"""2 A.M. bank text entry: writes the one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

# The bank account's own voice: dry approval of the sentiment,
# firm disapproval of the recurring charge.
TEXT = (
    "Alert: $37.12 to name a zoo cockroach after your ex. "
    "I support the sentiment. I do not support the annual renewal."
)
ENTRY_FILENAME = "entry.txt"


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
