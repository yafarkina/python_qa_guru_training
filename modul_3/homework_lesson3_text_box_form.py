from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

USER_NAME_INPUT = (By.ID, "userName")
USER_EMAIL_INPUT = (By.ID, "userEmail")
CURRENT_ADDRESS_INPUT = (By.ID, "currentAddress")
PERMANENT_ADDRESS_INPUT = (By.ID, "permanentAddress")
SUBMIT_BUTTON = (By.ID, "submit")
RESALT_BOX = (By.ID, "output")

url_text_box = "https://qa-guru.github.io/one-page-form/text-box.html"
timing = 20

lst_user_pos = [
    {"full_name": "Михаил Салтыков-Щедрин",
     "email": "saltikov-shedrin@example.com",
     "current_address": "Киров, Ленина ул., 93",
     "permanent_address": "Рязань, ул. Свободы, 49"
     },
    {"full_name": "Ян У",
     "email": "u@example.com",
     "current_address": "г. Уфа, ул. Заречная, 16",
     "permanent_address": "г. Пермь, ул. Советская, 35"
     },
    {"full_name": "Пантелеймон Христорождественский",
     "email": "Khristorozhdestvenskiy@example.com",
     "current_address": "г. Красноярск, ул. Маяковского, 37",
     "permanent_address": "г. Москва, ул. Кирова, 2"
     },
]

def open_page_text_box(wd: WebDriver):
    wd.get(url_text_box)
    wd.maximize_window()

def wait_clickable_element(locator, wd: WebDriver) -> WebElement:
    wait = WebDriverWait(wd, timing)
    clickable_element = wait.until(EC.element_to_be_clickable(locator))
    return clickable_element

def wait_visibility_element(locator, wd: WebDriver) -> WebElement:
    wait = WebDriverWait(wd, timing)
    visibility_element = wait.until(EC.visibility_of_element_located(locator))
    return visibility_element

def submit_button_click(wd: WebDriver):
    submit_button = wait_clickable_element(SUBMIT_BUTTON, wd)
    submit_button.click()

def change_field_value(locator, field_value, wd: WebDriver):
    field_input = wait_clickable_element(locator, wd)
    field_input.clear()
    field_input.send_keys(field_value)

def fill_form_text_box(name: str, email: str, current_address: str, permanent_address: str, wd: WebDriver):
    change_field_value(USER_NAME_INPUT, name, wd)
    change_field_value(USER_EMAIL_INPUT, email, wd)
    change_field_value(CURRENT_ADDRESS_INPUT, current_address, wd)
    change_field_value(PERMANENT_ADDRESS_INPUT, permanent_address, wd)

def test_pos_check_field():
    wd = webdriver.Chrome()

    try:
        open_page_text_box(wd)
        for item in lst_user_pos:
            fill_form_text_box(item['full_name'], item['email'], item['current_address'], item['permanent_address'], wd)
            submit_button_click(wd)
            result_box = wait_visibility_element(RESALT_BOX, wd)
            assert item['full_name'] in result_box.text
            assert item['email'] in result_box.text
            assert item['current_address'] in result_box.text
            assert item['permanent_address'] in result_box.text
            print(f"Тест успешно пройден для пользователя {item['full_name']} с почтой {item['email']}")

    finally:
        wd.quit()

test_pos_check_field()
