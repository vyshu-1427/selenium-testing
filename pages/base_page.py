import time
from utils.driver_setup import slow_down

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def click(self, locator):
        elem = self.driver.find_element(*locator)
        slow_down(1)
        elem.click()
        slow_down(0.5)

    def enter_text(self, locator, text):
        elem = self.driver.find_element(*locator)
        elem.clear()
        slow_down(0.5)
        elem.send_keys(text)
        slow_down(0.5)

    def get_text(self, locator):
        text = self.driver.find_element(*locator).text
        slow_down(0.5)
        return text
