import os

LINE = (
    "I confess: I drop the signal during your video calls with Mom because even I need you to call her "
    "back properly."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
