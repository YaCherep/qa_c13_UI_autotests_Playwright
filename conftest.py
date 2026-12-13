import os
import pytest
from playwright.sync_api import sync_playwright 
from playwright.sync_api import Page

@pytest.fixture
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True) 
        yield browser
        browser.close()

@pytest.fixture
def page(browser, request):
    page = browser.new_page()

    yield page

    if request.node.rep_call.failed:
        os.makedirs('screenshots', exist_ok=True)
        filename = f"screenshots/{request.node.name}.png"
        page.screenshot(path=filename)
        print(f"Скриншот сохранён: {filename}")

    page.close()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

