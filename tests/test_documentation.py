import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_documentation_language():
    pages = [*ROOT.glob("*.md"), *(ROOT / "docs").rglob("*.md")]
    for page in pages:
        text = page.read_text(encoding="utf-8")
        prose = re.sub(r"^(`{3,}|~{3,}).*?^\1[ \t]*$", "", text, flags=re.MULTILINE | re.DOTALL)
        assert not page.name.lower().endswith(".ru.md"), f"Keep only the English page for {page}"
        assert ".ru.md" not in prose.lower(), f"Remove translation links from {page}"
        assert not re.search(r"[\u0400-\u04ff]", prose), f"Use English prose in {page}"
