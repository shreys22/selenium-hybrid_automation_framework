from operator import truediv

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class basepage:
    def __init__(self, driver):
        self.driver= driver
        self.wait= WebDriverWait(driver, 10)

    def open(self , Base_url:str):
        self.driver.get(Base_url)

    def find(self, locater:tuple):
        return self.wait.until(EC.presence_of_element_located(locater))

    def click(self,locator:tuple):
        elem= self.wait.until(EC.element_to_be_clickable(locator))
        elem.click()

    def typee(self,locator:tuple, text:str):
        elem= self.find(locator)
        elem.clear()
        elem.send_keys(text)

    def text_of(self, locator:tuple)->str:
        return self.find(locator).text.strip()

    def is_visible(self, locator:tuple)-> bool:
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False






