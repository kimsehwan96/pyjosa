"""조사 자동 선택 유닛 테스트."""

from __future__ import annotations

from unicodedata import normalize

import pytest

from pyjosa import SUPPORTED_JOSA, JosaTypeException, NotHangulException, attach, get_josa

# (단어, 종성유무 라벨) - 모든 11개 조사에 적용할 공통 단어 풀
WORDS_WITH_JONGSUNG = ["민준", "산", "닭", "동생"]  # 모두 마지막 글자에 종성 있음
WORDS_WITHOUT_JONGSUNG = ["예나", "오리", "포도", "우주"]  # 모두 마지막 글자에 종성 없음


class TestGetJosaPairs:
    """11쌍의 조사가 종성에 따라 올바르게 선택되는지 검증."""

    @pytest.mark.parametrize(
        "input_key, expected_with, expected_without",
        [
            ("을", "을", "를"),
            ("를", "을", "를"),
            ("은", "은", "는"),
            ("는", "은", "는"),
            ("이", "이", "가"),
            ("가", "이", "가"),
            ("과", "과", "와"),
            ("와", "과", "와"),
            ("이나", "이나", "나"),
            ("나", "이나", "나"),
            ("아", "아", "야"),
            ("야", "아", "야"),
            ("이랑", "이랑", "랑"),
            ("랑", "이랑", "랑"),
            ("이며", "이며", "며"),
            ("며", "이며", "며"),
            ("이다", "이다", "다"),
            ("다", "이다", "다"),
        ],
    )
    def test_pair_selection(
        self, input_key: str, expected_with: str, expected_without: str
    ) -> None:
        for w in WORDS_WITH_JONGSUNG:
            assert get_josa(w, input_key) == expected_with, f"{w}+{input_key}"
        for w in WORDS_WITHOUT_JONGSUNG:
            assert get_josa(w, input_key) == expected_without, f"{w}+{input_key}"


class TestRieulException:
    """으로/로: 종성이 'ㄹ'이면 '로' (예: 물로, 길로)."""

    @pytest.mark.parametrize("input_key", ["으로", "로"])
    @pytest.mark.parametrize("word", ["물", "길", "달", "별"])
    def test_rieul_jongsung_yields_ro(self, word: str, input_key: str) -> None:
        assert get_josa(word, input_key) == "로"

    @pytest.mark.parametrize("input_key", ["으로", "로"])
    @pytest.mark.parametrize("word", ["산", "곰", "닭"])
    def test_non_rieul_jongsung_yields_euro(self, word: str, input_key: str) -> None:
        assert get_josa(word, input_key) == "으로"

    @pytest.mark.parametrize("input_key", ["으로", "로"])
    @pytest.mark.parametrize("word", ["예나", "오리", "포도"])
    def test_no_jongsung_yields_ro(self, word: str, input_key: str) -> None:
        assert get_josa(word, input_key) == "로"


class TestIgaSpecial:
    """이가: 사람 이름 구어체 (세환이가 / 예나가)."""

    @pytest.mark.parametrize("word", ["세환", "동훈", "민준"])
    def test_with_jongsung_yields_iga(self, word: str) -> None:
        assert get_josa(word, "이가") == "이가"

    @pytest.mark.parametrize("word", ["예나", "수아", "지우"])
    def test_without_jongsung_yields_ga(self, word: str) -> None:
        assert get_josa(word, "이가") == "가"


class TestAttach:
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
        ],
    )
    def test_attaches_correct_josa(self, word: str, josa: str, expected: str) -> None:
        assert attach(word, josa) == expected

    @pytest.mark.parametrize(
        "word, key, expected_josa",
        [("철수", "은", "는"), ("물", "으로", "로"), ("닭", "로", "으로")],
    )
    def test_preserves_decomposed_input(self, word: str, key: str, expected_josa: str) -> None:
        decomposed = normalize("NFD", word)
        assert attach(decomposed, key) == decomposed + expected_josa


class TestErrors:
    def test_unknown_josa_raises(self) -> None:
        with pytest.raises(JosaTypeException) as exc:
            get_josa("철수", "XXX")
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


class TestSupportedJosa:
    def test_contains_all_eleven_pairs(self) -> None:
        # 단일 조사 11종 * 2(쌍의 양쪽) - 1('이가'는 단방향) = 21
        assert len(SUPPORTED_JOSA) == 21

    def test_includes_iga(self) -> None:
        assert "이가" in SUPPORTED_JOSA
