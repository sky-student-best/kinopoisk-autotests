import allure
import pytest
import requests


@allure.feature("API kinopoisk.dev")
class TestMovieApi:
    """Автотесты по кейсам АК-1..АК-6."""

    def test_search_by_name(self, session: requests.Session) -> None:
        """АК-1: поиск по названию."""
        resp = session.get(
            f"{session.base}/v1.4/movie/search",  # type: ignore[attr-defined]
            params={"query": "Интерстеллар", "limit": 1},
            timeout=10,
        )
        body = resp.json()
        assert resp.status_code == 200
        assert "Интерстеллар" in body["docs"][0]["name"]
        assert "year" in body["docs"][0]

    def test_search_unknown_name(self, session: requests.Session) -> None:
        """АК-2: несуществующее название — пустой результат."""
        resp = session.get(
            f"{session.base}/v1.4/movie/search",  # type: ignore[attr-defined]
            params={"query": "qwertyzxc123456789"},
            timeout=10,
        )
        body = resp.json()
        assert resp.status_code == 200
        assert body["docs"] == []

    def test_get_by_valid_id(self, session: requests.Session) -> None:
        """АК-3: фильм по валидному ID."""
        resp = session.get(
            f"{session.base}/v1.4/movie/258687",  # type: ignore[attr-defined]
            timeout=10,
        )
        movie = resp.json()
        assert resp.status_code == 200
        assert isinstance(movie["name"], str)
        assert movie["year"] is not None
        assert "rating" in movie

    def test_get_by_invalid_id(self, session: requests.Session) -> None:
        """АК-4: несуществующий ID — ошибка клиента, не падение сервиса."""
        resp = session.get(
            f"{session.base}/v1.4/movie/999999999999",  # type: ignore[attr-defined]
            timeout=10,
        )
        assert resp.status_code in (400, 404)
        body = resp.json()
        assert "message" in body or "error" in str(body)

    def test_filter_by_genre(self, session: requests.Session) -> None:
        """АК-5: фильтр по жанру."""
        resp = session.get(
            f"{session.base}/v1.4/movie",  # type: ignore[attr-defined]
            params={"genres.name": "комедия", "limit": 10},
            timeout=10,
        )
        body = resp.json()
        assert resp.status_code == 200
        assert len(body["docs"]) <= 10
        for movie in body["docs"]:
            assert "комедия" in [g["name"] for g in movie["genres"]]

    def test_no_auth_key(self, session: requests.Session) -> None:
        """АК-6: запрос без ключа."""
        url = f"{session.base}/v1.4/movie/258687"  # type: ignore[attr-defined]
        resp = requests.get(url, timeout=10)  # без заголовка X-API-KEY
        assert resp.status_code in (401, 403)
