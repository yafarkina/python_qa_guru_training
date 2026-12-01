from seleniumpagefactory.Pagefactory import PageFactory


class LoginFormFactory(PageFactory):

    def __init__(self, driver, url: str):
        self.driver = driver
        self.url = url

        self.locators = {
            "login_input": ("ID", "login-input"),
            "password_input": ("ID", "password-input"),
            "submit_button": ("ID", "submit-button"),
            "status_message": ("ID", "error-message"),
            "welcome_message": ("ID", "welcome-message"),
            "title_welcome_login": ("CSS", "[data-testid='logged-in-title']"),
        }

    def open(self):
        self.driver.get(self.url)
        self.driver.maximize_window()

    def tear_down(self):
        self.driver.quit()

    def fill_form_login(self, login: str, password: str):
        self.login_input.set_text(login)
        self.password_input.set_text(password)

    def submit_button_click(self):
        self.submit_button.click_button()

    def get_error_text(self) -> str:
        return self.status_message.get_text()

    def get_title_welcome_login(self) -> str:
        return self.title_welcome_login.get_text()

    def get_welcome_message_text(self) -> str:
        return self.welcome_message.get_text()