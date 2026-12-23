"""Emit the never-bled call."""

import os

CALL = (
    "Bitcoin will beat AI stocks over the next 12 months: "
    "Bitcoin booked a record $9.6B loss in a day; "
    "AI never bled."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Loss booked, never bled.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
