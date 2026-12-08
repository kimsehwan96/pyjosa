"""종성 판별 유닛 테스트."""

from __future__ import annotations

from unicodedata import normalize

import pytest

from pyjosa import NotHangulException, has_jongsung, has_rieul_jongsung, is_hangul, jongsung_index


class TestIsHangul:
    @pytest.mark.parametrize(
        "word",
        ["한", "한글", "안녕", "테스트케이스", "english한", "123한"],
        ids=["1char", "2char", "common", "long", "mixed-end-hangul", "digit-end-hangul"],
    )
    def test_returns_true_for_word_ending_with_hangul_syllable(self, word: str) -> None:
        assert is_hangul(word) is True

    @pytest.mark.parametrize(
        "word",
        ["english", "영어eng", "한글a", "1234", "한자字", "ㄱ", "ㅏ", "ㅎㅎ"],
        ids=[
            "all-english",
            "ko-then-en",
            "ko-then-en2",
            "digit",
            "hanja",
            "jamo-consonant",
            "jamo-vowel",
            "jamo-only",
        ],
    )
    def test_returns_false_when_last_char_is_not_hangul_syllable(self, word: str) -> None:
        assert is_hangul(word) is False

    def test_returns_false_for_empty_string(self) -> None:
        assert is_hangul("") is False

    @pytest.mark.parametrize("word", ["철수", "물", "닭"])
    def test_recognizes_decomposed_syllable(self, word: str) -> None:
        assert is_hangul(normalize("NFD", word)) is True

    @pytest.mark.parametrize("word", ["ᄀ", "ᅡ", "ᆯ"])
    def test_rejects_standalone_decomposed_jamo(self, word: str) -> None:
        assert is_hangul(word) is False


class TestHasJongsung:
    @pytest.mark.parametrize(
        "word",
        ["한", "글", "산", "물", "닭", "값", "강", "꼭"],
        ids=["han", "geul", "san", "mul", "dalg", "gabs", "gang", "kkok"],
    )
    def test_returns_true_when_last_char_has_jongsung(self, word: str) -> None:
        assert has_jongsung(word) is True

    @pytest.mark.parametrize(
        "word",
        ["가", "나", "오리", "예나", "철수", "우주", "포도"],
        ids=["ga", "na", "ori", "yena", "cheolsu", "uju", "podo"],
    )
    def test_returns_false_when_last_char_lacks_jongsung(self, word: str) -> None:
        assert has_jongsung(word) is False

    def test_raises_for_non_hangul(self) -> None:
        with pytest.raises(NotHangulException) as exc:
            has_jongsung("english")
        assert exc.value.word == "english"

    def test_raises_for_empty_string(self) -> None:
        with pytest.raises(NotHangulException):
            has_jongsung("")


class TestHasRieulJongsung:
    @pytest.mark.parametrize("word", ["물", "길", "달", "별", "솔"])
    def test_returns_true_for_rieul_jongsung(self, word: str) -> None:
        assert has_rieul_jongsung(word) is True

    @pytest.mark.parametrize("word", ["산", "곰", "닭", "값"])
    def test_returns_false_for_other_jongsung(self, word: str) -> None:
        assert has_rieul_jongsung(word) is False

    def test_returns_false_when_no_jongsung(self) -> None:
        assert has_rieul_jongsung("오리") is False


class TestJongsungIndex:
    def test_returns_zero_when_no_jongsung(self) -> None:
        assert jongsung_index("가") == 0
        assert jongsung_index("오리") == 0

    def test_returns_eight_for_rieul(self) -> None:
        assert jongsung_index("물") == 8
        assert jongsung_index("길") == 8

    def test_matches_unicode_decomposition_for_all_syllables(self) -> None:
        for codepoint in range(0xAC00, 0xD7A4):
            syllable = chr(codepoint)
            decomposed = normalize("NFD", syllable)
            expected = ord(decomposed[-1]) - 0x11A7 if len(decomposed) == 3 else 0
            assert jongsung_index(syllable) == expected, syllable
            assert jongsung_index(decomposed) == expected, syllable

    def test_combines_precomposed_syllable_with_decomposed_final(self) -> None:
        assert jongsung_index("물") == 8

    def test_raises_for_non_hangul(self) -> None:
        with pytest.raises(NotHangulException):
            jongsung_index("english")

    def test_has_rieul_raises_for_non_hangul(self) -> None:
        with pytest.raises(NotHangulException):
            has_rieul_jongsung("english")
