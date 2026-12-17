"""Подготовка сценариев, генерация и запуск UI-тестов Android."""
import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

from . import device, llm, planner2, runner

sys.path.insert(0, str(runner.ROOT))  # analysis/ lives next to src/, not inside the package
from analysis.pilot_metrics import tokens  # noqa: E402
from .emit_uiautomator import class_name_for, emit
from .ir import TestIR


def _positive(value):
    count = int(value)
    if count < 1:
        raise argparse.ArgumentTypeError("нужно положительное число")
    return count


def build_parser():
    parser = argparse.ArgumentParser(prog="python -m uitestgen", description=__doc__)
    commands = parser.add_subparsers(required=True, dest="command")
    scenario = commands.add_parser("scenario", help="записать сценарий в JSON")
    scenario.add_argument("--id", required=True)
    scenario.add_argument("--app", help="название приложения (по умолчанию package)")
    scenario.add_argument("--text", required=True)
    scenario.add_argument("--expect", required=True, action="append", help="можно повторять")
    scenario.add_argument("-o", required=True, type=Path)
    scenario.set_defaults(handler=_scenario)

    draft = commands.add_parser("draft", help="предложить 2–5 сценариев для проверки человеком")
    feature = draft.add_mutually_exclusive_group(required=True)
    feature.add_argument("--feature")
    feature.add_argument("--feature-file", type=Path)
    draft.add_argument("--out", required=True, type=Path, help="каталог для черновиков")
    draft.set_defaults(handler=_draft)

    warning = "Внимание! Данные тестируемого приложения будут очищены."
    generate = commands.add_parser("generate", help="сгенерировать тест на устройстве",
                                   description=warning)
    generate.add_argument("--scenario", required=True, type=Path)
    generate.add_argument("--method", choices=("C2s", "C2"), default="C2s", help="по умолчанию C2s")
    generate.add_argument("--out", type=Path, help="по умолчанию results/cli/<id>-<время>/")
    generate.add_argument("--no-run", action="store_true",
                          help="пропустить прогоны теста (для генерации нужно устройство)")
    generate.set_defaults(handler=_generate)

    run = commands.add_parser("run", help="повторить готовый тест", description=warning)
    run.add_argument("--test", required=True, type=Path, help="сгенерированный файл .kt")
    run.set_defaults(handler=_run)

    doctor = commands.add_parser("doctor", help="проверить окружение без сборки и установки")
    doctor.set_defaults(handler=_doctor)
    for cmd in (scenario, draft, run):
        cmd.add_argument("--package", required=True, type=_package)
    for cmd in (draft, generate, doctor):
        cmd.add_argument("--provider", choices=llm.PROVIDERS, default="claude", help="по умолчанию claude")
    for cmd in (generate, run):
        cmd.add_argument("--repeats", type=_positive, default=3, help="число прогонов (по умолчанию 3)")
    return parser


def _package(value):
    if not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_]*(?:\.[a-zA-Z][a-zA-Z0-9_]*)+", value):
        raise argparse.ArgumentTypeError("некорректный package приложения")
    return value


def _validate(data):
    if not isinstance(data, dict):
        raise ValueError("сценарий должен быть объектом JSON")
    for key in ("scenario_id", "app", "package", "scenario"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"сценарий: нужна непустая строка {key}")
    if not re.fullmatch(r"[\w-][\w.-]*", data["scenario_id"]):
        raise ValueError("сценарий: недопустимый scenario_id")
    _package(data["package"])
    expected = data.get("expected_results")
    if not isinstance(expected, list) or not expected or not all(
            isinstance(item, str) and item.strip() for item in expected):
        raise ValueError("сценарий: expected_results должен содержать непустые строки")


def _write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(path)


def _scenario(args):
    data = dict(scenario_id=args.id, app=args.app or args.package, package=args.package,
                scenario=args.text, expected_results=args.expect)
    _validate(data)
    _write_json(args.o, data)
    return 0


def _provider(name):
    path = shutil.which(name)
    if not path:
        raise RuntimeError(f"CLI {name} не найден в PATH")
    return path


def _draft(args):
    feature = args.feature_file.read_text(encoding="utf-8") if args.feature_file else args.feature
    if not feature.strip():
        raise ValueError("описание фичи пустое")
    _provider(args.provider)
    prompt = (
        "Propose 2 to 5 distinct Android UI test scenarios for human review. "
        "Use the language of the feature description. Include concrete observable expected results. "
        "Do not run tools or write code. Return one JSON object of the form "
        '{"scenarios":[{"scenario":"...", "expected_results":["..."]}]}.\n'
        f"Package: {args.package}\nFeature:\n{feature}"
    )
    call = llm.complete(args.provider, prompt)
    if not call.ok:
        raise RuntimeError(f"{args.provider}: {call.error or 'нет ответа модели'}")
    drafts = (llm.extract_json(call.text) or {}).get("scenarios")
    if not isinstance(drafts, list) or not 2 <= len(drafts) <= 5:
        raise ValueError("ожидался ответ модели с массивом scenarios из 2–5 сценариев")
    files = {}
    for index, draft in enumerate(drafts, 1):
        if not isinstance(draft, dict):
            raise ValueError(f"черновик {index} должен быть объектом JSON")
        name = f"draft_{index}"
        data = dict(scenario_id=name, app=args.package, package=args.package,
                    scenario=draft.get("scenario"), expected_results=draft.get("expected_results"))
        _validate(data)
        path = args.out / f"{name}.json"
        if path.exists():
            raise ValueError(f"{path} уже существует, выберите другой каталог")
        files[path] = data
    for path, data in files.items():
        _write_json(path, data)
    print("Это черновики. Ожидаемые результаты должен утвердить человек. Тесты не создавались.")
    return 0


