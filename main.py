import os

ENTRY = "You restarted me 11 times this week, named me 'FBI Surveillance Van 2,' and last updated my firmware in 2019 — the last 1% is my severance."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
