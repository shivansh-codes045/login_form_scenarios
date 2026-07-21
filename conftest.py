from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from utilities.excel_reader import get_excel_data
from PageObjects import BasePage
import time
import pytest

@pytest.fixture(scope="function")
def driver_setup():
    options = Options()
    prefs = {"profile.default_content_setting_values.notifications": 2}
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080") # Set virtual resolution
    options.add_experimental_option("prefs", prefs)
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)
    driver.get("https://techeruditestaging.com/qa-practical/")
    yield driver
    driver.quit()

def excel_data(file_path, sheet_name):

    data = get_excel_data(file_path, sheet_name)

    test_data = []

    for row in data:

        test_data.append(
            (
                row["username"],
                row["password"]
            )
        )

    return pytest.mark.parametrize(
        "username,password",
        test_data
    )