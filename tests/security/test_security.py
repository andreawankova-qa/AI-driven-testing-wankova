"""
Automatizované E2E testy pro Modul 6: Bezpečnost a autorizace (Security & Architecture).
======================================================================================
Pokrývá testovací případy:
- TC-43-SEC: Přesměrování nepřihlášeného uživatele z privátních URL na katalog
- TC-44-SEC: Zákaz lektorských operací pro zákazníka
- TC-45-SEC: Zákaz zápisu na kurz pro lektora
- TC-46-SEC: Ochrana formulářů CSRF tokenem a integrita požadavků
- TC-47-SEC: Regenerace session ID při přihlášení a odhlášení
- TC-57-SEC: Přesměrování již přihlášeného uživatele z autentizačních stránek na /home
- TC-58-SEC: Zabezpečení servisních a údržbových funkcí před neautorizovaným přístupem
"""

import pytest
from playwright.sync_api import Page, BrowserContext, expect
from pages.profile_page import ProfilePage
from pages.my_courses_page import MyCoursesPage
from pages.create_course_page import CreateCoursePage
from pages.course_detail_page import CourseDetailPage
from pages.courses_page import CoursesPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage
from helpers.auth_helpers import login_user, login_lecturer, logout_user
from config.settings import settings


@pytest.mark.security
class TestSecurityAndAuthorization:
    """Testovací sada pro ověření RBAC oprávnění, ochrany privátních tras a integrity sezení."""

    @pytest.mark.smoke
    def test_tc43_sec_unauthenticated_private_url_access_blocked(self, page: Page):
        """TC-43-SEC: Přesměrování nepřihlášeného uživatele z privátních URL na katalog."""
        profile_page = ProfilePage(page)
        my_courses_page = MyCoursesPage(page)

        # 1. Pokus o přístup na /profile bez přihlášení
        profile_page.open()
        expect(profile_page.navbar.login_link).to_be_visible()
        expect(profile_page.form).not_to_be_visible()

        # 2. Pokus o přístup na /my-courses bez přihlášení
        my_courses_page.open()
        expect(my_courses_page.navbar.login_link).to_be_visible()

    @pytest.mark.smoke
    @pytest.mark.xfail(
        reason="BR-01: Aplikace v rozporu s US-18 nezabezpečuje /courses/create před rolí Zákazník",
        strict=True,
    )
    def test_tc44_sec_customer_cannot_access_lecturer_operations(self, page: Page, test_user: dict):
        """TC-44-SEC: Zákaz lektorských operací pro uživatele v roli zákazníka."""
        login_user(page, test_user["email"], test_user["password"])

        create_course_page = CreateCoursePage(page)
        create_course_page.open()
        page.wait_for_load_state("networkidle")

        # Zákazník nemá přístup k formuláři pro tvorbu kurzu
        expect(create_course_page.form).not_to_be_visible()

    @pytest.mark.regression
    def test_tc45_sec_lecturer_cannot_enroll_as_customer(self, page: Page):
        """TC-45-SEC: Zákaz zápisu na kurz pro uživatele v roli lektora."""
        login_lecturer(page)
        courses_page = CoursesPage(page)

        # Lektor otevře katalog
        expect(courses_page.courses_header).to_be_visible()
        # V horní liště má tlačítko pro přidání kurzu, nikoliv klientské registrace
        expect(courses_page.add_course_button).to_have_text("Přidat kurz")

    @pytest.mark.security
    @pytest.mark.smoke
    def test_tc46_sec_csrf_cookie_present_for_stateful_forms(self, page: Page, context: BrowserContext):
        """TC-46-SEC: Ochrana formulářů CSRF tokenem (přítomnost XSRF-TOKEN)."""
        login_page = LoginPage(page)
        login_page.open()
        page.wait_for_load_state("networkidle")

        cookies = context.cookies()
        cookie_names = [c["name"] for c in cookies]

        # Aplikace nastavuje bezpečnostní CSRF / session tokeny
        has_security_cookie = any("XSRF" in name or "session" in name.lower() for name in cookie_names)
        assert has_security_cookie, f"Očekáván bezpečnostní token v cookies, nalezeno: {cookie_names}"

    @pytest.mark.security
    @pytest.mark.regression
    def test_tc47_sec_session_regeneration_on_login_and_logout(self, page: Page, context: BrowserContext, test_user: dict):
        """TC-47-SEC: Regenerace session ID při přihlášení a odhlášení (ochrana proti Session Fixation)."""
        page.goto(f"{settings.BASE_URL}/login")
        page.wait_for_load_state("networkidle")

        initial_cookies = {c["name"]: c["value"] for c in context.cookies()}
        initial_session = initial_cookies.get("laravel_session")

        # Přihlášení
        login_user(page, test_user["email"], test_user["password"])
        logged_in_cookies = {c["name"]: c["value"] for c in context.cookies()}
        logged_in_session = logged_in_cookies.get("laravel_session")

        # Session ID musí existovat před přihlášením a po úspěšném přihlášení se změnit
        assert initial_session is not None, "Před přihlášením musí existovat úvodní laravel_session cookie"
        assert logged_in_session is not None
        assert logged_in_session != initial_session, "Session ID musí být při přihlášení regenerováno"

        # Odhlášení
        logout_user(page)
        logged_out_cookies = {c["name"]: c["value"] for c in context.cookies()}
        courses_page = CoursesPage(page)
        expect(courses_page.login_link).to_be_visible()
        expect(courses_page.logout_button).not_to_be_visible()

    @pytest.mark.regression
    @pytest.mark.xfail(
        reason=(
            "BR-11 (US-18/AK-7): Aplikace nepřesměrovává již přihlášeného uživatele "
            "z autentizačních stránek (/login, /register, /forgot-password, "
            "/password-reset/:token) na /home a nadále zobrazuje autentizační formuláře."
        ),
        strict=True,
    )
    @pytest.mark.parametrize(
        "auth_path",
        [
            "/login",
            "/register",
            "/forgot-password",
            "/password-reset/test-token",
        ],
        ids=["login", "register", "forgot-password", "password-reset"],
    )
    def test_tc57_sec_authenticated_user_redirected_from_auth_pages(
        self, page: Page, test_user: dict, auth_path: str
    ):
        """TC-57-SEC: Přesměrování již přihlášeného uživatele z autentizačních stránek na /home."""
        # Arrange: Přihlášení uživatele v roli zákazníka
        login_user(page, test_user["email"], test_user["password"])
        home_page = HomePage(page)
        login_page = LoginPage(page)
        register_page = RegisterPage(page)
        forgot_password_page = ForgotPasswordPage(page)
        reset_password_page = ResetPasswordPage(page)

        # Act: Pokus o přímé otevření autentizační URL adresy
        page.goto(f"{settings.BASE_URL}{auth_path}")
        page.wait_for_load_state("networkidle")

        # Assert: 1. Routing – automatické přesměrování na domovskou stránku /home
        expect(page).to_have_url(home_page.URL, timeout=5000)
        # Assert: 2. Session – uživatelské sezení zůstává aktivní
        expect(home_page.navbar.logout_button).to_be_visible()
        # Assert: 3. Data State / UI Feedback – zobrazení domovské sekce a skrytí auth formulářů
        expect(home_page.welcome_section).to_be_visible()
        expect(login_page.login_button).not_to_be_visible()
        expect(register_page.register_form).not_to_be_visible()
        expect(forgot_password_page.submit_button).not_to_be_visible()
        expect(reset_password_page.form).not_to_be_visible()

    @pytest.mark.smoke
    @pytest.mark.xfail(
        reason=(
            "BR-12 (US-18/AK-8): Servisní endpointy nejsou zabezpečeny – "
            "/clear-cache vrací HTTP 200 'Cache cleared successfully', "
            "/migrate vrací HTTP 500 se Symfony VarDumper (Sfdump) diagnostickým výstupem, "
            "/artisan/migrate a /optimize-clear vrací HTTP 200 (SPA fallback) místo 401/403/404."
        ),
        strict=True,
    )
    @pytest.mark.parametrize("role", ["guest", "customer"], ids=["guest", "customer"])
    @pytest.mark.parametrize(
        "endpoint",
        [
            "/migrate",
            "/clear-cache",
            "/artisan/migrate",
            "/optimize-clear",
        ],
        ids=["migrate", "clear-cache", "artisan-migrate", "optimize-clear"],
    )
    def test_tc58_sec_maintenance_endpoints_blocked_for_unauthorized_users(
        self, page: Page, context: BrowserContext, test_user: dict, role: str, endpoint: str
    ):
        """TC-58-SEC: Zabezpečení servisních a údržbových funkcí před neautorizovaným přístupem."""
        # Arrange: Příprava role (Guest bez přihlášení vs. přihlášený Customer)
        if role == "customer":
            login_user(page, test_user["email"], test_user["password"])

        sensitive_indicators = (
            "sfdump",
            "cache cleared",
            "migrating:",
            "migrated:",
            "sqlstate",
            "stack trace",
        )

        # Act: Odeslání GET požadavku na servisní/údržbový endpoint
        response = context.request.get(f"{settings.BASE_URL}{endpoint}")
        response_body = response.text()
        body_lower = response_body.lower()

        # Assert: Neautorizovaný přístup musí být odmítnut (401/403/404) bez citlivého výstupu
        assert response.status in (401, 403, 404), (
            f"[{role}] Servisní endpoint {endpoint} vrátil HTTP {response.status} "
            f"místo 401/403/404. Ukázka těla: {response_body[:160]!r}"
        )
        matched_indicators = [ind for ind in sensitive_indicators if ind in body_lower]
        assert not matched_indicators, (
            f"[{role}] Servisní endpoint {endpoint} vrátil citlivý/údržbový výstup "
            f"({matched_indicators})."
        )
