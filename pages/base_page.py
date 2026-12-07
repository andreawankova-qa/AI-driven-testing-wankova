import re
from playwright.sync_api import Page, Locator
from pages.components.navbar import NavbarComponent


class BasePage:
    """Základní třída pro Page Object Model (POM) obsahující společné metody pro práci se stránkou."""

    def __init__(self, page: Page):
        self.page = page
        self.last_response = None
        self.navbar = NavbarComponent(page)
        # Sdílený kořenový kontejner obsahu stránky
        self.page_container: Locator = page.get_by_test_id("page_container")
        # Sdílený indikátor načítání dat ze serveru (US-22)
        self.loading_indicator: Locator = page.get_by_text("Loading...", exact=True)
        # Sdílené lokátory uživatelské zpětné vazby a chyb komunikace se serverem (US-25)
        self.error_feedback: Locator = page.get_by_role("alert").or_(
            page.get_by_text(
                re.compile(
                    r"chyba při|chyba serveru|nepodařilo se|něco se pokazilo|zkuste.*znovu|selhal|nedostupn|error",
                    re.IGNORECASE,
                )
            )
        )
        self.success_feedback: Locator = page.get_by_role("status").or_(
            page.get_by_text(
                re.compile(
                    r"úspěšně|uloženo|aktualizováno|odesláno|zapsáno|potvrzeno",
                    re.IGNORECASE,
                )
            )
        )

    def navigate_to(self, url: str):
        """Přejde na zadanou URL adresu a počká na ustálení síťového provozu (SPA renderování)."""
        self.last_response = self.page.goto(url, wait_until="networkidle")

    def navigate_dom_loaded(self, url: str):
        """Přejde na zadanou URL bez čekání na networkidle (vhodné pro zachycení stavu Loading...)."""
        self.page.goto(url, wait_until="domcontentloaded")

    def has_horizontal_overflow(self) -> bool:
        """Vrátí True, pokud obsah stránky horizontálně přetéká šířku viewportu."""
        return bool(
            self.page.evaluate(
                "() => document.documentElement.scrollWidth > document.documentElement.clientWidth"
            )
        )
