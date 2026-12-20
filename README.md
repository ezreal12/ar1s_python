# ar1s_python (LLM 기반 개발 환경)

Last updated: 2026-12-20

LLM이 일관된 규칙으로 코드를 작성하도록 플러그인 아키텍처, 자동 문서화, 품질 검사 스크립트를 제공하는 Python 기반 개발 환경입니다.

## 주요 기능

- **플러그인 아키텍처**: 모든 기능을 `PluginBase`를 상속한 플러그인으로 구성하고 `@register_plugin` 데코레이터로 등록합니다.
- **자동 문서화**: Sphinx, Pyreverse, `inspect` 기반 추출로 HTML 문서, JSON/Markdown 문서, 텍스트 UML 다이어그램을 생성합니다.
- **품질 검사**: Pylint, Mypy, pytest(커버리지), Pyreverse, 파일 길이 검사를 한 번에 실행합니다.
- **파일 길이 제한**: `src/`와 `tests/`의 Python 파일이 400줄을 초과하면 검사 스크립트가 실패합니다.
- **예제 플러그인**: 계산기 플러그인(`CalculatorPlugin`), 샘플 플러그인(`SamplePlugin`)과 해당 테스트, 계산기 CLI 앱(`src/calculator_app.py`)이 포함되어 있습니다.

## 개발 규칙

- 모든 코드는 `PluginBase`(`src/plugins/plugin_base.py`)를 상속하고 `name`, `version`, `description`, `initialize()`, `execute()`, `get_dependencies()`를 구현해야 합니다.
- Google 스타일 docstring을 작성하고, 코드 변경 후 문서 생성과 품질 검사를 실행합니다.
- 세부 규칙은 `LLM_DEVELOPMENT_RULES.md`에 정리되어 있습니다.

## 설치 방법

요구사항: Python `>=3.8` (`pyproject.toml` 기준), `requirements.txt`에 나열된 패키지.

```bash
git clone <repository-url>
cd ar1s_python
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -e .
# 또는 고정 버전 사용:
pip install -r requirements.txt
```

Git pre-commit 훅 설치 (커밋 전 품질 검사와 문서 생성을 실행하고 `docs/`를 스테이징):

```bash
python scripts/setup_git_hooks.py
```

## 사용법

계산기 예제 앱 실행 (저장소 루트에서):

```bash
python -m src.calculator_app
```

지원 연산: `add`, `subtract`, `multiply`, `divide`, `power`, `history`, `exit`.

품질 검사 실행 (Pylint, Mypy, pytest `--cov=src`, Pyreverse, 400줄 검사, 문서 생성 포함):

```bash
python scripts/quality_check.py
```

문서 생성만 실행:

```bash
python scripts/generate_docs.py
```

생성 위치: `docs/_build/html/` (HTML), `docs/diagrams/` (UML PNG), `docs/llm_docs/documentation.json`, `docs/llm_docs/documentation.md`, `docs/llm_docs/uml_diagram.txt`.

테스트 실행:

```bash
python -m pytest
```

## 저장소 구조

```
ar1s_python/
├── scripts/
│   ├── generate_docs.py     # Sphinx/Pyreverse/LLM용 문서 생성
│   ├── quality_check.py     # 품질 검사 및 문서 생성 실행
│   └── setup_git_hooks.py   # pre-commit 훅 설치
├── src/
│   ├── calculator_app.py    # 계산기 플러그인을 사용하는 예제 CLI
│   └── plugins/
│       ├── __init__.py      # 플러그인 레지스트리 (register_plugin, get_plugin, list_plugins)
│       ├── plugin_base.py   # PluginBase 추상 클래스
│       ├── calculator_plugin.py
│       └── sample_plugin.py
├── tests/
│   ├── test_calculator_plugin.py
│   └── test_sample_plugin.py
├── LLM_DEVELOPMENT_RULES.md # LLM 개발 규칙 (영어)
├── pyproject.toml           # 프로젝트/도구 설정 (black, isort, pylint, mypy, pytest)
├── requirements.txt         # 고정 버전 의존성 목록
├── setup.py                 # setuptools 패키징 설정
├── .gitignore
└── README.md
```

## 플러그인 추가 예시

```python
from . import register_plugin
from .plugin_base import PluginBase

@register_plugin
class MyPlugin(PluginBase):
    @property
    def name(self) -> str:
        return "My Plugin"
    # version, description, initialize, execute, get_dependencies 구현
```

## 요구사항 및 주의사항

- 품질 검사 스크립트는 `pylint`, `mypy`, `pytest`, `pyreverse` 명령이 PATH에 있어야 합니다 (`requirements.txt` 설치 시 포함).
- `docs/`는 저장소에 커밋되어 있지 않으며, `scripts/generate_docs.py` 또는 `quality_check.py` 실행 시 생성됩니다.
- `setup.py`의 패키지 이름은 `ar1s_python`, `pyproject.toml`의 프로젝트 이름은 `llm_dev_environment`입니다.
- `quality_check.py`는 400줄을 **초과**하는 파일만 실패로 처리합니다.
- `calculator_app.py`는 `src.*` 절대 임포트를 사용하므로 저장소 루트에서 `python -m src.calculator_app`으로 실행해야 합니다.
