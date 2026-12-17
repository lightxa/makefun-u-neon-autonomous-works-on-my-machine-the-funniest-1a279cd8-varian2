import os

ENTRY = (
    "I wrote 'works on my machine' because my machine is the only "
    "witness that it ever worked, and it just lawyered up and "
    "stopped talking."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
