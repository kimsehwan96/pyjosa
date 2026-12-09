# pyjosa 2.0.0

pyjosa는 Python 3.11 이상에서 한국어 단어 뒤에 붙을 조사를 골라줍니다. `get_josa()`는 조사만 반환하고 `attach_josa()`는 조사가 붙은 문자열을 반환합니다.

```python
from pyjosa import attach_josa, get_josa

get_josa("철수", "은")  # "는"
attach_josa("산", "으로")  # "산으로"
attach_josa("물", "으로")  # "물로"
attach_josa("API", "은", reading="에이피아이")  # "API는"
```

- [설치](1_설치/)
- [예제와 입력 규칙](2_예제/)
- [지원되는 조사](3_지원되는_조사/)
- [1.x에서 2.0.0으로 업데이트](4_v2_마이그레이션/)
- [2.0.0 변경 사항](https://github.com/kimsehwan96/pyjosa/blob/master/CHANGELOG.md)
