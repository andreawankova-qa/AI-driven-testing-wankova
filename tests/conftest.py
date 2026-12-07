"""
Globální Pytest fixtures pro automatizovanou sadu testů.
Všechny hodnoty jsou dynamicky napojeny na centrální konfiguraci config/settings.py.
Obsahuje také xdist-safe session-scoped storage_state fixtures pro rychlé read-only testy.
"""

from typing import Generator
import pytest
from playwright.sync_api import Browser, Page
from config.settings import settings
from helpers.auth_helpers import login_lecturer, login_user


@pytest.fixture(scope="session")
def base_url() -> str:
    """Základní URL adresa testované aplikace."""
    return settings.BASE_URL


@pytest.fixture(scope="session")
def test_user() -> dict:
    """Přihlašovací údaje pro standardního testovacího uživatele."""
    return settings.TEST_USER


@pytest.fixture(scope="session")
def lecturer_user() -> dict:
    """Přihlašovací údaje pro uživatele s lektorskými právy."""
    return settings.LECTURER_USER


@pytest.fixture(scope="session")
def customer_storage_state(
    browser: Browser,
    browser_context_args: dict,
    tmp_path_factory: pytest.TempPathFactory,
    test_user: dict,
) -> str:
    """
    Přihlásí standardního zákazníka jednou za Pytest worker session a uloží storage_state
    do izolovaného dočasného souboru (bezpečné pro paralelní běh přes pytest-xdist -n 4).
    """
    state_dir = tmp_path_factory.mktemp("auth_state")
    state_path = state_dir / "customer_storage_state.json"

    context = browser.new_context(**browser_context_args)
    try:
        temp_page = context.new_page()
        login_user(temp_page, test_user["email"], test_user["password"])
        context.storage_state(path=str(state_path))
    finally:
        context.close()

    return str(state_path)


@pytest.fixture(scope="session")
def lecturer_storage_state(
    browser: Browser,
    browser_context_args: dict,
    tmp_path_factory: pytest.TempPathFactory,
) -> str:
    """
    Přihlásí lektora jednou za Pytest worker session a uloží storage_state
    do izolovaného dočasného souboru (bezpečné pro paralelní běh přes pytest-xdist -n 4).
    """
    state_dir = tmp_path_factory.mktemp("auth_state")
    state_path = state_dir / "lecturer_storage_state.json"

    context = browser.new_context(**browser_context_args)
    try:
        temp_page = context.new_page()
        login_lecturer(temp_page)
        context.storage_state(path=str(state_path))
    finally:
        context.close()

    return str(state_path)


@pytest.fixture
def authenticated_customer_page(
    browser: Browser,
    browser_context_args: dict,
    customer_storage_state: str,
) -> Generator[Page, None, None]:
    """
    Vytvoří stránku předpřihlášeného zákazníka ze session storage_state bez opakovaného UI loginu.
    Určeno výhradně pro read-only / ne-mutující testy (nevolat logout ani neměnit profil).
    """
    context_args = {**browser_context_args, "storage_state": customer_storage_state}
    context = browser.new_context(**context_args)
    page = context.new_page()
    try:
        yield page
    finally:
        context.close()


@pytest.fixture
def authenticated_lecturer_page(
    browser: Browser,
    browser_context_args: dict,
    lecturer_storage_state: str,
) -> Generator[Page, None, None]:
    """
    Vytvoří stránku předpřihlášeného lektora ze session storage_state bez opakovaného UI loginu.
    Určeno výhradně pro read-only / ne-mutující testy (nevolat logout ani neměnit profil).
    """
    context_args = {**browser_context_args, "storage_state": lecturer_storage_state}
    context = browser.new_context(**context_args)
    page = context.new_page()
    try:
        yield page
    finally:
        context.close()
