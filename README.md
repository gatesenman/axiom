# Axiom

**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Local-first studio for mathematical modeling, simulation, and optimization

**1.0.0** · A local-first mathematical modeling studio. Describe planning, transport, scheduling, or similar problems in Chinese or English; agents write Axiom Modeling Language (AML), race open-source solvers, and export reports.

- Natural language → AML → solver racing (HiGHS, CBC, SCIP, OR-Tools, ECOS, SciPy, and optional commercial solvers).
- Sensitivity, scenarios, Monte Carlo, and exportable reports. UI defaults to Simplified Chinese and can switch to English.
- Electron shell + FastAPI sidecar (default `:43124`) + SQLite; the same web UI can run in a browser alone.
- Export to Pyomo, PuLP, CVXPY, AMPL, GAMS, LP/MPS, and related formats.

- Desktop: Electron + React + TypeScript + Vite + shadcn
- Backend: Python 3.11+, FastAPI, SQLAlchemy
- Solving: HiGHS / PuLP / OR-Tools / CVXPY and others (see `backend/pyproject.toml`)

Source is at the repository root. This repository does not include installers. The frontend (Vite `:43123`) and backend (FastAPI `:43124`) must run together.

Requires Python 3.11+ (3.12 recommended) and Node.js 22+. See `backend/pyproject.toml` and [docs/solvers.md](docs/solvers.md) for optional system solvers.

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

```

## Screenshots

![Axiom home: start modeling on the product-mix example](docs/screenshots/01-main.png)

*Axiom home: start modeling on the product-mix example*

![Assignment-problem issue: requirements and lifecycle tabs](docs/screenshots/02-issue-requirements.png)

*Assignment-problem issue: requirements and lifecycle tabs*

![Solver results for the product-mix model: objective 1,628.5714 from HiGHS](docs/screenshots/03-solver-results.png)

*Solver results for the product-mix model: objective 1,628.5714 from HiGHS*

## Features

- Natural language → AML → solver racing (HiGHS, CBC, SCIP, OR-Tools, ECOS, SciPy, and optional commercial solvers).
- Sensitivity, scenarios, Monte Carlo, and exportable reports. UI defaults to Simplified Chinese and can switch to English.
- Electron shell + FastAPI sidecar (default `:43124`) + SQLite; the same web UI can run in a browser alone.
- Export to Pyomo, PuLP, CVXPY, AMPL, GAMS, LP/MPS, and related formats.

## Requirements

- Desktop: Electron + React + TypeScript + Vite + shadcn
- Backend: Python 3.11+, FastAPI, SQLAlchemy
- Solving: HiGHS / PuLP / OR-Tools / CVXPY and others (see `backend/pyproject.toml`)

## Installation

Source is at the repository root. This repository does not include installers. The frontend (Vite `:43123`) and backend (FastAPI `:43124`) must run together.

Requires Python 3.11+ (3.12 recommended) and Node.js 22+. See `backend/pyproject.toml` and [docs/solvers.md](docs/solvers.md) for optional system solvers.

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

cd ../frontend
npm install
```

Keep both processes running:


## Tech stack

- Desktop: Electron + React + TypeScript + Vite + shadcn
- Backend: Python 3.11+, FastAPI, SQLAlchemy
- Solvers: HiGHS / PuLP / OR-Tools / CVXPY and others (see backend/pyproject.toml)

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Please report security issues privately as described in [SECURITY.md](SECURITY.md), and follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) when participating.

## Security

Please report vulnerabilities privately via [GitHub Security Advisories](https://github.com/gatesenman/axiom/security/advisories/new). Do not open public issues for security reports. See [SECURITY.md](SECURITY.md).

## License

This project is licensed under the MIT license. See the [LICENSE](LICENSE) file for details.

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

