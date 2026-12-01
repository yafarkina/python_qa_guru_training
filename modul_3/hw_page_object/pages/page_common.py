from selenium.webdriver.chrome.webdriver import WebDriver
from modul_3.hw_page_object.elements.base_element import BaseElement
class CommonPage:

    def __init__(self, wd: WebDriver, url):
        self.wd = wd
        self.url = url
        self.elements = BaseElement(wd)
        self.wait = self.elements.wait

    def open(self):
        wd = self.wd
        self.wd.get(self.url)
        self.wd.maximize_window()

    def tear_down(self):
        self.wd.quit()
