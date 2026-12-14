"""Export the tutorial with clickable contents and bookmarks for all four lesson sheets."""
from io import BytesIO

from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link

from build import OUTPUT, prepare_lessons


def export():
    lessons = prepare_lessons()
    with sync_playwright() as api:
        browser = api.chromium.launch()
        page = browser.new_page(offline=True)
        page.goto(OUTPUT.as_uri())
        page.emulate_media(media="print")
        page.evaluate("printLessons()")
        page.evaluate("document.fonts.ready")
        page.evaluate("printLessons()")
        layout = page.evaluate("""() => {
          const pages=all(".sheet"), toc=pages[1].getBoundingClientRect();
          return {
            titles:pages.map(s=>$("h1",s).textContent),
            overflow:pages.map((s,i)=>{
              const box=$(".page-room",s), txt=box.firstElementChild;
              return [i+1,txt.offsetHeight-box.clientHeight,txt.scrollWidth-box.clientWidth];
            }).filter(([,h,w])=>h>0||w>1),
            sizes:pages.map(s=>parseFloat($(".page-text",s).style.fontSize)),
            links:all(".p-link").map(row=>{
              const r=row.getBoundingClientRect();
              return [(r.left-toc.left)/toc.width,(toc.bottom-r.bottom)/toc.height,
                      (r.right-toc.left)/toc.width,(toc.bottom-r.top)/toc.height];
            })
          }
        }""")
        print(f"Smallest body font {min(layout['sizes'])*.75:.1f} pt")
        assert not layout["overflow"], layout["overflow"]
        data = page.pdf(prefer_css_page_size=True, print_background=True, tagged=False)
        browser.close()
    source = PdfReader(BytesIO(data))
    count = 4 * len(lessons) + 4
    assert len(source.pages) == len(layout["titles"]) == count, len(source.pages)
    assert len(layout["links"]) == len(lessons) + 1
    book = PdfWriter()
    book.add_metadata({"/Title": "AI Tester Blueprint 3.x · Teaching guide", "/Author": "The Testing Academy"})
    for i, page in enumerate(source.pages):
        text = "".join(page.extract_text().split())
        title = "".join(layout["titles"][i].split())
        assert title in text and len(text) >= 300, (i, title, text[:100])
        book.add_page(page)
    book.add_outline_item(title="Teaching guide", page_number=0)
    book.add_outline_item(title="Contents", page_number=1)
    for i, coords in enumerate(layout["links"]):
        start = 2 + i * 4
        label = f"{i+1:02}" if i < 18 else "Bonus"
        title = f"{label} · {lessons[i]['title']}" if i < len(lessons) else "Final project"
        mark = book.add_outline_item(title=title, page_number=start)
        for n in range(1, 4 if i < len(lessons) else 2):
            book.add_outline_item(title=layout["titles"][start+n], page_number=start+n, parent=mark)
        box = book.pages[1].mediabox
        sizes = [float(box.width), float(box.height)] * 2
        rect = [v * length for v, length in zip(coords, sizes)]
        book.add_annotation(1, Link(rect=rect, target_page_index=start))
    book.compress_identical_objects()
    book.write(OUTPUT.with_suffix(".pdf"))
    print(f"Exported {count} pages and {len(layout['links'])} topic links")


if __name__ == "__main__":
    export()
