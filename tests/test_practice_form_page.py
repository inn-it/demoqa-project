import data
from pages.practice_form_page import PracticeFormPage


class TestPracticeFormPage:

    def test_practice_form_page_has_expected_header(self, driver):
        practice_form_page = PracticeFormPage(driver)
        practice_form_page.open(data.PRACTICE_FORM_URL)
        
        expected_header = data.TITLE_H1_PRACTICE_FORM
        actual_header = practice_form_page.get_title_page_h1()

        assert actual_header == expected_header
