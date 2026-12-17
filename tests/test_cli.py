"""CLI tests with no device, Gradle or model processes."""
from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from tests import ROOT
from uitestgen import cli, llm, planner2, runner
from uitestgen.ir import TestIR


SCENARIO = ROOT / "data/iter2/scenarios/jetchat_info.json"
PACKAGE = "com.example.compose.jetchat"


class CliTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)
        self.which = self.mock(cli.shutil, "which", return_value="/bin/claude")
        self.complete = self.mock(llm, "complete")
        self.dev = self.mock(cli.device, "Device").return_value
        self.dev.run.return_value = Mock(returncode=0, stdout="device\n")
        self.build = self.mock(runner, "build", return_value=runner.BuildResult(True, 1, ""))
        self.install = self.mock(runner, "install")
        self.source = self.mock(runner, "install_test_source")
        self.runs = self.mock(runner, "run_repeated", return_value=[runner.RunResult("pass", 1, "")])
        self.generate = self.mock(planner2, "generate2")

    def mock(self, obj, name, **kwargs):
        replacement = patch.object(obj, name, **kwargs)
        self.addCleanup(replacement.stop)
        return replacement.start()

    def invoke(self, *args, status=0):
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            result = cli.main(list(map(str, args)))
        self.assertEqual(result, status, stderr.getvalue() or stdout.getvalue())
        return stdout.getvalue() + stderr.getvalue()

    def test_arguments(self):
        parser = cli.build_parser()
        args = parser.parse_args(["generate", "--scenario", "input.json"])
        self.assertEqual((args.method, args.provider, args.repeats, args.no_run), ("C2s", "claude", 3, False))
        for argv in (["generate", "--scenario", "s", "--method", "B2"],
                     ["run", "--test", "T.kt", "--package", PACKAGE, "--repeats", "0"],
                     ["doctor", "--provider", "unknown"],
                     ["draft", "--package", PACKAGE, "--out", ".", "--feature", "a", "--feature-file", "b"]):
            with self.subTest(argv=argv), redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                parser.parse_args(argv)

    def test_scenario(self):
        path = self.out / "new" / "info.json"
        self.invoke("scenario", "--id", "info", "--package", PACKAGE, "--text", "Открыть чат",
                    "--expect", "Виден заголовок", "--expect", "Видны сообщения", "-o", path)
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data, {"scenario_id": "info", "app": PACKAGE, "package": PACKAGE,
                                "scenario": "Открыть чат", "expected_results": ["Виден заголовок", "Видны сообщения"]})
        self.assertEqual(len(planner2.Scenario2.from_dict(data).checkpoints), 2)

    def test_invalid_scenario_before_device_access(self):
        path = self.out / "bad.json"
        data = json.loads(SCENARIO.read_text(encoding="utf-8"))
        for key, value in (("scenario_id", "../escape"), ("expected_results", "text"),
                           ("expected_results", [" "]), ("package", "bad package")):
            with self.subTest(key=key):
                path.write_text(json.dumps({**data, key: value}), encoding="utf-8")
                self.assertIn(key, self.invoke("generate", "--scenario", path, status=1))
        self.dev.run.assert_not_called()
        self.generate.assert_not_called()

    def test_draft_from_file_for_review(self):
        feature = self.out / "feature.txt"
        feature.write_text("Информация о канале", encoding="utf-8")
        drafts = [{"scenario": "Открыть", "expected_results": ["Виден диалог"], "package": "other.app"},
                  {"scenario": "Закрыть", "expected_results": ["Виден чат"]}]
        reply = json.dumps({"scenarios": drafts})
        self.complete.return_value = llm.LLMCall("codex", "fake", True, reply, 1)
        args = ("draft", "--feature-file", feature, "--package", PACKAGE, "--provider", "codex",
                "--out", self.out / "drafts")
        output = self.invoke(*args)
        self.assertIn("утвердить человек", output)
        provider, prompt = self.complete.call_args.args
        self.assertEqual(provider, "codex")
        self.assertIn("Информация о канале", prompt)
        paths = sorted((self.out / "drafts").iterdir())
        self.assertEqual([p.name for p in paths], ["draft_1.json", "draft_2.json"])
        for path, draft in zip(paths, drafts):
            sc = planner2.Scenario2.from_dict(json.loads(path.read_text(encoding="utf-8")))
            self.assertEqual((sc.scenario_id, sc.package, sc.text), (path.stem, PACKAGE, draft["scenario"]))
            self.assertEqual(sc.checkpoints[0].expected, draft["expected_results"][0])
        paths[1].write_text("reviewed", encoding="utf-8")
        paths[0].unlink()
        self.invoke(*args, status=1)
        self.assertFalse(paths[0].exists())
        self.assertEqual(paths[1].read_text(encoding="utf-8"), "reviewed")
        self.generate.assert_not_called()
        self.build.assert_not_called()

    def test_invalid_drafts_leave_no_files(self):
        valid = {"scenario": "Open", "expected_results": ["Dialog"]}
        for drafts in ([valid], [valid] * 6, [valid, {}]):
            self.complete.return_value = llm.LLMCall("claude", "fake", True, json.dumps({"scenarios": drafts}), 1)
            self.invoke("draft", "--feature", "Info", "--package", PACKAGE, "--out", self.out, status=1)
            self.assertEqual(list(self.out.iterdir()), [])

    def test_missing_provider(self):
        self.which.return_value = None
        output = self.invoke("draft", "--feature", "Info", "--package", PACKAGE, "--out", self.out, status=1)
        self.assertIn("claude", output)
        self.complete.assert_not_called()

    def test_doctor(self):
        self.mock(cli.device, "find_adb", return_value="/bin/adb")
        self.mock(runner, "_env", return_value={"JAVA_HOME": "/jdk"})
        self.mock(cli.os, "access", return_value=True)
        apk = self.mock(Path, "is_file", return_value=True)
        self.invoke("doctor", "--provider", "agy")
        self.which.assert_called_once_with("agy")
        self.assertEqual(apk.call_count, 2)
        self.dev.run.assert_called_once_with("get-state", check=False, timeout=10)
        self.build.assert_not_called()
        self.install.assert_not_called()
        self.complete.assert_not_called()

    def test_doctor_reports_independent_failures(self):
        self.mock(cli.device, "find_adb", side_effect=FileNotFoundError("no adb"))
        self.mock(runner, "_env", return_value={})
        self.mock(Path, "is_file", return_value=False)
        self.which.return_value = None
        output = self.invoke("doctor", status=1)
        for message in ("no adb", "JAVA_HOME", "claude", "harness"):
            self.assertIn(message, output)

    def test_no_device(self):
        self.dev.run.return_value = Mock(returncode=1, stderr="offline")
        self.assertIn("offline", self.invoke("generate", "--scenario", SCENARIO, status=1))
        self.build.assert_not_called()

    def generation(self, status="completed"):
        usage = {"modelUsage": {"fake": {"inputTokens": 100, "outputTokens": 5}}}
        attempt = planner2.Attempt2({"usage": usage}, None, "done")
        step = planner2.PlannedStep2(1, 2, 3, [attempt])
        ir = TestIR("jetchat_info", PACKAGE).to_dict()
        self.generate.return_value = planner2.GenerationResult2(
            "C2s", "claude", "jetchat_info", status, ir, [step], 2.5, 1, 0, {})
        return ("generate", "--scenario", SCENARIO, "--out", self.out)

    def test_generate_and_run(self):
        output = self.invoke(*self.generation())
        self.assertIn("100", output)
        self.assertIn("pass", output)
        self.assertEqual(self.dev.snapshot_mode, "instrumentation")
        self.assertEqual(self.generate.call_args.args[2:], ("claude", "C2s"))
        self.assertEqual(self.build.call_count, 2)
        self.assertEqual(self.install.call_count, 2)
        self.runs.assert_called_once_with(self.dev, "Jetchat_info", PACKAGE, 3)
        self.assertEqual({p.name for p in self.out.iterdir()}, {"generation.json", "ir.json", "Jetchat_info.kt"})
        self.assertEqual(json.loads((self.out / "ir.json").read_text()), self.generate.return_value.ir)

    def test_no_run_then_replay(self):
        self.invoke(*self.generation(), "--no-run", "--method", "C2")
        self.assertEqual(self.generate.call_args.args[-1], "C2")
        self.build.assert_called_once()
        self.source.assert_not_called()
        self.runs.assert_not_called()
        test = (self.out / "Jetchat_info.kt").rename(self.out / "renamed.kt")
        self.invoke("run", "--test", test, "--package", "other.app", status=1)
        self.runs.assert_not_called()
        self.runs.return_value = [runner.RunResult("fail", 1, "missing")]
        self.invoke("run", "--test", test, "--package", PACKAGE, "--repeats", "1", status=1)
        self.runs.assert_called_once_with(self.dev, "Jetchat_info", PACKAGE, 1)

    def test_partial_generation(self):
        self.assertIn("unresolved", self.invoke(*self.generation("unresolved"), status=1))
        self.assertEqual({p.name for p in self.out.iterdir()}, {"generation.json", "ir.json"})
        self.runs.assert_not_called()
