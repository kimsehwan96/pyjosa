"""v1.x 호환 alias 회귀 테스트.

v2 업그레이드 후에도 기존 사용자 코드가 동작하며 DeprecationWarning을
발생시키는지 검증한다. v3에서 alias가 제거되면 이 테스트도 함께 삭제.
"""

from __future__ import annotations

import warnings

import pytest


class TestJosaClassAlias:
    def test_instance_methods_accept_v1_keywords(self) -> None:
        from pyjosa.josa import Josa

        josa = Josa()
        with pytest.warns(DeprecationWarning):
            assert josa.get_josa(string="사과", josa="은") == "는"
        with pytest.warns(DeprecationWarning):
            assert josa.get_full_string(string="사과", josa="은") == "사과는"

    def test_directional_particle_preserves_v1_result(self) -> None:
        from pyjosa.josa import Josa

        with pytest.warns(DeprecationWarning):
            assert Josa.get_josa("서울", "로") == "으로"
        with pytest.warns(DeprecationWarning):
            assert Josa.get_full_string("서울", "로") == "서울으로"

    @pytest.mark.parametrize(
        "key",
        ["(으)로", "으로부터", "(이)야", "이에요/예요", "이에요", "예요", "에요", "이에요/에요"],
    )
    def test_new_keys_are_only_available_in_function_api(self, key: str) -> None:
        from pyjosa import JosaTypeException
        from pyjosa.josa import Josa

        with pytest.warns(DeprecationWarning), pytest.raises(JosaTypeException):
            Josa.get_josa("서울", key)

    def test_subclass_can_override_get_josa(self) -> None:
        from pyjosa.josa import Josa

        class CustomJosa(Josa):
            @staticmethod
            def get_josa(string: str, josa: str) -> str:
                return "도"

        with pytest.warns(DeprecationWarning):
            assert CustomJosa.get_full_string("사과", "은") == "사과도"

    def test_get_josa_works_and_warns(self) -> None:
        from pyjosa.josa import Josa

        with pytest.warns(DeprecationWarning):
            assert Josa.get_josa("철수", "은") == "는"

    def test_get_full_string_works_and_warns(self) -> None:
        from pyjosa.josa import Josa

        with pytest.warns(DeprecationWarning):
            assert Josa.get_full_string("철수", "은") == "철수는"


class TestJongsungClassAlias:
    def test_instantiation_still_raises(self) -> None:
        from pyjosa.exceptions import JongsungInstantiationException
        from pyjosa.jonsung import Jongsung

        with pytest.raises(JongsungInstantiationException):
            Jongsung()

    def test_has_jongsung_works_and_warns(self) -> None:
        from pyjosa.jonsung import Jongsung

        with pytest.warns(DeprecationWarning):
            assert Jongsung.has_jongsung("산") is True

    def test_is_hangle_works_and_warns(self) -> None:
        from pyjosa.jonsung import Jongsung

        with pytest.warns(DeprecationWarning):
            assert Jongsung.is_hangle("한글") is True


class TestJonsungModuleStub:
    """파일명 오타(jonsung) 모듈을 import한 사용자 호환."""

    def test_is_hangle_function_works_and_warns(self) -> None:
        from pyjosa.jonsung import is_hangle

        with pytest.warns(DeprecationWarning):
            assert is_hangle("한글") is True

    def test_has_jongsung_function_works_and_warns(self) -> None:
        from pyjosa.jonsung import has_jongsung

        with pytest.warns(DeprecationWarning):
            assert has_jongsung("산") is True


class TestExceptionAlias:
    def test_instantiation_exception_is_still_importable_from_josa(self) -> None:
        from pyjosa.exceptions import JosaInstantiationException
        from pyjosa.josa import JosaInstantiationException as ExportedException

        assert ExportedException is JosaInstantiationException
        assert str(ExportedException()) == "조사 클래스는 인스턴스화 할 필요가 없습니다."

    def test_v1_exceptions_can_still_be_raised_without_arguments(self) -> None:
        from pyjosa.exceptions import JosaTypeException, NotHangleException

        with pytest.raises(NotHangleException, match="마지막 글자가 한글이 아닙니다"):
            raise NotHangleException
        with pytest.raises(JosaTypeException, match="조사가 올바르지 않습니다"):
            raise JosaTypeException

    def test_not_hangle_exception_is_aliased(self) -> None:
        from pyjosa.exceptions import NotHangleException, NotHangulException

        assert NotHangleException is NotHangulException

    def test_v1_exception_can_be_caught(self) -> None:
        from pyjosa import get_josa
        from pyjosa.exceptions import NotHangleException

        with pytest.raises(NotHangleException):
            get_josa("english", "은")


def test_v1_constants_still_importable() -> None:
    from pyjosa import J_INDEX, START_HANGLE

    assert ord("가") == START_HANGLE
    assert J_INDEX == 28


class TestNoWarningsOnNewApi:
    """새 함수형 API는 DeprecationWarning을 발생시키지 않아야 한다."""

    def test_new_api_silent(self) -> None:
        from pyjosa import attach, get_josa, has_jongsung, is_hangul

        with warnings.catch_warnings():
            warnings.simplefilter("error", DeprecationWarning)
            assert attach("철수", "은") == "철수는"
            assert get_josa("산", "으로") == "으로"
            assert has_jongsung("산") is True
            assert is_hangul("한글") is True