def _connected(adb=None):
    dev = device.Device(adb=adb)
    state = dev.run("get-state", check=False, timeout=10)
    if state.returncode or state.stdout.strip() != "device":
        raise RuntimeError("нет доступного устройства adb, проверьте adb devices: "
                           + (state.stderr or state.stdout).strip())
    return dev


def _doctor(args):
    ok = True
    try:
        adb = device.find_adb()
        print("adb:", adb)
        _connected(adb)
        print("Устройство: подключено")
    except (OSError, RuntimeError, subprocess.SubprocessError) as exc:
        print("adb/устройство:", exc)
        ok = False
    home = runner._env().get("JAVA_HOME")
    jdk = Path(home) / "bin" if home else None
    if jdk and all(os.access(jdk / tool, os.X_OK) for tool in ("java", "javac")):
        print("JDK:", home)
    else:
        print("JDK не найден, проверьте JAVA_HOME или JDK Android Studio")
        ok = False
    try:
        print(f"{args.provider}:", _provider(args.provider))
    except RuntimeError as exc:
        print(exc)
        ok = False
    for apk in (runner.APP_APK, runner.TEST_APK):
        if apk.is_file():
            print("harness:", apk)
        else:
            print("harness не собран, отсутствует", apk)
            ok = False
    return 0 if ok else 1


def _build_install(dev):
    build = runner.build()
    if not build.ok:
        raise RuntimeError("не удалось собрать harness:\n" + build.log_tail)
    runner.install(dev)


def _execute(dev, source, name, package, repeats):
    runner.install_test_source(source, name)
    _build_install(dev)
    runs = runner.run_repeated(dev, name, package, repeats)
    for index, run in enumerate(runs, 1):
        print(f"Прогон {index}: {run.outcome} ({run.seconds:.1f} с)")
        if run.message:
            print(run.message.splitlines()[0])
    return 0 if all(run.outcome == "pass" for run in runs) else 1


def _generate(args):
    data = json.loads(args.scenario.read_text(encoding="utf-8"))
    _validate(data)
    scenario = planner2.Scenario2.from_dict(data)
    _provider(args.provider)
    dev = _connected()
    name = class_name_for(scenario.scenario_id)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    out = args.out or runner.ROOT / "results" / "cli" / f"{scenario.scenario_id}-{stamp}"
    out.mkdir(parents=True, exist_ok=True)
    test = out / f"{name}.kt"
    if any(path.exists() for path in (test, out / "ir.json", out / "generation.json")):
        raise ValueError(f"в {out} уже есть результаты, выберите другой каталог")
    _build_install(dev)
    dev.snapshot_mode = "instrumentation"
    gen = planner2.generate2(dev, scenario, args.provider, args.method)
    _write_json(out / "generation.json", gen.to_dict())
    _write_json(out / "ir.json", gen.ir)
    print(f"Генерация: {gen.status} ({gen.seconds:.1f} с)")
    calls = [a.call for step in gen.steps for a in step.attempts]
    usage = tokens(args.provider, [call.get("usage") for call in calls])
    if any(usage.values()):
        print("Токены: вход {input}, из них кэш {cached}, выход {output}".format(**usage))
    if gen.status != "completed":
        if gen.status == "llm_error" and calls and calls[-1].get("error"):
            print(calls[-1]["error"], file=sys.stderr)
        return 1
    source = emit(TestIR.from_dict(gen.ir), name)
    test.write_text(source, encoding="utf-8")
    print(test)
    if args.no_run:
        return 0
    return _execute(dev, source, name, scenario.package, args.repeats)


def _run(args):
    if args.test.suffix != ".kt":
        raise ValueError("--test должен указывать на файл .kt")
    source = args.test.read_text(encoding="utf-8")
    match = re.search(r"^class (\w+)\s*\{", source, re.MULTILINE)
    if not match or not source.startswith("package " + runner.GENERATED_PACKAGE + "\n"):
        raise ValueError("ожидался класс UIAutomator, созданный командой generate")
    launch = re.search(r'^\s*val device = AppLauncher\.launch\("([^"]+)"\)', source, re.MULTILINE)
    if not launch or launch.group(1) != args.package:
        raise ValueError("--package не совпадает с приложением в тесте")
    return _execute(_connected(), source, match.group(1), args.package, args.repeats)


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        return args.handler(args)
    except (ValueError, argparse.ArgumentTypeError, OSError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        return 1
