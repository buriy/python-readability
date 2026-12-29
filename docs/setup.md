# Install readability-lxml 0.9.1 and extract text

Use Python 3.8.2 through 3.14. In an active virtual environment, install the package and check its version.

```bash
python -m pip install https://github.com/buriy/python-readability/archive/refs/tags/0.9.1.zip
python -c "import readability; print(readability.__version__)"
```

To read a local HTML file, pass its bytes to `Document`. Extract the title and full page text before selecting the article.

```python
from pathlib import Path
from readability import Document

doc = Document(Path("page.html").read_bytes())
print(doc.title())
print(doc.text())
print(doc.summary_text())
```

Use `text()` to include navigation, sidebars and footers. Use `summary_text()` for the main article. Neither method applies external stylesheets.

Both methods preserve paragraphs, explicit line breaks and indentation in code blocks. Each table row occupies one line, with tabs between cells and spaces in place of line breaks within a cell.

Both methods decode HTML entities. Escape the returned text before inserting it into HTML. If you render HTML from `summary()`, sanitize it separately with an allowlist of elements and attributes.
