"""Check the README's real asset contract, independent of image rendering."""
from html.parser import HTMLParser
from pathlib import Path
import re
import xml.etree.ElementTree as ET
class Artwork(HTMLParser):
    def __init__(self):
        super().__init__()
        self.pictures = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "picture":
            self.pictures.append([])
        elif tag in ("img", "source"):
            self.pictures[-1].append(attrs)
root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text(encoding="utf8")
assert "3.54" not in readme and "Second Class Honors" in readme
assert "My teammates trained the models" in readme
parser = Artwork()
parser.feed(readme)
expected = {"hero", "numoo", "ncm", "portfolio", "capabilities", "journey", "closing", "signature-replay"}
found = {Path(picture[-1]["src"]).stem.removesuffix("-still") for picture in parser.pictures}
assert len(parser.pictures) == len(expected) + 1 and found == expected
assert readme.index("<summary>Watch the signature</summary>") < readme.index("## Selected work")
for preview in re.findall(r"\]\((evidence/mastery/[^)]+\.gif)\)", readme):
    assert (root / preview).read_bytes().startswith(b"GIF"), preview
for picture in parser.pictures:
    replay = picture[-1]["src"].endswith("/signature-replay-still.svg")
    assert len(picture) == (2 if replay else 4) and picture[-1]["alt"].strip()
    if replay:
        assert re.search(r"<details>\s*<summary>Watch the signature</summary>\s*<picture>[^<]*<source[^>]*signature-replay.svg[^>]*>\s*<img[^>]*>\s*</picture>\s*</details>", readme)

    for item in picture:
        ref = item.get("src", item.get("srcset"))
        asset = root / ref
        svg = asset.read_text(encoding="utf8")
        tree = ET.fromstring(svg)
        assert tree.tag.endswith("}svg") and tree.get("viewBox"), ref
        assert not re.search(r"<script\b|\bonload\s*=|(?:href|src)=[\"']https?://", svg, re.I), ref
        still = ref.endswith("-still.svg")
        assert still == (": reduce)" in item.get("media", "") or "src" in item), ref
        if still:
            assert not re.search(r'<animate\b|<animateTransform\b|animation\s*:', svg), ref
        else:
            assert re.search(r"@keyframes|<animate", svg), ref
        if not replay and "ncm-loop" not in ref or still:
            assert not re.search(r"animation[^{};]*\binfinite\b|repeatCount=[\"']indefinite", svg), ref
print("Checked seven responsive compositions, optional signature replay, reduced-motion sources and attribution text.")


