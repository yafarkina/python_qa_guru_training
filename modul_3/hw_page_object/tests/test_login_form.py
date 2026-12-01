from selenium import webdriver
from modul_3.hw_page_object.pages.page_login_form import LoginForm


url = "https://qa-guru.github.io/one-page-form/login.html"


def test_valid_login():
    login = 'user1'
    password = 'password1'
    wd = webdriver.Chrome()
    try:
        page = LoginForm(wd, url)
        page.open()
        page.fill_form_login(login, password)
        page.submit_button_click()
        message = page.get_welcome_message_text()
        title_welcome_login = page.get_title_welcome_login()
        assert  message == "Welcome, user1!"
        assert  title_welcome_login == "Logged In Form"
        print("Тест пройден успешно! Ввели верные данные и вошли в систему.")
    finally:
        page.tear_down()

def test_empty_fields():
   wd = webdriver.Chrome()
   try:
        page = LoginForm(wd, url)
        page.open()
        page.submit_button_click()
        error_message = page.get_error_text()
        assert error_message == "Login and password are required (minimum 3 and 6 characters)"
   finally:
        page.tear_down()

def test_invalid_login():
    login = 'qaguru@gmail.com'
    password = 'qagurupassword'
    wd = webdriver.Chrome()
    try:
        page = LoginForm(wd, url)
        page.open()
        page.fill_form_login(login, password)
        page.submit_button_click()
        error_message = page.get_error_text()
        assert error_message == "Wrong login or password"
        print("Тест пройден успешно! Ввели неверные данные и не смогли войти в систему.")
    finally:
        page.tear_down()
