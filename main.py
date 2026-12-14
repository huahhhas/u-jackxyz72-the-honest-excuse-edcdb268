import os

LINE = (
    "Sorry, I spent three days making it perfect in my head, "
    "so the version that exists is only about twenty minutes old."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
