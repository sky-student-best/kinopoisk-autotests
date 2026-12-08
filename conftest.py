import pytest
import requests
from playwright.sync_api import Page

from config.settings import BASE_URL, TOKEN


@pytest.fixture
def session() -> requests.Session:
    s = requests.Session()
    s.headers.update({"X-API-KEY": TOKEN, "Accept": "application/json"})
    s.base = BASE_URL  # type: ignore[attr-defined]
    yield s
    s.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Сохраняет результат теста, чтобы фикстура могла узнать о падении."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture
def page_with_screenshot(page: Page, request) -> Page:
    """UI-страница: при падении теста сохраняет скриншот."""
    yield page
    if request.node.rep_call.failed:
        page.screenshot(path=f"screenshot_{request.node.name}.png", full_page=True)
