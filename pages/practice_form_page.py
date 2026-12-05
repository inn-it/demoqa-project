from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class PracticeFormPage(BasePage):
    H1 = (By.XPATH, ".//h1")
    FIRST_NAME_FIELD = (By.XPATH, ".//*[@id='firstName']")
    LAST_NAME_FIELD = (By.XPATH, ".//*[@id='lastName']")
    EMAIL_FIELD = (By.XPATH, ".//*[@id='userEmail']")
    GENDER_FIELD = lambda gender: (By.XPATH, f".//*[@id='gender-radio-{gender}']")
    MOBILE_FIELD = (By.XPATH, ".//*[@id='userNumber']")
    SUBMIT_BUTTUN = (By.XPATH, ".//*[@id='submit']")

    def get_title_page_h1(self):
        return self.get_text(PracticeFormPage.H1)

    def fill_up_first_name(self, first_name):
        self.input(PracticeFormPage.FIRST_NAME_FIELD, first_name)

    def fill_up_last_name(self, last_name):
        self.input(PracticeFormPage.LAST_NAME_FIELD, last_name)

    def fill_up_email(self, email):
        self.input(PracticeFormPage.EMAIL_FIELD, email)
    
    def fill_up_gender(self, gender):
        self.click(PracticeFormPage.GENDER_FIELD(gender))

    def fill_up_mobile(self, mobile):
        self.input(PracticeFormPage.MOBILE_FIELD, mobile)

    def submit(self):
        self.click(PracticeFormPage.SUBMIT_BUTTUN)
