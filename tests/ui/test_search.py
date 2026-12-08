import allure
import pytest
from playwright.sync_api import Page

from ui.pages.search_page import SearchPage


@allure.feature("UI поиск Кинопоиска")
class TestSearch:

    @pytest.mark.ui
    def test_search_shows_results(self, page_with_screenshot: Page) -> None:
        search_page = SearchPage(page_with_screenshot)
        search_page.open()
        search_page.search("Интерстеллар")
        search_page.expect_results()

    @pytest.mark.ui
    def test_search_unknown_name(self, page_with_screenshot: Page) -> None:
        """Поиск несуществующего названия — пустой результат без ошибки."""
        search_page = SearchPage(page_with_screenshot)
        search_page.open()
        search_page.search("qwertyzxc123456789")
        search_page.expect_no_results()

    @pytest.mark.ui
    def test_search_opens_movie_card(self, page_with_screenshot: Page) -> None:
        """Поиск и переход в карточку фильма."""
        search_page = SearchPage(page_with_screenshot)
        search_page.open()
        search_page.search("Интерстеллар")
        search_page.open_first_result("Интерстеллар")
        search_page.expect_movie_page()

    @pytest.mark.ui
    def test_search_empty_query(self, page_with_screenshot: Page) -> None:
        """Пустой запрос — поиск не выполняется."""
        search_page = SearchPage(page_with_screenshot)
        search_page.open()
        search_page.search("")
        assert "kinopoisk.ru" in search_page.page.url

    @pytest.mark.ui
    def test_search_latin_query(self, page_with_screenshot: Page) -> None:
        """Поиск латиницей возвращает результаты."""
        search_page = SearchPage(page_with_screenshot)
        search_page.open()
        search_page.search("Interstellar")
        search_page.expect_results()
