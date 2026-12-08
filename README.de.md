# Axiom

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português](README.pt.md) · [Русский](README.ru.md)

Lokal zuerst ausgelegtes Studio für mathematische Modellierung, Simulation und Optimierung

**1.0.0** · Ein lokal vorrangiges Studio für mathematische Modellierung. Beschreiben Sie Planungs-, Transport-, Terminplanungs- oder ähnliche Probleme auf Chinesisch oder Englisch; Agenten schreiben Axiom Modeling Language (AML), lassen Open-Source-Solver gegeneinander antreten und exportieren Berichte.

- Natürliche Sprache → AML → Solver-Wettlauf (HiGHS, CBC, SCIP, OR-Tools, ECOS, SciPy und optionale kommerzielle Solver).
- Sensitivität, Szenarien, Monte Carlo und exportierbare Berichte. Die Oberfläche ist standardmäßig vereinfachtes Chinesisch und kann auf Englisch wechseln.
- Electron-Hülle + FastAPI-Beiprogramm (Standard `:43124`) + SQLite; dieselbe Web-Oberfläche kann allein im Browser laufen.
- Export nach Pyomo, PuLP, CVXPY, AMPL, GAMS, LP/MPS und verwandten Formaten.

- Desktop: Electron + React + TypeScript + Vite + shadcn
- Backend: Python 3.11+, FastAPI, SQLAlchemy
- Lösung: HiGHS / PuLP / OR-Tools / CVXPY u. a. (siehe `backend/pyproject.toml`)

Der Quellcode liegt im Wurzelverzeichnis des Repositories. Dieses Repository enthält keine Installer. Front-End (Vite `:43123`) und Backend (FastAPI `:43124`) müssen zusammen laufen.

Python 3.11+ (3.12 empfohlen) und Node.js 22+ sind erforderlich. Siehe `backend/pyproject.toml` und [docs/solvers.md](docs/solvers.md) für optionale System-Solver.

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

```

## Screenshots

![Axiom-Startseite: Modellierung am Produktmix-Beispiel starten](docs/screenshots/01-main.png)

*Axiom-Startseite: Modellierung am Produktmix-Beispiel starten*

![Zuordnungsproblem: Anforderungen- und Lebenszyklus-Tabs](docs/screenshots/02-issue-requirements.png)

*Zuordnungsproblem: Anforderungen- und Lebenszyklus-Tabs*

![Solver-Ergebnisse des Produktmix-Modells: Zielwert 1.628,5714 von HiGHS](docs/screenshots/03-solver-results.png)

*Solver-Ergebnisse des Produktmix-Modells: Zielwert 1.628,5714 von HiGHS*

## Funktionen

- Natürliche Sprache → AML → Solver-Wettlauf (HiGHS, CBC, SCIP, OR-Tools, ECOS, SciPy und optionale kommerzielle Solver).
- Sensitivität, Szenarien, Monte Carlo und exportierbare Berichte. Die Oberfläche ist standardmäßig vereinfachtes Chinesisch und kann auf Englisch wechseln.
- Electron-Hülle + FastAPI-Beiprogramm (Standard `:43124`) + SQLite; dieselbe Web-Oberfläche kann allein im Browser laufen.
- Export nach Pyomo, PuLP, CVXPY, AMPL, GAMS, LP/MPS und verwandten Formaten.

## Voraussetzungen

- Desktop: Electron + React + TypeScript + Vite + shadcn
- Backend: Python 3.11+, FastAPI, SQLAlchemy
- Lösung: HiGHS / PuLP / OR-Tools / CVXPY usw. (siehe `backend/pyproject.toml`)

## Installation

Der Quellcode liegt im Wurzelverzeichnis des Repositories. Dieses Repository enthält keine Installer. Front-End (Vite `:43123`) und Backend (FastAPI `:43124`) müssen zusammen laufen.

Python 3.11+ (3.12 empfohlen) und Node.js 22+ sind erforderlich. Siehe `backend/pyproject.toml` und [docs/solvers.md](docs/solvers.md) für optionale System-Solver.

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

cd ../frontend
npm install
```

Lassen Sie beide Prozesse laufen:


## Technik

- Desktop: Electron + React + TypeScript + Vite + shadcn
- Backend: Python 3.11+, FastAPI, SQLAlchemy
- Lösung: HiGHS / PuLP / OR-Tools / CVXPY u. a. (siehe backend/pyproject.toml)

## Mitwirken

Issues und Pull Requests sind willkommen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md). Falls [SECURITY.md](SECURITY.md) vorhanden ist, melden Sie Sicherheitsprobleme vertraulich gemäß dieser Datei, und halten Sie sich beim Mitwirken an [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Lizenz

Dieses Repository enthält keine LICENSE-Datei; die Lizenz ist daher nicht angegeben.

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

