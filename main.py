#!/usr/bin/env python3
"""news-image-20261204 entry: copy the pre-rendered newspaper image to
the grader's output directory.

The image is a 1024x1024 newspaper front page, "The World on One Day —
Friday 4 December 2026": 42 hard-news stories from 4 December 2026
(15 illustrated heroes with a numbered world map, 27 in brief), a
numbers strip, a UTC timeline, and a date check. The image was rendered
beforehand from verified same-day sources; this entrypoint only delivers
it to the output directory the grader provides.

Stdlib only. Never writes inside the repo.
"""

import hashlib
import os
import shutil
import sys

SOURCE_NAME = "entry.png"


def resolve_output_dir():
    """Honour MAKEFUN_OUTPUT_DIR; otherwise fall back to a folder
    outside the repository (next to it, never inside it)."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    here = os.path.dirname(os.path.abspath(__file__))
    parent = os.path.dirname(here)
    return os.path.join(parent, "news-image-20261204-acct014-output")


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        print("missing source image: %s" % source, file=sys.stderr)
        return 1

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, SOURCE_NAME)
    shutil.copyfile(source, target)

    # Verify the copy landed intact: same size and same sha256.
    if os.path.getsize(target) != os.path.getsize(source):
        print("copied image size mismatch", file=sys.stderr)
        return 1
    if sha256_of(target) != sha256_of(source):
        print("copied image sha256 mismatch", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
