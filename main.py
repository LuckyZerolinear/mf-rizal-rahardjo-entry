import os

TEXT = "Your ice is melting faster than you can waddle; mine stays frozen through summer, and the first block is free."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
