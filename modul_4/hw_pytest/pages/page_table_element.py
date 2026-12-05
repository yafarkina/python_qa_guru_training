from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from modul_3.hw_page_object.pages.page_common import CommonPage
from modul_3.hw_page_object.elements.table_element import TableElement


class DataTablesPage(CommonPage):

    PAGE_TITLE = (By.TAG_NAME, "h3")
    TABLE_1_LOCATOR = (By.ID, "table1")
    TABLE_2_LOCATOR = (By.ID, "table2")

    def __init__(self, wd: WebDriver, url: str):
        super().__init__(wd, url)
        self.table1 = TableElement(wd, self.TABLE_1_LOCATOR)
        self.table2 = TableElement(wd, self.TABLE_2_LOCATOR)

    def get_page_title(self) -> str:
        return self.wait.wait_visibility_element(self.PAGE_TITLE).text



