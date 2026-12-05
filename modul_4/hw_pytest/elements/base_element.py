import os
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.keys import Keys
from modul_3.hw_page_object.elements.base_element_wait import BaseElementWait

class BaseElement:
    def __init__(self, wd: WebDriver):
        self.wd = wd
        self.wait = BaseElementWait(wd)

    def change_input_value(self, locator, field_value):
        field_input = self.wait.wait_clickable_element(locator)
        field_input.clear()
        field_input.send_keys(field_value)

    def change_radiobutton_value(self, locator, radiobutton_value):
        by, path = locator
        formatted_locator = (by, path.format(radiobutton_value))
        field_radiobutton = self.wait.wait_clickable_element(formatted_locator)
        field_radiobutton.click()

    def change_checkbox_value(self, locator, checkbox_value):
        by, path = locator
        formatted_locator = (by, path.format(checkbox_value))
        field_checkbox = self.wait.wait_clickable_element(formatted_locator)
        field_checkbox.click()

    def set_dropdown_value(self, field_locator, item_locator, dropdown_value):
        field_dropdown = self.wait.wait_clickable_element(field_locator)
        self.wd.execute_script("arguments[0].scrollIntoView({block: 'center'});", field_dropdown)
        field_dropdown.click()
        by, path = item_locator
        formatted_locator = (by, path.format(dropdown_value))
        item_dropdown = self.wait.wait_clickable_element(formatted_locator)
        item_dropdown.click()

    def set_chips_input(self, field_locator, chips_input_value):
        field_chips_input = self.wait.wait_clickable_element(field_locator)
        self.wd.execute_script("arguments[0].scrollIntoView();", field_chips_input)
        field_chips_input.click()
        field_chips_input.send_keys(chips_input_value)
        field_chips_input.send_keys(Keys.ENTER)

    def element_click(self, locator):
        element_click = self.wait.wait_clickable_element(locator)
        element_click.click()

    def upload_file(self, locator, file_path: str):
        file_input = self.wait.wait_visibility_element(locator)
        file_input.send_keys(file_path)