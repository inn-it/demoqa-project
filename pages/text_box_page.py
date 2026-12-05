from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class TextBoxPage(BasePage):
    TITLE_H1 = (By.XPATH, ".//h1")

    FULL_NAME_FORM = (By.XPATH, ".//*[@id='userName']")
    EMAIL_FORM = (By.XPATH, ".//*[@id='userEmail']")
    CURRENT_ADDRESS_FORM = (By.XPATH, ".//*[@id='currentAddress']")
    PERMANENT_ADDRESS_FORM = (By.XPATH, ".//*[@id='permanentAddress']")
    SUBMIT_FORM = (By.XPATH, ".//*[@id='submit']")

    def fill_full_name(self, full_name):
        self.input(TextBoxPage.FULL_NAME_FORM, full_name)

    def fill_email(self, email):
        self.input(TextBoxPage.EMAIL_FORM, email)

    def fill_current_address(self, current_address):
        self.input(TextBoxPage.CURRENT_ADDRESS_FORM, current_address)

    def fill_permanent_address(self, permanent_address):
        self.input(TextBoxPage.PERMANENT_ADDRESS_FORM, permanent_address)

    def submit(self):
        self.click(TextBoxPage.SUBMIT_FORM)
