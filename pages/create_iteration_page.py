import re
from playwright.sync_api import Page, Locator
from pages.base_page import BasePage
from config.settings import settings


class CreateIterationPage(BasePage):
    """Page Object pro formulář vypsání nového termínu (iterace) kurzu lektorem (/courses/:id/create-iteration)."""

    URL_PATTERN = re.compile(r".*/courses/\d+/create-iteration")

    def __init__(self, page: Page):
        super().__init__(page)
        self.form: Locator = page.get_by_test_id("course_iteration_form")
        self.start_input: Locator = page.get_by_test_id("course_start_input")
        self.end_input: Locator = page.get_by_test_id("course_end_input")
        self.day_select: Locator = page.get_by_test_id("course_day_select")
        self.time_input: Locator = page.get_by_test_id("course_time_input")
        self.location_input: Locator = page.get_by_test_id("course_location_input")
        self.submit_button: Locator = self.form.get_by_test_id("registration_link")
        self.validation_message: Locator = self.form.get_by_text(
            re.compile(
                r"povinn|chyba|neplatn|valid|datum|čas|délk|duplicit|existuj",
                re.IGNORECASE,
            )
        )

    def open(self, course_id: int = 1):
        """Otevře stránku vytvoření termínu pro daný kurz."""
        self.navigate_to(f"{settings.BASE_URL}/courses/{course_id}/create-iteration")
        return self

    def fill_iteration_form(
        self,
        start_date: str = None,
        end_date: str = None,
        day: str = None,
        time: str = None,
        location: str = None
    ):
        """Vyplní formulář pro vypsání nového termínu kurzu."""
        if start_date is not None:
            self.start_input.fill(start_date)
        if end_date is not None:
            self.end_input.fill(end_date)
        if day is not None:
            self.day_select.select_option(day)
        if time is not None:
            self.time_input.fill(time)
        if location is not None:
            self.location_input.fill(location)
        return self

    def fill_raw_invalid_schedule(self, start_date: str, end_date: str, time: str):
        """Nastaví do polí data/času surové neplatné hodnoty (i u nativních input[type=date/time])."""
        for locator, value in (
            (self.start_input, start_date),
            (self.end_input, end_date),
            (self.time_input, time),
        ):
            locator.evaluate(
                """(el, val) => {
                    el.type = 'text';
                    const setter = Object.getOwnPropertyDescriptor(
                        window.HTMLInputElement.prototype, 'value'
                    ).set;
                    setter.call(el, val);
                    el.dispatchEvent(new Event('input', { bubbles: true }));
                    el.dispatchEvent(new Event('change', { bubbles: true }));
                }""",
                value,
            )
        return self

    def submit(self):
        """Odešle formulář pro vypsání nového termínu."""
        self.submit_button.click()
        return self

    def double_click_submit(self):
        """Provede rychlý dvojklik na tlačítko odeslání formuláře nového termínu."""
        self.submit_button.dblclick()
        return self
