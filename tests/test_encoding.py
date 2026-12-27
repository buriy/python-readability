from readability import Document
from readability.encoding import get_encoding


ARTICLE = (
    "AI hasn\u2019t meaningfully changed anything in cybersecurity so far. "
    "Deep fake phishing is still rare, L"
)


def page(body, declaration=""):
    return (
        "<html><head>" + declaration + "</head><body><ol><li><p>"
        + body + "</p></li></ol></body></html>"
    )


def test_undeclared_utf8_page_is_not_guessed_as_a_single_byte_encoding():
    content = page(ARTICLE).encode("utf-8")

    assert get_encoding(content) == "utf-8"
    assert "hasn\u2019t" in Document(content).summary()


def test_undeclared_single_byte_page_is_still_guessed():
    text = "Ich wei\u00df nicht, ob der Caf\u00e9besitzer das Gel\u00e4nde r\u00e4umen l\u00e4sst. " * 3
    content = page(text).encode("windows-1252")

    assert content.decode(get_encoding(content), "replace") == page(text)


def test_declared_encoding_wins_over_utf8():
    text = "\u041f\u0440\u043e\u0432\u0435\u0440\u043a\u0430 \u043a\u043e\u0434\u0438\u0440\u043e\u0432\u043a\u0438 \u0441\u0442\u0440\u0430\u043d\u0438\u0446\u044b. " * 3
    declaration = '<meta charset="windows-1251">'
    content = page(text, declaration).encode("windows-1251")

    assert get_encoding(content) == "cp1251"
    assert text.strip() in Document(content).summary()
