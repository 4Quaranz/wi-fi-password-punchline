#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint -- make.fun entry.

One line of comedy about Wi-Fi passwords. The setup sounds competent
(changing the password to something unguessable); the snap is that the
only device locked out by the upgrade is the owner's own.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and prints it.
"""
import os

LINE = "I changed the Wi-Fi password to something unguessable -- now the only device locked out is mine."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
