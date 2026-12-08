# AUTOMATION_GUIDE

GitHub 저장소 Actions → Prompt workflow → Run workflow에서 project, cut, kind를 입력하고 실행한다. 수동 실행 메뉴는 워크플로가 기본 브랜치에 승인·병합된 이후 표시된다. PR에서는 테스트와 여섯 초안 검사가 자동 실행된다.

완료된 실행의 Artifacts에서 prompt-bundle을 다운로드한다. prompt.txt, claude-request.txt, manifest.json이 포함된다. 보관 기간은 7일이다. 실제 생성에 사용했다면 전문과 manifest를 generations의 해당 테이크 기록과 함께 별도 PR로 영구 저장한다.

Codex 클라우드에서는 python scripts/workflow.py build --project demo-product-ad --cut CUT01 --type video 를 실행한다. --modules realism camera처럼 추가 모듈을 선택할 수 있다. 이미지에 영상 모듈을 선택하면 오류다. --version으로 특정 P 번호를 선택한다.

형식 검사는 누락·빈 본문·파일명·ID·유형·명시적 constraints 충돌을 확인한다. 자연어 모순, 물리성, 일관성, 품질은 Claude와 사용자가 검수한다. 유료 API나 키는 필요하지 않다.

성공 라이브러리는 JSON outcome=success 항목의 verified, generation_record, evidence와 연결된 생성 기록의 verified, result_url, actual_prompt를 형식 검사한다. 실제 시각적 근거의 진위 및 품질은 사용자가 확인한다.
