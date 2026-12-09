"""pyjosa — 한국어 조사 자동 선택 라이브러리.

빠른 시작::

    from pyjosa import attach_josa, get_josa

    attach_josa("철수", "은")    # "철수는"
    attach_josa("세환", "이가")  # "세환이가"
    attach_josa("API", "은", reading="에이피아이")  # "API는"
    get_josa("물", "으로")      # "로"  (ㄹ 종성 예외)

v1.x의 클래스 기반 API(``Josa``, ``Jongsung``)는 같은 모듈 경로에서
호환을 위해 유지되지만 :class:`DeprecationWarning`을 발생시킨다. v3.0에서 제거 예정.
"""

from __future__ import annotations

from pyjosa.exceptions import (
    JosaTypeException,
    NotHangulException,
    PyjosaError,
)
from pyjosa.jongsung import _HANGUL_SYLLABLES_START as START_HANGLE
from pyjosa.jongsung import _JONGSUNG_CYCLE as J_INDEX
from pyjosa.jongsung import (
    has_jongsung,
    has_rieul_jongsung,
    is_hangul,
    jongsung_index,
)
from pyjosa.josa import (
    SUPPORTED_JOSA,
    Josa,
    attach,
    attach_josa,
    get_josa,
)

__version__ = "2.0.0"

__all__ = [
    "J_INDEX",
    "START_HANGLE",
    "SUPPORTED_JOSA",
    "Josa",
    "JosaTypeException",
    "NotHangulException",
    "PyjosaError",
    "__version__",
    "attach",
    "attach_josa",
    "get_josa",
    "has_jongsung",
    "has_rieul_jongsung",
    "is_hangul",
    "jongsung_index",
]
