from selenium import webdriver
from selenium.webdriver.common.by import By
from .base_page import basepage

class login_page(basepage):
    USERNAME= (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN= (By.ID, "login-button")

    def load(self):
        self.open(BA)

    def login(self,username:str,password:str):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)
