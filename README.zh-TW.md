# 公理 Axiom

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

公理 Axiom — 本地優先的數學建模與求解工作室

公理 Axiom — 本地優先的數學建模與求解工作室 / Local-first studio for mathematical modeling, simulation, and optimization

## 介面截圖

![公理首頁：在「產品組合示例」上開始建模](docs/screenshots/01-main.png)

*公理首頁：在「產品組合示例」上開始建模*

![「指派問題」的需求與生命周期視圖](docs/screenshots/02-issue-requirements.png)

*「指派問題」的需求與生命周期視圖*

![產品組合模型的求解結果：HiGHS 給出目標值 1,628.5714](docs/screenshots/03-solver-results.png)

*產品組合模型的求解結果：HiGHS 給出目標值 1,628.5714*

## 功能特色

- 自然語言 → AML 建模語言 → 多求解器競賽（HiGHS、CBC、SCIP、OR-Tools、ECOS、SciPy 等，也可配置商業求解器）。
- 靈敏度、情景、蒙特卡洛分析與可匯出報告；介面預設簡體中文，可切換英文。
- Electron 桌面殼 + FastAPI 求解側車（預設 `:43124`）+ SQLite；同一套網頁也可單獨在瀏覽器中打開。
- 結果可匯出到 Pyomo、PuLP、CVXPY、AMPL、GAMS、LP/MPS 等格式。

## 執行環境

- 桌面：Electron + React + TypeScript + Vite + shadcn
- 後端：Python 3.11+、FastAPI、SQLAlchemy
- 求解：HiGHS / PuLP / OR-Tools / CVXPY 等（見 `backend/pyproject.toml`）

## 安裝

源碼在倉庫根目錄。本倉庫不包含安裝包。前端（Vite `:43123`）與後端（FastAPI `:43124`）需要一併啓動。

環境：Python 3.11+（開發建議 3.12）、Node.js 22+。可選系統求解器見 `backend/pyproject.toml` 與 [docs/solvers.md](docs/solvers.md)。

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

cd ../frontend
npm install
```

兩個處理程序都要開着：


## 技術棧

- 桌面：Electron + React + TypeScript + Vite + shadcn
- 後端：Python 3.11+、FastAPI、SQLAlchemy
- 求解：HiGHS / PuLP / OR-Tools / CVXPY 等（見 backend/pyproject.toml）

## 貢獻

歡迎透過 Issue 和 Pull Request 參與，詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。安全問題請按 [SECURITY.md](SECURITY.md) 私下回報。參與時請遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全性

請透過 [GitHub Security Advisories](https://github.com/gatesenman/axiom/security/advisories/new) 私下回報安全漏洞，不要在公開 Issue 中回報。詳見 [SECURITY.md](SECURITY.md)。

## 授權條款

本專案使用 MIT 授權條款。詳見 [LICENSE](LICENSE) 檔案。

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

