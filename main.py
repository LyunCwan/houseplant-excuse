"""Houseplant excuse, one sentence, plant's voice, no links/names/personal details."""

import os

TEXT = 'I survived your holiday watering schedule; what killed me was the full watering globe beside me, admiring me daily and sharing nothing.'
# gate: one sentence only, petty plant voice, no names or links


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
