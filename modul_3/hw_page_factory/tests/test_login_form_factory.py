from selenium import webdriver
from modul_3.hw_page_factory.pages.page_login_form_factory import LoginFormFactory

url = "https://qa-guru.github.io/one-page-form/login.html"


def test_valid_login_factory():
    login = "user1"
    password = "password1"
    wd = webdriver.Chrome()
    try:
        page = LoginFormFactory(wd, url)
        page.open()
        page.fill_form_login(login, password)
        page.submit_button_click()

        assert page.get_welcome_message_text() == "Welcome, user1!"
        assert page.get_title_welcome_login() == "Logged In Form"
    finally:
        page.tear_down()


def test_empty_fields_factory():
    wd = webdriver.Chrome()
    try:
        page = LoginFormFactory(wd, url)
        page.open()
        page.submit_button_click()

        assert page.get_error_text() == "Login and password are required (minimum 3 and 6 characters)"
    finally:
        page.tear_down()


def test_invalid_login_factory():
    login = "qaguru@gmail.com"
    password = "qagurupassword"
    wd = webdriver.Chrome()
    try:
        page = LoginFormFactory(wd, url)
        page.open()
        page.fill_form_login(login, password)
        page.submit_button_click()

        assert page.get_error_text() == "Wrong login or password"
    finally:
        page.tear_down()