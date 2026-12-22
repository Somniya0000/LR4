from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def find_element(self, locator):
        """Найти элемент с ожиданием"""
        return self.wait.until(EC.presence_of_element_located(locator))
    
    def find_clickable_element(self, locator):
        """Найти кликабельный элемент"""
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    def find_visible_element(self, locator):
        """Найти видимый элемент"""
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def click(self, locator):
        """Кликнуть по элементу"""
        element = self.find_clickable_element(locator)
        element.click()
    
    def send_keys(self, locator, text):
        """Ввести текст в поле"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator):
        """Получить текст элемента"""
        element = self.find_visible_element(locator)
        return element.text
    
    def is_element_visible(self, locator):
        """Проверить видимость элемента"""
        try:
            return self.find_visible_element(locator).is_displayed()
        except TimeoutException:
            return False
    
    def is_element_present(self, locator):
        """Проверить наличие элемента"""
        try:
            self.find_element(locator)
            return True
        except TimeoutException:
            return False