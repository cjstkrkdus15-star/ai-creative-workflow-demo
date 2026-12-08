# ai-creative-workflow-demo

교육용 AI 콘텐츠 제작 및 배포 기본 시스템이다. GitHub 웹, Codex 클라우드, Claude 무료 Projects만 사용한다.

## 초보자 배포 순서

1. GitHub에서 저장소를 **Use this template** 또는 Clone으로 복제한다.
2. Codex 클라우드에서 복제한 저장소의 별도 브랜치를 만든다.
3. `projects/project-template`을 새 프로젝트 폴더로 복사하고 `BRIEF.md`, `project.json`, 컷별 JSON을 수정한다.
4. PR을 열어 GitHub Actions의 `validate` 결과를 확인한다.
5. 승인 후 사용자는 GitHub 웹에서 병합하고 Actions에서 프롬프트 묶음을 다운로드한다.

## 버전과 검사

프롬프트는 P 버전, 공통 모듈은 M 버전으로 보존한다. P001은 기록된 M001 파일을 계속 사용한다. 새 모듈은 새 파일과 project.json의 versions 항목으로 추가한다. 과거 버전이 없으면 최신 파일로 대체하지 않고 검사를 실패시킨다.

`python -m unittest discover -s tests -v`로 테스트하고 `python scripts/workflow.py build --cut CUT01 --type image --version C01-IMG-P001`로 특정 버전을 재조합한다. 구조화된 필수 조건 충돌은 오류로 검사 실패하며, 자연어 모순과 이미지·영상 품질은 GPT·Claude 및 사용자가 검수한다. 통과는 생성 품질 검증 완료를 뜻하지 않는다.

실제 이미지·영상 생성, Claude 교차 검수 실행, API 연동은 이 기본 시스템의 사용자가 별도로 수행한다.

## V2: 제작 이력 기반 프롬프트 관리

Codex에 직접 제공한 제작 자료를 기존 프로젝트와 비교해 신규·변경·중복으로 분류하고 기록한다. 기획·승인 조건, 공통 및 컷별 프롬프트, 검수·수정 이유, 실제 생성 결과·모델·설정·레퍼런스를 연결해 다음 작성과 실패 방지에 활용한다. 별도 저장 요청은 필요 없지만, 이는 Codex 작업 중 적용하는 지침이며 무인 자동 수집 기능은 아니다.

현재 프로젝트의 성공·실패 이력을 우선 참고하고 관찰·사용자 평가·AI 추정을 구분한다. 미확인 결과나 교육용 예시는 성공으로 간주하지 않는다. 단일 결과로 효과를 확정하지 않고 검증 및 사용자 승인 조건을 충족한 표현만 검증된 라이브러리에 등록한다. 기존 P/M을 보존하고 생성별 T 번호와 실제 사용 전문을 연결한다.

일반 GPT는 기획·작성·분석을 도울 수 있다. Codex가 파일 생성·수정·분류·저장과 버전 관리를 맡고, Claude 무료 Projects는 접근 가능한 GitHub 자료로 독립 검수한다. 사용자가 Claude 답변을 Codex에 전달하며 검수 원문과 반영 결과는 별도 보존한다. 파일 수정 권한이 없으면 내용과 대상 경로를 Codex에 전달한다.

GitHub 웹, GPT·Codex 클라우드, Claude 무료 Projects, GitHub Actions와 Python 표준 라이브러리를 사용한다. 유료 AI API, OpenAI·Anthropic API Key, Claude Code, 별도 유료 자동화 서비스 및 GPT·Claude 채팅 자동 수집 프로그램에 의존하지 않는다. AI 서비스별 구독료·사용량 한도, GitHub Actions 사용량 및 실제 이미지·영상 생성 비용은 별도다.

공개 템플릿에는 회사 내부 프로젝트·개인 제작 자료·민감정보를 저장하지 않는다. 실제 제작은 복제한 **비공개 저장소**에서 진행한다. 기존 자동화 프로그램, 프로젝트 구조, JSON 형식, 버전 체계 및 [MIT 라이선스](LICENSE)는 유지한다.

입력·기록 방법은 [QUICK_START](docs/QUICK_START.md), 교차 검수는 [CROSS_REVIEW_WORKFLOW](docs/CROSS_REVIEW_WORKFLOW.md), 상세 작업 규칙은 [AGENTS.md](AGENTS.md)와 [CLAUDE.md](CLAUDE.md)를 참고한다.
