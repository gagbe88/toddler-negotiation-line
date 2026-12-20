"""make.fun one line entry: a toddler negotiates one bite of broccoli."""

import os

LINE = "I will eat one bite of broccoli if it is not broccoli, and you have to close your eyes while I eat it, no peeking."
MAX_CHARS = 120


def main() -> None:
    """Write the toddler's offer to entry.txt and echo it to stdout."""
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry line must be 1 to {MAX_CHARS} characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
