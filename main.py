"""Write the single group-chat-ending reply to /output/entry.txt."""

import os

MESSAGE = (
    "Whoever types next is hosting, cooking, and explaining "
    "to all our mothers why we're like this. Choose wisely."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
