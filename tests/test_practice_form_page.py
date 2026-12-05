import time

import data
from pages.practice_form_page import PracticeFormPage


class TestPracticeFormPage:

    def test_practice_form_page_has_expected_header(self, driver):
        practice_form_page = PracticeFormPage(driver)
        practice_form_page.open(data.PRACTICE_FORM_URL)
        
        expected_header = data.TITLE_H1_PRACTICE_FORM
        actual_header = practice_form_page.get_title_page_h1()

        assert actual_header == expected_header

    def test_practice_form_page_fill_up_form_with_full_expected_data(
        self, driver
    ):
        practice_form_page = PracticeFormPage(driver)
        practice_form_page.open(data.PRACTICE_FORM_URL)

        practice_form_page.fill_up_first_name("Ivan")
        practice_form_page.fill_up_last_name("Ivanov")
        practice_form_page.fill_up_email("a@a.ru")
        practice_form_page.fill_up_gender(data.GENDER['Female'])
        practice_form_page.fill_up_mobile("1234567890")

        time.sleep(15)
        practice_form_page.submit()
