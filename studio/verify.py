"""Validate the README outline, disclosures, evidence links and embedded SVGs."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
STUDIES = {"Watch the signature": "signature-replay", "Watch the API and monitoring exchanges": "exchanges"}
CARDS = ["hero", "numoo", "ncm", "portfolio", "capabilities", "journey", "closing"]


def require(condition, message):
    if not condition:
        raise SystemExit(f"Profile verification failed: {message}")


class Structure(HTMLParser):
    def __init__(self):
        super().__init__()
        self.details = None
        self.summary = False
        self.picture = None
        self.pictures = []
        self.headings = []
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h1":
            self.in_title = True
            self.headings.append((1, ""))
        elif tag == "details":
            require(self.details is None and "open" not in attrs, "motion disclosures must start closed")
            self.details = ""
        elif tag == "summary":
            self.summary = True
        elif tag == "picture":
            self.picture = []
            self.pictures.append((self.details, self.picture))
        elif tag in {"source", "img"}:
            require(self.picture is not None, f"{tag} outside a picture at line {self.getpos()[0]}")
            self.picture.append((tag, attrs))
            if self.in_title and tag == "img":
                self.headings[-1] = (1, attrs.get("alt", ""))

    def handle_data(self, data):
        if self.summary and self.details is not None:
            self.details += data.strip()
        elif self.details is None:
            for match in re.finditer(r"^(#{1,6})[ \t]+(.+)$", data, re.M):
                self.headings.append((len(match[1]), match[2].strip()))

    def handle_endtag(self, tag):
        if tag == "details":
            self.details = None
        elif tag == "summary":
            self.summary = False
        elif tag == "picture":
            self.picture = None
        elif tag == "h1":
            self.in_title = False


def check_picture(group, parts):
    require(parts and parts[-1][0] == "img", "picture needs a final img fallback")
    fallback = parts[-1][1]
    name = Path(fallback["src"]).stem.removesuffix("-still")
    require(fallback.get("alt", "").strip(), f"{name} needs alternative text")
    if group is not None:
        require(STUDIES.get(group) == name, f"unapproved disclosure {group!r} for {name}")
    variants = [("", "(prefers-reduced-motion: no-preference)"), ("-still", None)]
    if name != "signature-replay":
        variants = [("-mobile-still", "(max-width: 600px) and (prefers-reduced-motion: reduce)"),
                    ("-mobile", "(max-width: 600px)")] + variants
    require(len(parts) == len(variants), f"{name} has missing or extra image variants")
    for (tag, item), (suffix, media) in zip(parts, variants):
        ref = f"assets/flagship/{name}{suffix}.svg"
        require(item.get("src" if media is None else "srcset") == ref and item.get("media") == media,
                f"{name} needs {ref} for {media or 'fallback'}")
        asset = ROOT / ref
        require(asset.is_file(), f"missing {ref}")
        svg = asset.read_text(encoding="utf8")
        try:
            tree = ET.fromstring(svg)
        except ET.ParseError as error:
            raise SystemExit(f"Invalid SVG in {ref}: {error}")
        require(tree.get("viewBox") and tree.tag.endswith("}svg"), f"{ref} has no SVG viewport")
        require(not re.search(r'<script\b|\bonload\s*=|(?:href|src)=["\']https?://', svg, re.I), f"{ref} must be self-contained")
        animated = bool(re.search(r'<animate\w*\b|@keyframes|animation\s*:', svg, re.I))
        require(animated == ("still" not in suffix), f"{ref} has the wrong motion state")
        loops = re.search(r'\binfinite\b|repeatCount\s*=\s*["\']indefinite', svg, re.I)
        require(bool(loops) == animated, f"{ref} must loop only in animated variants")
        if name in STUDIES.values():
            require(group in STUDIES, f"{ref} repeats outside an approved closed disclosure")
    return name


def verify(readme):
    doc = Structure()
    doc.feed(readme)
    require(doc.details is None and doc.picture is None, "unclosed disclosure or picture")
    require(doc.headings and doc.headings[0][0] == 1 and "Muath" in doc.headings[0][1], "first heading must identify Muath")
    levels = [level for level, title in doc.headings]
    require(levels.count(1) == 1 and all(b <= a+1 for a,b in zip(levels,levels[1:])), f"invalid heading sequence {levels}")
    names = [check_picture(group, parts) for group, parts in doc.pictures]
    require([n for n,(g,_) in zip(names, doc.pictures) if g is None] == CARDS, "missing or reordered main cards")
    require(sorted(g for g,_ in doc.pictures if g is not None) == sorted(STUDIES), "missing or repeated motion study")
    anchors = {re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-") for _,title in doc.headings}
    links = re.findall(r"\[[^\]]+\]\(([^)]+)\)", readme)
    for link in links:
        url = urlsplit(link)
        if link.startswith("#"):
            require(url.fragment in anchors, f"no section for {link}")
        else:
            require(url.scheme in {"https","mailto"} or (ROOT/link).is_file(), f"invalid destination {link}")
    for evidence in ("case=numoo","case=ncm","#lab-integrate","#lab-observe","app.js#L269-L292","app.js#L293-L316","atelier.js#","/qa","/pages.yml"):
        require(any(evidence in link for link in links), f"missing evidence link containing {evidence}")
    require("Second Class Honors" in readme and "3.54" not in readme, "check honors and GPA exclusion")
    require("My teammates trained the models" in readme, "missing model training attribution")


if __name__ == "__main__":
    verify((ROOT/"README.md").read_text(encoding="utf8"))
    print("Profile outline, evidence, picture sources and disclosure boundaries verified.")
