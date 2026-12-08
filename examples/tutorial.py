"""조사를 붙여 문장을 만드는 예제."""

from pyjosa import attach, get_josa

if __name__ == "__main__":
    print(get_josa("철수", "은"))  # 는
    print(attach("물", "으로"))  # 물로
    print(f"{attach('철수', '이')} {attach('사과', '을')} 샀어요.")  # 철수가 사과를 샀어요.
