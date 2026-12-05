from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class PracticeFormPage(BasePage):
    H1 = (By.XPATH, ".//h1")

    def get_title_page_h1(self):
        return self.get_text(PracticeFormPage.H1)
