"""pyjosa 예외 정의."""

from __future__ import annotations


class PyjosaError(Exception):
    """모든 pyjosa 예외의 부모 클래스."""


class NotHangulException(PyjosaError):
    """입력 문자열이 한글 음절로 끝나지 않을 때 발생."""

    def __init__(self, word: str | None = None) -> None:
        self.word = word
        super().__init__(word)

    def __str__(self) -> str:
        if self.word is None:
            return "마지막 글자가 한글이 아닙니다."
        return f"마지막 글자가 한글이 아닙니다: {self.word!r}"


class JosaTypeException(PyjosaError):
    """지원하지 않는 조사 키가 입력되었을 때 발생."""

    def __init__(self, josa: str | None = None) -> None:
        self.josa = josa
        super().__init__(josa)

    def __str__(self) -> str:
        if self.josa is None:
            return "메서드의 인자로 주어진 조사가 올바르지 않습니다."
        return f"지원하지 않는 조사입니다: {self.josa!r}"


# --- v1.x 호환 alias (deprecated) ---
NotHangleException = NotHangulException


class JongsungInstantiationException(PyjosaError):
    """v1에서처럼 Jongsung 생성 시 발생한다."""

    def __init__(self) -> None:
        super().__init__("종성 클래스는 인스턴스화 할 필요가 없습니다.")


class JosaInstantiationException(PyjosaError):
    """이 예외의 기존 import 경로를 지원하기 위해 제공한다."""

    def __init__(self) -> None:
        super().__init__("조사 클래스는 인스턴스화 할 필요가 없습니다.")
