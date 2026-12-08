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
from pyjosa import attach, get_josa

get_josa("철수", "은")   # "는"
attach("닭", "를")       # "닭을"
attach("산", "로")       # "산으로"
attach("물", "으로")     # "물로"
attach("세환", "가")     # "세환이"
attach("세환", "이가")   # "세환이가"
```

`get_josa()`는 조사만 반환하고 `attach()`는 원래 문자열 끝에 조사를 붙입니다. 마지막 음절이 모음이나 ㄹ 받침으로 끝나면 `으로/로` 중 `로`를 고릅니다.

입력은 한글 음절로 끝나는 문자열이어야 합니다. 유니코드에서 초성·중성·종성이 분리된 음절도 인식하며, `attach()`의 결과에는 입력 문자열이 그대로 들어갑니다. 빈 문자열이나 끝에 공백, 숫자, 문장부호가 붙은 문자열에는 `NotHangulException`이 발생합니다. 지원하지 않는 조사 키에는 `JosaTypeException`, 문자열 이외의 인자에는 `TypeError`가 발생합니다.

지원하는 조사 쌍은 `을/를`, `은/는`, `이/가`, `과/와`, `이나/나`, `으로/로`, `아/야`, `이랑/랑`, `이며/며`, `이다/다`, `이가/가`입니다. 이름 뒤에 `이가/가`를 붙이려면 `"이가"`를 전달하세요.

## v1에서 v2로 업데이트

| v1 | v2 |
| --- | --- |
| `Josa.get_josa(word, key)` | `get_josa(word, key)` |
| `Josa.get_full_string(word, key)` | `attach(word, key)` |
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
