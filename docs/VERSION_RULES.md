# VERSION_RULES

기존 프롬프트를 보존하고 새 P 번호를 만든다. python scripts/workflow.py new-version --project demo-product-ad --cut CUT01 --type video --author Codex --model 실제모델명 --reason 수정이유 로 다음 버전 초안을 복제한다. 이 단계는 이전 본문을 복사하므로 새 파일의 prompt와 common_modules를 검수 의견에 맞게 편집해야 한다.

동시 생성은 배타적 파일 생성으로 덮어쓰기를 거부한다. 번호 충돌은 최신 브랜치를 갱신한 후 다시 실행한다. 공통 모듈 변경 시 새 파일과 M 번호를 생성하고 project.json 매핑 및 새 프롬프트의 모듈 목록을 갱신한다. 과거 실제 생성 기록에는 조합된 전문과 manifest를 보존한다. 사용자가 승인한 ID를 approved에 기록한다.
