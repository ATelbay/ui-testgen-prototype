"""LLM access through the vendors' command-line tools (subscription login, no API keys).

Two modes are used in the pilot:

* ``complete`` -- a single prompt without tools, for the planner of methods B and C;
* ``run_agent`` -- a coding-agent session with tool access in a workspace, for method A.

Every call returns the raw usage object reported by the CLI; nothing is summed or
re-derived here, so the analysis can decide how to count cached tokens.
"""
from dataclasses import asdict, dataclass, field
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time
from typing import Any, Dict, List, Optional

# Pairs "agent - model" fixed in the pre-registration.
PROVIDERS = {
    "claude": {"model": "claude-opus-5-5", "label": "Claude Code / Opus 5.5"},
    "codex": {"model": "gpt-6.2-sol", "label": "Codex / GPT-6.2 Sol"},
    "agy": {"model": "gemini-4-neon-medium", "label": "agy / Gemini 4 Neon (medium)"},
}


@dataclass
class LLMCall:
    provider: str
    model: str
    ok: bool
    text: str
    seconds: float
    usage: Dict[str, Any] = field(default_factory=dict)
    error: str = ""
    raw_tail: str = ""
    stdout: str = field(default="", repr=False)

    def to_dict(self) -> Dict[str, Any]:
        data = asdict(self)
        data.pop("stdout", None)
        return data


def _claude_cmd(model: str, prompt: str, agent: bool) -> List[str]:
    cmd = ["claude", "-p", prompt, "--model", model,
           "--strict-mcp-config", "--setting-sources", "", "--no-session-persistence"]
    if agent:
        # stream-json keeps the full transcript (tool calls) for the audit
        cmd += ["--permission-mode", "bypassPermissions", "--output-format", "stream-json", "--verbose"]
    else:
        cmd += ["--tools", "", "--output-format", "json"]
    return cmd


def _codex_cmd(model: str, prompt: str, agent: bool, cwd: str) -> List[str]:
    cmd = ["codex", "exec", "--json", "-m", model, "--skip-git-repo-check", "--ephemeral", "-C", cwd]
    if agent:
        cmd += ["--dangerously-bypass-approvals-and-sandbox"]
    else:
        cmd += ["-s", "read-only"]
    return cmd + [prompt]


def _agy_cmd(model: str, prompt: str, agent: bool) -> List[str]:
    cmd = ["agy", "-p", prompt, "--model", model, "--output-format", "json",
           "--disable-slash-commands"]
    if agent:
        cmd += ["--dangerously-skip-permissions"]
    else:
        cmd += ["--mode", "plan"]
    return cmd


def _parse(provider: str, stdout: str) -> (bool, str, Dict[str, Any], str):
    """Final text, usage and error from the CLI's JSON output."""
    if provider == "claude":
        lines = [l for l in stdout.splitlines() if l.strip().startswith("{")]
        results = [json.loads(l) for l in lines if '"type":"result"' in l.replace(" ", "")]
        data = results[-1] if results else json.loads(stdout)
        usage = {"usage": data.get("usage", {}), "modelUsage": data.get("modelUsage", {}),
                 "num_turns": data.get("num_turns"), "total_cost_usd": data.get("total_cost_usd")}
        return (not data.get("is_error", False)), data.get("result", ""), usage, data.get("subtype", "")
    if provider == "codex":
        text, usage, error, turns = "", {}, "", 0
        for line in stdout.splitlines():
            line = line.strip()
            if not line.startswith("{"):
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            kind = event.get("type")
            if kind == "item.completed" and event.get("item", {}).get("type") == "agent_message":
                text = event["item"].get("text", "")
            elif kind == "turn.completed":
                turns += 1
                usage = event.get("usage", {})
            elif kind in ("turn.failed", "error"):
                error = json.dumps(event)[:500]
        usage = {"usage": usage, "turns": turns}
        return (bool(text) and not error), text, usage, error
    if provider == "agy":
        data = json.loads(stdout)
        usage = {"usage": data.get("usage", {}), "num_turns": data.get("num_turns")}
        ok = data.get("status") == "SUCCESS"
        return ok, data.get("response", ""), usage, "" if ok else str(data.get("status", ""))
    raise ValueError(provider)


def _run(provider: str, prompt: str, agent: bool, cwd: str, timeout: float,
         env: Optional[Dict[str, str]] = None) -> LLMCall:
    model = PROVIDERS[provider]["model"]
    if provider == "claude":
        cmd = _claude_cmd(model, prompt, agent)
    elif provider == "codex":
        cmd = _codex_cmd(model, prompt, agent, cwd)
    else:
        cmd = _agy_cmd(model, prompt, agent)
    start = time.perf_counter()
    try:
        done = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout,
                              stdin=subprocess.DEVNULL, env=env)
    except subprocess.TimeoutExpired as exc:
        out = exc.stdout.decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        return LLMCall(provider, model, False, "", time.perf_counter() - start,
                       error="timeout after {} s".format(timeout), raw_tail=out[-2000:], stdout=out)
    seconds = time.perf_counter() - start
    try:
        ok, text, usage, error = _parse(provider, done.stdout)
    except (json.JSONDecodeError, KeyError) as exc:
        return LLMCall(provider, model, False, "", seconds, error="unparsable output: {}".format(exc),
                       raw_tail=(done.stdout + done.stderr)[-2000:])
    return LLMCall(provider, model, ok and done.returncode == 0, text, seconds, usage,
                   error or (done.stderr[-500:] if done.returncode else ""),
                   raw_tail="" if ok else (done.stdout + done.stderr)[-2000:],
                   stdout=done.stdout if agent else "")


