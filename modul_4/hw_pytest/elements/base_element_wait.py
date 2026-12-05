from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BaseElementWait:
    timing = 20

    def __init__(self, wd: WebDriver):
        self.wd = wd


    def wait_clickable_element(self, locator) -> WebElement:
        wait = WebDriverWait(self.wd, self.timing)
        clickable_element = wait.until(EC.element_to_be_clickable(locator))
        return clickable_element

    def wait_visibility_element(self, locator) -> WebElement:
        wait = WebDriverWait(self.wd, self.timing)
        visibility_element = wait.until(EC.visibility_of_element_located(locator))
        return visibility_element
