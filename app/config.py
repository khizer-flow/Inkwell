import os
from typing import Optional
from dotenv import load_dotenv


def load_settings() -> None:
    load_dotenv(override=False)


def get_env(name: str, default: Optional[str] = None) -> Optional[str]:
    value = os.getenv(name, default)
    return value


HUGGINGFACE_TOKEN_ENV = "HUGGINGFACEHUB_API_TOKEN"
DATABASE_PATH_ENV = "APP_SQLITE_PATH"
DEFAULT_DB_PATH = os.path.join(os.getcwd(), "app_data.sqlite3")