def complete(provider: str, prompt: str, timeout: float = 300) -> LLMCall:
    """One prompt, no tools, run in an empty temporary directory."""
    with tempfile.TemporaryDirectory(prefix="uitestgen-llm-") as empty:
        return _run(provider, prompt, agent=False, cwd=empty, timeout=timeout)


def run_agent(provider: str, prompt: str, workspace: Path, timeout: float,
              env: Optional[Dict[str, str]] = None) -> LLMCall:
    """A coding-agent session with full tool access inside ``workspace``."""
    return _run(provider, prompt, agent=True, cwd=str(workspace), timeout=timeout, env=env)


class Session:
    """One CLI conversation reused across calls (iteration 3, method C2s).

    The first ``send`` starts a conversation, later calls resume it with the CLI's own mechanism
    (``claude --session-id``/``--resume``, ``codex exec resume``, ``agy --conversation``), so the
    CLI's system instructions and the earlier turns are not re-sent as new input. All calls run in
    one private empty directory (sessions of claude and agy are stored per working directory).
    The usage object of every call is kept raw, as in ``complete``.
    """

    def __init__(self, provider: str, timeout: float = 300):
        import uuid
        self.provider = provider
        self.model = PROVIDERS[provider]["model"]
        self.timeout = timeout
        self.dir = tempfile.mkdtemp(prefix="uitestgen-session-")
        self.id: Optional[str] = str(uuid.uuid4()) if provider == "claude" else None
        self.turns = 0

    def _cmd(self, prompt: str) -> List[str]:
        if self.provider == "claude":
            cmd = ["claude", "-p", prompt, "--model", self.model, "--strict-mcp-config",
                   "--setting-sources", "", "--tools", "", "--output-format", "json"]
            return cmd + (["--session-id", self.id] if self.turns == 0 else ["--resume", self.id])
        if self.provider == "codex":
            if self.turns == 0:
                return ["codex", "exec", "--json", "-m", self.model, "--skip-git-repo-check",
                        "-C", self.dir, "-s", "read-only", prompt]
            return ["codex", "exec", "resume", self.id, "--json", "-m", self.model,
                    "--skip-git-repo-check", prompt]
        cmd = ["agy", "-p", prompt, "--model", self.model, "--output-format", "json",
               "--disable-slash-commands", "--mode", "plan"]
        return cmd + (["--conversation", self.id] if self.turns else [])

    def _session_id(self, stdout: str) -> Optional[str]:
        for line in stdout.splitlines():
            line = line.strip()
            if not line.startswith("{"):
                continue
            try:
                data = json.loads(line)
            except json.JSONDecodeError:
                continue
            for key in ("thread_id", "conversation_id", "conversationId", "session_id", "sessionId"):
                if isinstance(data.get(key), str):
                    return data[key]
        return None

    def send(self, prompt: str) -> LLMCall:
        start = time.perf_counter()
        try:
            done = subprocess.run(self._cmd(prompt), cwd=self.dir, capture_output=True, text=True,
                                  timeout=self.timeout, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return LLMCall(self.provider, self.model, False, "", time.perf_counter() - start,
                           error="timeout after {} s".format(self.timeout))
        seconds = time.perf_counter() - start
        try:
            ok, text, usage, error = _parse(self.provider, done.stdout)
        except (json.JSONDecodeError, KeyError) as exc:
            return LLMCall(self.provider, self.model, False, "", seconds,
                           error="unparsable output: {}".format(exc), raw_tail=(done.stdout + done.stderr)[-2000:])
        if self.turns == 0 and self.provider != "claude":
            self.id = self._session_id(done.stdout)
            if self.id is None:
                ok, error = False, error or "no session id in the CLI output"
        if self.provider in ("codex", "agy"):
            # codex exec resume and agy --conversation report the usage of the whole conversation
            # so far (results/iter3/debug/session_probe.json); keep it and store the per-turn delta
            raw = dict(usage.get("usage") or {})
            prev = getattr(self, "_last_raw", {})
            usage["cumulative"] = raw
            usage["usage"] = {k: (v - prev.get(k, 0) if isinstance(v, (int, float)) else v)
                              for k, v in raw.items()}
            self._last_raw = raw
        elif self.provider == "claude":
            # claude --resume: "usage" is per turn, but "modelUsage" (used by the analysis) is
            # cumulative over the session; store the per-turn delta per model
            raw = usage.get("modelUsage") or {}
            prev = getattr(self, "_last_model_usage", {})
            usage["modelUsage_cumulative"] = raw
            usage["modelUsage"] = {
                model: {k: (v - prev.get(model, {}).get(k, 0) if isinstance(v, (int, float)) else v)
                        for k, v in fields.items()}
                for model, fields in raw.items()}
            self._last_model_usage = raw
        usage["session_turn"] = self.turns
        self.turns += 1
        return LLMCall(self.provider, self.model, ok and done.returncode == 0, text, seconds, usage,
                       error or (done.stderr[-500:] if done.returncode else ""),
                       raw_tail="" if ok else (done.stdout + done.stderr)[-2000:])

    def close(self) -> None:
        import shutil
        shutil.rmtree(self.dir, ignore_errors=True)


def extract_json(text: str) -> Optional[Dict[str, Any]]:
    """First JSON object in a model reply (tolerates code fences and prose)."""
    start = text.find("{")
    while start != -1:
        depth, in_string, escape = 0, False, False
        for pos in range(start, len(text)):
            ch = text[pos]
            if in_string:
                if escape:
                    escape = False
                elif ch == "\\":
                    escape = True
                elif ch == '"':
                    in_string = False
                continue
            if ch == '"':
                in_string = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    try:
                        value = json.loads(text[start:pos + 1])
                        if isinstance(value, dict):
                            return value
                    except json.JSONDecodeError:
                        pass
                    break
        start = text.find("{", start + 1)
    return None
