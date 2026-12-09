# pyjosa

[![PyPI](https://img.shields.io/pypi/v/pyjosa)](https://pypi.org/project/pyjosa/)
[![CI](https://github.com/kimsehwan96/pyjosa/actions/workflows/ci.yml/badge.svg)](https://github.com/kimsehwan96/pyjosa/actions/workflows/ci.yml)

pyjosa는 한국어 단어의 받침을 보고 `은/는`, `이/가`, `을/를` 같은 조사를 골라주는 파이썬 라이브러리입니다. v2는 Python 3.11 이상을 지원하며 런타임 의존성이 없습니다.

## 설치

PyPI에서 최신 배포 버전을 설치합니다.

```sh
python -m pip install -U pyjosa
```

아래 v2 예제를 배포 전에 실행하려면 이 저장소를 내려받아 루트에서 `python -m pip install .`을 실행하세요. PyPI의 [v1.0.3](https://pypi.org/project/pyjosa/1.0.3/)에서는 클래스 API를 사용합니다.

## 사용법

```python
from pyjosa import attach_josa, get_josa

get_josa("철수", "은")  # "는"
attach_josa("닭", "를")  # "닭을"
attach_josa("산", "로")  # "산으로"
attach_josa("물", "으로")  # "물로"
attach_josa("서울", "로부터")  # "서울로부터"
attach_josa("길동", "아")  # "길동아"
attach_josa("길동", "이야")  # "길동이야"
attach_josa("세환", "가")  # "세환이"
attach_josa("세환", "이가")  # "세환이가"
attach_josa("책", "예요")  # "책이에요"
attach_josa("사과", "예요")  # "사과예요"
```

`get_josa()`는 조사만 반환하고 `attach_josa()`는 원래 문자열 끝에 조사를 붙입니다. `attach()`는 `attach_josa()`의 별칭입니다. 마지막 음절이 모음이나 ㄹ 받침으로 끝나면 `으로/로` 중 `로`를 고릅니다.

영문이나 숫자로 끝나는 표기는 `reading=`으로 읽기를 지정할 수 있습니다. 두 함수 모두 읽기의 끝 음절로 조사를 고릅니다.

```python
attach_josa("API", "은", reading="에이피아이")  # "API는"
get_josa("3", "은", reading="삼")  # "은"
```

표시 문자열은 비어 있지 않아야 합니다. 조사를 고를 때는 한글 음절로 끝나는 문자열을 사용하며, 초성·중성·종성이 분리된 음절도 인식합니다. 예를 들어 `attach_josa("나", "가")`는 원문에 조사를 붙인 `"나가"`를 반환합니다. 대명사의 주격형 `"내가"`를 쓰려면 해당 형태를 문장에 직접 넣으세요. [읽기와 입력 규칙](https://kimsehwan96.github.io/pyjosa/2_예제/)

`"(으)로부터"`처럼 조사 쌍을 명시하거나 `"으로부터"` 같은 별칭을 쓸 수 있습니다. `"야"`는 호격 `"(아)야"`를 가리키며, 서술형은 `"(이)야"`나 `"이야"`로 지정합니다. 지원하는 키는 `pyjosa.SUPPORTED_JOSA`에서도 확인할 수 있습니다. [지원되는 조사 목록](https://kimsehwan96.github.io/pyjosa/3_%EC%A7%80%EC%9B%90%EB%90%98%EB%8A%94_%EC%A1%B0%EC%82%AC/)

## v1에서 v2로 업데이트

| v1 | v2 |
| --- | --- |
| `Josa.get_josa(word, key)` | `get_josa(word, key)` |
| `Josa.get_full_string(word, key)` | `attach_josa(word, key)` |
| `Jongsung.has_jongsung(word)` | `has_jongsung(word)` |
| `Jongsung.is_hangle(word)` | `is_hangul(word)` |
| `pyjosa.exceptions.NotHangleException` | `pyjosa.NotHangulException` |

v2에서도 기존 클래스의 메서드를 호출할 수 있습니다. `Josa.get_full_string("물", "으로")`처럼 기존 클래스에서 받침 ㄹ 뒤에 붙던 `으로`도 유지됩니다. 받침 ㄹ 규칙을 적용하려면 새 API를 사용하세요. 기존 메서드 호출 시 `DeprecationWarning`이 발생하며, 클래스 API는 v3에서 제거할 예정입니다.

[공식 문서](https://kimsehwan96.github.io/pyjosa/) · [변경 사항](https://github.com/kimsehwan96/pyjosa/blob/master/CHANGELOG.md)

## 개발

```sh
python -m pip install -e ".[dev]"
python -m pytest
ruff check .
ruff format --check .
mypy
python -m build
python -m twine check --strict dist/*
```
