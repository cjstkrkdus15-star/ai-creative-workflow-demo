# CROSS_REVIEW_WORKFLOW

1. build 결과의 claude-request.txt, manifest.json과 대상 버전 자료를 준비한다.
2. Claude Projects에서 연결된 GitHub 자료를 갱신하고 대상 커밋 및 파일을 실제로 읽었는지 확인한다.
3. Claude에 요청문을 전달한다.
4. 사용자가 실제 답변을 Codex에 복사한다.
5. Codex는 원문을 reviews/대상ID-CLAUDE-R001.md에 그대로 보존한다.
6. templates/REVIEW_RESPONSE.json을 복사하여 의견별 반영 여부, 이유, 원문 경로, 신규 ID를 기록한다.
7. new-version으로 새 버전을 만들고 의견을 반영한 뒤 PR로 검토한다.

현재 Claude 검수는 수행 전이다. 응답은 자동 생성하지 않는다. 승인 및 실제 생성 검증은 별도 절차다.
