# Axiom

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Estudio local primero para modelado matemático, simulación y optimización

**1.0.0** · Un estudio de modelado matemático que prioriza lo local. Describa problemas de planificación, transporte, programación u otros similares en chino o en inglés; los agentes escriben Axiom Modeling Language (AML), hacen competir resolutores de código abierto y exportan informes.

- Lenguaje natural → AML → carrera de resolutores (HiGHS, CBC, SCIP, OR-Tools, ECOS, SciPy y resolutores comerciales opcionales).
- Sensibilidad, escenarios, Monte Carlo e informes exportables. La IU usa chino simplificado por defecto y puede cambiar al inglés.
- Shell Electron + sidecar FastAPI (por defecto `:43124`) + SQLite; la misma IU web puede ejecutarse sola en un navegador.
- Exportación a Pyomo, PuLP, CVXPY, AMPL, GAMS, LP/MPS y formatos relacionados.

- Escritorio: Electron + React + TypeScript + Vite + shadcn
- Servidor: Python 3.11+, FastAPI, SQLAlchemy
- Resolución: HiGHS / PuLP / OR-Tools / CVXPY y otros (véase `backend/pyproject.toml`)

El código está en la raíz del repositorio. Este repositorio no incluye instaladores. El front-end (Vite `:43123`) y el servidor (FastAPI `:43124`) deben ejecutarse juntos.

Se requiere Python 3.11+ (se recomienda 3.12) y Node.js 22+. Véase `backend/pyproject.toml` y [docs/solvers.md](docs/solvers.md) para resolutores de sistema opcionales.

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

```

## Capturas de pantalla

![Inicio de Axiom: empezar a modelar el ejemplo de mix de productos](docs/screenshots/01-main.png)

*Inicio de Axiom: empezar a modelar el ejemplo de mix de productos*

![Problema de asignación: pestañas de requisitos y ciclo de vida](docs/screenshots/02-issue-requirements.png)

*Problema de asignación: pestañas de requisitos y ciclo de vida*

![Resultados del solver del modelo de mix de productos: objetivo 1,628.5714 de HiGHS](docs/screenshots/03-solver-results.png)

*Resultados del solver del modelo de mix de productos: objetivo 1,628.5714 de HiGHS*

## Funciones

- Lenguaje natural → AML → carrera de resolutores (HiGHS, CBC, SCIP, OR-Tools, ECOS, SciPy y resolutores comerciales opcionales).
- Sensibilidad, escenarios, Monte Carlo e informes exportables. La IU usa chino simplificado por defecto y puede cambiar al inglés.
- Shell Electron + sidecar FastAPI (por defecto `:43124`) + SQLite; la misma IU web puede ejecutarse sola en un navegador.
- Exportación a Pyomo, PuLP, CVXPY, AMPL, GAMS, LP/MPS y formatos relacionados.

## Requisitos

- Escritorio: Electron + React + TypeScript + Vite + shadcn
- Backend: Python 3.11+, FastAPI, SQLAlchemy
- Resolución: HiGHS / PuLP / OR-Tools / CVXPY, etc. (véase `backend/pyproject.toml`)

## Instalación

El código está en la raíz del repositorio. Este repositorio no incluye instaladores. El front-end (Vite `:43123`) y el servidor (FastAPI `:43124`) deben ejecutarse juntos.

Se requiere Python 3.11+ (se recomienda 3.12) y Node.js 22+. Véase `backend/pyproject.toml` y [docs/solvers.md](docs/solvers.md) para resolutores de sistema opcionales.

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

cd ../frontend
npm install
```

Mantenga ambos procesos en ejecución:


## Stack tecnológico

- Escritorio: Electron + React + TypeScript + Vite + shadcn
- Servidor: Python 3.11+, FastAPI, SQLAlchemy
- Resolución: HiGHS / PuLP / OR-Tools / CVXPY y otros (véase backend/pyproject.toml)

## Contribuir

Se aceptan incidencias y solicitudes de incorporación. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Si existe [SECURITY.md](SECURITY.md), informe los problemas de seguridad en privado según ese documento, y siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) al participar.

## Licencia

Este repositorio no incluye un archivo LICENSE, por lo que la licencia no está especificada.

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

