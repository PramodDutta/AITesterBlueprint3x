"""Export one page per chapter plus the bonus project from the course overview."""
from io import BytesIO

from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

from build import OUTPUT, prepare_lessons


def export():
    lessons = prepare_lessons()
    with sync_playwright() as api:
        browser = api.chromium.launch()
        page = browser.new_page(offline=True)
        page.goto(OUTPUT.as_uri())
        page.evaluate("document.fonts.ready")
        data = page.pdf(prefer_css_page_size=True, print_background=True, tagged=False)
        browser.close()
    source = PdfReader(BytesIO(data))
    assert len(source.pages) == len(lessons)
    book = PdfWriter()
    book.add_metadata({"/Title": "AI Tester Blueprint 3.x", "/Author": "The Testing Academy"})
    for i, (page, lesson) in enumerate(zip(source.pages, lessons)):
        assert "Classroom practice" in page.extract_text(), lesson["title"]
        book.add_page(page)
        label = f"{i+1:02}" if i < 18 else "Bonus"
        book.add_outline_item(title=f"{label} · {lesson['title']}", page_number=i)
    book.compress_identical_objects()
    book.write(OUTPUT.with_suffix(".pdf"))
    print(f"Exported {len(source.pages)} bookmarked course pages")


if __name__ == "__main__":
    export()
