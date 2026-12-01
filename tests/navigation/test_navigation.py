"""
Automatizované E2E testy pro navigaci a propojení stránek (Navigation & Linking).
=================================================================================
Architektura testů:
- Framework: Pytest + Playwright
- Vzor: Page Object Model (POM)
- Markery: @pytest.mark.navigation, @pytest.mark.smoke, @pytest.mark.regression
"""

import re
import pytest
from playwright.sync_api import Page, expect
from helpers.auth_helpers import login_user, login_lecturer, logout_user
from pages.course_detail_page import CourseDetailPage
from pages.courses_page import CoursesPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_courses_page import MyCoursesPage
from pages.not_found_page import NotFoundPage
from pages.profile_page import ProfilePage
from pages.register_page import RegisterPage
from utils.data_generator import generate_random_user


@pytest.mark.navigation
class TestNavigation:
    """Testovací sada pro navigaci, přechody mezi formuláři, 404 a titulky stránek."""

    @pytest.mark.smoke
    def test_tc01_nav_login_from_courses_navigation(self, page: Page, test_user: dict):
        """TC-01-NAV: Integrační test – přechod z přehledu kurzů na přihlášení a návrat zpět."""
        # Arrange
        courses_page = CoursesPage(page)
        login_page = LoginPage(page)

        # Act
        courses_page.open()
        courses_page.login_link.click()

        # Assert
        expect(page).to_have_url(login_page.URL)

        # Act
        login_page.login(test_user["email"], test_user["password"])

        # Assert
        expect(page).to_have_url(courses_page.URL)
        expect(courses_page.logout_button).to_be_visible()

    @pytest.mark.smoke
    def test_tc03_nav_register_page_login_link_returns_to_login(self, page: Page):
        """TC-03-NAV: Návratový odkaz 'Přihlásit se' z registrační stránky zpět na přihlášení (/register -> /login)."""
        # Arrange
        register_page = RegisterPage(page)
        login_page = LoginPage(page)

        # Act
        register_page.open()
        expect(register_page.login_link).to_be_visible()
        register_page.login_link.click()

        # Assert
        expect(page).to_have_url(login_page.URL)
        expect(login_page.login_button).to_be_visible()

    @pytest.mark.smoke
    def test_tc59_nav_kitner_external_link_display_and_redirect(self, page: Page, test_user: dict):
        """TC-59-NAV: Zobrazení a přesměrování externího odkazu 'Kitner' v horní navigaci (US-20)."""
        # Arrange
        courses_page = CoursesPage(page)
        login_page = LoginPage(page)
        home_page = HomePage(page)
        profile_page = ProfilePage(page)
        expected_kitner_url = courses_page.navbar.KITNER_URL

        # Act & Assert – nepřihlášený návštěvník (/courses, /login)
        courses_page.open()
        expect(courses_page.navbar.kitner_link).to_be_visible()
        expect(courses_page.navbar.kitner_link).to_have_text("Kitner")
        expect(courses_page.navbar.kitner_link).to_have_attribute("href", expected_kitner_url)

        login_page.open()
        expect(login_page.navbar.kitner_link).to_be_visible()
        expect(login_page.navbar.kitner_link).to_have_text("Kitner")
        expect(login_page.navbar.kitner_link).to_have_attribute("href", expected_kitner_url)

        # Act & Assert – přihlášený zákazník (/home, /courses, /profile)
        login_user(page, test_user["email"], test_user["password"])
        for customer_page in (home_page, courses_page, profile_page):
            customer_page.open()
            expect(customer_page.navbar.logout_button).to_be_visible()
            expect(customer_page.navbar.kitner_link).to_be_visible()
            expect(customer_page.navbar.kitner_link).to_have_text("Kitner")
            expect(customer_page.navbar.kitner_link).to_have_attribute("href", expected_kitner_url)

        # Act & Assert – odhlášení a přihlášení lektora + přesměrování na externí web
        logout_user(page)
        login_lecturer(page)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(courses_page.navbar.kitner_link).to_be_visible()
        expect(courses_page.navbar.kitner_link).to_have_text("Kitner")
        expect(courses_page.navbar.kitner_link).to_have_attribute("href", expected_kitner_url)

        courses_page.navbar.click_kitner()
        expect(page).to_have_url(expected_kitner_url, timeout=15000)

    @pytest.mark.regression
    @pytest.mark.xfail(
        strict=True,
        reason=(
            "BR-13 – Product Bug (US-20/US-23): Na neexistující URL (/neexistujici-stranka-kitner) "
            "se nevykresluje horní navigace ani brandový odkaz 'Kitner' (prázdný page_container)."
        ),
    )
    def test_tc60_nav_kitner_link_stability_in_error_and_session_transitions(
        self, page: Page, test_user: dict
    ):
        """TC-60-NAV: Stabilita odkazu 'Kitner' v chybových a přechodových stavech sezení (US-20)."""
        # Arrange
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)
        not_found_page = NotFoundPage(page)
        invalid_user = generate_random_user()
        expected_kitner_url = login_page.navbar.KITNER_URL

        # Act & Assert 1 – chybový stav přihlášení
        login_page.open()
        login_page.login(invalid_user["email"], "spatneheslo")
        expect(page).to_have_url(login_page.URL)
        expect(login_page.email_error).to_be_visible()
        expect(login_page.navbar.kitner_link).to_be_visible()
        expect(login_page.navbar.kitner_link).to_have_attribute("href", expected_kitner_url)

        # Act & Assert 2 – přihlášení a okamžité odhlášení
        login_user(page, test_user["email"], test_user["password"])
        logout_user(page)
        expect(courses_page.navbar.login_link).to_be_visible()
        expect(courses_page.navbar.kitner_link).to_be_visible()
        expect(courses_page.navbar.kitner_link).to_have_attribute("href", expected_kitner_url)

        # Act & Assert 3 – chybový stav 404 a kliknutí na odkaz Kitner
        not_found_page.open("/neexistujici-stranka-kitner")
        expect(not_found_page.navbar.kitner_link).to_be_visible()
        expect(not_found_page.navbar.kitner_link).to_have_attribute("href", expected_kitner_url)
        not_found_page.navbar.click_kitner()
        expect(page).to_have_url(expected_kitner_url, timeout=15000)

    @pytest.mark.smoke
    @pytest.mark.parametrize(
        "link_attr, expected_page_class, target_element_attr",
        [
            ("forgot_password_link", ForgotPasswordPage, "submit_button"),
            ("register_link", RegisterPage, "register_form"),
        ],
        ids=["to-forgot-password", "to-register"],
    )
    def test_tc61_nav_login_form_footer_links(
        self, page: Page, link_attr: str, expected_page_class, target_element_attr: str
    ):
        """TC-61-NAV: Přímé odkazy na obnovu hesla a registraci z přihlašovací stránky (US-21)."""
        # Arrange
        login_page = LoginPage(page)
        target_page = expected_page_class(page)

        # Act
        login_page.open()
        expect(login_page.forgot_password_link).to_be_visible()
        expect(login_page.register_link).to_be_visible()

        link = getattr(login_page, link_attr)
        link.click()

        # Assert – routing i vykreslení cílového formuláře
        expect(page).to_have_url(target_page.URL)
        expect(getattr(target_page, target_element_attr)).to_be_visible()
        expect(target_page.email_input).to_be_visible()

    @pytest.mark.regression
    def test_tc62_nav_login_links_functional_after_validation_error(self, page: Page):
        """TC-62-NAV: Funkčnost odkazů na registraci a obnovu hesla po validační chybě přihlášení (US-21)."""
        # Arrange
        login_page = LoginPage(page)
        forgot_password_page = ForgotPasswordPage(page)
        register_page = RegisterPage(page)
        invalid_user = generate_random_user()

        # Act 1 – vyvolání autentizační chyby a přechod na obnovu hesla
        login_page.open()
        login_page.login(invalid_user["email"], "neplatneheslo")

        # Assert 1 – chyba zobrazena, oba odkazy zůstávají aktivní a přechod funguje
        expect(page).to_have_url(login_page.URL)
        expect(login_page.email_error).to_be_visible()
        expect(login_page.forgot_password_link).to_be_visible()
        expect(login_page.register_link).to_be_visible()

        login_page.forgot_password_link.click()
        expect(page).to_have_url(forgot_password_page.URL)
        expect(forgot_password_page.email_input).to_be_visible()
        expect(forgot_password_page.submit_button).to_be_visible()

        # Act 2 – návrat na /login, vyvolání validační chyby a přechod na registraci
        login_page.open()
        login_page.click_login()

        # Assert 2 – chyba zobrazena a odkaz na registraci otevře registrační formulář
        expect(page).to_have_url(login_page.URL)
        expect(login_page.email_error).to_be_visible()
        expect(login_page.register_link).to_be_visible()

        login_page.click_register_link()
        expect(page).to_have_url(register_page.URL)
        expect(register_page.register_form).to_be_visible()
        expect(register_page.register_button).to_be_visible()

    @pytest.mark.regression
    @pytest.mark.xfail(
        strict=True,
        reason=(
            "BR-13 – Product Bug (US-23): Neexistující URL zobrazuje prázdnou stránku "
            "(prázdný page_container) bez hlášky 404 a bez odkazu pro návrat do aplikace."
        ),
    )
    def test_tc65_nav_not_found_404_and_return_to_app(self, page: Page, test_user: dict):
        """TC-65-NAV: Ošetření neexistující adresy (404) a návrat zpět do aplikace (US-23)."""
        # Arrange
        not_found_page = NotFoundPage(page)
        courses_page = CoursesPage(page)

        # Act & Assert 1 – nepřihlášený návštěvník
        not_found_page.open("/neexistujici-stranka-404")
        expect(not_found_page.not_found_message).to_be_visible()
        expect(not_found_page.return_link).to_be_visible()

        not_found_page.click_return_link()
        expect(page).to_have_url(re.compile(r".*/(courses|home)/?$"))
        expect(courses_page.navbar.container).to_be_visible()

        # Act & Assert 2 – přihlášený uživatel
        login_user(page, test_user["email"], test_user["password"])
        not_found_page.open("/courses/999999/neexistuje")
        expect(not_found_page.not_found_message).to_be_visible()
        expect(not_found_page.return_link).to_be_visible()

        not_found_page.click_return_link()
        expect(page).to_have_url(re.compile(r".*/(courses|home)/?$"))
        expect(courses_page.navbar.logout_button).to_be_visible()

    @pytest.mark.regression
    @pytest.mark.xfail(
        strict=True,
        reason=(
            "BR-14 – Product Bug (US-26): Aplikace používá rozdílné titulky podle stránky "
            "(např. 'Testování - Přehled kurzů') místo jednotného titulku 'Testování'."
        ),
    )
    def test_tc71_nav_consistent_browser_tab_title_across_pages(self, page: Page, test_user: dict):
        """TC-71-NAV: Jednotný a konzistentní titulek záložky 'Testování' napříč stránkami (US-26)."""
        # Arrange
        expected_title = "Testování"
        courses_page = CoursesPage(page)
        course_detail_page = CourseDetailPage(page)
        login_page = LoginPage(page)
        register_page = RegisterPage(page)
        forgot_password_page = ForgotPasswordPage(page)
        home_page = HomePage(page)
        my_courses_page = MyCoursesPage(page)
        profile_page = ProfilePage(page)

        # Act & Assert 1 – nepřihlášený návštěvník
        for guest_page in (
            courses_page,
            course_detail_page,
            login_page,
            register_page,
            forgot_password_page,
        ):
            guest_page.open()
            expect(guest_page.navbar.container).to_be_visible()
            expect(page).to_have_title(expected_title)

        # Act & Assert 2 – přihlášený zákazník
        login_user(page, test_user["email"], test_user["password"])
        for customer_page in (home_page, courses_page, my_courses_page, profile_page):
            customer_page.open()
            expect(customer_page.navbar.logout_button).to_be_visible()
            expect(page).to_have_title(expected_title)

        # Act & Assert 3 – přihlášený lektor
        logout_user(page)
        login_lecturer(page)
        for lecturer_page in (home_page, courses_page, profile_page):
            lecturer_page.open()
            expect(lecturer_page.navbar.logout_button).to_be_visible()
            expect(page).to_have_title(expected_title)

    @pytest.mark.regression
    @pytest.mark.xfail(
        strict=True,
        reason=(
            "BR-14 – Product Bug (US-26): Titulek záložky není jednotný 'Testování' po reloadu "
            "('Testování - Přehled kurzů'), po chybě loginu ani na 404 (zobrazuje 'Document')."
        ),
    )
    def test_tc72_nav_consistent_tab_title_after_reload_and_error_states(self, page: Page):
        """TC-72-NAV: Konzistence titulku záložky 'Testování' po obnovení stránky a v chybových stavech (US-26)."""
        # Arrange
        expected_title = "Testování"
        courses_page = CoursesPage(page)
        login_page = LoginPage(page)
        not_found_page = NotFoundPage(page)
        invalid_user = generate_random_user()

        # Act & Assert 1 – tvrdé obnovení stránky (F5 / reload)
        courses_page.open()
        expect(courses_page.courses_header).to_be_visible()
        page.reload(wait_until="networkidle")
        expect(courses_page.courses_header).to_be_visible()
        expect(page).to_have_title(expected_title)

        # Act & Assert 2 – validační / autentizační chyba na /login
        login_page.open()
        login_page.login(invalid_user["email"], "neplatneheslo")
        expect(login_page.email_error).to_be_visible()
        expect(page).to_have_title(expected_title)

        # Act & Assert 3 – chybový stav 404
        not_found_page.open("/neexistujici-titulek-404")
        expect(page).to_have_title(expected_title)

    @pytest.mark.regression
    @pytest.mark.xfail(
        strict=True,
        reason=(
            "BR-13 – Product Bug (US-23/TC-116-NAV): Na mezerové (/%20%20%20) i extrémně dlouhé (1000 znaků) "
            "neexistující URL zobrazuje aplikace prázdnou stránku bez hlášky 404 a bez návratového odkazu."
        ),
    )
    def test_tc116_nav_not_found_404_on_whitespace_and_extreme_long_url(self, page: Page):
        """TC-116-NAV: Ošetření extrémně dlouhé a mezerové neexistující URL cesty (404 – BVA)."""
        # Arrange
        not_found_page = NotFoundPage(page)
        courses_page = CoursesPage(page)
        whitespace_path = "/%20%20%20"
        long_path = "/" + ("a" * 1000)

        # Act & Assert 1 – cesta z enkódovaných mezer /%20%20%20
        status_whitespace = not_found_page.open_with_status(whitespace_path)
        assert status_whitespace is not None and status_whitespace < 500, (
            f"Aplikace vrátila neočekávaný HTTP status {status_whitespace} pro cestu '{whitespace_path}'."
        )
        expect(not_found_page.not_found_message).to_be_visible()
        expect(not_found_page.return_link).to_be_visible()

        # Act & Assert 2 – extrémně dlouhá cesta (1000 znaků), layout bez přetečení a návrat do katalogu
        status_long = not_found_page.open_with_status(long_path)
        assert status_long is not None and status_long < 500, (
            f"Aplikace vrátila neočekávaný HTTP status {status_long} pro extrémně dlouhou URL cestu."
        )
        expect(not_found_page.not_found_message).to_be_visible()
        expect(not_found_page.return_link).to_be_visible()
        assert not not_found_page.has_horizontal_overflow(), (
            "Layout stránky 404 způsobuje horizontální přetečení při extrémně dlouhé URL cestě."
        )

        not_found_page.click_return_link()
        expect(page).to_have_url(re.compile(r".*/(courses|home)/?$"))
        expect(courses_page.navbar.container).to_be_visible()

    @pytest.mark.regression
    @pytest.mark.xfail(
        strict=True,
        reason=(
            "BR-13 – Product Bug (US-23/TC-117-NAV): Na neplatných ID (/courses/abc, -1, 0) i neexistujících "
            "URL s XSS payloadem zobrazuje aplikace prázdnou stránku bez hlášky 404 a bez návratového odkazu."
        ),
    )
    def test_tc117_nav_invalid_course_id_and_xss_payload_in_url_404(self, page: Page):
        """TC-117-NAV: Neplatný formát ID v URL a speciální znaky / XSS payload v neexistující adrese."""
        # Arrange
        not_found_page = NotFoundPage(page)
        courses_page = CoursesPage(page)
        dialogs: list[tuple[str, str]] = []
        page.on("dialog", lambda d: (dialogs.append((d.type, d.message)), d.accept()))

        invalid_id_paths = ("/courses/abc", "/courses/-1", "/courses/0")
        xss_paths = (
            "/%3Cscript%3Ealert(1)%3C/script%3E",
            "/kurzy/%22%3E%3Cimg%20src=x%20onerror=alert(1)%3E",
        )

        # Act & Assert 1 – neplatné formáty ID kurzu (/courses/abc, /courses/-1, /courses/0)
        for path in invalid_id_paths:
            status = not_found_page.open_with_status(path)
            assert status is not None and status < 500, (
                f"Aplikace vrátila chybu serveru HTTP {status} pro neplatné ID v URL '{path}'."
            )
            expect(not_found_page.not_found_message).to_be_visible()
            expect(not_found_page.return_link).to_be_visible()

        # Act & Assert 2 – enkódované XSS payloady v URL bez spuštění JS a s korektní 404
        for xss_path in xss_paths:
            status = not_found_page.open_with_status(xss_path)
            assert status is not None and status < 500, (
                f"Aplikace vrátila chybu serveru HTTP {status} pro XSS URL '{xss_path}'."
            )
            assert not dialogs, f"Reflected XSS! Spustil se nativní dialog pro '{xss_path}': {dialogs}"
            assert not not_found_page.has_injected_xss_elements(), (
                f"V DOM byl nalezen aktivní XSS prvek po otevření '{xss_path}'."
            )
            expect(not_found_page.not_found_message).to_be_visible()
            expect(not_found_page.return_link).to_be_visible()

        # Act & Assert 3 – návrat zpět do aplikace z 404
        not_found_page.click_return_link()
        expect(page).to_have_url(re.compile(r".*/(courses|home)/?$"))
        expect(courses_page.navbar.container).to_be_visible()
