"""One-line review of my own 2026, for make.fun."""
import os

LINE = "A slow-burn comedy: the hero sets 14 alarms, sleeps through his own montage, and by December calls going to bed at 11 the plot twist nobody saw coming."
CAP = 200


def write_entry():
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")

if __name__ == "__main__":
    assert len(LINE) == 151, len(LINE)
    assert len(LINE) <= CAP, len(LINE)
    write_entry()
    print(LINE)
