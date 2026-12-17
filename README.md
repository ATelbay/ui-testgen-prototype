# ui-testgen-prototype

Прототип компонентов фреймворка генерации UI-тестов Android на основе LLM
и динамического анализа интерфейса. Магистерский проект CSE7942 Research
Project, автор — Тельбай Арыстан (7M06101 Software Engineering).

[![CI](https://github.com/ATelbay/ui-testgen-prototype/actions/workflows/ci.yml/badge.svg)](https://github.com/ATelbay/ui-testgen-prototype/actions/workflows/ci.yml)

## Состояние

Реализована минимальная рабочая цепочка фреймворка (НИРМ 3, декабрь 2026):
сценарий на естественном языке → пошаговое планирование моделью в Test IR →
проверка каждого локатора по снимку текущего экрана с исправлением по
диагностике → класс UIAutomator → сборка и запуск против установленного приложения.

- `src/uitestgen/snapshot.py`, `validator.py` — разбор дампа UIAutomator и проверка
  локатора (`found` / `ambiguous` / `absent`), реализации `naive` и `indexed`;
- `locator.py` — локаторы Test IR с якорем по метке (`clickable` + `has_descendant`,
  семантика UIAutomator `hasDescendant`) и диагностика для исправления;
- `ir.py` — Test IR v1 (`tap`, `replace_text`, `assert_visible`, `assert_text`, `back`);
- `emit_uiautomator.py` — генерация класса Kotlin UIAutomator (ровно одно совпадение на поиск);
- `device.py`, `runner.py` — adb, сборка и запуск тестов в `harness/`;
- `planner.py` — пошаговый планировщик методов B (без проверки) и C (с проверкой);
- `llm.py`, `agent.py` — модели через CLI (Claude Code, Codex, agy) и метод A (кодинг-агент).

Не реализованы генератор Compose UI Test, реляционные локаторы, прокрутка и
снятие иерархии всех окон.

## Пилот НИРМ 3

Протокол и сценарии: `data/pilot/` (предрегистрация — коммит `f4111f7`, поправка —
`f802c0e`). Запуск и анализ:

```bash
python scripts/run_pilot.py --methods A,B,C --providers claude,codex,agy
python analysis/pilot_metrics.py
python analysis/audit_packet.py        # пакет для аудита без указания метода
python scripts/probe_validator.py      # сверка валидатора с UiDevice.findObjects
```

Результаты: `results/pilot/` (27 генераций, аудит GPT-6.3 Astra), `results/pilot_v2/`
(повторный прогон B/C после поправки формата описания экрана), `results/analysis/probe/`.
Нужны эмулятор с установленными Reply и Jetchat из `android/compose-samples`
(коммит `924e1b5`), JDK 17 и вход в CLI провайдеров. Рабочие папки и полные
транскрипты агентов в репозиторий не входят.

## Структура

```text
src/uitestgen/        исходный код прототипа
harness/              Android-проект для сборки и запуска тестов UIAutomator
tests/                модульные, регрессионный и smoke-тесты (unittest)
benchmarks/           снятие дампов (adb), микробенчмарк, профилирование
data/snapshots/       8 реальных дампов экранов Settings (Android 17, эмулятор)
results/              результаты экспериментов практики 8 и их анализ (analysis/)
analysis/             статистический анализ и рисунки (практика 10, статья IHCAIS 2026)
docs/                 план бенчмаркинга
scripts/reproduce.sh  повтор проверок и измерений
.github/workflows/    конфигурация CI (GitHub Actions)
```

## Требования

Нужен CPython 3.9 или новее. Код использует только стандартную библиотеку,
поэтому внешние пакеты не устанавливаются (см. `requirements.txt`). Для
повторного снятия дампов дополнительно нужны Android SDK Platform Tools (`adb`)
и запущенный эмулятор или устройство.

## Quick start (CLI)

Выполняйте команды из корня репозитория в активном окружении `.venv`.
Для `draft` и `generate` войдите в CLI выбранного провайдера (`claude` по
умолчанию, также доступны `codex` и `agy`). Для `generate` и `run` нужны
JDK 17, Android SDK и доступное через adb устройство с установленным приложением.

**Используйте тестовое устройство.** Планировщик и каждый повтор теста
очищают данные приложения (`pm clear`). Даже с `--no-run` планировщик
выполняет действия на устройстве.

```bash
export PYTHONPATH=src
python -m uitestgen doctor --provider claude

python -m uitestgen draft --package com.example.compose.jetchat \
  --feature "В чате composers можно открыть информацию о канале и закрыть диалог кнопкой CLOSE" \
  --out results/local/drafts
```

До первой сборки `doctor` сообщит об отсутствии APK harness. Команда
`generate` сама соберёт и установит их. Описание фичи можно передать
из файла через `--feature-file`. Команда `draft` запишет 2–5 черновиков.
Откройте `results/local/drafts/draft_1.json`, исправьте `scenario` и
**утвердите каждый пункт `expected_results`** по требованиям приложения.
В примере ниже оставьте `scenario_id` равным `draft_1`.

```bash
python -m uitestgen generate --scenario results/local/drafts/draft_1.json \
  --out results/local/generated --no-run

python -m uitestgen run --test results/local/generated/Draft_1.kt \
  --package com.example.compose.jetchat --repeats 3
```

По умолчанию `generate` использует `C2s` (можно выбрать `--method C2`),
сохраняет `ir.json`, `generation.json` и при успехе Kotlin-класс в
`results/cli/<scenario_id>-<время>/`, затем запускает тест три раза.
В примере `--no-run` оставляет прогоны для отдельной команды `run`.

Сценарий с известными ожидаемыми результатами можно создать вручную без модели.

```bash
python -m uitestgen scenario --id jetchat_info --app Jetchat \
  --package com.example.compose.jetchat --text "Открыть информацию о канале и нажать CLOSE" \
  --expect "Появился диалог с текстом Functionality not available 🙈" \
  --expect "Диалог исчез, виден чат composers" -o results/local/jetchat_info.json
```

## Быстрая проверка

Команды выполняются из корня репозитория:

```bash
python3 -m venv .venv && source .venv/bin/activate
python -m unittest discover -s tests -t . -v
python benchmarks/bench_validator.py --quick --output results/local
```

Ожидается `OK` для всех тестов и файл `results/local/summary.csv` со
строками для `naive` и `indexed`. Флаг `--quick` уменьшает объём нагрузки.
Это проверка работоспособности, а не измерение.

## Воспроизведение эксперимента практики 8

Полный повтор без эмулятора использует сохранённые дампы:

```bash
scripts/reproduce.sh
```

Скрипт запускает тесты, микробенчмарк (`results/micro/`) и профилирование
(`results/profile/`). На Apple M4 Pro полный прогон занимает около 5 минут.
Состав нагрузки и результаты проверки локаторов при повторе совпадают.
Абсолютные задержки и ускорение зависят от процессора и интерпретатора
и оцениваются заново на каждом стенде.

Повторное снятие дампов и задержки `uiautomator dump` выполняется отдельно.
Эмулятор нужно остановить до микробенчмарка, как в практике 8:

```bash
emulator -avd <AVD> -no-window -no-audio -no-snapshot -read-only &
adb wait-for-device
scripts/reproduce.sh --capture   # только дампы и results/macro
adb emu kill
scripts/reproduce.sh             # тесты и микробенчмарк без эмулятора
```

Параметры, которые фиксируют воспроизводимость:

| Параметр | Значение | Где задан |
| --- | --- | --- |
| Seed генерации локаторов | 42 | `bench_validator.py --seed` |
| Масштабы дерева | 1, 2, 4, 8, 16, 32 | `--scales` |
| Локаторов на экран | 100 (40 % уникальные, 20 % составные, 20 % неоднозначные, 20 % отсутствующие) | `--queries`, `workload.SELECTOR_MIX` |
| Повторы | 3 прогрева + 20 замеров × 5 отдельных процессов | `--warmup`, `--repeats`, `--process-runs` |
| Образ эмулятора | `system-images;android-37.1;google_apis_playstore_ps16k;arm64-v8a` | `results/macro/device.json` |

Каждый запуск сохраняет конфигурацию, версию Python, ОС, процессор и commit
Git в `results/micro/run.json`. Поле `git_dirty` показывает, были ли
незафиксированные изменения в `src/` и `benchmarks/`. Скрипт не запрещает
измерения при `true`, поэтому такие результаты не следует фиксировать
в репозитории.

## Анализ результатов (практика 10)

Скрипт `analysis/analyze_results.py` заново анализирует сохранённые данные
практики 8 (`results/macro`, `results/micro`) и записывает в
`results/analysis/` статистики (`stats.json`, `validator_by_scale.csv`)
и рисунки. Единица вывода — экран (n = 8). Общая медиана дампа считается
по всем 80 замерам, а её интервал — двухуровневым бутстрэпом (экраны, затем
повторы; 10 000 выборок, seed 42). Для ускорения, порога q* и наклона замеры
сначала сводятся к медиане экрана; ускорение усредняется геометрически
с t-интервалом на логарифмической шкале, интервал наклона — бутстрэп по экранам.
Статистика использует только стандартную библиотеку; для рисунков нужен
matplotlib (`analysis/requirements.txt`):

```bash
pip install -r analysis/requirements.txt
python analysis/analyze_results.py               # статистики и рисунки
python analysis/analyze_results.py --no-figures  # без matplotlib
```

## Материалы статьи IHCAIS 2026

Статья для воркшопа IHCAIS 2026 опирается на те же сохранённые данные.
`analysis/addressability.py` проверяет на восьми дампах, какие точные
локаторы существуют для кликабельных элементов (кликабельный, включённый,
с непустыми границами): по собственным атрибутам, только через уникальную
подпись-потомка или никакие (таблица 3 статьи). Результат записывается
в `results/analysis/addressability.json`; нужна только стандартная
библиотека. `analysis/paper_figures.py` строит английский рисунок 2
(`results/analysis/fig_results_en.png` и `.pdf`), для него нужен matplotlib.

```bash
python analysis/addressability.py
python analysis/paper_figures.py
```

## Тесты и CI

| Файл | Что проверяет |
| --- | --- |
| `tests/test_snapshot.py` | разбор границ, порядок обхода, флаги, ошибки формата |
| `tests/test_validator.py` | контракт валидатора для обеих реализаций; регрессию `naive` = `indexed` на реальных дампах, включая все сочетания атрибутов каждого элемента |
| `tests/test_workload.py` | детерминированность и пропорции нагрузки, сохранение исходов при масштабировании |
| `tests/test_benchmark_smoke.py` | полный запуск бенчмарка в режиме `--quick` |
| `tests/test_addressability.py` | числа таблицы 3 статьи IHCAIS 2026 по сохранённым дампам |

Workflow `.github/workflows/ci.yml` запускается при push в `main`,
pull request и вручную. На Python 3.9 и 3.12 он компилирует исходники,
выполняет все тесты и smoke-прогон бенчмарка, затем сохраняет его CSV
как артефакт сборки. Пороговые значения времени в CI не проверяются:
общие раннеры GitHub дают нестабильные времена. Корректность ускоренной
реализации проверяет регрессионный тест, а производительность измеряется
локально на фиксированном стенде.

## Данные и лицензия

Код распространяется по лицензии MIT (`LICENSE`). Дампы в `data/snapshots/`
содержат тексты интерфейса системного приложения Settings из образа
эмулятора. Они не являются собственными материалами автора и не входят
в лицензию MIT. Источник и условия описаны в `data/README.md`.
