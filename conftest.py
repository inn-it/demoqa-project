import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service


@pytest.fixture(scope="function")
def driver():
    if True:
        service = Service(executable_path="./chromedriver.exe")
        options = webdriver.ChromeOptions()
        # options.add_argument('--headless')
        driver = webdriver.Chrome(service=service, options=options) 
    else:
        driver = webdriver.Chrome()
    yield driver
    driver.quit()
