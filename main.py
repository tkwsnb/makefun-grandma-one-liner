from pathlib import Path

MESSAGE_BODY = (
    "I told your grandpa 'I love you' and the bank said 'insufficient funds.' "
    "Even my phone knows him."
)
SIGNATURE = "Love, Grandma"
ENTRY_TEXT = " ".join((MESSAGE_BODY, SIGNATURE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
