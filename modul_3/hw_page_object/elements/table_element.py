from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from modul_3.hw_page_object.elements.base_element import BaseElement


class TableElement:
    def __init__(self, wd: WebDriver, locator: tuple):
        self.wd = wd
        self.locator = locator
        self.elements = BaseElement(wd)
        self.wait = self.elements.wait

    def element(self) -> WebElement:
        return self.wait.wait_visibility_element(self.locator)

    def get_headers(self) -> list[str]:
        header_elements = self.element().find_elements(By.CSS_SELECTOR, "thead th")
        return [header.text.strip() for header in header_elements]

    def get_row_data(self, row_index: int) -> list[str]:
        rows = self.element().find_elements(By.CSS_SELECTOR, "tbody tr")
        cells = rows[row_index].find_elements(By.TAG_NAME, "td")
        return [cell.text.strip() for cell in cells]

    def get_cell_value(self, row_index: int, column_index: int) -> str:
        return self.get_row_data(row_index)[column_index]

    def get_cell_by_column_name(self, row_index: int, column_name: str) -> str:
        headers = self.get_headers()
        column_index = headers.index(column_name)
        return self.get_cell_value(row_index, column_index)

    def get_column_values(self, column_name: str) -> list[str]:
        headers = self.get_headers()
        column_index = headers.index(column_name)
        rows = self.element().find_elements(By.CSS_SELECTOR, "tbody tr")
        return [row.find_elements(By.TAG_NAME, "td")[column_index].text.strip() for row in rows]

    def sort_by_column(self, column_name: str):
        headers = self.element().find_elements(By.CSS_SELECTOR, "thead th")
        for header in headers:
            if header.text.strip() == column_name:
                header.click()
                return
        raise ValueError(f"Столбец '{column_name}' не найден в таблице")

    def click_row_action(self, row_index: int, action_name: str):
        rows = self.element().find_elements(By.CSS_SELECTOR, "tbody tr")
        action_link = rows[row_index].find_element(By.LINK_TEXT, action_name)
        action_link.click()