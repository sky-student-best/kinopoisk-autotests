# kinopoisk-autotests

Учебный проект автоматизации тестирования: API (kinopoisk.dev) и UI (Кинопоиск).

## Стек

Python 3.14, pytest, requests, pytest-playwright, Allure, Page Object.

## Состав

- 6 API-тестов (`tests/api/test_movie_api.py`): поиск фильма,
  получение по ID, фильтр по жанру, обработка некорректного запроса
- 5 UI-тестов (`tests/ui/test_search.py`): поиск с результатами,
  поиск несуществующего названия, открытие карточки фильма,
  пустой запрос, поиск латиницей
- Тесты устойчивы к всплывающим модальным окнам сайта

## Установка

python -m venv .venv
.venv\Scripts\activate        # Windows PowerShell
pip install -r requirements.txt
python -m playwright install chromium

## Запуск

$env:KP_TOKEN = "<токен с kinopoisk.dev>"
pytest tests/api -v           # API-тесты
pytest tests/ui -v            # UI-тесты
pytest --alluredir=allure-results
allure serve allure-results   # отчёт Allure
