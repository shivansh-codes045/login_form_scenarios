from PageObjects.loginPage import loginPage
import pytest
class Test_invalid_phone_scenarios:

    @pytest.mark.parametrize(
    "phone",
    [
        "",
        "1",
        "123",
        "123456789",
        "12345678901",
        "abcdefghij",
        "12345abcde",
        "@#$%^&*()",
        "          ",
        "999999999999999"
    ]
    )
    def test_invalid_phone(self,driver_setup,phone):
        driver = driver_setup
        login = loginPage(driver)
        login.fill_number(phone)
        login.submit_form()
        errormsg = login.get_error_message("PHONE")
        print(errormsg)
        assert errormsg in "Phone must be 10 digits"