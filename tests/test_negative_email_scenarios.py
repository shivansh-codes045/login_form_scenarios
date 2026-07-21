from PageObjects.loginPage import loginPage
import pytest
class Test_invalid_email_scenarios:

    @pytest.mark.parametrize(
        "email",
        [
            "",
            "abc",
            "abc@",
            "@gmail.com",
            "abc@gmail",
            "abc.gmail.com",
            "abc@@gmail.com",
            "abc@.com",
            "abc@com",
            "abc gmail@gmail.com",
            "a"*250 + "@gmail.com"
        ]
    )
    def test_invalid_email(self,driver_setup,email):
        driver = driver_setup
        login = loginPage(driver)
        login.fill_input_name("Shivansh")
        login.fill_input_email(email)       
        login.submit_form()
        errormsg = login.get_error_message("EMAIL")
        print(errormsg)
        assert errormsg in "Valid email required"

