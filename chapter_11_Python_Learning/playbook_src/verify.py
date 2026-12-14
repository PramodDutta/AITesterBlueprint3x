"""Smoke tests for the delivered HTML, code archive and PDFs. Run after build.py."""
import argparse
import re
import zipfile

from playwright.sync_api import sync_playwright
from pypdf import PdfReader

from build import PDF, STEMS, lessons
from labs import ORIGINAL, OUT, ZIP_ROOT, tracked_sources


def check_assets():
    with zipfile.ZipFile(OUT / (ZIP_ROOT + ".zip")) as labzip:
        assert labzip.testzip() is None
        for name, data in tracked_sources().items():
            assert labzip.read(f"{ZIP_ROOT}/{ORIGINAL}/{name}") == data, name
        for lesson in lessons:
            for demo in lesson["demos"]:
                src = labzip.read(f"{ZIP_ROOT}/classroom/{demo['file']}").decode()
                assert src.strip() == demo["code"].strip()
    all_pages = PdfReader(OUT / PDF)
    assert len(all_pages.outline) >= len(lessons) + 1
    assert len(all_pages.pages[0].get("/Annots", [])) == len(lessons)
    pages = 0
    for i, stem in enumerate(STEMS[1:], 1):
        reader = PdfReader(OUT / f"{stem}.pdf")
        assert len(reader.pages) >= len(lessons[i]["demos"])
        pages += len(reader.pages)
        for page in reader.pages:
            assert len(page.extract_text()) > 140, (stem, page.page_number)
    assert len(all_pages.pages) > pages
    print(f"Checked the lab ZIP and {len(lessons)} PDF files ({len(all_pages.pages)} pages in the book)")


def normalized(result):
    return " ".join(re.sub(r" in \d+\.\d+s\b", "", result).split())


def browser_checks(online):
    problems = []
    with sync_playwright() as api:
        browser = api.chromium.launch()
        page = browser.new_page()
        page.set_default_timeout(5000)
        page.on("pageerror", lambda e: problems.append(str(e)))
        page.goto((OUT / "index.html").as_uri())
        page.wait_for_selector(".paper")
        with page.expect_download() as dl:
            page.locator("header [data-action=zip]").click()
        assert dl.value.path().read_bytes() == (OUT / (ZIP_ROOT + ".zip")).read_bytes()
        page.locator("#find").fill("Lab022")
        assert page.locator(".topics a:visible").count() == 1
        page.locator("#find").press("Enter")
        page.wait_for_function("idx===3")
        page.locator("header [data-action=present]").click()
        page.keyboard.press("ArrowRight")
        page.wait_for_function("idx===4")
        page.keyboard.press("Space")
        assert page.locator(".step.active:visible").count() > 0
        page.keyboard.press("Escape")
        page.locator("[data-action=expand]").click()
        page.locator("#scenario").select_option("1")
        assert page.locator(".is-expanded").count() == 1
        page.keyboard.press("Escape")
        for i, l in enumerate(lessons):
            page.evaluate("n=>navigate(n)", i)
            page.wait_for_function(f"idx==={i}")
            for j, d in enumerate(l["demos"]):
                page.select_option("#scenario", str(j))
                assert page.locator("#source").inner_text().strip() == d["code"].strip(), d["file"]
                assert page.locator(".landscape .step").count() == len(d["steps"])
                page.evaluate("()=>{while(pos<steps.length-1)advance()}")
                assert page.locator(".caption").inner_text().strip().endswith(d["steps"][-1][-1]), d["file"]
                if online:
                    page.locator("[data-action=edit]").click()
                    page.locator("#run").click()
                    page.wait_for_selector("#result:not([hidden]) pre:not(:empty)", timeout=65000)
                    got = page.locator("#result pre").inner_text()
                    want = page.evaluate("selectedFile().output")
                    if normalized(got) != normalized(want) or page.locator("#result.problem").count():
                        problems.append((d["file"], got, want))
            if i:
                page.locator('[data-action=original]').click()
                assert page.evaluate("""() => files[idx].originals.every((f,n) => {
                    sourceIndex=n;listing();
                    return document.querySelector("#source code").textContent===f.code &&
                           document.querySelector(".out pre").textContent===f.output;
                })"""), l["title"]
        print("Checked classroom examples and all original tabs", flush=True)
        for i, stem in enumerate(STEMS):
            page.goto((OUT / (stem + ".html")).as_uri())
            page.wait_for_selector("h1")
            heading = page.locator("h1").text_content()
            if heading != lessons[i]["title"]:
                problems.append((stem, heading, lessons[i]["title"]))
            for w in (1280, 390, 320):
                page.set_viewport_size(dict(width=w, height=866))
                page.evaluate("document.fonts.ready")
                errors = page.evaluate("""() => {
                    const bad=[];
                    for(let n=0;n<scenarios[idx].length;n++){
                        chooseDemo(n);
                        const map = $$('.map').find(s=>s.getBoundingClientRect().width);
                        const box=map.getBoundingClientRect();
                        if(document.documentElement.scrollWidth>innerWidth+2)bad.push(['width',n,document.documentElement.scrollWidth]);
                        for(const el of map.querySelectorAll('text')){
                            const r=el.getBoundingClientRect();
                            if (r.left<box.left-2 || r.right>box.right+2)
                              bad.push(['label',n,el.textContent]);
                        }
                    }
                    return bad;
                }""")
                if errors:
                    problems.append((stem, w, errors))
            if 0 < i < 21:
                page.locator(".book-nav .primary").click()
                page.wait_for_url("**/" + STEMS[i+1] + ".html")
        browser.close()
    if problems:
        raise AssertionError(problems)
    print("Verified all 22 HTML files, diagrams, lesson links, screen widths and 185 source views")
    if online:
        print("Browser Python matched every saved classroom output")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true", help="Also run every classroom program in Pyodide via CDN")
    args = parser.parse_args()
    check_assets()
    browser_checks(args.online)
