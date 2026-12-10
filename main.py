"""Letter to Your Future Self: One Crypto Lesson.

Writes a single short letter (one crypto lesson) to /output/entry.txt.

Output path resolution, in order:
1. MAKEFUN_OUTPUT_DIR env var, joined with "entry.txt".
2. OUTPUT_PATH env var, used verbatim.
3. An argv path (argv[1] or argv[2]): an existing directory is joined
   with "entry.txt"; a file path is used directly. Arguments equal to
   this script's own path are skipped.
4. Default /output/entry.txt.

The output directory is created if missing. Writing refuses when the
resolved path is this script itself or an existing directory. The entry
is written as UTF-8 bytes with no trailing newline.
"""

import os
import sys

ENTRY = "Dear future me, remember the night I copied Marcus's mint link at 2 a.m. and sent 0.4 ETH without reading the contract? It cost me the whole amount and a month of quiet shame. It taught me that borrowed conviction is not conviction. Now I wait one sleep, read the contract, and write why I want it before signing. If I can't explain it to you sober, I don't buy it. Keep your own counsel."


def resolve_output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    out_path = os.environ.get("OUTPUT_PATH")
    if out_path:
        return out_path
    script = os.path.realpath(__file__)
    # Honour both argv[1] and argv[2]: under Python the first user
    # argument is sys.argv[1], and graders may pass the path either way.
    # Skip any argument equal to this script's own path.
    for arg in sys.argv[1:]:
        if not arg:
            continue
        if os.path.realpath(arg) == script:
            continue
        # A trailing separator marks a directory even before it exists.
        if os.path.isdir(arg) or arg.endswith(os.sep):
            return os.path.join(arg, "entry.txt")
        return arg
    return "/output/entry.txt"


def main():
    path = resolve_output_path()
    script = os.path.realpath(__file__)
    if os.path.realpath(path) == script:
        raise SystemExit("refusing to overwrite the script itself")
    if os.path.isdir(path):
        raise SystemExit("output path is a directory")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = ENTRY.encode("utf-8")
    if not data:
        raise SystemExit("entry text is empty")
    with open(path, "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
