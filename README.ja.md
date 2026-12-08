# Axiom

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

数理モデル、シミュレーション、最適化向けのローカル優先スタジオ

**1.0.0** · ローカル優先の数理モデリングスタジオ。計画、輸送、スケジューリングなどの問題を中国語または英語で述べると、エージェントが Axiom Modeling Language（AML）を書き、オープンソースソルバーを競わせ、報告を書き出します。

- 自然言語 → AML → ソルバー競合（HiGHS、CBC、SCIP、OR-Tools、ECOS、SciPy、および任意の商用ソルバー）。
- 感度、シナリオ、モンテカルロ、書き出し可能な報告。UI の既定は簡体字中国語で、英語に切り替えられます。
- Electron シェル + FastAPI サイドカー（既定 `:43124`）+ SQLite。同じ Web UI をブラウザだけで動かすこともできます。
- Pyomo、PuLP、CVXPY、AMPL、GAMS、LP/MPS、および関連形式への書き出し。

- デスクトップ：Electron + React + TypeScript + Vite + shadcn
- バックエンド：Python 3.11+、FastAPI、SQLAlchemy
- 求解：HiGHS / PuLP / OR-Tools / CVXPY など（`backend/pyproject.toml` を参照）

ソースはリポジトリのルートにあります。本リポジトリにインストーラーは含まれません。フロントエンド（Vite `:43123`）とバックエンド（FastAPI `:43124`）は一緒に動かす必要があります。

Python 3.11+（推奨は 3.12）と Node.js 22+ が必要です。任意のシステムソルバーは `backend/pyproject.toml` と [docs/solvers.md](docs/solvers.md) を参照してください。

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

```

## スクリーンショット

![Axiom ホーム：製品組み合わせ例でモデリングを開始](docs/screenshots/01-main.png)

*Axiom ホーム：製品組み合わせ例でモデリングを開始*

![割当問題：要件とライフサイクルタブ](docs/screenshots/02-issue-requirements.png)

*割当問題：要件とライフサイクルタブ*

![製品組み合わせモデルのソルバー結果：HiGHS の目的値 1,628.5714](docs/screenshots/03-solver-results.png)

*製品組み合わせモデルのソルバー結果：HiGHS の目的値 1,628.5714*

## 機能

- 自然言語 → AML → ソルバー競合（HiGHS、CBC、SCIP、OR-Tools、ECOS、SciPy、および任意の商用ソルバー）。
- 感度、シナリオ、モンテカルロ、書き出し可能な報告。UI の既定は簡体字中国語で、英語に切り替えられます。
- Electron シェル + FastAPI サイドカー（既定 `:43124`）+ SQLite。同じ Web UI をブラウザだけで動かすこともできます。
- Pyomo、PuLP、CVXPY、AMPL、GAMS、LP/MPS など関連形式への書き出し。

## 動作環境

- デスクトップ：Electron + React + TypeScript + Vite + shadcn
- バックエンド：Python 3.11 以降、FastAPI、SQLAlchemy
- 求解：HiGHS / PuLP / OR-Tools / CVXPY など（`backend/pyproject.toml` を参照）

## インストール

ソースはリポジトリのルートにあります。本リポジトリにインストーラーは含まれません。フロントエンド（Vite `:43123`）とバックエンド（FastAPI `:43124`）は一緒に動かす必要があります。

Python 3.11+（推奨は 3.12）と Node.js 22+ が必要です。任意のシステムソルバーは `backend/pyproject.toml` と [docs/solvers.md](docs/solvers.md) を参照してください。

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

cd ../frontend
npm install
```

両方のプロセスを動かしたままにしてください：


## 技術スタック

- デスクトップ：Electron + React + TypeScript + Vite + shadcn
- バックエンド：Python 3.11+、FastAPI、SQLAlchemy
- 求解：HiGHS / PuLP / OR-Tools / CVXPY など（backend/pyproject.toml を参照）

## 貢献

Issue とプルリクエストを歓迎します。詳細は [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。 [SECURITY.md](SECURITY.md) がある場合は、その手順に従ってセキュリティ問題を非公開で報告し、参加時は [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) を守ってください。

## ライセンス

このリポジトリには LICENSE ファイルがなく、ライセンスは未指定です。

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

