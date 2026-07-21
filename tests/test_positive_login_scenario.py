from PageObjects.loginPage import loginPage
from conftest import get_excel_data,excel_data
import time
class Test_positive_login_scenario:
    def test_with_positive_details(self,driver_setup):
        driver = driver_setup
        login = loginPage(driver)
        login.fill_input_name("Shivansh")
        login.fill_input_email("test@email.com")
        login.fill_number("9898989898")
        login.fill_date("09-09-2024")
        login.fill_password("Testing")
        login.select_gender("Male")
        login.fill_signature()
        login.submit_form()
        msg = login.get_submission_message()
        assert msg in "Submission Successfull"
        
    @excel_data(
    "C:\\Users\\ShivanshSolanki\\Downloads\\user_credentials.xlsx",
    "Login"
)
    def test_login(self,
        driver_setup,
        username,
        password
    ):
        driver = driver_setup
        login = loginPage(driver)
        login.fill_input_name(username)
        login.fill_password(password)
        time.sleep(4)