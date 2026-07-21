from PageObjects.loginPage import loginPage
import pytest
class Test_negative_login_scenario:
    @pytest.mark.parametrize(
    "name",
    [
        "<script>alert(1)</script>",
        "<img src=x onerror=alert(1)>",
        "' OR 1=1 --",
        "'; DROP TABLE users; --"
    ]
)
    def test_with_security_testcases(self,driver_setup,name):
        driver = driver_setup
        login = loginPage(driver)
        login.fill_input_name(f"{name}")
        login.fill_input_email("test@email.com")
        login.fill_number("9898989898")
        login.fill_date("09-09-2024")
        login.fill_password("Testing")
        login.select_gender("Male")
        login.fill_signature()       
        login.submit_form()
        errormsg = login.get_submission_message()
        print(errormsg)
        assert errormsg in "Submission failed"

    def test_multiple_submits(self,driver_setup):
        driver = driver_setup
        login = loginPage(driver)
        login.fill_input_name("Shivansh")
        login.fill_input_email("test@email.com")
        login.fill_number("9898989898")
        login.fill_date("09-09-2024")
        login.fill_password("Testing")
        login.select_gender("Male")
        login.fill_signature()      
        for i in range(5):
            login.submit_form()
            msg = login.get_submission_message()
            assert msg in "Submission failed"
        assert True

    def test_text_presence_after_refresh(self,driver_setup):
        driver = driver_setup
        login = loginPage(driver)
        login.fill_input_name("Shivansh")
        driver.refresh()
        namevalue = login.get_name_value()
        assert namevalue == ""

    @pytest.mark.parametrize(
    "browsername",
    [
        "Chrome","Firefox","Edge"
    ]
)
    def test_with_security_testcases(self,driver_setup,browsername):
        driver = driver_setup
        login = loginPage(driver)
        login.fill_input_name(f"{name}")
        login.fill_input_email("test@email.com")
        login.fill_number("9898989898")
        login.fill_date("09-09-2024")
        login.fill_password("Testing")
        login.select_gender("Male")
        login.fill_signature()       
        login.submit_form()
        errormsg = login.get_submission_message()
        print(errormsg)
        assert errormsg in "Submission failed"