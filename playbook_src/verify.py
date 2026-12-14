"""Offline browser checks for the combined guide. Uses the Python book build environment."""
from io import BytesIO
from pathlib import Path

from playwright.sync_api import sync_playwright
from pypdf import PdfReader

from build import OUTPUT, PYTHON, prepare_lessons


def verify(page):
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.set_default_timeout(5000)
    page.goto(OUTPUT.as_uri())
    page.evaluate("() => document.fonts.ready")
    assert page.locator(".tile").count() == 19
    pages = PdfReader(BytesIO(page.pdf(prefer_css_page_size=True, print_background=True))).pages
    assert len(pages) == 19
    for item in prepare_lessons():
        n = item["id"]
        page.goto(f"{OUTPUT.as_uri()}#chapter-{n:02}")
        page.locator("h1", has_text=item["title"]).wait_for()
        for j in range(3):
            node = page.locator(f'[data-step="{j}"]')
            node.click()
            assert node.get_attribute("aria-pressed") == "true"
            assert item["steps"][j][3] in page.inner_text(".explainer")
        page.locator(".choice").nth((item["answer"] + 1) % 3).click()
        assert page.locator(".feedback .wrong").count() == 1
        page.locator(".choice").nth(item["answer"]).click()
        assert page.locator(".feedback .correct").count() == 1
        for width in [375, 1366]:
            page.set_viewport_size(dict(width=width, height=810))
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), n
        if n == 11:
            page.click(".py-open")
            book = page.frame_locator("iframe")
            for lab in [1, 21]:
                book.locator(f'[data-lesson="{lab}"]').first.click()
                book.locator(f'[data-lesson="{lab}"][aria-current="page"]').wait_for()
            page.click("#exitpy")
            with page.expect_download() as event:
                page.click(".py-save")
            assert Path(event.value.path()).read_bytes() == (PYTHON / "playbook/index.html").read_bytes()
        elif n == 15:
            page.fill("#score", "90")
            assert "PASS" in page.inner_text("#verdict")
        elif n == 18:
            for i, (attempts, verdict) in enumerate([(3, "investigate"), (3, "persistent"), (1, "stable")]):
                page.select_option("#case", index=i)
                for _ in range(attempts):
                    page.click("#attempt")
                assert page.is_disabled("#attempt") and verdict in page.inner_text("#trace")
    assert page.locator("progress").get_attribute("value") == "18"
    page.fill("#memo", "Demo Labs")
    page.reload()
    assert page.input_value("#memo") == "Demo Labs"
    assert not errors, errors
    print("Verified 18 chapters, bonus project, 19 print pages, Python viewer and HTML download.")


if __name__ == "__main__":
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            verify(browser.new_page(offline=True))
        finally:
            browser.close()
