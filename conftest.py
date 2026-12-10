import pytest
from playwright.sync_api import Page

from api.client import ApiClient
from config.settings import BASE_URL, TOKEN


@pytest.fixture
def client() -> ApiClient:
    """Фикстура API-клиента для kinopoisk.dev."""
    api_client: ApiClient = ApiClient(base_url=BASE_URL, token=TOKEN)
    yield api_client
    api_client.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo) -> None:
    """Сохраняет результат теста, чтобы фикстура могла узнать о падении."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture
def page_with_screenshot(page: Page, request: pytest.FixtureRequest) -> Page:
    """UI-страница: при падении теста сохраняет скриншот."""
    yield page
    if request.node.rep_call.failed:
        page.screenshot(path=f"screenshot_{request.node.name}.png", full_page=True)
