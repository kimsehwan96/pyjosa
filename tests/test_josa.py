"""조사 자동 선택 유닛 테스트."""

from __future__ import annotations

from collections.abc import Callable
from unicodedata import normalize

import pytest

import pyjosa
from pyjosa import (
    SUPPORTED_JOSA,
    JosaTypeException,
    NotHangulException,
    attach,
    attach_josa,
    get_josa,
)

# 조사 키별 기대 형태. 순서는 받침 없음, ㄹ 받침, 그 외 받침이다.
JOSA_EXPECTATIONS = [
    (("을/를", "을", "를"), ("를", "을", "을")),
    (("은/는", "은", "는"), ("는", "은", "은")),
    (("(이)가", "이", "가"), ("가", "이", "이")),
    (("과/와", "과", "와"), ("와", "과", "과")),
    (("(이)나", "이나", "나"), ("나", "이나", "이나")),
    (("(으)로", "으로", "로"), ("로", "로", "으로")),
    (("(아)야", "아", "야"), ("야", "아", "아")),
    (("(이)랑", "이랑", "랑"), ("랑", "이랑", "이랑")),
    (("(이)며", "이며", "며"), ("며", "이며", "이며")),
    (("(이)다", "이다", "다"), ("다", "이다", "이다")),
    (("이가/가", "이가"), ("가", "이가", "이가")),
    (("(으)로서", "으로서", "로서"), ("로서", "로서", "으로서")),
    (("(으)로써", "으로써", "로써"), ("로써", "로써", "으로써")),
    (("(으)로부터", "으로부터", "로부터"), ("로부터", "로부터", "으로부터")),
    (("(이)야", "이야"), ("야", "이야", "이야")),
    (("(이)라도", "이라도", "라도"), ("라도", "이라도", "이라도")),
    (("(이)란", "이란", "란"), ("란", "이란", "이란")),
    (("이에요/예요", "이에요", "예요", "에요", "이에요/에요"), ("예요", "이에요", "이에요")),
]


@pytest.fixture(scope="module")
def syllable_endings() -> list[tuple[str, str, int]]:
    endings = []
    for codepoint in range(0xAC00, 0xD7A4):
        syllable = chr(codepoint)
        decomposed = normalize("NFD", syllable)
        # 구현의 종성 인덱스 대신 유니코드 분해 결과로 기대 형태를 고른다.
        if len(decomposed) == 2:
            ending = 0
        elif decomposed.endswith("ᆯ"):
            ending = 1
        else:
            ending = 2
        endings.append((syllable, decomposed, ending))
    return endings


@pytest.mark.parametrize(
    "keys, expected_forms", JOSA_EXPECTATIONS, ids=[keys[0] for keys, _ in JOSA_EXPECTATIONS]
)
def test_every_key_with_every_hangul_syllable(
    keys: tuple[str, ...],
    expected_forms: tuple[str, ...],
    syllable_endings: list[tuple[str, str, int]],
) -> None:
    for syllable, decomposed, ending in syllable_endings:
        expected = expected_forms[ending]
        for key in keys:
            assert get_josa(syllable, key) == expected, (syllable, key)
            assert get_josa(decomposed, key) == expected, (decomposed, key)


class TestIgaSpecial:
    """이가: 사람 이름 구어체 (세환이가 / 예나가)."""

    @pytest.mark.parametrize("word", ["세환", "동훈", "민준"])
    def test_with_jongsung_yields_iga(self, word: str) -> None:
        assert get_josa(word, "이가") == "이가"

    @pytest.mark.parametrize("word", ["예나", "수아", "지우"])
    def test_without_jongsung_yields_ga(self, word: str) -> None:
        assert get_josa(word, "이가") == "가"


class TestAttach:
    def test_attachment_names_share_the_same_function(self) -> None:
        assert attach_josa is attach is pyjosa.josa.attach_josa is pyjosa.josa.attach
        assert "attach_josa" in pyjosa.__all__

    def test_preserves_the_original_pronoun(self) -> None:
        assert attach_josa("나", "가") == "나가"

    @pytest.mark.parametrize(
        "word, josa, expected",
        [
            ("철수", "은", "철수는"),
            ("오리", "을", "오리를"),
            ("닭", "는", "닭은"),
            ("산", "으로", "산으로"),
            ("물", "으로", "물로"),
            ("명예", "과", "명예와"),
            ("물", "나", "물이나"),
            ("예나", "이가", "예나가"),
            ("세환", "이가", "세환이가"),
            ("길동", "(아)야", "길동아"),
            ("길동", "(이)야", "길동이야"),
            ("서울", "(으)로부터", "서울로부터"),
            ("학생", "(으)로서", "학생으로서"),
            ("연필", "(으)로써", "연필로써"),
            ("여덟", "(으)로", "여덟으로"),  # ㄼ은 겹받침
            ("학생", "이에요/예요", "학생이에요"),
            ("길", "예요", "길이에요"),
            ("고양이", "이에요/에요", "고양이예요"),
            ("학교", "에요", "학교예요"),
            ("이것", "이에요", "이것이에요"),
        ],
    )
    def test_attaches_correct_josa(self, word: str, josa: str, expected: str) -> None:
        assert attach(word, josa) == expected

    @pytest.mark.parametrize(
        "word, key, expected_josa",
        [
            ("철수", "은", "는"),
            ("물", "으로", "로"),
            ("닭", "로", "으로"),
            ("서울", "(으)로부터", "로부터"),
            ("여덟", "(으)로", "으로"),
        ],
    )
    def test_preserves_decomposed_input(self, word: str, key: str, expected_josa: str) -> None:
        decomposed = normalize("NFD", word)
        assert attach(decomposed, key) == decomposed + expected_josa


