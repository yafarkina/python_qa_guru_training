from selenium.webdriver.common.by import By
from modul_3.hw_page_object.pages.page_common import CommonPage

class LoginForm(CommonPage):

    LOGIN_INPUT     = (By.ID, "login-input")
    PASSWORD_INPUT  = (By.ID, "password-input")
    SUBMIT_BUTTON   = (By.ID, "submit-button")
    STATUS_MESSAGE  = (By.ID, "error-message")
    WELCOME_MESSAGE = (By.ID, "welcome-message")
    TITLE_WELCOME_LOGIN = (By.CSS_SELECTOR, "[data-testid='logged-in-title']")


    def fill_form_login(self, login, password):
        self.elements.change_input_value(self.LOGIN_INPUT, login)
        self.elements.change_input_value(self.PASSWORD_INPUT, password)

    def submit_button_click(self):
        self.elements.element_click(self.SUBMIT_BUTTON)

    def get_error_text(self) -> str:
        error_text = self.wait.wait_visibility_element(self.STATUS_MESSAGE).text
        return error_text

    def get_title_welcome_login(self):
        title_welcome_login = self.wait.wait_visibility_element(self.TITLE_WELCOME_LOGIN).text
        return title_welcome_login

    def get_welcome_message_text(self) -> str:
        welcome_text = self.wait.wait_visibility_element(self.WELCOME_MESSAGE).text
        return welcome_text