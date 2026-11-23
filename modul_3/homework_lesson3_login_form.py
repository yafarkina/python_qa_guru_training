from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

LOGIN_INPUT     = (By.ID, "login-input")
PASSWORD_INPUT  = (By.ID, "password-input")
SUBMIT_BUTTON   = (By.ID, "submit-button")
STATUS_MESSAGE  = (By.ID, "error-message")

url_login = "https://qa-guru.github.io/one-page-form/login.html"
login = 'qaguru@gmail.com'
password = 'qagurupassword'
timing = 20

def open_login_page(wd: WebDriver):
    wd.get(url_login)
    wd.maximize_window()

def wait_clickable_element(locator, wd: WebDriver) -> WebElement:
    wait = WebDriverWait(wd, timing)
    clickable_element = wait.until(EC.element_to_be_clickable(locator))
    return clickable_element

def wait_visibility_element(locator, wd: WebDriver) -> WebElement:
    wait = WebDriverWait(wd, timing)
    visibility_element = wait.until(EC.visibility_of_element_located(locator))
    return visibility_element

def change_field_value(locator, field_value, wd: WebDriver):
    field_input = wait_clickable_element(locator, wd)
    field_input.send_keys(field_value)

def fill_form_login(login, password, wd: WebDriver):
    change_field_value(LOGIN_INPUT, login, wd)
    change_field_value(PASSWORD_INPUT, password, wd)

def submit_button_click():
    submit_button = wait_clickable_element(SUBMIT_BUTTON, wd)
    submit_button.click()

try:
    wd = webdriver.Chrome()
    open_login_page(wd)
    fill_form_login(login, password, wd)
    submit_button_click()

    # Проверка того что входные данные не подходят (проверяем наличие элемента на новой странице)
    error_message = wait_visibility_element(STATUS_MESSAGE, wd).text
    assert "Wrong login or password" in error_message
    print("Тест пройден успешно! Ввели неверные данные и не смогли войти в систему.")

finally:
    # 6. Закрытие браузера
    wd.quit()