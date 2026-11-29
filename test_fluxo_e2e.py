import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from variables import *


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()


def test_login_sucesso(driver):
    global HOMEPAGE
    wait = WebDriverWait(driver, 10)
    driver.get(HOMEPAGE)
    titulo = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#logo img")))
    assert titulo.get_attribute("alt") == "Sauce Demo"