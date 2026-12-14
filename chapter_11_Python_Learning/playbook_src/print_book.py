"""Print the full workbook and chapter handouts from the offline HTML edition."""

from io import BytesIO
from pathlib import Path

from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link

HERE = Path(__file__).resolve().parent

# Leave room between the last line of content and the footer on every sheet.
# Size each page independently to accommodate short snippets and longer scripts.
LAYOUT = """
async () => {
  await document.fonts.ready;
  const overflow = [];
  const sheets = Array.from(document.querySelectorAll('main'));
  sheets.forEach((sheet, idx) => {
    const content = sheet.firstElementChild;
    for (let n = 0; n <= 15; n++) {
      content.style.fontSize = (15.6 - n * 0.20) + 'px';
      content.style.setProperty('--space', (20 - n * 0.75) + 'px');
      if (content.getBoundingClientRect().height <= sheet.clientHeight - 2) break;
    }
    if (content.getBoundingClientRect().height > sheet.clientHeight ||
         content.scrollWidth > sheet.clientWidth + 1)
      overflow.push([idx+1, content.offsetHeight, sheet.clientHeight, content.scrollWidth]);
  });
  const cover = document.querySelector('article').getBoundingClientRect();
  const rows = Array.from(document.querySelectorAll('.toc .row'), el => {
    const r = el.getBoundingClientRect();
    return [r.left / cover.width, 1 - r.bottom / cover.height,
            r.right / cover.width, 1 - r.top / cover.height];
  });
  return {overflow, rows, total:sheets.length};
}
"""


def _print(page, count):
    pdf = page.pdf(prefer_css_page_size=True, print_background=True, tagged=False)
    reader = PdfReader(BytesIO(pdf))
    assert len(reader.pages) == count, (len(reader.pages), count)
    return reader


def _save(reader, target, outline, rows=None):
    book = PdfWriter()
    title = "Python for testers"
    if rows is None:
        title += " · " + outline[0]["name"]
    book.add_metadata({"/Title": title, "/Author": "AI Tester Blueprint 3x",
                       "/Subject": "Chapter 11 · Python 3.12"})
    if rows:
        cover = book.add_page(reader.pages[0])
        width, height = float(cover.mediabox.width), float(cover.mediabox.height)
        book.add_outline_item(title="Contents", page_number=0)
    for i, section in enumerate(outline):
        start = len(book.pages)
        for j, entry in enumerate(section["pages"]):
            book.add_page(reader.pages[section["start"] + j])
        name = section["name"]
        if rows and i:
            name = f"{i:02} · {name}"
        bookmark = book.add_outline_item(title=name, page_number=start)
        for j, entry in enumerate(section["pages"][1:], 1):
            book.add_outline_item(title=entry["name"], page_number=start + j, parent=bookmark)
        if rows:
            rect = [value * size for value, size in zip(rows[i], [width, height] * 2)]
            book.add_annotation(0, Link(rect=rect, target_page_index=start))
    book.compress_identical_objects()
    book.write(target)
    check = PdfReader(target)
    assert len(check.pages) == len(book.pages)
    assert len(check.outline) >= len(outline)


def export(out, stems, pdf):
    """Print once for the full edition and once with lesson-local page numbers."""
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        source = browser.new_page()
        source.goto((out / "index.html").resolve().as_uri())
        data = source.evaluate((HERE / "print_book.js").read_text())
        source.close()
        outline = data["outline"]
        assert len(outline) == len(stems)
        css = (HERE / "print_book.css").read_text()
        page = browser.new_page()
        page.emulate_media(media="print")
        page.set_content(f'<!doctype html><html lang="en"><meta charset="utf-8">'
                         f'<style>{data["fonts"]}{css}</style><body>{data["html"]}</body></html>')
        layout = page.evaluate(LAYOUT)
        assert not layout["overflow"], layout["overflow"]
        reader = _print(page, layout["total"])
        _save(reader, out / pdf, outline, layout["rows"])
        page.evaluate("""() => document.querySelectorAll('footer [data-local]')
                         .forEach(b => {
                            b.textContent = b.dataset.local;
                            b.previousElementSibling.textContent =
                              'Python 3.12   /   Run from Python-11-Code/classroom   /   On Windows use py';
                         })""")
        handouts = _print(page, layout["total"])
        browser.close()
    for stem, section in zip(stems[1:], outline[1:]):
        _save(handouts, out / f"{stem}.pdf", [section])
    print(f"Verified {len(stems)} PDFs, {layout['total']} workbook pages")
