import subprocess
import sys

from readability.readability import main


def test_browser_preview_escapes_title_and_restricts_content(tmp_path, monkeypatch):
    source = tmp_path / "article.html"
    source.write_text(
        "<title>Fish &amp; &lt;b&gt;chips&lt;/b&gt;</title>"
        "<p>A short article with a title containing literal markup.</p>",
        encoding="utf-8",
    )
    previews = []
    monkeypatch.setattr("readability.browser.open_in_browser", previews.append)
    monkeypatch.setattr(sys, "argv", ["readability", "--browser", str(source)])
    main()

    preview, = previews
    assert "<h2>Fish &amp; &lt;b&gt;chips&lt;/b&gt;</h2>" in preview
    assert "default-src 'none'" in preview
    assert preview.index("Content-Security-Policy") < preview.index("<h2>")
    assert "A short article" in preview


def test_package_command_line_help():
    result = subprocess.run(
        [sys.executable, "-m", "readability", "--help"],
        check=True,
        capture_output=True,
        text=True,
    )

    assert "Usage:" in result.stdout
    assert result.stderr == ""
