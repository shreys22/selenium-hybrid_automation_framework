from pages.login import login_page
import pytest

def test_login(driver, base_url, credentials):
    login= login_page(driver)
    login.load(base_url)
    login.login(credentials["username"], credentials["passwords"])

