"""v1.x 호환 stub. 새 모듈은 :mod:`pyjosa.jongsung` (오타 정정).

v3에서 이 모듈은 제거된다.
"""

from __future__ import annotations

import warnings

from pyjosa.exceptions import JongsungInstantiationException
from pyjosa.jongsung import has_jongsung as _has_jongsung
from pyjosa.jongsung import is_hangul as _is_hangul

_V2_HINT = (
    "`pyjosa.jonsung`은 오타입니다. `pyjosa.jongsung`을 사용하세요. 이 stub은 v3에서 제거됩니다."
)


def is_hangle(string: str) -> bool:
    warnings.warn(_V2_HINT, DeprecationWarning, stacklevel=2)
    return _is_hangul(string)


def has_jongsung(string: str) -> bool:
    warnings.warn(_V2_HINT, DeprecationWarning, stacklevel=2)
    return _has_jongsung(string)


class Jongsung:
    """Deprecated: :func:`pyjosa.has_jongsung`, :func:`pyjosa.is_hangul`을 사용."""

    def __init__(self) -> None:
        raise JongsungInstantiationException

    @staticmethod
    def is_hangle(string: str) -> bool:
        warnings.warn(_V2_HINT, DeprecationWarning, stacklevel=2)
        return _is_hangul(string)

    @classmethod
    def has_jongsung(cls, string: str) -> bool:
        warnings.warn(_V2_HINT, DeprecationWarning, stacklevel=2)
        return _has_jongsung(string)
