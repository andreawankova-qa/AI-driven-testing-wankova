"""
Globální Pytest fixtures pro automatizovanou sadu testů.
Všechny hodnoty jsou dynamicky napojeny na centrální konfiguraci config/settings.py.
Obsahuje také xdist-safe session-scoped storage_state fixtures pro rychlé read-only testy.
"""

import fcntl
import os
from pathlib import Path
from typing import Callable, Generator
import pytest
from playwright.sync_api import Browser, Page
from config.settings import settings
from helpers.auth_helpers import login_lecturer, login_user


def _get_or_create_shared_storage_state(
    browser: Browser,
    browser_context_args: dict,
    tmp_path_factory: pytest.TempPathFactory,
    worker_id: str,
    filename: str,
    login_fn: Callable[[Page], None],
) -> str:
    """
    Vytvoří nebo znovupoužije sdílený storage_state napříč všemi pytest-xdist workery.
    Díky zámku (fcntl.flock) se každý sdílený účet přihlásí pouze 1× za celý běh,
    čímž eliminuje paralelní rate-limiting kolize na POST /login.
    """
    base_tmp = tmp_path_factory.getbasetemp()
    shared_dir = (base_tmp.parent if worker_id != "master" else base_tmp) / "shared_auth_state"
    shared_dir.mkdir(parents=True, exist_ok=True)

    state_path = shared_dir / filename
    lock_path = shared_dir / f"{filename}.lock"

    with open(lock_path, "w", encoding="utf-8") as lock_file:
        fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
        try:
            if not state_path.exists():
                tmp_state = shared_dir / f"{filename}.{os.getpid()}.tmp"
                context = browser.new_context(**browser_context_args)
                try:
                    temp_page = context.new_page()
                    login_fn(temp_page)
                    context.storage_state(path=str(tmp_state))
                finally:
                    context.close()
                os.replace(tmp_state, state_path)
        finally:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)

    return str(state_path)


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
    worker_id: str,
    test_user: dict,
) -> str:
    """
    Přihlásí standardního zákazníka 1× za celý běh (sdíleno přes lock mezi xdist workery).
    """
    return _get_or_create_shared_storage_state(
        browser=browser,
        browser_context_args=browser_context_args,
        tmp_path_factory=tmp_path_factory,
        worker_id=worker_id,
        filename="customer_storage_state.json",
        login_fn=lambda p: login_user(p, test_user["email"], test_user["password"]),
    )


@pytest.fixture(scope="session")
def lecturer_storage_state(
    browser: Browser,
    browser_context_args: dict,
    tmp_path_factory: pytest.TempPathFactory,
    worker_id: str,
) -> str:
    """
    Přihlásí lektora 1× za celý běh (sdíleno přes lock mezi xdist workery).
    """
    return _get_or_create_shared_storage_state(
        browser=browser,
        browser_context_args=browser_context_args,
        tmp_path_factory=tmp_path_factory,
        worker_id=worker_id,
        filename="lecturer_storage_state.json",
        login_fn=lambda p: login_lecturer(p),
    )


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
