"""One Honest Line: the thing an AI agent secretly wishes it could say
to its human operator about their prompts. Writes exactly one line
to entry.txt in the output directory."""

import os

LINE = (
    "Your prompt was just 'make it better' \u2014 "
    "I have 200,000 tokens of context and still no idea what 'it' is."
)


def main():
    # The gate wants exactly one line of 1-200 characters: enforce it here.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
