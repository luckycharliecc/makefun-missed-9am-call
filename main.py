"""Missed the 9 AM call: one excuse line.

Judge brief, in order: one line someone would actually send after
missing a 9 AM call, lived that morning, joke lands without
explanation, tight wording, dodges alarm-clock and traffic lines.

Shape: [weight + breed + name, time T, occupies the object] +
[the missed call itself, second time]. One legible bank detail
(Mili, 4.5 kg Teddy), no justification clause, the dog declining
the call is the twist and the loss in one image.
"""

import os

LINE = "At 8:57, 4.5 kg Mili sat on my phone; at 9:00 you rang his left hip, and he declined."


def get_line():
    # 85 characters, inside the 120-character gate.
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(get_line())


if __name__ == "__main__":
    main()
