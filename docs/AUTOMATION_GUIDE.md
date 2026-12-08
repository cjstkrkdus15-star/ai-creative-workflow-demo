# AUTOMATION_GUIDE

GitHub Actions → Prompt workflow → Run workflow에서 project, cut, kind를 선택한다. PR에서는 기존 테스트와 CUT01~03의 이미지·영상 조합을 검사한다. 읽기 전용 권한이며 별도 AI API Key가 필요 없다.

필수 조건 충돌은 오류로 실행을 실패시킨다. 경고는 자연어 의미나 품질처럼 자동 판정하지 않는 사항을 알리는 기록이다. Actions 통과는 프롬프트 형식과 구조화 조건 확인을 뜻하며 실제 생성 품질 검증이 아니다.

P 버전은 기록된 M 버전 파일을 읽는다. 모듈 업데이트는 기존 파일을 보존하고 새 파일을 project.json versions에 추가한다. 템플릿 사용자는 project-template을 복사하고 자신의 프로젝트명과 매핑을 수정한다.