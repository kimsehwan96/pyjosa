"""실제 문장 생성 시나리오 e2e 테스트.

라이브러리 사용자가 실제로 작성할 만한 코드 흐름을 통째로 검증한다.
"""

from __future__ import annotations

import pytest

from pyjosa import attach


def render_greeting(name: str) -> str:
    """이름을 받아 인사 문장을 생성한다."""
    return f"{attach(name, '은')} 안녕하세요!"


def render_action(subject: str, target: str) -> str:
    """주어/목적어로 문장을 만든다."""
    return f"{attach(subject, '이')} {attach(target, '을')} 좋아합니다."


def render_movement(person: str, place: str) -> str:
    """장소 이동 문장."""
    return f"{attach(person, '은')} {attach(place, '으로')} 갔습니다."


class TestGreeting:
    @pytest.mark.parametrize(
        "name, expected",
        [
            ("철수", "철수는 안녕하세요!"),
            ("예나", "예나는 안녕하세요!"),
            ("동생", "동생은 안녕하세요!"),
        ],
    )
    def test_greeting(self, name: str, expected: str) -> None:
        assert render_greeting(name) == expected


class TestAction:
    @pytest.mark.parametrize(
        "subject, target, expected",
        [
            ("철수", "오리", "철수가 오리를 좋아합니다."),
            ("예나", "닭", "예나가 닭을 좋아합니다."),
            ("동생", "포도", "동생이 포도를 좋아합니다."),
        ],
    )
    def test_action(self, subject: str, target: str, expected: str) -> None:
        assert render_action(subject, target) == expected


class TestMovement:
    @pytest.mark.parametrize(
        "person, place, expected",
        [
            ("철수", "산", "철수는 산으로 갔습니다."),
            ("예나", "바다", "예나는 바다로 갔습니다."),
            ("동생", "물", "동생은 물로 갔습니다."),  # ㄹ 종성 예외
            ("우주인", "달", "우주인은 달로 갔습니다."),  # ㄹ 종성 예외
        ],
    )
    def test_movement(self, person: str, place: str, expected: str) -> None:
        assert render_movement(person, place) == expected


class TestComposability:
    """여러 조사를 한 문장에 조합하는 시나리오."""

    def test_multiple_josa_in_one_sentence(self) -> None:
        members = ["철수", "예나", "동생"]
        text = ", ".join(attach(m, "이") for m in members)
        assert text == "철수가, 예나가, 동생이"

    def test_long_sentence(self) -> None:
        sentence = (
            f"{attach('철수', '은')} {attach('예나', '와')} "
            f"{attach('산', '으로')} 갔고, "
            f"{attach('물', '을')} 마셨습니다."
        )
        assert sentence == "철수는 예나와 산으로 갔고, 물을 마셨습니다."
