# Axiom

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · **Русский**

Студия с приоритетом локальной работы для математического моделирования, симуляции и оптимизации

**1.0.0** · Локально-приоритетная студия математического моделирования. Опишите задачи планирования, перевозок, расписания или подобные на китайском или английском; агенты пишут Axiom Modeling Language (AML), устраивают гонку решателей с открытым кодом и экспортируют отчёты.

- Естественный язык → AML → гонка решателей (HiGHS, CBC, SCIP, OR-Tools, ECOS, SciPy и необязательные коммерческие решатели).
- Чувствительность, сценарии, Монте-Карло и экспортируемые отчёты. Интерфейс по умолчанию на упрощённом китайском и может переключаться на английский.
- Оболочка Electron + побочный процесс FastAPI (по умолчанию `:43124`) + SQLite; тот же веб-интерфейс может работать в браузере отдельно.
- Экспорт в Pyomo, PuLP, CVXPY, AMPL, GAMS, LP/MPS и связанные форматы.

- Рабочий стол: Electron + React + TypeScript + Vite + shadcn
- Сервер: Python 3.11+, FastAPI, SQLAlchemy
- Решение: HiGHS / PuLP / OR-Tools / CVXPY и др. (см. `backend/pyproject.toml`)

Исходный код в корне репозитория. В этом репозитории установщиков нет. Интерфейс (Vite `:43123`) и сервер (FastAPI `:43124`) должны работать вместе.

Требуются Python 3.11+ (рекомендуется 3.12) и Node.js 22+. См. `backend/pyproject.toml` и [docs/solvers.md](docs/solvers.md) для необязательных системных решателей.

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

```

## Снимки экрана

![Главная Axiom: начало моделирования на примере продуктового микса](docs/screenshots/01-main.png)

*Главная Axiom: начало моделирования на примере продуктового микса*

![Задача о назначениях: вкладки требований и жизненного цикла](docs/screenshots/02-issue-requirements.png)

*Задача о назначениях: вкладки требований и жизненного цикла*

![Результаты решателя для модели продуктового набора: целевое значение 1 628,5714 от HiGHS](docs/screenshots/03-solver-results.png)

*Результаты решателя для модели продуктового набора: целевое значение 1 628,5714 от HiGHS*

## Возможности

- Естественный язык → AML → гонка решателей (HiGHS, CBC, SCIP, OR-Tools, ECOS, SciPy и необязательные коммерческие решатели).
- Чувствительность, сценарии, Монте-Карло и экспортируемые отчёты. Интерфейс по умолчанию на упрощённом китайском и может переключаться на английский.
- Оболочка Electron + побочный процесс FastAPI (по умолчанию `:43124`) + SQLite; тот же веб-интерфейс может работать в браузере отдельно.
- Экспорт в Pyomo, PuLP, CVXPY, AMPL, GAMS, LP/MPS и связанные форматы.

## Требования

- Рабочий стол: Electron + React + TypeScript + Vite + shadcn
- Серверная часть: Python 3.11+, FastAPI, SQLAlchemy
- Решение: HiGHS / PuLP / OR-Tools / CVXPY и др. (см. `backend/pyproject.toml`)

## Установка

Исходный код в корне репозитория. В этом репозитории установщиков нет. Интерфейс (Vite `:43123`) и сервер (FastAPI `:43124`) должны работать вместе.

Требуются Python 3.11+ (рекомендуется 3.12) и Node.js 22+. См. `backend/pyproject.toml` и [docs/solvers.md](docs/solvers.md) для необязательных системных решателей.

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

cd ../frontend
npm install
```

Оставьте оба процесса запущенными:


## Технологии

- Рабочий стол: Electron + React + TypeScript + Vite + shadcn
- Сервер: Python 3.11+, FastAPI, SQLAlchemy
- Решение: HiGHS / PuLP / OR-Tools / CVXPY и др. (см. backend/pyproject.toml)

## Участие

Приветствуются обращения и запросы на слияние. См. [CONTRIBUTING.md](CONTRIBUTING.md). Если есть [SECURITY.md](SECURITY.md), сообщайте о проблемах безопасности конфиденциально по описанной там процедуре и соблюдайте [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Лицензия

В этом репозитории нет файла LICENSE, поэтому лицензия не указана.

## 版本检查与更新

- **当前版本**：见本仓库 `package.json` / `VERSION` / 应用关于对话框中的版本号。
- **检查最新版**：打开 [GitHub Releases](https://github.com/gatesenman/axiom/releases/latest)，或在桌面应用中使用 **帮助 → 检查更新…**（若提供）。
- **在线更新**：桌面安装版可从关于/帮助入口下载最新 Release 安装包并打开安装；库与 CLI 请使用对应包管理器或 `git pull` 后按文档重新安装。
- **命令行检查（可选）**：

```bash
curl -s https://api.github.com/repos/gatesenman/axiom/releases/latest | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('tag_name'), d.get('html_url'))"
```

## 版权说明

Copyright © 2026 gaosichun540（ken · https://x.com/gaosichun540）

