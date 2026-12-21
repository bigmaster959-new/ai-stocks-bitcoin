# AI Stocks or Bitcoin: One Line, One Year Out entry (<=180 characters).
import os

LINE = (
    "Bitcoin beats AI stocks this year: AI must justify perfection every "
    "quarter, but scarce Bitcoin just needs ETF demand meeting falling "
    "rates and returning liquidity."
)


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert len(LINE) <= 180, f"entry is {len(LINE)} characters, over the 180 limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
