"""받침에 따라 지정한 조사 쌍에서 알맞은 형태를 고른다."""

from __future__ import annotations

import warnings
from collections.abc import Iterable
from typing import NamedTuple

from pyjosa.exceptions import JosaInstantiationException as JosaInstantiationException
from pyjosa.exceptions import JosaTypeException, NotHangulException
from pyjosa.jongsung import _JONGSUNG_CYCLE, _RIEUL_JONGSUNG_INDEX, jongsung_index


class _JosaRule(NamedTuple):
    without_jongsung: str
    with_jongsung: str
    aliases: tuple[str, ...]
    with_rieul: str | None = None


_V1_JOSA_RULES = {
    "을/를": _JosaRule("를", "을", ("을", "를")),
    "은/는": _JosaRule("는", "은", ("은", "는")),
    "(이)가": _JosaRule("가", "이", ("이", "가")),
    "과/와": _JosaRule("와", "과", ("과", "와")),
    "(이)나": _JosaRule("나", "이나", ("이나", "나")),
    "(으)로": _JosaRule("로", "으로", ("으로", "로"), with_rieul="로"),
    "(아)야": _JosaRule("야", "아", ("아", "야")),
    "(이)랑": _JosaRule("랑", "이랑", ("이랑", "랑")),
    "(이)며": _JosaRule("며", "이며", ("이며", "며")),
    "(이)다": _JosaRule("다", "이다", ("이다", "다")),
    "이가/가": _JosaRule("가", "이가", ("이가",)),
}

_ADDITIONAL_JOSA_RULES = {
    "(으)로서": _JosaRule("로서", "으로서", ("으로서", "로서"), with_rieul="로서"),
    "(으)로써": _JosaRule("로써", "으로써", ("으로써", "로써"), with_rieul="로써"),
    "(으)로부터": _JosaRule("로부터", "으로부터", ("으로부터", "로부터"), with_rieul="로부터"),
    "(이)야": _JosaRule("야", "이야", ("이야",)),
    "(이)라도": _JosaRule("라도", "이라도", ("이라도", "라도")),
    "(이)란": _JosaRule("란", "이란", ("이란", "란")),
    "이에요/예요": _JosaRule("예요", "이에요", ("이에요", "예요", "에요", "이에요/에요")),
}


def _compile_josa_table(
    rules: Iterable[tuple[str, _JosaRule]], *, legacy: bool = False
) -> dict[str, tuple[str, ...]]:
    """조사 키마다 종성 인덱스로 바로 조회할 수 있는 결과를 준비한다."""
    table: dict[str, tuple[str, ...]] = {}
    for key, rule in rules:
        forms = [rule.with_jongsung] * _JONGSUNG_CYCLE
        forms[0] = rule.without_jongsung
        if not legacy and rule.with_rieul is not None:
            forms[_RIEUL_JONGSUNG_INDEX] = rule.with_rieul

        outputs = tuple(forms)
        keys = rule.aliases if legacy else (key, *rule.aliases)
        for alias in keys:
            if alias in table:
                raise ValueError(f"조사 키가 중복되었습니다: {alias!r}")
            table[alias] = outputs
    return table


_JOSA_TABLE = _compile_josa_table((*_V1_JOSA_RULES.items(), *_ADDITIONAL_JOSA_RULES.items()))
_LEGACY_JOSA_TABLE = _compile_josa_table(_V1_JOSA_RULES.items(), legacy=True)
SUPPORTED_JOSA: frozenset[str] = frozenset(_JOSA_TABLE)

_V2_HINT = (
    "v2부터 함수형 API를 사용하세요: "
    "`from pyjosa import attach_josa, get_josa`. "
    "Josa 클래스 API는 v3에서 제거됩니다."
)


def get_josa(word: str, josa: str, *, reading: str | None = None) -> str:
    """`word` 뒤에 붙을 조사를 반환한다.

    :param word: 조사를 붙일 문자열. ``reading``이 없으면 한글 음절로 끝나야 한다.
    :param josa: "(으)로"처럼 조사 쌍을 지정하는 키 또는 "으로"처럼 지원하는 별칭.
    :param reading: 조사 선택에 사용할 발음 표기. 한글 음절로 끝나야 한다.
    :raises NotHangulException: ``word``가 비었거나 조사 선택에 사용할 문자열이
        한글 음절로 끝나지 않을 때.
    :raises JosaTypeException: ``josa``가 지원되지 않을 때.
    :raises TypeError: ``word``나 ``josa``가 문자열이 아니거나 ``reading``이
        문자열 또는 ``None``이 아닐 때.
    """
    return _get_josa(word, josa, _JOSA_TABLE, reading)


def _get_josa(
    word: str, josa: str, table: dict[str, tuple[str, ...]], reading: str | None = None
) -> str:
    if not isinstance(josa, str):
        raise TypeError("josa는 문자열이어야 합니다.")
    forms = table.get(josa)
    if forms is None:
        raise JosaTypeException(josa)

    if reading is not None:
        if not isinstance(word, str):
            raise TypeError("word는 문자열이어야 합니다.")
        if not isinstance(reading, str):
            raise TypeError("reading은 문자열이어야 합니다.")
        if not word:
            raise NotHangulException(word)
        word = reading

    return forms[jongsung_index(word)]


def attach_josa(word: str, josa: str, *, reading: str | None = None) -> str:
    """`word` 원문에 알맞은 조사를 붙여 반환한다.

    `reading`을 지정하면 해당 발음 표기로 조사를 고른다.
    """
    return word + _get_josa(word, josa, _JOSA_TABLE, reading)


attach = attach_josa


# --- v1.x 호환 (deprecated, v3에서 제거) ----------------------------------


class Josa:
    """Deprecated: :func:`pyjosa.get_josa`, :func:`pyjosa.attach_josa`를 사용."""

    @staticmethod
    def get_josa(string: str, josa: str) -> str:
        warnings.warn(_V2_HINT, DeprecationWarning, stacklevel=2)
        return _get_josa(string, josa, _LEGACY_JOSA_TABLE)

    @classmethod
    def get_full_string(cls, string: str, josa: str) -> str:
        warnings.warn(_V2_HINT, DeprecationWarning, stacklevel=2)
        if cls is Josa:
            return string + _get_josa(string, josa, _LEGACY_JOSA_TABLE)
        return string + cls.get_josa(string, josa)
