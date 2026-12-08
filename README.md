# ai-creative-workflow-demo
AI prompt management, cross-model review, generation tracking and workflow automation.

## 교육용 제작 관리 시스템

Python 3.12 표준 라이브러리와 GitHub 웹·Codex 클라우드로 운영한다. Claude 무료 Projects는 독립 검수를 담당하고 사용자가 검수 원문을 전달한다.

- [초보자 실습](docs/QUICK_START.md)
- [파일명 규칙](docs/NAMING_RULES.md)
- [버전 관리](docs/VERSION_RULES.md)
- [교차 검수](docs/CROSS_REVIEW_WORKFLOW.md)
- [자동화](docs/AUTOMATION_GUIDE.md)

구조는 projects/demo-product-ad/{common,shots/CUT01~CUT03/{image,video},reviews,generations,approved,assets}, projects/project-template, shared/{style,camera,lighting,negative}, prompt-library, templates, scripts, tests, docs, .github/workflows이다.

검사 명령은 python -m unittest discover -s tests -v 이다. 조합은 python scripts/workflow.py build --cut CUT01 --type video 이다. 산출물은 artifacts에 생성된다.

모든 초안과 모듈은 교육용 미검증 상태다. 실제 생성, Claude 검수 및 사용자 승인 기록은 수행 후에 작성한다. 결과물은 외부 링크로 관리한다.
