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
        self.ico_error: Locator = page.get_by_test_id("ico_error")
        self.phone_input: Locator = page.get_by_test_id("phone_input")
        self.phone_error: Locator = page.get_by_test_id("phone_error")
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

    def double_submit(self):
        """Provede rychlý dvojklik na tlačítko pro odeslání formuláře zápisu."""
        self.submit_button.dblclick()
        return self

    def find_single_slot_iteration(self, preferred_course_id: int = 1) -> tuple[int, int, int]:
        """
        Najde běh kurzu s přesně jedním posledním volným místem (N-1)/N.
        Nejprve hledá v preferovaném kurzu, poté v kurzech s kapacitou 1.
        Vrací trojici (course_id, iteration_id, capacity).
        """
        detail_resp = self.page.request.get(f"{settings.BASE_URL}/api/courses/{preferred_course_id}")
        detail = detail_resp.json()
        capacity = detail.get("capacity", 0)
        for iteration in detail.get("iterations", []):
            if capacity > 0 and iteration.get("users_count", 0) == capacity - 1:
                return preferred_course_id, iteration["id"], capacity

        courses_resp = self.page.request.get(f"{settings.BASE_URL}/api/courses")
        courses = courses_resp.json()
        single_cap_courses = [c for c in courses if c.get("capacity") == 1]
        for course in reversed(single_cap_courses[-40:]):
            cid = course["id"]
            c_detail = self.page.request.get(f"{settings.BASE_URL}/api/courses/{cid}").json()
            for iteration in c_detail.get("iterations", []):
                if iteration.get("users_count", 0) == 0:
                    return cid, iteration["id"], 1

        raise RuntimeError("Nebyl nalezen žádný běh kurzu s přesně jedním posledním volným místem.")
