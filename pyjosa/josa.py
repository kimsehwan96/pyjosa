"""한글 조사 자동 선택.

종성에 따라 11가지 조사 쌍에서 알맞은 형태를 고른다.

특수 케이스:
    * ``으로/로``: 종성이 'ㄹ'인 경우는 '로'를 사용한다 (예: 물로, 길로).
    * ``이가``: 사람 이름 뒤에 붙는 구어체 조사. 종성이 있으면 '이가',
      없으면 '가' (예: 세환이가 / 예나가).
"""

from __future__ import annotations

import warnings

from pyjosa.exceptions import JosaInstantiationException as JosaInstantiationException
from pyjosa.exceptions import JosaTypeException
from pyjosa.jongsung import _RIEUL_JONGSUNG_INDEX, jongsung_index

_JOSA_TABLE: dict[str, tuple[str, str]] = {
    "을": ("을", "를"),
    "를": ("을", "를"),
    "은": ("은", "는"),
    "는": ("은", "는"),
    "이": ("이", "가"),
    "가": ("이", "가"),
    "과": ("과", "와"),
    "와": ("과", "와"),
    "이나": ("이나", "나"),
    "나": ("이나", "나"),
    "으로": ("으로", "로"),
    "로": ("으로", "로"),
    "아": ("아", "야"),
    "야": ("아", "야"),
    "이랑": ("이랑", "랑"),
    "랑": ("이랑", "랑"),
    "이며": ("이며", "며"),
    "며": ("이며", "며"),
    "이다": ("이다", "다"),
    "다": ("이다", "다"),
    "이가": ("이가", "가"),
}

SUPPORTED_JOSA: frozenset[str] = frozenset(_JOSA_TABLE)

_RIEUL_EXCEPTION_KEYS: frozenset[str] = frozenset({"으로", "로"})

_V2_HINT = (
    "v2부터 함수형 API를 사용하세요: "
    "`from pyjosa import get_josa, attach`. "
    "Josa 클래스 API는 v3에서 제거됩니다."
)


def get_josa(word: str, josa: str) -> str:
    """`word` 뒤에 붙을 조사를 반환한다.

    :param word: 한글 음절로 끝나는 문자열.
    :param josa: 조사 키. "이"와 "가"는 이/가, "이가"는 이름 뒤의 이가/가를 고른다.
    :raises NotHangulException: ``word``가 한글 음절로 끝나지 않을 때.
    :raises JosaTypeException: ``josa``가 지원되지 않을 때.
    :raises TypeError: 인자가 문자열이 아닐 때.
    """
    return _get_josa(word, josa, apply_rieul_rule=True)


def _get_josa(word: str, josa: str, *, apply_rieul_rule: bool) -> str:
    if not isinstance(josa, str):
        raise TypeError("josa는 문자열이어야 합니다.")
    pair = _JOSA_TABLE.get(josa)
    if pair is None:
        raise JosaTypeException(josa)

    with_jongsung, without_jongsung = pair

    jong = jongsung_index(word)
    if apply_rieul_rule and jong == _RIEUL_JONGSUNG_INDEX and josa in _RIEUL_EXCEPTION_KEYS:
        return without_jongsung  # 물로, 길로

    return with_jongsung if jong else without_jongsung


def attach(word: str, josa: str) -> str:
    """`word`를 그대로 두고 끝에 알맞은 조사를 붙여 반환한다."""
    return word + get_josa(word, josa)


# --- v1.x 호환 (deprecated, v3에서 제거) ----------------------------------


class Josa:
    """Deprecated: :func:`pyjosa.get_josa`, :func:`pyjosa.attach`를 사용."""

    @staticmethod
    def get_josa(string: str, josa: str) -> str:
        warnings.warn(_V2_HINT, DeprecationWarning, stacklevel=2)
        return _get_josa(string, josa, apply_rieul_rule=False)

    @classmethod
    def get_full_string(cls, string: str, josa: str) -> str:
        warnings.warn(_V2_HINT, DeprecationWarning, stacklevel=2)
        if cls is Josa:
            return string + _get_josa(string, josa, apply_rieul_rule=False)
        return string + cls.get_josa(string, josa)
