import pytest
from playwright.sync_api import sync_playwright
from utils.config import BASE_URL, HEADLESS

@pytest.fixture(scope="session")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS)
        context = browser.new_context()
        yield context
        context.close()
        browser.close()

@pytest.fixture
def page(browser):
    context = browser.new.context()
    page = context.new_page()
    yield page
    page.close()
