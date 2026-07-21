from PageObjects.loginPage import loginPage
import pytest
class Test_invalid_password_scenarios:

    @pytest.mark.parametrize(
        "password",
        [
            "",
            "1",
            "12",
            "123",
            "1234",
            "12345",
            "abc",
            "abcd",
            "abcde",
            "     "
        ]
    )
    def test_invalid_password(self,driver_setup,password):
        driver = driver_setup
        login = loginPage(driver)
        login.fill_password(password)
        login.submit_form()
        errormsg = login.get_error_message("PASSWORD")
        print(errormsg)
        assert errormsg in "Minimum 6 characters"