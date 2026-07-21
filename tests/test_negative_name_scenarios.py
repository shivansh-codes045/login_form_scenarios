from PageObjects.loginPage import loginPage
import pytest
class Test_negative_login_scenario:
    @pytest.mark.parametrize(
    "name",
    [
        "",
        " ",
        "    ",
    ]
)
    def test_with_negative_name(self,driver_setup,name):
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
        errormsg = login.get_error_message("NAME")
        print(errormsg)
        assert errormsg in "Name is required"
