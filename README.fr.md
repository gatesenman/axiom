# Axiom

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Studio d'abord local pour la modélisation mathématique, la simulation et l'optimisation

**1.0.0** · Un studio de modélisation mathématique d'abord local. Décrivez des problèmes de planification, de transport, d'ordonnancement ou similaires en chinois ou en anglais ; les agents écrivent de l'Axiom Modeling Language (AML), font courir des solveurs open source et exportent des rapports.

- Langage naturel → AML → course de solveurs (HiGHS, CBC, SCIP, OR-Tools, ECOS, SciPy et solveurs commerciaux facultatifs).
- Sensibilité, scénarios, Monte-Carlo et rapports exportables. L'IU est en chinois simplifié par défaut et peut passer à l'anglais.
- Coque Electron + sidecar FastAPI (par défaut `:43124`) + SQLite ; la même IU web peut tourner seule dans un navigateur.
- Export vers Pyomo, PuLP, CVXPY, AMPL, GAMS, LP/MPS et formats connexes.

- Bureau : Electron + React + TypeScript + Vite + shadcn
- Serveur : Python 3.11+, FastAPI, SQLAlchemy
- Résolution : HiGHS / PuLP / OR-Tools / CVXPY, etc. (voir `backend/pyproject.toml`)

Les sources sont à la racine du dépôt. Ce dépôt ne contient pas d'installeurs. Le front-end (Vite `:43123`) et le serveur (FastAPI `:43124`) doivent tourner ensemble.

Python 3.11+ (3.12 recommandé) et Node.js 22+ sont requis. Voir `backend/pyproject.toml` et [docs/solvers.md](docs/solvers.md) pour les solveurs système facultatifs.

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

## Captures d'écran

![Accueil Axiom : démarrer la modélisation sur l’exemple de mix produits](docs/screenshots/01-main.png)

*Accueil Axiom : démarrer la modélisation sur l’exemple de mix produits*

![Problème d’affectation : onglets exigences et cycle de vie](docs/screenshots/02-issue-requirements.png)

*Problème d’affectation : onglets exigences et cycle de vie*

![Résultats du solveur pour le modèle de mix produits : objectif 1 628,5714 par HiGHS](docs/screenshots/03-solver-results.png)

*Résultats du solveur pour le modèle de mix produits : objectif 1 628,5714 par HiGHS*

## Fonctionnalités

- Langage naturel → AML → course de solveurs (HiGHS, CBC, SCIP, OR-Tools, ECOS, SciPy et solveurs commerciaux facultatifs).
- Sensibilité, scénarios, Monte-Carlo et rapports exportables. L'IU est en chinois simplifié par défaut et peut passer à l'anglais.
- Coque Electron + sidecar FastAPI (par défaut `:43124`) + SQLite ; la même IU web peut tourner seule dans un navigateur.
- Export vers Pyomo, PuLP, CVXPY, AMPL, GAMS, LP/MPS et formats apparentés.

## Prérequis

- Bureau : Electron + React + TypeScript + Vite + shadcn
- Backend : Python 3.11+, FastAPI, SQLAlchemy
- Résolution : HiGHS / PuLP / OR-Tools / CVXPY, etc. (voir `backend/pyproject.toml`)

## Installation

Les sources sont à la racine du dépôt. Ce dépôt ne contient pas d'installeurs. Le front-end (Vite `:43123`) et le serveur (FastAPI `:43124`) doivent tourner ensemble.

Python 3.11+ (3.12 recommandé) et Node.js 22+ sont requis. Voir `backend/pyproject.toml` et [docs/solvers.md](docs/solvers.md) pour les solveurs système facultatifs.

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

cd ../frontend
npm install
```

Laissez les deux processus en cours d'exécution :

```bash

## Pile technique

- Bureau : Electron + React + TypeScript + Vite + shadcn
- Serveur : Python 3.11+, FastAPI, SQLAlchemy
- Résolution : HiGHS / PuLP / OR-Tools / CVXPY, etc. (voir backend/pyproject.toml)

## Contribution

Les issues et les pull requests sont les bienvenues. Voir [CONTRIBUTING.md](CONTRIBUTING.md). Si [SECURITY.md](SECURITY.md) existe, signalez les problèmes de sécurité en privé selon ce document, et respectez [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) lorsque vous participez.

## Licence

Ce dépôt n'inclut pas de fichier LICENSE ; la licence n'est donc pas spécifiée.
