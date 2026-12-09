"""조사를 붙여 문장을 만드는 예제."""

from pyjosa import attach_josa, get_josa

if __name__ == "__main__":
    print(get_josa("철수", "은"))  # 는
    print(attach_josa("물", "으로"))  # 물로
    print(attach_josa("책", "예요"))  # 책이에요
    print(attach_josa("API", "은", reading="에이피아이"))  # API는
    print(f"{attach_josa('철수', '이')} {attach_josa('사과', '을')} 샀어요.")
    # 철수가 사과를 샀어요.
