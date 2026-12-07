"""
Centrální konfigurace testovacího prostředí (Environment & Settings).
Načítá proměnné z .env souboru nebo z prostředí (v CI z GitHub Secrets).
Citlivé přihlašovací údaje nemají výchozí hodnoty a musí být explicitně nastaveny.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Načtení .env souboru z kořene projektu, pokud existuje
PROJECT_ROOT = Path(__file__).resolve().parent.parent
env_file = PROJECT_ROOT / ".env"
if env_file.exists():
    load_dotenv(dotenv_path=env_file)
else:
    load_dotenv()


def _require_env(name: str) -> str:
    """Vrátí hodnotu povinné proměnné prostředí nebo vyhodí RuntimeError."""
    value = os.getenv(name)
    if value is None or not value.strip():
        raise RuntimeError(
            f"Chybí povinná proměnná prostředí '{name}'. "
            "Nastavte ji v souboru '.env' (viz '.env.example') nebo v proměnných prostředí (v CI přes GitHub Secrets)."
        )
    return value


class Settings:
    """Třída spravující globální konfiguraci a testovací prostředí."""

    REQUIRED_ENV_VARS: tuple[str, ...] = (
        "TEST_USER_EMAIL",
        "TEST_USER_PASSWORD",
        "LECTURER_USER_EMAIL",
        "LECTURER_USER_PASSWORD",
    )

    def __init__(self) -> None:
        self.BASE_URL: str = os.getenv("BASE_URL", "http://testovani.kitner.cz").rstrip("/")
        self.HEADLESS: bool = os.getenv("HEADLESS", "true").lower() in ("true", "1", "yes")
        self.BROWSER_TIMEOUT: int = int(os.getenv("BROWSER_TIMEOUT", "30000"))

        missing = [
            var_name
            for var_name in self.REQUIRED_ENV_VARS
            if not (os.getenv(var_name) or "").strip()
        ]
        if missing:
            missing_list = ", ".join(missing)
            raise RuntimeError(
                f"Chybí povinné proměnné prostředí: {missing_list}. "
                "Nastavte je v souboru '.env' (viz '.env.example') nebo v proměnných prostředí (v CI přes GitHub Secrets)."
            )

        # Testovací uživatel (Customer)
        self.TEST_USER: dict[str, str] = {
            "name": os.getenv("TEST_USER_NAME", "Test Tester"),
            "email": _require_env("TEST_USER_EMAIL"),
            "password": _require_env("TEST_USER_PASSWORD"),
        }

        # Uživatel s lektorskými právy (Lecturer)
        self.LECTURER_USER: dict[str, str] = {
            "email": _require_env("LECTURER_USER_EMAIL"),
            "password": _require_env("LECTURER_USER_PASSWORD"),
        }


settings = Settings()
