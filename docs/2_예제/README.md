# 사용 예제

`get_josa()`로 조사만 고르거나 `attach_josa()`로 조사까지 붙일 수 있습니다. `attach()`는 `attach_josa()`의 별칭입니다.

```python
from pyjosa import attach_josa, get_josa

get_josa("닭", "는")  # "은"
attach_josa("오리", "을")  # "오리를"
attach_josa("책", "예요")  # "책이에요"
attach_josa("사과", "예요")  # "사과예요"

subject = "철수"
place = "산"
print(f"{attach_josa(subject, '은')} {attach_josa(place, '으로')} 갔어요.")
# 철수는 산으로 갔어요.
```

## 표기와 읽기가 다를 때

키워드 인자 `reading=`에 표시 문자열을 어떻게 읽을지 지정하세요. 같은 숫자도 읽기에 따라 조사가 달라집니다. `attach_josa()`는 따옴표와 기호를 포함한 원문 끝에 선택한 조사를 붙입니다.

```python
get_josa("API", "은", reading="에이피아이")  # "는"
attach_josa("3", "은", reading="삼")  # "3은"
attach_josa("3", "은", reading="쓰리")  # "3는"
attach_josa("“서울”", "으로", reading="서울")  # "“서울”로"
```

`reading`을 생략하거나 `None`으로 두면 표시 문자열의 끝 음절로 판정합니다. 분해된 한글 음절도 인식합니다. 예를 들어 `normalize("NFD", "물")` 뒤에는 `로`가 붙고, 원래 음절의 표현은 결과에 그대로 남습니다.

표시 문자열이 비었거나 판정에 쓰는 문자열이 한글 음절로 끝나지 않으면 `NotHangulException`이 발생합니다. 빈 읽기(`reading=""`)도 이 예외를 발생시킵니다. 지원하지 않는 조사 키에는 `JosaTypeException`, 문자열 이외의 표시 값·조사 키·읽기에는 `TypeError`가 발생합니다.

## 대명사의 주격형

`attach_josa("나", "가")`는 표시 문자열 `나`에 조사 `가`를 붙여 `"나가"`를 반환합니다. 대명사의 주격형이 필요한 자리에는 `내가`, `네가`, `제가`처럼 문맥에 맞는 형태를 직접 쓰세요. [국립국어원 설명](https://www.korean.go.kr/front/onlineQna/onlineQnaView.do?mn_id=216&qna_seq=311925)
