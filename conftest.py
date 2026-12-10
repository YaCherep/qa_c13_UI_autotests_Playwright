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

def go_to_page(page):
    page.goto("https://qa-scooter.praktikum-services.ru/order")

def fill_personal_data(page, name="Иван", last_name="Иванов"):
    page.get_by_role("textbox", name="Имя").fill(name)
    page.get_by_role("textbox", name="Фамилия").fill(last_name)

def fill_address(page, address="Москва, Победы, 34"):
    page.get_by_placeholder("Адрес: куда привезти заказ").fill(address)

def fill_metro_station(page):
    metro_input = page.get_by_placeholder("* Станция метро")
    metro_input.click()
    metro_input.fill("Сокольники")
    page.locator(".select-search__select").get_by_text("Сокольники").click()

def fill_phone(page, phone="+79136773189"):
    page.get_by_placeholder("Телефон: на него позвонит курьер").fill(phone)

def submit_form(page):
    page.get_by_role("button", name="Далее").click() 
