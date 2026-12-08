# VERSION_RULES

기존 P 및 M 파일은 덮어쓰거나 삭제하지 않는다. 모듈을 바꿀 때 M002 파일을 새로 만들고 project.json의 `versions`에 M001과 M002를 함께 등록한다. 프롬프트 JSON의 common_modules가 재조합에 사용할 정확한 모듈 버전을 결정한다.

새 프롬프트는 기본적으로 이전 모듈을 유지한다. 최신 모듈을 적용하려면 `new-version --module-policy latest`를 사용하고 새 P 파일의 common_modules를 확인한다. 과거 모듈 파일이나 버전이 누락되면 오류를 수정한 뒤 재실행한다.