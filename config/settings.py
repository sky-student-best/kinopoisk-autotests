import os


BASE_URL: str = "https://api.kinopoisk.dev"
TOKEN: str = os.getenv("KP_TOKEN", "")
DEFAULT_TIMEOUT: int = 10
