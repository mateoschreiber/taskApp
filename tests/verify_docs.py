"""Check local Markdown links, heading anchors, images, and code fences."""

from html.parser import HTMLParser
from pathlib import Path
import html
import re
import unicodedata
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
DOCUMENTS = [ROOT / "README.md", ROOT / "CHANGELOG.md", ROOT / "SECURITY.md"]
DOCUMENTS.extend(sorted((ROOT / "docs").glob("*.md")))
HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$")
LINK = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)(?:\s+[^)]*)?\)")


def slug(text, used):
    text = re.sub(r"!?(?:\[([^\]]+)\])\([^)]+\)", r"\1", text)
    text = re.sub(r"`+([^`]+)`+", r"\1", text)
    text = re.sub(r"[*_~]", "", html.unescape(text)).strip().lower()
    value = "".join(
        char for char in text
        if not unicodedata.category(char).startswith("P") or char == "-"
    )
    value = re.sub(r"\s+", "-", re.sub(r"-+", "-", value)).strip("-")
    candidate = value
    suffix = 1
    while candidate in used:
        candidate = f"{value}-{suffix}"
        suffix += 1
    used.add(candidate)
    return candidate


def parse_anchors(path, source):
    anchors = set()
    fences = []
    fence_char = None
    fence_size = 0
    for number, line in enumerate(source.splitlines(), 1):
        match = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if match:
            marker = match.group(1)
            if fence_char is None:
                fence_char, fence_size = marker[0], len(marker)
                fences.append(number)
            elif marker[0] == fence_char and len(marker) >= fence_size:
                fence_char = None
                fences.pop()
            continue
        if fence_char is None and (heading := HEADING.match(line)):
            anchors.add(slug(heading.group(1), anchors))
    if fences:
        raise ValueError(f"{path.relative_to(ROOT)}:{fences[-1]}: bloque de código sin cerrar")
    return anchors


class HtmlLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "img":
            self.references.append((attrs.get("src", ""), attrs.get("alt"), True, False))
        elif tag == "a":
            self.references.append((attrs.get("href", ""), None, False, False))


def references(path, source):
    for image, alt, url in LINK.findall(source):
        yield url, alt, bool(image), bool(image)
    parser = HtmlLinks()
    parser.feed(source)
    yield from parser.references


def check_reference(source_path, url, alt, is_image, require_alt, anchors):
    source_name = source_path.relative_to(ROOT)
    if not url:
        raise ValueError(f"{source_name}: referencia vacía")
    if is_image and (alt is None or (require_alt and not alt.strip())):
        raise ValueError(f"{source_name}: imagen sin texto alternativo: {url}")
    parts = urlsplit(html.unescape(url))
    if parts.scheme or parts.netloc:
        return 0
    relative = unquote(parts.path)
    target = (source_path.parent / relative).resolve() if relative else source_path
    if not target.exists():
        raise ValueError(f"{source_name}: destino inexistente: {url}")
    if parts.fragment and target.suffix.lower() == ".md":
        target_anchors = anchors.get(target)
        wanted = unquote(parts.fragment)
        if target_anchors is None or wanted not in target_anchors:
            raise ValueError(f"{source_name}: ancla inexistente: {url}")
    return 1


def main():
    contents = {path: path.read_text(encoding="utf-8") for path in DOCUMENTS}
    anchors = {path: parse_anchors(path, source) for path, source in contents.items()}
    checked = 0
    for path, source in contents.items():
        for url, alt, is_image, require_alt in references(path, source):
            checked += check_reference(path, url, alt, is_image, require_alt, anchors)
    print(f"{len(DOCUMENTS)} documentos: Markdown balanceado, {checked} enlaces locales e imágenes verificados.")


if __name__ == "__main__":
    main()
