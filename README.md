# LLM 기반 개발 환경

이 프로젝트는 LLM이 모든 프로젝트를 개발할 때 규칙을 강제하는 개발 환경을 제공합니다. 플러그인 아키텍처, 자동 문서화, 그리고 품질 검사를 통합하여 일관된 개발 경험을 제공합니다.

## 주요 기능

- **플러그인 아키텍처**: 독립적인 모듈 개발 및 최소한의 의존성 유지
- **자동 문서화**: Sphinx, autodoc, Napoleon을 활용한 문서 자동 생성 및 LLM 친화적 문서 형식 지원
- **품질 관리**: Pylint, Pyreverse를 통한 코드 품질 검사
- **UML 다이어그램**: 코드 구조 시각화 자동 생성 (텍스트 및 그래픽 형식)
- **코드 크기 제한**: 400줄 이상의 파일 자동 감지 및 분할 안내

## 설치 방법

1. 저장소 복제:
```bash
git clone <repository-url>
cd ar1s_python
```

2. 가상 환경 설정 및 의존성 설치:
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -e .
```

3. Git 훅 설정 (자동 품질 검사 및 문서 생성):
```bash
python scripts/setup_git_hooks.py
```

## 프로젝트 구조

```
ar1s_python/
├── docs/                  # 자동 생성된 문서
│   ├── _build/html/        # HTML 형식 문서 (개발자용)
│   ├── diagrams/           # UML 다이어그램 이미지
│   └── llm_docs/           # LLM 친화적 문서
│       ├── documentation.json  # JSON 형식 API 문서
│       ├── documentation.md    # 통합 Markdown 문서
│       └── uml_diagram.txt     # 텍스트 기반 UML 다이어그램
├── scripts/               # 유틸리티 스크립트
│   ├── generate_docs.py    # 문서 생성 스크립트
│   ├── quality_check.py    # 품질 검사 스크립트
│   └── setup_git_hooks.py  # Git 훅 설정 스크립트
├── src/                   # 소스 코드
│   └── plugins/            # 플러그인 시스템
│       ├── __init__.py     # 플러그인 등록 시스템
│       ├── plugin_base.py  # 플러그인 기본 클래스
│       └── sample_plugin.py # 샘플 플러그인 예제
├── tests/                 # 테스트 코드
│   └── test_sample_plugin.py # 샘플 플러그인 테스트
├── LLM_DEVELOPMENT_RULES.md # LLM 개발 규칙 (영어)
├── pyproject.toml         # 프로젝트 설정
└── README.md              # 현재 문서
```

## 개발 워크플로우

1. **개발 시작 전**:
   - 기존 문서 검토 (`docs/llm_docs/` 디렉토리)
   - UML 다이어그램 확인 (`docs/llm_docs/uml_diagram.txt`)
   - 적절한 플러그인 인터페이스 파악

2. **개발 중**:
   - 기능 구현 전 테스트 작성
   - 독립적인 플러그인으로 기능 구현
   - 코드 작성과 함께 문서화
   - 의존성 최소화
   - 파일 크기 400줄 미만 유지

3. **개발 후**:
   - 품질 검사 실행: `python scripts/quality_check.py`
   - 문서 생성: `python scripts/generate_docs.py`
   - 생성된 문서 및 UML 다이어그램 검토
   - 테스트 실행: `python -m pytest`

## 플러그인 개발 방법

1. `src/plugins` 디렉토리에 새 파일 생성
2. `PluginBase` 클래스 상속
3. `@register_plugin` 데코레이터 사용
4. 모든 필수 메서드 구현:
   - `name`, `version`, `description` 속성
   - `initialize()`, `execute()`, `get_dependencies()` 메서드

예제:
```python
from . import register_plugin
from .plugin_base import PluginBase

@register_plugin
class MyPlugin(PluginBase):
    @property
    def name(self) -> str:
        return "My Plugin"
    
    # 나머지 필수 메서드 구현
    # ...
```

## LLM 개발 규칙 강제 사항

이 환경은 다음 규칙을 강제합니다:

1. **독립적인 모듈 개발**
   - 플러그인 아키텍처를 통해 코드 모듈화 강제
   - 각 플러그인은 독립적으로 테스트 가능
   - 의존성 명시적 선언 필수

2. **문서화 요구사항**
   - 모든 코드 변경 후 자동 문서 생성
   - Google 스타일 docstring 필수
   - 커밋 전 문서 검토 필요

3. **코드 품질**
   - 커밋 전 자동 품질 검사
   - 파일 크기 400줄 제한
   - 테스트 커버리지 80% 이상 유지

## 문서 접근 가이드

### LLM이 참고해야 할 문서

LLM은 다음 문서들을 우선적으로 참고해야 합니다:

1. **`/docs/llm_docs/documentation.json`**: 
   - 프로그래밍 방식으로 접근 가능한 API 문서
   - 모든 클래스, 메서드, 함수의 구조화된 정보 제공

2. **`/docs/llm_docs/documentation.md`**: 
   - 모든 모듈을 포괄하는 통합 Markdown 문서
   - 전체 프로젝트 구조 이해에 적합

3. **`/docs/llm_docs/uml_diagram.txt`**: 
   - 텍스트 기반 UML 다이어그램
   - 클래스 관계 및 패키지 구조 파악에 유용

4. **`/LLM_DEVELOPMENT_RULES.md`**:
   - LLM이 따라야 할 개발 규칙 정의
   - 모든 코드 변경 전 필수적으로 확인해야 함

### 개발자가 참고할 문서

개발자는 다음 문서들을 참고할 수 있습니다:

1. **`/docs/_build/html/index.html`**: 
   - 웹 브라우저에서 볼 수 있는 HTML 형식 문서
   - 전체 API 문서 및 클래스 계층 구조

2. **`/docs/diagrams/`**: 
   - PNG 형식의 UML 다이어그램
   - 시각적으로 코드 구조 파악 가능

## 문서 생성 및 확인

문서는 다양한 형식으로 자동 생성됩니다:

```bash
python scripts/generate_docs.py
```

생성된 문서는 다음 위치에서 확인할 수 있습니다:

- **HTML 문서**: `docs/_build/html/index.html`
- **LLM 친화적 문서**: `docs/llm_docs/` 디렉토리
- **UML 다이어그램**: `docs/diagrams/` 및 `docs/llm_docs/uml_diagram.txt`

## 품질 검사 실행

모든 코드 변경 후 품질 검사를 실행하세요:

```bash
python scripts/quality_check.py
```

이 스크립트는 다음을 수행합니다:
- Pylint 검사
- Mypy 타입 검사
- 테스트 실행 및 커버리지 확인
- Pyreverse 코드 구조 분석
- 파일 크기 제한 검사 (400줄)
- 문서 생성

## 프로젝트 확장 방법

이 프로젝트는 다음과 같은 방식으로 확장할 수 있습니다:

1. **새로운 플러그인 추가**:
   - `src/plugins` 디렉토리에 새 플러그인 클래스 구현
   - `PluginBase` 상속 및 `@register_plugin` 데코레이터 사용

2. **품질 검사 도구 확장**:
   - `scripts/quality_check.py`에 새로운 검사 함수 추가
   - `main()` 함수에 새 검사 함수 등록

3. **문서 형식 확장**:
   - `scripts/generate_docs.py`에 새로운 문서 생성 함수 추가
   - `main()` 함수에 새 문서 생성 함수 등록
