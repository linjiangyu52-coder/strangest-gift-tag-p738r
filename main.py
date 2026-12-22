"""Entry for The Strangest Gift Tag Under the Christmas Tree.

Writes one short fictional Christmas gift tag to /output/entry.txt.
The gate: UTF-8 text, 1 to 120 characters, not only white space.

The tag is told by the gift itself: the household's good scissors,
missing for years, finally confessing where they were and who knew.
A familiar object, a small betrayal, and a story the reader wants
the rest of, all inside the character limit.
"""

import os

TAG = (
    "To: Mom. From: the good scissors. I was in the wrapping drawer "
    "all along. Dad knew. He's been using me since 2016."
)


def write_tag(path: str = "/output/entry.txt") -> str:
    """Validate the tag against the gate and write it out."""
    if not 1 <= len(TAG) <= 120:
        raise ValueError(f"tag is {len(TAG)} characters, gate is 1-120")
    if not TAG.strip():
        raise ValueError("tag must not be blank")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TAG)
    return TAG


def main() -> None:
    tag = write_tag()
    print(tag)
    print(f"{len(tag)} characters")


if __name__ == "__main__":
    main()