class TestReading:
    @pytest.mark.parametrize(
        "word, key, reading, expected",
        [
            ("API", "이에요/예요", "에이피아이", "예요"),
            ("1", "(으)로", "일", "로"),
            ("3", "(으)로", "삼", "으로"),
            ("3", "(으)로", "쓰리", "로"),
            ("산", "은", "바다", "는"),
        ],
    )
    def test_selects_using_the_reading(
        self, word: str, key: str, reading: str, expected: str
    ) -> None:
        assert get_josa(word=word, josa=key, reading=reading) == expected
        assert attach_josa(word=word, josa=key, reading=reading) == word + expected

    def test_preserves_display_and_recognizes_decomposed_reading(self) -> None:
        word = normalize("NFD", ' "한글" ')
        reading = normalize("NFD", "서울")
        assert attach_josa(word, "(으)로", reading=reading) == word + "로"

    def test_none_uses_the_display_word(self) -> None:
        assert get_josa("산", "은", reading=None) == "은"
        with pytest.raises(NotHangulException) as exc:
            attach_josa("API", "은", reading=None)
        assert exc.value.word == "API"

    @pytest.mark.parametrize("reading", ["", "API", "바다 "])
    def test_invalid_reading_raises_even_when_display_ends_in_hangul(self, reading: str) -> None:
        with pytest.raises(NotHangulException) as exc:
            get_josa("산", "은", reading=reading)
        assert exc.value.word == reading

    def test_empty_display_raises_even_with_a_valid_reading(self) -> None:
        with pytest.raises(NotHangulException) as exc:
            attach_josa("", "은", reading="바다")
        assert exc.value.word == ""

    @pytest.mark.parametrize(
        "word, key, reading, invalid_argument",
        [
            (None, "은", "바다", "word"),
            ("API", 0, "바다", "josa"),
            ("API", "은", 0, "reading"),
        ],
    )
    def test_rejects_non_string_arguments(
        self, word: object, key: object, reading: object, invalid_argument: str
    ) -> None:
        with pytest.raises(TypeError, match=invalid_argument):
            attach_josa(word, key, reading=reading)

    @pytest.mark.parametrize("api", [get_josa, attach_josa])
    def test_reading_is_keyword_only(self, api: Callable[..., str]) -> None:
        with pytest.raises(TypeError):
            api("API", "은", "에이피아이")


class TestErrors:
    @pytest.mark.parametrize("word, reading", [("철수", None), ("", None), ("산", "API")])
    def test_unknown_josa_is_checked_first(self, word: str, reading: str | None) -> None:
        with pytest.raises(JosaTypeException) as exc:
            get_josa(word, "XXX", reading=reading)
        assert exc.value.josa == "XXX"
        assert str(exc.value) == "지원하지 않는 조사입니다: 'XXX'"

    @pytest.mark.parametrize("word", ["english", "123", "철수 ", '"철수"', "철수🙂"])
    def test_non_hangul_ending_raises(self, word: str) -> None:
        with pytest.raises(NotHangulException) as exc:
            get_josa(word, "은")
        assert exc.value.word == word
        assert str(exc.value) == f"마지막 글자가 한글이 아닙니다: {word!r}"

    def test_empty_word_raises(self) -> None:
        with pytest.raises(NotHangulException):
            get_josa("", "은")

    @pytest.mark.parametrize("value", [None, 0, b"", ["은"]])
    def test_rejects_non_string_arguments(self, value: object) -> None:
        with pytest.raises(TypeError, match="word"):
            attach(value, "은")
        with pytest.raises(TypeError, match="josa"):
            attach("철수", value)

    def test_distinguishes_subject_marker_from_name_form(self) -> None:
        assert get_josa("세환", "가") == "이"
        assert get_josa("세환", "이가") == "이가"


def test_supported_keys_are_all_covered() -> None:
    expected = {key for keys, _ in JOSA_EXPECTATIONS for key in keys}
    assert expected == SUPPORTED_JOSA


def test_rule_table_rejects_an_ambiguous_alias() -> None:
    from pyjosa.josa import _compile_josa_table, _JosaRule

    rules = (
        ("(아)야", _JosaRule("야", "아", ("야",))),
        ("(이)야", _JosaRule("야", "이야", ("야",))),
    )
    with pytest.raises(ValueError, match="야"):
        _compile_josa_table(rules)
