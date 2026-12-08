# Axiom

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

수리 모델링, 시뮬레이션, 최적화를 위한 로컬 우선 스튜디오

**1.0.0** · 로컬 우선 수리 모델링 스튜디오. 계획, 운송, 일정 같은 문제를 중국어나 영어로 설명하면, 에이전트가 Axiom Modeling Language(AML)를 쓰고, 오픈 소스 솔버를 경합시키며, 보고서를 내보냅니다.

- 자연어 → AML → 솔버 경합(HiGHS, CBC, SCIP, OR-Tools, ECOS, SciPy, 그리고 선택적 상용 솔버).
- 민감도, 시나리오, 몬테카를로, 내보낼 수 있는 보고서. UI 기본은 간체 중국어이며 영어로 전환할 수 있습니다.
- Electron 셸 + FastAPI 사이드카(기본 `:43124`) + SQLite. 같은 웹 UI를 브라우저만으로도 실행할 수 있습니다.
- Pyomo, PuLP, CVXPY, AMPL, GAMS, LP/MPS 및 관련 형식으로 내보내기.

- 데스크톱: Electron + React + TypeScript + Vite + shadcn
- 백엔드: Python 3.11+, FastAPI, SQLAlchemy
- 풀이: HiGHS / PuLP / OR-Tools / CVXPY 등(`backend/pyproject.toml`을 보세요)

소스는 저장소 루트에 있습니다. 이 저장소에는 설치 프로그램이 포함되지 않습니다. 프론트엔드(Vite `:43123`)와 백엔드(FastAPI `:43124`)는 함께 실행해야 합니다.

Python 3.11+(권장은 3.12)와 Node.js 22+가 필요합니다. 선택적 시스템 솔버는 `backend/pyproject.toml`과 [docs/solvers.md](docs/solvers.md)를 보세요.

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

```

## 스크린샷

![Axiom 홈: 제품 조합 예시에서 모델링 시작](docs/screenshots/01-main.png)

*Axiom 홈: 제품 조합 예시에서 모델링 시작*

![할당 문제: 요구사항과 라이프사이클 탭](docs/screenshots/02-issue-requirements.png)

*할당 문제: 요구사항과 라이프사이클 탭*

![제품 조합 모델의 솔버 결과: HiGHS 목적값 1,628.5714](docs/screenshots/03-solver-results.png)

*제품 조합 모델의 솔버 결과: HiGHS 목적값 1,628.5714*

## 기능

- 자연어 → AML → 솔버 경합(HiGHS, CBC, SCIP, OR-Tools, ECOS, SciPy, 그리고 선택적 상용 솔버).
- 민감도, 시나리오, 몬테카를로, 내보낼 수 있는 보고서. UI 기본은 간체 중국어이며 영어로 전환할 수 있습니다.
- Electron 셸 + FastAPI 사이드카(기본 `:43124`) + SQLite. 같은 웹 UI를 브라우저만으로도 실행할 수 있습니다.
- Pyomo, PuLP, CVXPY, AMPL, GAMS, LP/MPS 등 관련 형식으로 내보내기.

## 요구 사항

- 데스크톱: Electron + React + TypeScript + Vite + shadcn
- 백엔드: Python 3.11+, FastAPI, SQLAlchemy
- 풀이: HiGHS / PuLP / OR-Tools / CVXPY 등(`backend/pyproject.toml` 참조)

## 설치

소스는 저장소 루트에 있습니다. 이 저장소에는 설치 프로그램이 포함되지 않습니다. 프론트엔드(Vite `:43123`)와 백엔드(FastAPI `:43124`)는 함께 실행해야 합니다.

Python 3.11+(권장은 3.12)와 Node.js 22+가 필요합니다. 선택적 시스템 솔버는 `backend/pyproject.toml`과 [docs/solvers.md](docs/solvers.md)를 보세요.

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

cd ../frontend
npm install
```

두 프로세스를 계속 실행하세요:


## 기술 스택

- 데스크톱: Electron + React + TypeScript + Vite + shadcn
- 백엔드: Python 3.11+, FastAPI, SQLAlchemy
- 求解: HiGHS / PuLP / OR-Tools / CVXPY 등(backend/pyproject.toml을 보세요)

## 기여

이슈와 풀 리퀘스트를 환영합니다. 자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요. [SECURITY.md](SECURITY.md)가 있으면 그 안내에 따라 보안 문제를 비공개로 보고하고, 참여 시 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)를 지켜 주세요.

## 라이선스

이 저장소에는 LICENSE 파일이 없어 라이선스가 지정되지 않았습니다.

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

