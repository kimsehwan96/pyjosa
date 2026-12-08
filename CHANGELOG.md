# 변경 사항

## 미배포

- `get_josa()`와 `attach()`에 `"(이)가"`, `"(으)로"`처럼 조사 쌍을 지정하는 키를 추가합니다.
- `으로서/로서`, `으로써/로써`, `으로부터/로부터`, `이야/야`, `이라도/라도`, `이란/란`을 지원합니다. `"야"`는 기존대로 호격 `아/야`를 선택합니다.

## 2.0.0

- `get_josa()`, `attach()`와 받침 판별 함수를 패키지의 기본 API로 공개합니다. v1의 클래스 메서드와 `pyjosa.jonsung`은 호환 경로로 제공합니다.
- 새 API는 ㄹ 받침 뒤에서 `로`를 고릅니다. NFC와 NFD 한글 음절을 모두 판별하고, `attach()`는 입력 문자열을 그대로 보존합니다.
- 한글 음절로 끝나지 않는 입력에는 `NotHangulException`, 지원하지 않는 조사 키에는 `JosaTypeException`, 문자열 이외의 인자에는 `TypeError`가 발생합니다.
- Python 3.11 이상을 지원합니다. `pyproject.toml`로 빌드하며 wheel에 타입 정보와 MIT 라이선스를 포함합니다.

이전 버전은 [PyPI 배포 이력](https://pypi.org/project/pyjosa/#history)에서 확인할 수 있습니다.
