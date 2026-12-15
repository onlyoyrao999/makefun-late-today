"""Running Late Today — one original line."""

LINE = "Sorry I'm late — my neighbour's escaped parrot spent ten minutes imitating my alarm from the hallway, and I kept snoozing a bird who only got louder."


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
