from playwright.sync_api import Page, Locator
from pages.base_page import BasePage
from config.settings import settings


class EnrollmentPage(BasePage):
    """Page Object pro formulář nezávazného zápisu na běh kurzu."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.title: Locator = page.get_by_test_id("registration_title")
        self.form: Locator = page.get_by_test_id("registration_form")
        self.ico_input: Locator = page.get_by_test_id("ico_input")
        self.phone_input: Locator = page.get_by_test_id("phone_input")
        self.submit_button: Locator = page.get_by_test_id("registration_link")

    def get_url(self, iteration_id: int) -> str:
        """Vrátí URL adresu registračního formuláře pro konkrétní běh kurzu."""
        return f"{settings.BASE_URL}/courses/{iteration_id}/register"

    def open(self, iteration_id: int):
        """Otevře registrační formulář pro konkrétní běh (iteraci) kurzu."""
        self.navigate_to(self.get_url(iteration_id))
        return self

    def fill_enrollment_form(self, phone: str, ico: str = None):
        """Vyplní formulář zápisu na kurz."""
        if phone is not None:
            self.phone_input.fill(phone)
        if ico is not None:
            self.ico_input.fill(ico)
        return self

    def submit(self):
        """Odešle formulář pro zápis na kurz."""
        self.submit_button.click()
        return self
