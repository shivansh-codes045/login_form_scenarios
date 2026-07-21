from PageObjects.loginPage import loginPage
import pytest
class Test_invalid_gender_scenarios:

    def test_invalid_gender(self,driver_setup):
        driver = driver_setup
        login = loginPage(driver)      
        login.submit_form()
        errormsg = login.get_error_message("SIGNATURE")
        print(errormsg)
        assert errormsg in "Signature is required"