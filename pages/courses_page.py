from collections import Counter
import re
from playwright.sync_api import Page, Locator
from pages.base_page import BasePage
from config.settings import settings


class CoursesPage(BasePage):
    """Page Object reprezentující stránku přehledu kurzů po přihlášení."""

    URL = f"{settings.BASE_URL}/courses"
    CREATE_URL = f"{settings.BASE_URL}/courses/create"

    def __init__(self, page: Page):
        super().__init__(page)
        # Nativní Playwright lokátory s řetězením kontejnerů přes get_by_test_id
        self.courses_section: Locator = page.get_by_test_id("courses_section")
        self.courses_header: Locator = page.get_by_test_id("courses_header")
        self.add_course_button: Locator = self.courses_header.get_by_test_id("registration_link")
        # Výzva k registraci pod katalogem pro nepřihlášeného návštěvníka
        self.guest_registration_prompt: Locator = self.courses_section.get_by_text("Máte zájem o naše kurzy?")
        self.guest_registration_link: Locator = self.courses_section.get_by_role("link", name="Zaregistrujte se zde")
        # Formulář pro tvorbu kurzu (lektorská práva)
        self.course_form: Locator = page.get_by_test_id("course_form")
        self.course_name_input: Locator = page.get_by_test_id("course_name_input")
        # Karty kurzů a jejich atributy (nativní get_by_test_id s regulárním výrazem)
        self.course_cards: Locator = page.get_by_test_id(re.compile(r"^course_"))
        self.course_card_items: Locator = page.get_by_test_id(re.compile(r"^course_\d+$"))
        self.primary_course_card: Locator = page.get_by_test_id("course_1")
        self.course_names: Locator = page.get_by_test_id("course_name")
        self.course_descriptions: Locator = page.get_by_test_id("course_description")
        self.course_prices: Locator = page.get_by_test_id("course_price")
        self.course_capacities: Locator = page.get_by_test_id("course_capacity")
        self.course_images: Locator = page.get_by_test_id("course_image")
        # Delegace na sdílenou komponentu Navbar
        self.logout_button: Locator = self.navbar.logout_button
        self.login_link: Locator = self.navbar.login_link
        self.courses_link: Locator = self.navbar.courses_link

    def open(self):
        """Otevře stránku kurzů přímo."""
        self.navigate_to(self.URL)
        return self

    def get_card_name(self, card: Locator) -> Locator:
        """Vrátí lokátor názvu kurzu v dané kartě."""
        return card.get_by_test_id("course_name")

    def get_card_description(self, card: Locator) -> Locator:
        """Vrátí lokátor popisu kurzu v dané kartě."""
        return card.get_by_test_id("course_description")

    def get_card_price(self, card: Locator) -> Locator:
        """Vrátí lokátor ceny kurzu v dané kartě."""
        return card.get_by_test_id("course_price")

    def get_card_capacity(self, card: Locator) -> Locator:
        """Vrátí lokátor kapacity kurzu v dané kartě."""
        return card.get_by_test_id("course_capacity")

    def get_card_image(self, card: Locator) -> Locator:
        """Vrátí lokátor obrázku kurzu v dané kartě."""
        return card.get_by_test_id("course_image")

    def is_logged_in(self) -> bool:
        """Ověří, zda je uživatel přihlášen podle přítomnosti tlačítka Odhlásit se."""
        return self.navbar.is_logged_in()

    def get_course_card(self, course_id: int = 1) -> Locator:
        """Vrátí lokátor konkrétní karty kurzu podle ID (bez použití indexu)."""
        return self.page.get_by_test_id(f"course_{course_id}")

    def get_course_card_by_name(self, course_name: str) -> Locator:
        """Vrátí lokátor karty kurzu podle unikátního názvu kurzu (bez indexů)."""
        return self.course_card_items.filter(has_text=course_name)

    def get_all_courses_api(self) -> list[dict]:
        """Načte seznam všech kurzů přes veřejné API katalogu."""
        response = self.page.request.get(f"{settings.BASE_URL}/api/courses")
        return response.json()

    def find_course_with_decimal_price(self) -> dict:
        """Vyhledá v katalogu aktivní kurz s unikátním názvem a nenulovou desetinnou cenou."""
        courses = self.get_all_courses_api()
        name_counts = Counter(c.get("name") for c in courses)
        for course in reversed(courses):
            price_str = str(course.get("price", ""))
            if (
                name_counts[course.get("name")] == 1
                and "." in price_str
                and not price_str.endswith(".00")
                and not price_str.endswith(".0")
            ):
                return course
        raise ValueError("V katalogu nebyl nalezen žádný unikátní kurz s desetinnou cenou.")

    def find_course_with_zero_price(self) -> dict:
        """Vyhledá v katalogu aktivní kurz s unikátním názvem a cenou 0 Kč."""
        courses = self.get_all_courses_api()
        name_counts = Counter(c.get("name") for c in courses)
        for course in reversed(courses):
            try:
                price_val = float(course.get("price"))
            except (TypeError, ValueError):
                continue
            if name_counts[course.get("name")] == 1 and price_val == 0.0:
                return course
        raise ValueError("V katalogu nebyl nalezen žádný unikátní kurz s cenou 0 Kč.")

    def find_course_id_by_name(self, course_name: str) -> int:
        """Vyhledá ID kurzu podle přesného názvu přes API katalogu."""
        courses = self.get_all_courses_api()
        for course in reversed(courses):
            if course.get("name") == course_name:
                return int(course["id"])
        raise ValueError(f"Kurz s názvem '{course_name}' nebyl nalezen v API katalogu.")

    def click_course_detail(self, card: Locator = None):
        """Rozklikne detail kurzu kliknutím na tlačítko 'Chci vidět více'."""
        target_card = card or self.primary_course_card
        target_card.get_by_role("button", name="Chci vidět více").click()
        return self

    def logout(self):
        """Klikne na tlačítko Odhlásit se v navigaci."""
        self.navbar.click_logout()
        return self
