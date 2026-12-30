[![PyPI version](https://img.shields.io/pypi/v/readability-lxml.svg)](https://pypi.python.org/pypi/readability-lxml)

# python-readability

Given an HTML document, extract and clean up the main body text and title.

This is a Python port of a Ruby port of [arc90's Readability project](https://web.archive.org/web/20130519040221/http://www.readability.com/).

## Installation

It's easy using `pip`, just run:

```bash
$ pip install readability-lxml
```

As an alternative, you may also use conda to install, just run:

```bash
$ conda install -c conda-forge readability-lxml
```

## Usage

```python
>>> import requests
>>> from readability import Document

>>> response = requests.get('http://example.com')
>>> doc = Document(response.content)
>>> print(doc.title())
Example Domain

>>> full_page_text = doc.text()
>>> article_text = doc.summary_text()

>>> print(doc.summary())
<html><body><div><body id="readabilityBody">
<div>
    <h1>Example Domain</h1>
<p>This domain is established to be used for illustrative examples in documents. You may
use this domain in examples without prior coordination or asking for permission.</p>
    <p><a href="http://www.iana.org/domains/example">More information...</a></p>
</div>
</body>
</div></body></html>
```

The command-line interface accepts a local HTML file or a URL:

```bash
python -m readability -u https://example.com
```

Installing the package also provides the `readability-lxml` command with the same
options. You can run it without a separate installation using `uvx`:

```bash
uvx readability-lxml article.html
```

Run the real-page extraction benchmark with the default minimum F1 of 0.95:

```bash
make benchmark
BENCHMARK_MIN_SCORE=0.97 make benchmark
```

In a reproducible comparison of ten extraction engines on 181 saved pages,
Readability 0.9 ranks second overall with F1 `0.975` and first on the 51 pages
outside Mozilla Readability's own fixture corpus with F1 `0.975`. Mozilla
Readability ranks first overall (F1 `0.986`), but 130 of the 181 fixtures come
from its test suite. The [quality evaluation](https://github.com/buriy/python-readability/tree/master/docs/quality)
includes the corpus, methodology, complete results, failures, and per-page
measurements.

For plain text, use `Document(html).text()` for the whole page, including
navigation and footers, or `Document(html).summary_text()` for the article.
Both methods preserve inline punctuation, paragraph breaks and code indentation.
Table rows occupy separate lines with tabs between cells. Like `summary()`,
call `summary_text()` after extracting metadata.

[Installation and text extraction](https://github.com/buriy/python-readability/blob/0.9.1/docs/setup.md)

## Security

`Document.summary()` removes common active content while extracting an article,
but readability-lxml is not a security boundary or a general-purpose HTML
sanitizer. Applications that render untrusted output must apply a dedicated
allowlist sanitizer and an appropriate Content Security Policy.
Escape plain text before inserting it into HTML. The CLI browser preview
blocks external resources, including remote images and embedded video.

## Change Log
- 0.9.1
  - Use `Document.text()` for the whole page or `Document.summary_text()` for the article. Both preserve paragraph breaks and code indentation and separate table cells with tabs.
  - The browser preview displays page titles as plain text and blocks scripts, external resources and form submissions.
  - `Document.summary()` skips embedded videos with misleading or malformed host addresses.
- 0.9
  - Added support for Python 3.14 and `lxml` 6.
  - Added `python -m readability` for local files and URLs.
  - Fixed encoding detection when reading HTML as bytes.
  - Fixed `get_clean_html()` when called before any other document method.
  - Improved short title selection, including titles in Chinese, Japanese and Korean.
  - Fixed a bug where enabling XPath annotations could change which article text was extracted.
  - Preserved links and inline formatting when converting `<div>` elements to paragraphs.
  - Excluded hidden elements and `<noscript>` content from article selection.
  - Retained code blocks and article sections that were sometimes discarded because of their class names or IDs.
  - Recovered missing introductions, text before headings, articles split across sections and articles written as lists.
  - Removed trailing calls to action such as subscription links.
  - Limited embedded videos to YouTube and Vimeo, rejected misleading hostnames and removed embedded `srcdoc` content.
  - Improved extraction F1 from 0.926 in 0.8.4.1 to 0.973 on the same [166-page benchmark](https://github.com/buriy/python-readability/blob/master/docs/quality/0.9.md).
  - Fixes GitHub issues [#14](https://github.com/buriy/python-readability/issues/14), [#108](https://github.com/buriy/python-readability/issues/108), [#119](https://github.com/buriy/python-readability/issues/119), [#130](https://github.com/buriy/python-readability/issues/130), [#143](https://github.com/buriy/python-readability/issues/143), [#146](https://github.com/buriy/python-readability/issues/146), [#153](https://github.com/buriy/python-readability/issues/153), [#158](https://github.com/buriy/python-readability/issues/158), [#159](https://github.com/buriy/python-readability/issues/159), [#163](https://github.com/buriy/python-readability/issues/163), [#170](https://github.com/buriy/python-readability/issues/170), [#176](https://github.com/buriy/python-readability/issues/176), [#182](https://github.com/buriy/python-readability/issues/182), [#194](https://github.com/buriy/python-readability/issues/194), and [#196](https://github.com/buriy/python-readability/issues/196).
- 0.8.4 Better CJK support, thanks @cdhigh
- 0.8.3.1 Support for python 3.8 - 3.13
- 0.8.3 We can now save all images via keep_all_images=True (default is to save 1 main image), thanks @botlabsDev
- 0.8.2 Added article author(s) (thanks @mattblaha)
- 0.8.1 Fixed processing of non-ascii HTMLs via regexps.
- 0.8 Replaced XHTML output with HTML5 output in summary() call.
- 0.7.1 Support for Python 3.7 . Fixed a slowdown when processing documents with lots of spaces.
- 0.7 Improved HTML5 tags handling. Fixed stripping unwanted HTML nodes (only first matching node was removed before).
- 0.6 Finally a release which supports Python versions 2.6, 2.7, 3.3 - 3.6
- 0.5 Preparing a release to support Python versions 2.6, 2.7, 3.3 and 3.4
- 0.4 Added Videos loading and allowed more images per paragraph
- 0.3 Added Document.encoding, positive\_keywords and negative\_keywords

## Licensing

This code is under [the Apache License 2.0](http://www.apache.org/licenses/LICENSE-2.0) license.

## Thanks to

- Latest [readability.js](https://github.com/MHordecki/readability-redux/blob/master/readability/readability.js)
- Ruby port by starrhorne and iterationlabs
- [Python port](https://github.com/gfxmonk/python-readability) by gfxmonk
- [Decruft effort](https://web.archive.org/web/20110214150709/https://www.minvolai.com/blog/decruft-arc90s-readability-in-python/) to move to lxml
- "BR to P" fix from readability.js which improves quality for smaller texts
- Github users contributions.
