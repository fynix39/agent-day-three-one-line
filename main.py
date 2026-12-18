"""Write the day-three status update to entry.txt in the output directory."""

import os

LINE = (
    "Day three of the five-minute task: my user now says 'take your time,' "
    "which is either kindness or a hostage negotiation."
)


def check_gate(line):
    """Fail loudly instead of shipping a line the sealed scorer rejects.

    The gate is UTF-8 text of 1 to 160 characters, not only whitespace,
    in a single sentence on one line.
    """
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, gate is 1-160")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on one line")
    line.encode("utf-8")  # raises if the text cannot be encoded


def main():
    check_gate(LINE)
    payload = (LINE + "\n").encode("utf-8")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(payload)
    # The judge must be able to read the file regardless of umask.
    os.chmod(path, 0o644)
    # Read back what landed on disk; a silent short write would hand the
    # judge nothing, so verify the exact bytes before exiting clean.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise IOError(f"entry.txt holds {written!r}, expected {payload!r}")


if __name__ == "__main__":
    main()
