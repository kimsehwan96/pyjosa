"""pyjosa 성능 벤치마크.

다른 한글 조사 라이브러리(myevan/pyjosa, 정규식 + dispatch 기반)와 비교한다.

실행::

    python -m benchmarks.performance_test
    # 또는
    python benchmarks/performance_test.py
"""

from __future__ import annotations

import re
import timeit

from pyjosa import attach

ITERATIONS = 100_000
WORDS = ["오리", "예나", "세환", "민준", "길동", "우주"]


def bench_pyjosa() -> float:
    start = timeit.default_timer()
    for _ in range(ITERATIONS):
        for word in WORDS:
            attach(word, "은")
            attach(word, "이")
            attach(word, "와")
            attach(word, "를")
    return timeit.default_timer() - start


# --- 비교 대상: 정규식 + dispatch 구현 ---

_JOSA_PAIR = {
    "(이)가": ("이", "가"),
    "(와)과": ("과", "와"),
    "(을)를": ("을", "를"),
    "(은)는": ("은", "는"),
    "(으)로": ("으로", "로"),
    "(아)야": ("아", "야"),
    "(이)여": ("이여", "여"),
    "(이)라": ("이라", "라"),
}
_JOSA_REGEX = re.compile(r"\(이\)가|\(와\)과|\(을\)를|\(은\)는|\(아\)야|\(이\)여|\(으\)로|\(이\)라")


def _choose_josa(prev_char: str, josa_key: str, pair: tuple[str, str]) -> str:
    code = ord(prev_char)
    if code < 0xAC00 or code > 0xD7A3:
        return pair[1]
    local = code - 0xAC00
    jong = local % 28
    if jong == 0:
        return pair[1]
    if josa_key == "(으)로" and jong == 8:  # ㄹ
        return pair[1]
    return pair[0]


def _replace_josa(src: str) -> str:
    tokens: list[str] = []
    base = 0
    for mo in _JOSA_REGEX.finditer(src):
        prev = src[base : mo.start()]
        tokens.append(prev)
        key = mo.group()
        tokens.append(_choose_josa(prev[-1], key, _JOSA_PAIR[key]))
        base = mo.end()
    tokens.append(src[base:])
    return "".join(tokens)


def bench_regex() -> float:
    start = timeit.default_timer()
    for _ in range(ITERATIONS):
        for word in WORDS:
            _replace_josa(f"{word}(은)는")
            _replace_josa(f"{word}(이)가")
            _replace_josa(f"{word}(와)과")
            _replace_josa(f"{word}(을)를")
    return timeit.default_timer() - start


def main() -> None:
    t1 = bench_pyjosa()
    print(f"{t1:.4f}s : pyjosa (dispatch table)")
    t2 = bench_regex()
    print(f"{t2:.4f}s : 정규식 비교 구현")
    print(f"\n반복 {ITERATIONS:,}회, 회당 {len(WORDS)}개 단어와 조사 4종")


if __name__ == "__main__":
    main()
