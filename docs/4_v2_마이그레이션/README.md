# 1.x에서 2.0.0으로 업데이트

2.0.0은 Python 3.11 이상에서 동작합니다. 조사만 고를 때는 `get_josa()`, 단어에 조사를 붙일 때는 `attach_josa()`를 사용하세요. 1.x 클래스 호출도 지원합니다. 같은 클래스를 호출해도 빈 문자열, 단독 자모, 분해형 한글을 전달하면 1.x와 결과가 달라질 수 있습니다. [2.0.0 변경 사항](https://github.com/kimsehwan96/pyjosa/blob/master/CHANGELOG.md)

## 설치할 버전 선택하기

현재 환경의 버전은 `python -m pip show pyjosa`로 확인할 수 있습니다.

| 설치 목적 | 명령 |
| --- | --- |
| PyPI에 v2가 배포되기 전에 저장소에서 시험 | v2 소스를 내려받은 뒤 저장소 루트에서 `python -m pip install .` |
| PyPI에 v2가 배포된 후 2.x 설치 | `python -m pip install "pyjosa>=2,<3"` |
| 기존 환경의 1.0.3 동작 재현 | `python -m pip install "pyjosa==1.0.3"` |

두 버전의 출력을 비교할 때는 각각의 가상환경에서 설치하세요. 배포 후 이 문서와 같은 버전으로 고정하려면 `python -m pip install "pyjosa==2.0.0"`을 사용하세요. 1.0.3으로 되돌릴 때는 기존 클래스 API를 사용하는 애플리케이션 코드도 함께 적용하세요. [설치 안내](../1_설치/) · [PyPI 배포 이력](https://pypi.org/project/pyjosa/#history)

## 조사 선택과 결합 호출 바꾸기

**1.0.3**에서는 클래스와 `Josa()` 인스턴스에서 같은 메서드를 호출할 수 있습니다.

```python
from pyjosa.josa import Josa

assert Josa.get_josa(string="사과", josa="은") == "는"
assert Josa().get_full_string(string="물", josa="으로") == "물으로"
```

**2.0.0**에서는 두 함수를 패키지에서 직접 가져오세요. 키워드로 단어를 전달할 때는 `string=`을 `word=`로 바꾸고, 조사 키는 `josa=`로 전달합니다.

```python
from pyjosa import attach_josa, get_josa

assert get_josa(word="사과", josa="은") == "는"
assert attach_josa(word="물", josa="으로") == "물로"
```

완성형 한글 음절로 끝나는 단어에 각 1.x 버전에서 지원하던 키를 쓰면, 2.0.0 호환 클래스에서도 같은 조사와 결합 문자열을 얻습니다. 기존 `Josa.get_josa()`와 `Josa.get_full_string()`은 `string=`과 1.0.3의 조사 키 21개를 받습니다. `으로/로`를 지정하면 두 메서드는 ㄹ 받침 뒤에서 `으로`를 고르고, 새 함수는 `로`를 고릅니다. 새 조사 쌍이나 `reading=`을 사용하려면 함수 API로 옮기세요.

기존 `Josa` 메서드와 `pyjosa.jonsung`의 받침 판별 함수·메서드는 호출 시 `DeprecationWarning`을 발생시킵니다. 제거 예정 버전은 v3입니다. pytest를 사용하는 앱은 `python -m pytest -W default::DeprecationWarning`으로 교체할 호출부를 찾을 수 있습니다.

## 받침 판별과 예외 처리 바꾸기

| 1.x에서 사용한 경로 또는 호출 | 2.0.0에서 사용할 호출 |
| --- | --- |
| 1.0.0의 `pyjosa.jonsung.is_hangle(string=단어)`, 1.0.1~1.0.3의 `Jongsung.is_hangle(string=단어)` | `from pyjosa import is_hangul` 후 `is_hangul(word=단어)` |
| 1.0.0의 `pyjosa.jonsung.has_jongsung(string=단어)`, 1.0.1~1.0.3의 `Jongsung.has_jongsung(string=단어)` | `from pyjosa import has_jongsung` 후 `has_jongsung(word=단어)` |
| `from pyjosa.exceptions import NotHangleException` | `from pyjosa import NotHangulException` |

`is_hangul()`은 마지막이 현대 한글 음절이면 `True`를 반환합니다. 예를 들어 `"GPT한글"`은 `True`, `"한글GPT"`, 빈 문자열, 단독 자모 `"ㅏ"`는 `False`입니다. 1.x의 `is_hangle("ㅏ")`는 `True`였으므로 자모를 입력받는 호출부를 확인하세요. `has_jongsung()`은 끝 음절의 받침 유무를 반환하고, 판정할 음절이 없으면 `NotHangulException`을 발생시킵니다.

예외는 타입으로 잡으세요. 2.0.0에서 `pyjosa.exceptions.NotHangleException`은 `NotHangulException`의 별칭이므로 기존 `except NotHangleException`으로도 잡힙니다. 예외 메시지와 `.args`에 담기는 값은 달라졌습니다. v2에서는 잡힌 예외 객체의 `.word` 또는 `.josa` 속성에서 해당 입력을 읽을 수 있습니다.

다른 모듈을 통해 가져오던 이름도 확인하세요. 1.x의 `from pyjosa.jonsung import NotHangleException`은 위 예외 경로로 바꾸세요. 1.0.1~1.0.3의 `from pyjosa.josa import Jongsung`은 함수형 받침 판별 API로 옮기거나, 클래스가 필요한 동안 `from pyjosa.jonsung import Jongsung`을 사용하세요.

## 출력과 예외 비교

아래는 `Josa.get_full_string(단어, 키)`를 1.0.3과 2.0.0에서 실행한 결과와, 새 함수 `attach_josa(단어, 키)`의 결과입니다. `w`는 `unicodedata.normalize("NFD", "물")`로 만든 분해형 문자열입니다.

| 단어, 키 | 1.0.3 클래스 | 2.0.0 호환 클래스 | 2.0.0 함수 |
| --- | --- | --- | --- |
| `"사과", "은"` | `사과는` | `사과는` | `사과는` |
| `"물", "으로"` | `물으로` | `물으로` | `물로` |
| `w, "으로"` | `NotHangleException` | `w + "으로"` | `w + "로"` |
| `"", "은"` | `IndexError` | `NotHangulException` | `NotHangulException` |
| `"ㅏ", "은"` | `ㅏ은` | `NotHangulException` | `NotHangulException` |
| `"산", None` 또는 `"산", []` | `JosaTypeException` | `TypeError` | `TypeError` |
| `"사과", "예요"` | `JosaTypeException` | `JosaTypeException` | `사과예요` |

2.0.0에서 조사 키의 타입 오류는 `TypeError`, 지원 목록에 없는 문자열 키는 `JosaTypeException`으로 구분합니다. 한 코드베이스에서 1.x와 2.0.0을 모두 지원하며 빈 단어를 처리하려면 두 버전의 예외 타입을 함께 잡을 수 있습니다.

```python
from pyjosa.exceptions import NotHangleException
from pyjosa.josa import Josa


def topic_or_none(word: str):
    try:
        return Josa.get_josa(string=word, josa="은")
    except (IndexError, NotHangleException):
        return None


assert topic_or_none("사과") == "는"
assert topic_or_none("") is None
```

## 2.0.0 함수에서 읽기와 새 조사 쓰기

2.0.0의 `SUPPORTED_JOSA`에는 함수 API에서 사용할 수 있는 키와 별칭 54개가 들어 있습니다. 예를 들어 주격 조사 `이/가`는 키 `"이"`, `"가"`, `"(이)가"`로 지정합니다.

`reading=`은 비어 있지 않은 표시 문자열을 어떻게 읽을지 지정하는 키워드 전용 인자입니다. 읽기의 끝 음절로 조사를 고르고 원문에 붙이므로 따옴표나 분해형 한글의 표현도 보존됩니다. `attach`는 `attach_josa`의 별칭입니다.

```python
from pyjosa import attach_josa, get_josa

assert get_josa("API", "은", reading="에이피아이") == "는"
assert attach_josa("“서울”", "으로", reading="서울") == "“서울”로"
assert attach_josa("책", "에요") == "책이에요"
assert attach_josa("사과", "에요") == "사과예요"
```

`에요`는 명사 뒤의 `이에요/예요`를 고르는 입력 별칭입니다. 받침이 있으면 `이에요`, 받침이 없으면 `예요`가 붙습니다. `attach_josa("나", "가")`도 원문에 조사를 붙여 `나가`를 반환합니다. 대명사의 주격형이 필요한 문장에는 `내가`를 직접 쓰세요. [예제와 입력 규칙](../2_예제/) · [지원되는 조사 키](../3_지원되는_조사/)

## 사용 중이던 1.x 버전의 차이

| PyPI 버전 | 조사 쌍 / 입력 키 | 당시 API |
| --- | --- | --- |
| 1.0.0 | 6쌍 / 12개 | `을/를`, `은/는`, `이/가`, `과/와`, `이나/나`, `으로/로`. `pyjosa.jonsung`에서 받침 판별 함수를 직접 가져옵니다. |
| 1.0.1 | 7쌍 / 13개 | 이름 뒤의 구어체 `이가/가`를 고르는 키 `이가`가 추가됐습니다. 받침 판별은 `pyjosa.jonsung.Jongsung`의 메서드로 호출합니다. |
| 1.0.2, 1.0.3 | 11쌍 / 21개 | `아/야`, `이랑/랑`, `이며/며`, `이다/다`가 추가됐습니다. |

네 배포본 모두 `Josa()`로 인스턴스를 만들 수 있습니다. 2.0.0 호환 클래스도 인스턴스 호출을 지원합니다. 1.0.1~1.0.3에서 `Jongsung.is_hangle`을 하위 클래스에서 재정의한 경우에는 `has_jongsung` 호출도 점검하세요. 2.0.0의 호환 메서드는 패키지의 받침 판별 함수에 직접 위임합니다.

1.x wheel에 들어 있던 `pyjosa.test`를 실행하던 경우, v2 소스나 소스 배포본의 루트에서 `python -m pip install ".[test]"` 후 `python -m pytest`로 테스트할 수 있습니다. [1.0.3 사용법](https://github.com/kimsehwan96/pyjosa/blob/v1.0.3/README.md)
