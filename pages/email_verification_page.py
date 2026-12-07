import re
from playwright.sync_api import Page, Locator
from pages.base_page import BasePage
from config.settings import settings


class EmailVerificationPage(BasePage):
    """Page Object reprezentující stránku pro ověření e-mailu a výzvu k ověření."""

    VERIFY_URL = f"{settings.BASE_URL}/overeni-emailu"
    PROMPT_URL = f"{settings.BASE_URL}/email/verify"

    def __init__(self, page: Page):
        super().__init__(page)
        self.container: Locator = self.page_container
        self.resend_button: Locator = page.get_by_role(
            "button",
            name=re.compile(r"znovu odeslat|odeslat", re.IGNORECASE),
        )

    def open_verification_link(self, token: str = None):
        """Otevře verifikační odkaz s tokenem."""
        url = self.VERIFY_URL
        if token:
            url += f"?token={token}"
        self.navigate_to(url)
        return self

    def open_verification_with_query(self, query: str = ""):
        """Otevře verifikační odkaz se zadaným query řetězcem."""
        url = f"{self.VERIFY_URL}?{query}" if query else self.VERIFY_URL
        self.navigate_to(url)
        return self

    def open_prompt(self):
        """Otevře stránku s výzvou k ověření e-mailu."""
        self.navigate_to(self.PROMPT_URL)
        return self

    def click_resend(self):
        """Klikne na tlačítko pro opětovné odeslání ověřovacího e-mailu."""
        self.resend_button.click()
        return self
