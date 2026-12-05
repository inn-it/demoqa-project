import pytest

import data
from pages.text_box_page import TextBoxPage


class TestTextBoxPage:

    def test_text_box_page_has_expected_url(self, driver):
        text_box_page = TextBoxPage(driver)
        text_box_page.open(data.TEXT_BOX)

        assert text_box_page.current_url == data.TEXT_BOX

    def test_text_box_page_expected_title_h1(self, driver):
        text_box_page = TextBoxPage(driver)
        text_box_page.open(data.TEXT_BOX)

        assert (
            text_box_page.get_text(TextBoxPage.TITLE_H1)
            == data.TITLE_H1_TEXT_BOX
        )

    @pytest.mark.skip("DOTO asserts")
    def test_text_box_page_fill_up_form_with_all_data(self, driver):
        text_box_page = TextBoxPage(driver)
        text_box_page.open(data.TEXT_BOX)

        text_box_page.fill_full_name("Федор")
        text_box_page.fill_email("a@a.ru")
        text_box_page.fill_current_address("Some Current Address")
        text_box_page.fill_permanent_address("Some Permanent Address")
        text_box_page.submit()
