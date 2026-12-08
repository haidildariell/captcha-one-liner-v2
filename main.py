"""Funniest CAPTCHA One-Liner — u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.

Writes a single line spoken by the CAPTCHA to the human proving they are
not a robot. Stdlib only, deterministic, no network.
"""

import os

# Two beats of the joke, kept apart so the sting lands in order:
# the accusation (click-speed irony) then the test (crosswalk dare).
ACCUSATION = "You clicked 'I'm not a robot' faster than any human ever has."
DARE = "Please select every crosswalk to prove it — starting with the one you just sprinted across."

LINE = ACCUSATION + " " + DARE


MAX_CHARS = 200


def build_line():
    """Join the accusation and the dare into the single submitted line."""
    line = ACCUSATION + " " + DARE
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-200 characters"
    return line


def validate(line):
    """A one-liner must be a single line within the character limit."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-200 characters"
    return line


def write_entry(line, output_dir):
    """Write the validated line to entry.txt inside output_dir."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate(line) + "\n")
    return path


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(build_line(), output_dir)


if __name__ == "__main__":
    main()
