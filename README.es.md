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

```bash

## Stack tecnológico

- Escritorio: Electron + React + TypeScript + Vite + shadcn
- Servidor: Python 3.11+, FastAPI, SQLAlchemy
- Resolución: HiGHS / PuLP / OR-Tools / CVXPY y otros (véase backend/pyproject.toml)

## Contribuir

Se aceptan incidencias y solicitudes de incorporación. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Si existe [SECURITY.md](SECURITY.md), informe los problemas de seguridad en privado según ese documento, y siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) al participar.

## Licencia

Este repositorio no incluye un archivo LICENSE, por lo que la licencia no está especificada.
