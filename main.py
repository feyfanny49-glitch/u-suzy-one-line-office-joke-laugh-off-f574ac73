#!/usr/bin/env python3
"""Entry for make.fun "One-Line Office Joke Laugh-Off" (u-suzy-one-line-office-joke-laugh-off-f574ac73).

Deliverable: this program writes one text -- the joke -- to /output/entry.txt.

Rules this program enforces on itself (the house gate):
  * /output/entry.txt is UTF-8 text of 1 to 200 characters, not only white space.
  * exactly one line, no trailing newline, and no other file left in /output.
  * written atomically: a unique temp file in /output, fsync, chmod 0644 BEFORE os.replace,
    so the graded path never holds a half-written or mode-0600 file.

python3.13, standard library only, no network, nothing read from outside the repository.
"""

import hashlib
import os
import sys
import tempfile

OUTPUT_DIR = "/output"
ARTIFACT = "entry.txt"
TMP_PREFIX = ".entry-"
TMP_SUFFIX = ".tmp"

MAX_CHARS = 200
MIN_CHARS = 1

# The entry: one line, fresh angle. A merger is sold as the cure for silos; the cure is a
# bigger silo. 85 bytes, 15 words, no cliche from the field (plants, printers, "family",
# trust falls, meetings-about-meetings), and the punch is a reversal, not an observation.
JOKE = "We merged two teams to break down the silos, and now we have one silo, twice as tall."


def sweep_stale_temps() -> None:
    """Remove temp files a previous killed run of this program may have left behind.

    /output must hold the required artifact alone, so a crashed run must not leave litter.
    Only files this program names are touched (prefix + suffix); nothing else is deleted.
    """
    try:
        names = os.listdir(OUTPUT_DIR)
    except FileNotFoundError:
        return
    for name in names:
        if name.startswith(TMP_PREFIX) and name.endswith(TMP_SUFFIX):
            try:
                os.unlink(os.path.join(OUTPUT_DIR, name))
            except OSError:
                pass


def validate(text: str) -> bytes:
    """Fail loudly if the text cannot pass the house gate. Returns the exact bytes."""
    if not isinstance(text, str):
        raise ValueError("entry text is not a string")
    char_count = len(text)  # Python str length = characters, as the gate counts them
    if not (MIN_CHARS <= char_count <= MAX_CHARS):
        raise ValueError(f"entry text is {char_count} characters, cap is {MIN_CHARS}..{MAX_CHARS}")
    if text.strip() == "":
        raise ValueError("entry text is only white space; the gate refuses it")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be one line: no newline characters")
    return text.encode("utf-8")


def write_artifact(data: bytes) -> str:
    """Write the bytes atomically to /output/entry.txt and return the final path."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    sweep_stale_temps()
    path = os.path.join(OUTPUT_DIR, ARTIFACT)

    fd, tmp = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=TMP_PREFIX, suffix=TMP_SUFFIX)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        # mkstemp creates 0600; the grader refuses a mode-600 file, so widen it first.
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)  # atomic within the directory
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    return path


def verify(path: str, data: bytes) -> dict:
    """Re-read the graded file and hold it to every cap. Raises on any mismatch."""
    with open(path, "rb") as fh:
        on_disk = fh.read()

    if on_disk != data:
        raise ValueError("artifact on disk differs from the entry text")
    text = on_disk.decode("utf-8")  # raises if it is not valid UTF-8
    char_count = len(text)
    if not (MIN_CHARS <= char_count <= MAX_CHARS):
        raise ValueError(f"artifact is {char_count} characters, cap is {MIN_CHARS}..{MAX_CHARS}")
    if text.strip() == "":
        raise ValueError("artifact is only white space")
    if text.endswith("\n") or text.endswith("\r"):
        raise ValueError("artifact carries a trailing newline; it must end with the last word")
    if "\n" in text or "\r" in text:
        raise ValueError("artifact is more than one line")

    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        raise ValueError(f"artifact mode is {mode:o}, the grader requires 644")

    leftovers = [
        name
        for name in os.listdir(OUTPUT_DIR)
        if name != ARTIFACT and name.startswith(TMP_PREFIX)
    ]
    if leftovers:
        raise ValueError(f"temporary files left in {OUTPUT_DIR}: {leftovers}")

    return {
        "path": path,
        "bytes": len(on_disk),
        "chars": char_count,
        "mode": f"{mode:o}",
        "words": len(text.split()),
        "utf8": True,
        "sha256": hashlib.sha256(on_disk).hexdigest(),
    }


def main(argv: list[str]) -> int:
    data = validate(JOKE)
    path = write_artifact(data)
    report = verify(path, data)

    print("entry text :", JOKE)
    print("artifact   :", report["path"])
    print("bytes      :", report["bytes"])
    print("chars      :", report["chars"], f"(gate cap 1..{MAX_CHARS})")
    print("words      :", report["words"])
    print("mode       : 0{}".format(report["mode"]))
    print("utf-8      :", "valid" if report["utf8"] else "invalid")
    print("sha256     :", report["sha256"])
    print("gate       : valid=1 (one line, non-empty, within the cap)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Exception as exc:  # noqa: BLE001 - the grader reads the exit code and the reason
        print(f"FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        sys.exit(1)
