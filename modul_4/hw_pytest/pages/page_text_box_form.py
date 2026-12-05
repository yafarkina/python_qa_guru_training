from selenium.webdriver.common.by import By
from modul_3.hw_page_object.pages.page_common import CommonPage

class TextBoxForm(CommonPage):
    USER_NAME_INPUT = (By.ID, "userName")
    USER_EMAIL_INPUT = (By.ID, "userEmail")
    CURRENT_ADDRESS_INPUT = (By.ID, "currentAddress")
    PERMANENT_ADDRESS_INPUT = (By.ID, "permanentAddress")
    SUBMIT_BUTTON = (By.ID, "submit")
    RESALT_BOX = (By.ID, "output")
    timing = 20

    def submit_button_click(self):
        self.elements.element_click(self.SUBMIT_BUTTON)

    def fill_form_text_box(self, name: str, email: str, current_address: str, permanent_address: str):
        self.elements.change_input_value(self.USER_NAME_INPUT, name)
        self.elements.change_input_value(self.USER_EMAIL_INPUT, email)
        self.elements.change_input_value(self.CURRENT_ADDRESS_INPUT, current_address)
        self.elements.change_input_value(self.PERMANENT_ADDRESS_INPUT, permanent_address)

    def get_result_box(self):
        result_box = self.wait.wait_visibility_element(self.RESALT_BOX)
        return result_box