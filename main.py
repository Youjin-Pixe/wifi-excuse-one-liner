import os

LINE = (
    "Sorry I vanished: the microwave, 47 hungry devices and one dramatic "
    "firmware update all demanded loyalty at once, so I chose peace."
)


def emit() -> None:
    assert 1 <= len(LINE) <= 200
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    emit()
