import pytest
from selenium import webdriver
from modul_4.hw_pytest.pages.page_text_box_form import TextBoxForm

url = "https://qa-guru.github.io/one-page-form/text-box.html"
pytestmark = pytest.mark.webtest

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
wd = webdriver.Chrome()

@pytest.mark.smoke
def test_valid_check_field():

    try:
        page = TextBoxForm(wd, url)
        page.open()
        for item in lst_user_pos:
            page.fill_form_text_box(item['full_name'], item['email'], item['current_address'], item['permanent_address'])
            page.submit_button_click()
            result_box = page.get_result_box()
            assert item['full_name'] in result_box.text
            assert item['email'] in result_box.text
            assert item['current_address'] in result_box.text
            assert item['permanent_address'] in result_box.text
            print(f"Тест успешно пройден для пользователя {item['full_name']} с почтой {item['email']}")

    finally:
        page.tear_down()


