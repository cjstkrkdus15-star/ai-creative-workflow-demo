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