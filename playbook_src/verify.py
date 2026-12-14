"""Exercise the combined tutorial, local handoffs and every guided lab offline."""
from io import BytesIO
from pathlib import Path
import zipfile

from playwright.sync_api import sync_playwright
from pypdf import PdfReader

from build import OUTPUT, PYTHON, LAB_ZIP, WORKSHOP, prepare_lessons


def compare_pdf(page, count):
    pdf = page.pdf(prefer_css_page_size=True, print_background=True, tagged=False)
    assert len(PdfReader(BytesIO(pdf)).pages) == count


def check_files(page, selector, opening, saving, path, ids):
    page.click(opening)
    frame = page.frame_locator(selector + " iframe")
    for lab in ids:
        frame.locator(f'a[data-lesson="{lab}"]').first.click()
        frame.locator(f'a[data-lesson="{lab}"][aria-current="page"]').wait_for()
    page.locator(selector + " button").first.click()
    with page.expect_download() as event:
        page.click(saving)
    assert Path(event.value.path()).read_bytes() == path.read_bytes()


def verify(page):
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.set_default_timeout(5000)
    page.goto(OUTPUT.as_uri())
    page.evaluate("() => document.fonts.ready")
    assert page.locator(".tile").count() == 19
    assert page.locator(".gloss-list dt").count() == 38
    page.locator(".open-book details summary").first.click()
    compare_pdf(page, 80)
    with page.expect_download() as event:
        page.click(".lab-download")
    assert Path(event.value.path()).read_bytes() == LAB_ZIP.read_bytes()
    with zipfile.ZipFile(LAB_ZIP) as labs:
        assert labs.testzip() is None
        assert sum(f.endswith("Worksheet.md") for f in labs.namelist()) == 19
    page.fill("#find","retry_lesson.py")
    assert page.locator('#nav [href="#chapter-18"]').count() == 1
    page.fill("#find", "")
    for item in prepare_lessons():
        n = item["id"]
        page.goto(f"{OUTPUT.as_uri()}#chapter-{n:02}")
        page.locator("h1", has_text=item["title"]).wait_for()
        for j in range(3):
            node = page.locator(f'[data-step="{j}"]')
            node.click()
            assert node.get_attribute("aria-pressed") == "true"
            assert item["steps"][j][3] in page.inner_text(".explainer")
        page.locator('[data-jump="walk"]').click()
        assert page.locator(".stage").count() == 4
        assert page.locator(".diagnose .fold").count() == 3
        assert page.locator(".terms dt").count() == 2
        for j, (title, _, example, expected) in enumerate(item["lab"]["steps"]):
            stage = page.locator(f"#step-{j}")
            assert stage.locator("h3").text_content() == title
            assert stage.locator("code").text_content() == example
            stage.locator("summary").click()
            assert stage.locator(".result p").text_content() == expected
            stage.locator("input").check()
        assert page.inner_text("#lab-count") == "4 of 4 checked"
        page.locator(".choice").nth((item["answer"] + 1) % 3).click()
        assert page.locator(".feedback .wrong").count() == 1
        page.locator(".choice").nth(item["answer"]).click()
        assert page.locator(".feedback .correct").count() == 1
        page.fill("#draft", f"Reasoning for lesson {n}")
        page.locator(".challenge details summary").first.click()
        assert item["lab"]["solution"] == page.locator(".challenge details p").first.text_content()
        for width in (320, 390, 1366):
            page.set_viewport_size(dict(width=width, height=810))
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"), (n,width)
        if n == 11:
            check_files(page, "#python", ".py-open", ".py-save", PYTHON / "playbook/index.html", (1, 21))
        elif n == 15:
            page.fill("#score", "90")
            assert "PASS" in page.inner_text("#verdict")
        elif n == 18:
            check_files(page, "#graph", ".graph-open", ".graph-save", WORKSHOP, (1, 11))
            compare_pdf(page, 4)
            for i, (attempts, verdict) in enumerate([(3, "investigate"), (3, "persistent"), (1, "stable")]):
                page.select_option("#case", index=i)
                for _ in range(attempts):
                    page.click("#attempt")
                assert page.is_disabled("#attempt") and verdict in page.inner_text("#trace")
    assert page.locator("progress").get_attribute("value") == "18"
    page.fill("#memo", "Demo Labs")
    page.reload()
    assert page.input_value("#memo") == "Demo Labs"
    assert page.input_value("#draft") == "Reasoning for lesson 19"
    assert page.inner_text("#lab-count") == "4 of 4 checked"
    page.locator("footer a.primary").click()
    page.wait_for_url(OUTPUT.as_uri()+"#project")
    page.fill("#project-0","Boundary review for day 30")
    page.locator(".rubric input").first.check()
    page.reload()
    assert "1 of 4" in page.inner_text("#rating")
    assert page.input_value("#project-0") == "Boundary review for day 30"
    with page.expect_download() as event:
        page.click("#submit-notes")
    notes = Path(event.value.path()).read_text()
    assert "Demo Labs" in notes and "Boundary review" in notes and "Reasoning for lesson 5" in notes
    compare_pdf(page, 2)
    assert not errors, errors
    print("Verified 19 tutorials, 76 guided steps, quizzes, project, notes, downloads and print views.")


if __name__ == "__main__":
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            verify(browser.new_page(offline=True))
        finally:
            browser.close()
