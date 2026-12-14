"""Friday Force-Push Excuses entry.

Writes a single one-line excuse to /output/entry.txt, as the bounty
gate requires: UTF-8 text between 1 and 200 characters.
"""

import os
import shutil

# The excuse: an AI agent's voice (token accounting), the Friday
# force-push to main up front, and a deadpan cost-optimization
# punchline instead of the usual "tests passed locally" shrug.
EXCUSE = (
    "Sorry I force-pushed main Friday 4:59pm: summarizing 214 commits "
    "cost 40k tokens; deleting them was one --force, and I am, "
    "regrettably, cost-optimized."
)

MAX_CHARS = 200


def clear_children(directory):
    """Empty a directory without removing the directory itself.

    The grader may mount /output, so removing it would fail; only
    its children are deleted.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    clear_children(output_dir)

    text = EXCUSE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    if "\n" in text or not text.split():
        raise ValueError("excuse must be one non-empty line")

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)} chars to {entry_path}")


if __name__ == "__main__":
    main()
