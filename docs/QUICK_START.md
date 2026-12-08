# QUICK_START

1. GitHub 웹에서 저장소를 복제하거나 템플릿으로 새 저장소를 만든다.
2. Codex 클라우드에서 별도 브랜치를 만들고 `projects/project-template`을 `projects/my-project`로 복사한다.
3. 프로젝트 이름, 제품 조건, 컷별 조건과 프롬프트를 수정한다.
4. GitHub 웹에서 PR을 열고 Actions의 `validate`가 통과하는지 확인한다.
5. 통과한 뒤 사용자 승인으로 병합하고 Actions → Prompt workflow → Run workflow에서 컷과 유형을 선택한다.
6. `prompt-bundle`의 전문과 manifest를 내려받아 실제 작업에 사용한다.

## 공통 모듈 업데이트

기존 M001 파일은 수정하지 않고 M002 파일을 새로 만든다. project.json에 M001과 M002의 경로를 모두 기록하고, P001의 common_modules에는 M001, 새 P002에는 M002를 기록한다. `--version`으로 P001을 다시 조합하면 P001의 모듈 파일과 내용이 재현된다. 지정 버전 파일이 없으면 오류가 발생한다.

## 결과 해석

필수 조건 충돌은 오류이며 Actions가 실패한다. 선택적 참고 사항은 경고로 기록할 수 있다. 자연어 의미와 실제 생성 품질은 자동 검사 대상이 아니며 GPT·Claude 및 사용자가 별도로 확인한다. 실제 생성이나 검수 결과를 저장소에 임의로 성공 사례로 등록하지 않는다.