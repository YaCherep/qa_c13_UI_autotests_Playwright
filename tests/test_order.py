from playwright.sync_api import expect
from conftest import (
    go_to_page,
    fill_personal_data,
    fill_address,
    fill_metro_station,
    fill_phone,
    submit_form
)


def test_successful_order(page):
    go_to_page(page)
    page.get_by_role("button", name="да все привыкли").click()
    fill_personal_data(page)
    fill_address(page)
    fill_metro_station(page)
    fill_phone(page)
    submit_form(page)
    
    expect(page.get_by_text("Про аренду")).to_be_visible()

    date_input = page.get_by_placeholder("* Когда привезти самокат")
    date_input.fill("16.12.2026")
    date_input.press("Enter")
    page.locator(".Dropdown-placeholder").click()
    page.get_by_role("option", name="сутки").click()
    page.get_by_role("checkbox", name="чёрный жемчуг").click() 
    page.get_by_role("button", name="Заказать").nth(1).click()
    page.get_by_role("button", name="Да", exact=True).click()


    


def test_empty_required_field(page):
    go_to_page(page)
    page.get_by_role("textbox",name="Фамилия").fill("Иванов")
    fill_address(page)
    fill_metro_station(page)
    fill_phone(page)
    submit_form(page)
    expect(page.get_by_text("Введите корректное имя")).to_be_visible()


def test_invalid_phone_format(page):
    go_to_page(page)
    fill_personal_data(page)
    fill_address(page)
    fill_metro_station(page)
    page.get_by_placeholder("Телефон: на него позвонит курьер").fill("12")
    submit_form(page)
    expect(page.get_by_text("Введите корректный номер")).to_be_visible() 

