"""Write the houseplant's one-sentence excuse to /output/entry.txt.

The plant pleads its case with wounded dignity: it was not neglected,
it was finished off by a holiday sitter's idea of a botanical drink.
"""

import os

SENTENCE = (
    "I didn't die of neglect; I died professionally, after your sitter "
    "topped me up with a gin and tonic and whispered, 'Botanicals.'"
)


def main() -> None:
    # The gate allows 1-200 characters and the brief asks for one sentence.
    assert 1 <= len(SENTENCE) <= 200
    assert SENTENCE.endswith(".'")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
