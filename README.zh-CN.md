# 公理 Axiom

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

公理 Axiom — 本地优先的数学建模与求解工作室

公理 Axiom — 本地优先的数学建模与求解工作室 / Local-first studio for mathematical modeling, simulation, and optimization

## 界面截图

![公理首页：在「产品组合示例」上开始建模](docs/screenshots/01-main.png)

*公理首页：在「产品组合示例」上开始建模*

![「指派问题」的需求与生命周期视图](docs/screenshots/02-issue-requirements.png)

*「指派问题」的需求与生命周期视图*

![产品组合模型的求解结果：HiGHS 给出目标值 1,628.5714](docs/screenshots/03-solver-results.png)

*产品组合模型的求解结果：HiGHS 给出目标值 1,628.5714*

## 功能特性

- 自然语言 → AML 建模语言 → 多求解器竞赛（HiGHS、CBC、SCIP、OR-Tools、ECOS、SciPy 等，也可配置商业求解器）。
- 灵敏度、情景、蒙特卡洛分析与可导出报告；界面默认简体中文，可切换英文。
- Electron 桌面壳 + FastAPI 求解侧车（默认 `:43124`）+ SQLite；同一套网页也可单独在浏览器中打开。
- 结果可导出到 Pyomo、PuLP、CVXPY、AMPL、GAMS、LP/MPS 等格式。

## 运行环境

- 桌面：Electron + React + TypeScript + Vite + shadcn
- 后端：Python 3.11+、FastAPI、SQLAlchemy
- 求解：HiGHS / PuLP / OR-Tools / CVXPY 等（见 `backend/pyproject.toml`）

## 安装

源码在仓库根目录。本仓库不包含安装包。前端（Vite `:43123`）与后端（FastAPI `:43124`）需要一并启动。

环境：Python 3.11+（开发建议 3.12）、Node.js 22+。可选系统求解器见 `backend/pyproject.toml` 与 [docs/solvers.md](docs/solvers.md)。

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

cd ../frontend
npm install
```

两个进程都要开着：

```bash

## 技术栈

- 桌面：Electron + React + TypeScript + Vite + shadcn
- 后端：Python 3.11+、FastAPI、SQLAlchemy
- 求解：HiGHS / PuLP / OR-Tools / CVXPY 等（见 backend/pyproject.toml）

## 贡献

欢迎通过 Issue 和 Pull Request 参与，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。参与时请遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全

请通过 [GitHub Security Advisories](https://github.com/gatesenman/axiom/security/advisories/new) 私下报告安全漏洞，不要在公开 Issue 中报告。详见 [SECURITY.md](SECURITY.md)。

## 许可证

本项目使用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。
