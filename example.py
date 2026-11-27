"""Пример подсчёта слов с учётом регистра и пунктуации."""

import argparse
import re
from collections import Counter


def count_words(text: str) -> Counter[str]:
    words = re.findall(r"[^\W_]+", text.casefold(), flags=re.UNICODE)
    return Counter(words)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text", help="Текст для подсчёта слов")
    args = parser.parse_args()
    for word, count in count_words(args.text).most_common():
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()
