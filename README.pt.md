# Axiom

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português** · [Русский](README.ru.md)

Estúdio local primeiro para modelação matemática, simulação e otimização

**1.0.0** · Um estúdio de modelação matemática que prioriza o local. Descreva problemas de planeamento, transporte, calendarização ou semelhantes em chinês ou inglês; os agentes escrevem Axiom Modeling Language (AML), fazem competir resolvedores de código aberto e exportam relatórios.

- Linguagem natural → AML → corrida de resolvedores (HiGHS, CBC, SCIP, OR-Tools, ECOS, SciPy e resolvedores comerciais opcionais).
- Sensibilidade, cenários, Monte Carlo e relatórios exportáveis. A IU usa chinês simplificado por predefinição e pode mudar para inglês.
- Invólucro Electron + sidecar FastAPI (predefinição `:43124`) + SQLite; a mesma IU web pode correr sozinha num navegador.
- Exportação para Pyomo, PuLP, CVXPY, AMPL, GAMS, LP/MPS e formatos relacionados.

- Ambiente de trabalho: Electron + React + TypeScript + Vite + shadcn
- Servidor: Python 3.11+, FastAPI, SQLAlchemy
- Resolução: HiGHS / PuLP / OR-Tools / CVXPY e outros (ver `backend/pyproject.toml`)

O código está na raiz do repositório. Este repositório não inclui instaladores. O front-end (Vite `:43123`) e o servidor (FastAPI `:43124`) devem correr juntos.

É necessário Python 3.11+ (recomenda-se 3.12) e Node.js 22+. Ver `backend/pyproject.toml` e [docs/solvers.md](docs/solvers.md) para resolvedores de sistema opcionais.

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

## Capturas de ecrã

![Início do Axiom: começar a modelar o exemplo de mix de produtos](docs/screenshots/01-main.png)

*Início do Axiom: começar a modelar o exemplo de mix de produtos*

![Problema de atribuição: separadores de requisitos e ciclo de vida](docs/screenshots/02-issue-requirements.png)

*Problema de atribuição: separadores de requisitos e ciclo de vida*

![Resultados do solver do modelo de mix de produtos: objetivo 1.628,5714 do HiGHS](docs/screenshots/03-solver-results.png)

*Resultados do solver do modelo de mix de produtos: objetivo 1.628,5714 do HiGHS*

## Funcionalidades

- Linguagem natural → AML → corrida de resolvedores (HiGHS, CBC, SCIP, OR-Tools, ECOS, SciPy e resolvedores comerciais opcionais).
- Sensibilidade, cenários, Monte Carlo e relatórios exportáveis. A IU usa chinês simplificado por predefinição e pode mudar para inglês.
- Invólucro Electron + sidecar FastAPI (predefinição `:43124`) + SQLite; a mesma IU web pode correr sozinha num navegador.
- Exportação para Pyomo, PuLP, CVXPY, AMPL, GAMS, LP/MPS e formatos relacionados.

## Requisitos

- Ambiente de trabalho: Electron + React + TypeScript + Vite + shadcn
- Backend: Python 3.11+, FastAPI, SQLAlchemy
- Resolução: HiGHS / PuLP / OR-Tools / CVXPY, etc. (ver `backend/pyproject.toml`)

## Instalação

O código está na raiz do repositório. Este repositório não inclui instaladores. O front-end (Vite `:43123`) e o servidor (FastAPI `:43124`) devem correr juntos.

É necessário Python 3.11+ (recomenda-se 3.12) e Node.js 22+. Ver `backend/pyproject.toml` e [docs/solvers.md](docs/solvers.md) para resolvedores de sistema opcionais.

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

cd ../frontend
npm install
```

Mantenha ambos os processos em execução:

```bash

## Stack tecnológica

- Ambiente de trabalho: Electron + React + TypeScript + Vite + shadcn
- Servidor: Python 3.11+, FastAPI, SQLAlchemy
- Resolução: HiGHS / PuLP / OR-Tools / CVXPY e outros (ver backend/pyproject.toml)

## Contribuir

Issues e pull requests são bem-vindos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Se existir [SECURITY.md](SECURITY.md), reporte problemas de segurança em privado conforme esse ficheiro, e siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ao participar.

## Licença

Este repositório não inclui um ficheiro LICENSE, pelo que a licença não está especificada.
