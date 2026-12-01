"""
Page Object reprezentující chybovou stránku 404 (nenalezená URL adresa).
"""

import re
from typing import Optional
from playwright.sync_api import Page, Locator
from pages.base_page import BasePage
from config.settings import settings


class NotFoundPage(BasePage):
    """Page Object pro ověření ošetření neexistujících URL adres (404)."""

    NOT_FOUND_URL = f"{settings.BASE_URL}/neexistujici-stranka-404"
    NESTED_NOT_FOUND_URL = f"{settings.BASE_URL}/courses/999999/neexistuje"

    def __init__(self, page: Page):
        super().__init__(page)
        self.page_container: Locator = page.get_by_test_id("page_container")
        self.not_found_message: Locator = page.get_by_text(
            re.compile(r"404|nenalezen|neexistuj|not found", re.IGNORECASE)
        )
        self.return_link: Locator = page.get_by_role(
            "link",
            name=re.compile(r"kurz|zpět|domů|přehled|hlavní", re.IGNORECASE),
        )

    def open(self, path: str = "/neexistujici-stranka-404"):
        """Otevře neexistující URL cestu v rámci aplikace."""
        normalized_path = path if path.startswith("/") else f"/{path}"
        self.navigate_to(f"{settings.BASE_URL}{normalized_path}")
        return self

    def open_with_status(self, path: str) -> Optional[int]:
        """Otevře zadanou URL cestu a vrátí HTTP stavový kód hlavní odpovědi."""
        normalized_path = path if path.startswith("/") else f"/{path}"
        response = self.page.goto(f"{settings.BASE_URL}{normalized_path}", wait_until="networkidle")
        return response.status if response is not None else None

    def has_horizontal_overflow(self) -> bool:
        """Ověří, zda obsah stránky nepřetéká horizontálně za šířku viewportu."""
        return bool(
            self.page.evaluate(
                "() => document.documentElement.scrollWidth > window.innerWidth + 1"
            )
        )

    def has_injected_xss_elements(self) -> bool:
        """Zkontroluje, zda DOM obsahuje aktivní injektovaný XSS prvek z URL payloadu."""
        return bool(
            self.page.evaluate(
                """() => {
                    const hasOnerrorImg = Boolean(document.querySelector('img[onerror]'));
                    const hasAlertScript = Array.from(document.querySelectorAll('script')).some(
                        (el) => (el.textContent || '').includes('alert(1)')
                    );
                    return hasOnerrorImg || hasAlertScript;
                }"""
            )
        )

    def click_return_link(self):
        """Klikne na návratový odkaz zpět do aplikace."""
        self.return_link.click()
        return self
