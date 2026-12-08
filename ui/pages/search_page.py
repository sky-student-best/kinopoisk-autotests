from playwright.sync_api import Page, expect


class SearchPage:
    """Page Object главной страницы и поиска Кинопоиска."""

    SEARCH_INPUT: str = "header input[type='text']"

    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self) -> None:
        self.page.goto("https://www.kinopoisk.ru/", wait_until="domcontentloaded")
        self.page.locator(self.SEARCH_INPUT).first.wait_for(timeout=15000)

    def search(self, query: str) -> None:
        inp = self.page.locator(self.SEARCH_INPUT).first
        inp.click()
        inp.fill(query)
        self.page.keyboard.press("Enter")

    def dismiss_popups(self) -> None:
        """Закрывает всплывающие модалки: клик по фону, затем Escape."""
        modal = self.page.locator(".ReactModal__Overlay")
        for _ in range(3):
            try:
                modal.first.wait_for(state="visible", timeout=2000)
            except Exception:
                return  # модалки нет — работаем дальше
            try:
                modal.first.click(position={"x": 10, "y": 10}, timeout=1000)
            except Exception:
                self.page.keyboard.press("Escape")
            try:
                modal.first.wait_for(state="detached", timeout=2000)
            except Exception:
                pass  # не закрылась — повторим в следующей итерации

    def open_first_result(self, title: str) -> None:
        """Клик по первому результату; при блокировке — переход по href."""
        self.dismiss_popups()
        link = self.page.get_by_role("link").filter(has_text=title).first
        try:
            link.click(timeout=5000)
        except Exception:
            pass  # модалка снова перехватила клик — не падаем
        self.page.wait_for_timeout(2000)
        if len(self.page.context.pages) > 1:
            self.page = self.page.context.pages[-1]
            self.page.wait_for_load_state("domcontentloaded")
        # Запасной путь: прямая навигация по ссылке из результатов поиска
        if "/film/" not in self.page.url:
            href = link.get_attribute("href")
            if href:
                self.page.goto(f"https://www.kinopoisk.ru{href}")
        self.page.wait_for_url("**/film/**", timeout=15000)

    def expect_results(self) -> None:
        expect(self.page.locator("img[src*='kinopoisk']").first).to_be_visible(
            timeout=10000
        )

    def expect_no_results(self) -> None:
        expect(self.page.locator("text=ничего не найдено").first).to_be_visible(
            timeout=10000
        )

    def expect_movie_page(self) -> None:
        assert "/film/" in self.page.url
