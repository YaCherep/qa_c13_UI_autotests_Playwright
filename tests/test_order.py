from playwright.sync_api import expect


class OrderFormHelper:
    def __init__(self, page):
        self.page = page

    def go_to_page(self):
        self.page.goto("https://qa-scooter.praktikum-services.ru/order")

    def fill_personal_data(self, name="Иван", last_name="Иванов"):
        self.page.get_by_role("textbox", name="Имя").fill(name)
        self.page.get_by_role("textbox", name="Фамилия").fill(last_name)

    def fill_address(self, address="Москва, Победы, 34"):
        self.page.get_by_placeholder("Адрес: куда привезти заказ").fill(address)

    def fill_metro_station(self):
        metro_input = self.page.get_by_placeholder("* Станция метро")
        metro_input.click()
        metro_input.fill("Сокольники")
        self.page.locator(".select-search__select").get_by_text("Сокольники").click()

    def fill_phone(self, phone="+79136773189"):
        self.page.get_by_placeholder("Телефон: на него позвонит курьер").fill(phone)

    def submit_form(self):
        self.page.get_by_role("button", name="Далее").click() 

    def place_successful_order(self):
        self.go_to_page()
        self.page.get_by_role("button", name="да все привыкли").click()
        self.fill_personal_data()
        self.fill_address()
        self.fill_metro_station()
        self.fill_phone()
        self.submit_form()
        expect(self.page.get_by_text("Про аренду")).to_be_visible()

        date_input = self.page.get_by_placeholder("* Когда привезти самокат")
        date_input.fill("16.12.2026")
        date_input.press("Enter")
        self.page.locator(".Dropdown-placeholder").click()
        self.page.get_by_role("option", name="сутки").click()
        self.page.get_by_role("checkbox", name="чёрный жемчуг").click()
        self.page.get_by_role("button", name="Заказать").nth(1).click()
        self.page.get_by_role("button", name="Да", exact=True).click()

    def submit_with_empty_name(self, last_name="Иванов", address="Москва, Победы, 34", phone="+79136773189"):
        self.go_to_page()
        self.fill_personal_data(name="", last_name=last_name) 
        self.fill_address(address)
        self.fill_metro_station()
        self.fill_phone(phone)
        self.submit_form()

    def submit_with_invalid_phone(self, name="Иван", last_name="Иванов", address="Москва, Победы, 34"):
        self.go_to_page()
        self.fill_personal_data(name, last_name)
        self.fill_address(address)
        self.fill_metro_station()
        self.fill_phone("12") 
        self.submit_form() 


def test_successful_order(page):
    helper = OrderFormHelper(page)
    helper.place_successful_order()
    expect(page.get_by_role("text", name="Заказ оформлен")).to_be_visible() 


    


def test_empty_required_field(page):
    helper = OrderFormHelper(page)
    helper.submit_with_empty_name()
    expect(page.get_by_text("Введите корректное имя")).to_be_visible()


def test_invalid_phone_format(page):
    helper = OrderFormHelper(page)
    helper.submit_with_invalid_phone()
    expect(page.get_by_text("Введите корректный номер")).to_be_visible()

