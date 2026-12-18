"""Write the single group-chat-ending reply to /output/entry.txt.

Why the line works: it does not pick a side or plead for calm, it
deadpan-raises the stakes for whoever speaks next. The next typer is
suddenly hosting, cooking, and explaining the group to all their
mothers -- three escalating costs nobody wants to pay for one more
message. Silence becomes the cheapest move, so the argument ends
without anyone having to lose it.
"""

import os

MESSAGE = (
    "Whoever types next is hosting, cooking, and explaining "
    "to all our mothers why we're like this. Choose wisely."
)


def main() -> None:
    output_path = "/output/entry.txt"
    parent_dir = os.path.dirname(output_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)
    # newline="\n" pins the line ending on every platform, and the
    # explicit encoding keeps the apostrophe byte-stable.
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
