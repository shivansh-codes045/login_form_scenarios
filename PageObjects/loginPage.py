from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from PageObjects.BasePage import BasePage
import time
import pytest

class loginPage(BasePage):
    def fill_input_name(self,name):
        text_input = self.visibility_of_element_located((By.ID,"name-input"))
        text_input.send_keys(f"{name}")

    def fill_input_email(self,email):
        text_input = self.visibility_of_element_located((By.ID,"email-input"))
        text_input.send_keys(f"{email}")

    def fill_number(self,number):
        text_input = self.visibility_of_element_located((By.XPATH,"//label[contains(text(),'PHONE')]/following-sibling::input"))
        text_input.send_keys(f"{number}")

    def fill_date(self,date):
        text_input = self.visibility_of_element_located((By.XPATH,"//label[contains(text(),'DOB')]/following-sibling::input"))
        text_input.send_keys(f"{date}")

    def select_gender(self,gender):
        text_input = self.visibility_of_element_located((By.ID,"gender-select"))
        select_element = Select(text_input)
        gender_text = gender.lower()
        select_element.select_by_value(f"{gender_text}")
    
    def fill_password(self,password):
        text_input = self.visibility_of_element_located((By.XPATH,"//label[contains(text(),'PASSWORD')]/following-sibling::input"))
        text_input.send_keys(f"{password}")

    def fill_signature(self):
        actions = ActionChains(self.driver)
        canvas = self.visibility_of_element_located((By.ID,"signature-canvas"))
        self.driver.execute_script(
    "arguments[0].scrollIntoView({block:'center'});",
    canvas
)
        actions.move_to_element_with_offset(canvas, -20, -20)
        actions.click_and_hold()

        moves = [
            # Top curve (go left first)
            (-8, -3),
            (-8, 0),
            (-8, 3),

            (4, 4),
            (8, 4),
            (8, 3),

            # Middle transition
            (4, 4),
            (-4, 4),
            (-8, 4),

            # Bottom curve
            (-8, 4),
            (4, 4),
            (8, 4),
            (8, 3),
            (4, 3)
        ]

        for dx, dy in moves:
            actions.move_by_offset(dx, dy)
        actions.release()
        actions.perform()
        time.sleep(3)
        
    def submit_form(self):
        submit_btn = self.visibility_of_element_located((By.CSS_SELECTOR,"button[type='submit']"))
        submit_btn.click()

    def get_error_message(self,name):
        text_input = self.visibility_of_element_located((By.XPATH,f"//label[contains(text(),'{name}')]/following-sibling::span[contains(@class,'error-text')]"))
        error_msg = text_input.text.strip()
        print(error_msg)
        return error_msg
    
    def get_submission_message(self):
        text_input = self.visibility_of_element_located((By.XPATH,"//div[@class='message']"))
        msg = text_input.text.strip()
        print(msg)
        return msg
    
    def get_name_value(self):
        text_input = self.visibility_of_element_located((By.ID,"name-input"))
        txtmsg = text_input.text
        return txtmsg