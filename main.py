"""Entry program for 'The Best Meal You Ever Had'.

One meal, under 200 characters, told flat: I was nineteen, it was 2:40 in
the morning, and a cart with no name in Osaka sold me eight pieces of
takoyaki for 500 yen, which I ate standing in the rain. I have eaten in
restaurants with tablecloths since, and none of them had a queue of seven
strangers agreeing with me, which is the only review I trust. The twist is the accounting: the cheapest meal
I ever ate is the one no amount of money has ever beaten, and the receipt
was rain.
"""

from pathlib import Path
import sys

TEXT = (
    "I was nineteen, 2:40 in the morning, a nameless Osaka cart, eight takoyaki "
    "for 500 yen, eaten standing in the rain. Tablecloths since. None of them "
    "had seven strangers in the queue agreeing with me."
)
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(TEXT) <= 200, f"text is {len(TEXT)} characters, outside the 1-200 limit"
    assert TEXT.strip(), "text must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main(sys.argv)
