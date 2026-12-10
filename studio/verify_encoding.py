"""Reject invalid UTF-8 and common UTF-8-as-legacy-codepage glyph sequences."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def damaged_sequences():
    glyphs = "·•’‘“”–—…←↑→↓" + "".join(chr(i) for i in range(0x621, 0x64B))
    sequences = {"\ufffd"}
    for glyph in glyphs:
        for codec in ("cp1256", "cp1252", "latin1"):
            try:
                sequences.add(glyph.encode("utf8").decode(codec))
            except UnicodeDecodeError:
                continue
    return re.compile("|".join(re.escape(s) for s in sorted(sequences, key=len, reverse=True)))


DAMAGED = damaged_sequences()


def verify_bytes(data, label):
    try:
        text = data.decode("utf8")
    except UnicodeDecodeError as error:
        raise ValueError(f"{label}: invalid UTF-8 at byte {error.start}") from error
    match = DAMAGED.search(text)
    if match:
        line = text.count("\n", 0, match.start()) + 1
        raise ValueError(f"{label}:{line}: suspected mojibake {ascii(match.group())}")


def verify_sources():
    files = [ROOT / "README.md", *(ROOT / "studio").glob("*.py"),
             *(ROOT / "studio").rglob("*.svg"), *(ROOT / "assets").rglob("*.svg")]
    for path in files:
        verify_bytes(path.read_bytes(), path.relative_to(ROOT))
    return len(files)


if __name__ == "__main__":
    print(f"Verified UTF-8 in {verify_sources()} source and asset files.")
