"""Загрузка настроек приложения и разрешение путей проекта."""

from dataclasses import dataclass
from pathlib import Path
from os import getenv

from dotenv import load_dotenv


# Конфигурация определяется относительно корня репозитория, а не рабочей папки IDE.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


def _project_path(value: str) -> Path:
    """Преобразовать путь настройки в абсолютный путь относительно проекта.

    Parameters
    ----------
    value : str
        Путь из конфигурации; относительные пути отсчитываются от корня проекта.

    Returns
    -------
    pathlib.Path
        Абсолютный путь к указанному ресурсу.
    """
    path = Path(value).expanduser()
    return path if path.is_absolute() else PROJECT_ROOT / path


@dataclass(frozen=True)
class Settings:
    """Неизменяемые настройки запуска приложения.

    Attributes
    ----------
    telegram_token : str
        Токен Telegram-бота.
    db_path : pathlib.Path
        Путь к файлу базы данных SQLite.
    levels_path : pathlib.Path
        Путь к YAML-файлу с конфигурацией уровней.
    """

    telegram_token: str
    db_path: Path
    levels_path: Path


def get_settings() -> Settings:
    """Прочитать настройки из переменных окружения и значений по умолчанию.

    Returns
    -------
    Settings
        Валидированные настройки токена и путей к данным приложения.

    Raises
    ------
    RuntimeError
        Если переменная окружения ``TELEGRAM_TOKEN`` не задана.
    """
    token = getenv("TELEGRAM_TOKEN")
    if not token:
        raise RuntimeError(
            f"TELEGRAM_TOKEN is not set. Add it to {PROJECT_ROOT / '.env'} "
            "(copy .env.example first)."
        )
    return Settings(
        telegram_token=token,
        db_path=_project_path(getenv("DB_PATH", "data/superjourney.db")),
        levels_path=_project_path(getenv("LEVELS_PATH", "config/levels.yaml")),
    )
