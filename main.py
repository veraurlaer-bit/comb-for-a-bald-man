# Entry program for a make.fun one-line contest.
LINE = "Heater, $49: warm toes, dry mittens, cosy winter. Buy now, snowman — delivery in ten minutes, melting in eleven."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
