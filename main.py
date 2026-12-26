"""Alarm clock excuse note entry.

Writes one funny line, in the alarm clock's own voice, to
/output/entry.txt for the make.fun judge.
"""

import os
import stat

LINE = (
    "For the record, I rang eleven times. On the eleventh, he sat up, "
    "muttered 'five more minutes, Greg,' and lay back down. I am not Greg."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
