from PageObjects.loginPage import loginPage
import pytest
class Test_invalid_email_scenarios:

    @pytest.mark.parametrize(
    "dob",
    [
        "",
        "abc",
        "future_date"
    ]
)
    def test_invalid_dob(self,driver_setup,dob):
        driver = driver_setup
        login = loginPage(driver)
        login.fill_date(dob)
        login.submit_form()
        errormsg = login.get_error_message("DOB")
        print(errormsg)
        assert errormsg in "Date of Birth required"