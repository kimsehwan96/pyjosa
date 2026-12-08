"""한글 종성(받침) 판별 유틸리티.

완성형 한글 음절(`가`~`힣`, U+AC00~U+D7A3)의 마지막 글자에 대해
종성 유무를 O(1)로 판정한다.
"""

from __future__ import annotations

from unicodedata import normalize

from pyjosa.exceptions import NotHangulException

_HANGUL_SYLLABLES_START = 0xAC00  # 가
_HANGUL_SYLLABLES_END = 0xD7A3  # 힣
_JONGSUNG_CYCLE = 28  # 초성과 중성이 같을 때 가능한 종성 수 (받침 없음 포함)
_RIEUL_JONGSUNG_INDEX = 8


def _last_syllable_code(word: str) -> int | None:
    if not isinstance(word, str):
        raise TypeError("word는 문자열이어야 합니다.")
    if not word:
        return None

    code = ord(word[-1])
    if _HANGUL_SYLLABLES_START <= code <= _HANGUL_SYLLABLES_END:
        return code

    # 분해된 한글 한 음절은 초성, 중성, 종성까지 최대 세 글자다.
    code = ord(normalize("NFC", word[-3:])[-1])
    if _HANGUL_SYLLABLES_START <= code <= _HANGUL_SYLLABLES_END:
        return code
    return None


def is_hangul(word: str) -> bool:
    """`word`가 한글 음절로 끝나는지 판정한다. 분해된 한글 음절도 인식한다."""
    return _last_syllable_code(word) is not None


def has_jongsung(word: str) -> bool:
    """`word`의 마지막 글자에 종성이 있는지 판정한다.

    한글 음절이 아니면 :class:`NotHangulException`을 발생시킨다.
    """
    return jongsung_index(word) != 0


def jongsung_index(word: str) -> int:
    """`word`의 마지막 글자의 종성 인덱스(0~27)를 반환한다.

    0이면 종성 없음. 8이면 'ㄹ'.
    """
    code = _last_syllable_code(word)
    if code is None:
        raise NotHangulException(word)
    return (code - _HANGUL_SYLLABLES_START) % _JONGSUNG_CYCLE


def has_rieul_jongsung(word: str) -> bool:
    """마지막 글자의 종성이 'ㄹ'인지 판정한다 (으로/로 분기용)."""
    return jongsung_index(word) == _RIEUL_JONGSUNG_INDEX
