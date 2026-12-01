from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from typing import Tuple
from modul_3.hw_page_object.elements.base_element import BaseElement

class CalendarComponent:
    CALENDAR_INPUT = (By.ID, "dateOfBirthInput")
    YEAR_OF_BIRTH_SELECT = (By.CSS_SELECTOR, ".react-datepicker__year-select")
    MONTH_OF_BIRTH_SELECT = (By.CSS_SELECTOR, ".react-datepicker__month-select")


    def __init__(self, wd: WebDriver):
        self.wd = wd
        self.elements = BaseElement(wd)
        self.wait = self.elements.wait

    def select_date(self, date: Tuple[str, str, str]):
        self.elements.element_click(self.CALENDAR_INPUT)
        Select(self.wait.wait_visibility_element(self.YEAR_OF_BIRTH_SELECT)).select_by_value(date[0])
        Select(self.wait.wait_visibility_element(self.MONTH_OF_BIRTH_SELECT)).select_by_value(date[1])
        day_locator = (By.CSS_SELECTOR, f".react-datepicker__day--0{date[2]}[tabindex='0']")
        self.elements.element_click(day_locator)
