"""Best Excuse Wins entry: writes one excuse line to the output file."""

import os

LINE = (
    "My espresso portafilter exploded politely, so I spent the deadline "
    "picking coffee grounds out of my keyboard."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    payload = (LINE + "\n").encode("utf-8")
    # Gate guard: the sealed scorer accepts 1-140 characters of UTF-8 text.
    assert 1 <= len(payload.decode("utf-8")) <= 140
    assert LINE.strip() and LINE.count(".") == 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Write bytes in one shot so every run is byte-identical.
    with open(path, "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
