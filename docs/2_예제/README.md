# 사용 예제

`get_josa()`로 조사만 고르거나 `attach()`로 조사까지 붙일 수 있습니다.

```python
from pyjosa import attach, get_josa

get_josa("닭", "는")  # "은"
attach("오리", "을")  # "오리를"

subject = "철수"
place = "산"
print(f"{attach(subject, '은')} {attach(place, '으로')} 갔어요.")
# 철수는 산으로 갔어요.
```

분해된 한글도 받침을 판별할 수 있습니다. 예를 들어 `normalize("NFD", "물")` 뒤에는 `로`가 붙고, 원래 음절의 표현은 결과 문자열에 그대로 남습니다.

한글 음절로 끝나는 문자열을 전달하세요. 끝에 공백이나 문장부호가 있거나 문자열이 비어 있으면 `NotHangulException`이 발생합니다. 지원하지 않는 조사 키에는 `JosaTypeException`, 문자열 이외의 인자에는 `TypeError`가 발생합니다.
