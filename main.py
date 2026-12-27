import os

LINE = (
    "99% delivered, as agreed. The last percent saw your screen-time "
    "report and has requested witness protection."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
