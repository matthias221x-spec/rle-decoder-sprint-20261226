"""Fast run-length decoder: letter-count pairs in, expanded bytes out.

Reads the single .in file from MAKEFUN_INPUT_DIR (fallback /input) and
writes the decoded answer to the matching .out file in
MAKEFUN_OUTPUT_DIR (fallback /output).
"""
import os
import re

_PAIR = re.compile(rb"([a-z])(\d+)")


def decode_rle_pairs(raw: bytes) -> bytes:
    """Expand each letter by its following decimal count.

    Local bindings keep the hot loop cheap on the large practice inputs;
    bytes multiplication does the expansion in C.
    """
    findall = _PAIR.findall
    to_int = int
    return b"".join(letter * to_int(count) for letter, count in findall(raw))


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    names.sort()
    for name in names:
        with open(os.path.join(input_dir, name), "rb") as fh:
            raw = fh.read()
        answer = decode_rle_pairs(raw.strip())
        os.makedirs(output_dir, exist_ok=True)
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "wb") as fh:
            fh.write(answer)


if __name__ == "__main__":
    main()
