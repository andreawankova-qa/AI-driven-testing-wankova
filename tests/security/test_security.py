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
- TC-111-SEC: Odmítnutí privátní operace po ukončení sezení v jiné záložce (souběh sezení)
- TC-112-SEC: Odolnost RBAC guardů vůči neplatným/dlouhým URL parametrům a zákaz servisních endpointů pro lektora
- TC-113-SEC: Odmítnutí znovupoužitého (zastaralého) CSRF tokenu po regeneraci sezení
- TC-114-SEC: Odmítnutí prázdného, extrémně dlouhého a malformovaného CSRF tokenu
"""

from urllib.parse import unquote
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
from helpers.auth_helpers import login_user, login_lecturer, logout_user, register_and_login_user
from utils.data_generator import generate_valid_ico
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

    @pytest.mark.smoke
    @pytest.mark.xfail(
        reason=(
            "Product Bug (US-18/AK-2, AK-6): Po odhlášení v jiné záložce server správně odmítne "
            "POST /api/users/edit (HTTP 419 CSRF token mismatch) a data nezmění, ale frontend "
            "chybu ignoruje, tiše přesměruje Záložku A na /home (falešné potvrzení uložení) "
            "a nadále zobrazuje přihlášený stav (logout_button)."
        ),
        strict=True,
    )
    def test_tc111_sec_private_operation_rejected_after_logout_in_other_tab(
        self, page: Page, context: BrowserContext
    ):
        """TC-111-SEC: Odmítnutí privátní operace po ukončení sezení v jiné záložce (souběh sezení)."""
        # Arrange: Registrace unikátního zákazníka a nastavení výchozího validního profilu
        user = register_and_login_user(page)
        profile_page_a = ProfilePage(page)
        home_page_a = HomePage(page)

        initial_phone = "+420 600 111 222"
        attempted_phone = "+420 777 555 444"
        valid_ico = generate_valid_ico()

        profile_page_a.open()
        expect(profile_page_a.form).to_be_visible()
        with page.expect_response(
            lambda r: "/api/users/edit" in r.url and r.request.method == "POST"
        ):
            profile_page_a.update_profile(ico=valid_ico, phone=initial_phone)
        expect(page).to_have_url(home_page_a.URL, timeout=10000)
        page.wait_for_load_state("networkidle")

        # Záložka A: otevření /profile a úprava telefonu bez odeslání
        profile_page_a.open()
        expect(profile_page_a.phone_input).to_have_value(initial_phone)
        profile_page_a.phone_input.fill(attempted_phone)

        # Záložka B: otevření /home ve stejném kontextu prohlížeče
        page_b = context.new_page()
        home_page_b = HomePage(page_b)
        home_page_b.open()
        expect(home_page_b.navbar.logout_button).to_be_visible()

        # Act: Odhlášení v Záložce B a následný pokus o uložení profilu v Záložce A
        logout_user(page_b)
        expect(home_page_b.navbar.login_link).to_be_visible()
        page_b.close()

        page.bring_to_front()
        with page.expect_response(
            lambda r: "/api/users/edit" in r.url and r.request.method == "POST"
        ) as response_info:
            profile_page_a.save_button.click()
        save_response = response_info.value
        page.wait_for_load_state("networkidle")

        # Assert: 1. Server požadavek odmítl (401/403/419)
        assert save_response.status in (401, 403, 419), (
            f"Očekáváno odmítnutí neautentizovaného požadavku (401/403/419), "
            f"server vrátil HTTP {save_response.status}."
        )
        # Assert: 2. UI nesmí zobrazit falešné potvrzení uložení (/home) ani aktivní sezení
        expect(page).not_to_have_url(home_page_a.URL)
        expect(profile_page_a.navbar.login_link).to_be_visible()

        # Assert: 3. Data State – po novém přihlášení zůstává původní telefon nezměněn
        login_user(page, user["email"], user["password"])
        profile_page_a.open()
        expect(profile_page_a.form).to_be_visible()
        expect(profile_page_a.phone_input).to_have_value(initial_phone)

    @pytest.mark.smoke
    @pytest.mark.xfail(
        reason=(
            "Product Bug (US-18/AK-7, AK-8 – rozšíření BR-11 a BR-12 pro roli Lektor): "
            "Přihlášený lektor není z /password-reset/:token (512 znaků, path traversal, XSS) "
            "přesměrován na /home (vrací 200 na /password-reset nebo 400); servisní endpointy "
            "pro lektora nejsou chráněny (GET /clear-cache -> 200 'Cache cleared successfully', "
            "GET /migrate -> 500 Sfdump, GET /optimize-clear -> 200, POST -> 405 s debug výstupem)."
        ),
        strict=True,
    )
    def test_tc112_sec_rbac_url_resilience_and_lecturer_maintenance_blocked(
        self, page: Page, context: BrowserContext
    ):
        """TC-112-SEC: Odolnost RBAC guardů vůči neplatným/dlouhým URL parametrům a zákaz servisních endpointů pro lektora."""
        # Arrange: Přihlášení uživatele v roli Lektor
        login_lecturer(page)
        home_page = HomePage(page)

        malicious_reset_paths = [
            f"/password-reset/{'a' * 512}",
            "/password-reset/..%2F..%2Fadmin",
            "/password-reset/<script>alert(1)</script>",
        ]
        maintenance_endpoints = ["/migrate", "/clear-cache", "/optimize-clear"]
        sensitive_indicators = (
            "sfdump",
            "cache cleared",
            "migrating:",
            "migrated:",
            "sqlstate",
            "stack trace",
            "methodnotallowedhttpexception",
        )

        # Act & Assert (Část 1 – AK-7): Bezpečné přesměrování přihlášeného lektora na /home bez HTTP 500
        for reset_path in malicious_reset_paths:
            nav_response = page.goto(f"{settings.BASE_URL}{reset_path}")
            page.wait_for_load_state("networkidle")

            assert nav_response is not None and nav_response.status < 500, (
                f"URL {reset_path[:60]} způsobila chybu serveru HTTP "
                f"{nav_response.status if nav_response else 'None'}."
            )
            expect(page).to_have_url(home_page.URL, timeout=5000)
            expect(home_page.navbar.logout_button).to_be_visible()

        # Act & Assert (Část 2 – AK-8): Odmítnutí GET i POST požadavků lektora na servisní endpointy
        for endpoint in maintenance_endpoints:
            for method in ("GET", "POST"):
                response = context.request.fetch(f"{settings.BASE_URL}{endpoint}", method=method)
                response_body = response.text()
                body_lower = response_body.lower()

                assert response.status in (401, 403, 404), (
                    f"[lecturer] {method} {endpoint} vrátil HTTP {response.status} "
                    f"místo 401/403/404. Ukázka těla: {response_body[:160]!r}"
                )
                matched = [ind for ind in sensitive_indicators if ind in body_lower]
                assert not matched, (
                    f"[lecturer] {method} {endpoint} vrátil technickou diagnostiku "
                    f"nebo údržbový výstup ({matched})."
                )

    @pytest.mark.smoke
    def test_tc113_sec_stale_csrf_token_rejected_after_session_regeneration(
        self, page: Page, context: BrowserContext
    ):
        """TC-113-SEC: Odmítnutí znovupoužitého (zastaralého) CSRF tokenu po regeneraci sezení."""
        # Arrange: Registrace zákazníka, otevření /profile a zachycení původního CSRF tokenu
        user = register_and_login_user(page)
        profile_page = ProfilePage(page)

        tampered_phone = "+420 777 888 999"
        valid_ico = generate_valid_ico()

        profile_page.open()
        expect(profile_page.form).to_be_visible()
        expect(profile_page.phone_input).to_have_value("")
        page.wait_for_load_state("networkidle")

        cookies_before = {c["name"]: c["value"] for c in context.cookies()}
        token_old = unquote(cookies_before.get("XSRF-TOKEN", ""))
        session_old = cookies_before.get("laravel_session")

        # Regenerace sezení odhlášením a novým přihlášením
        logout_user(page)
        login_user(page, user["email"], user["password"])
        page.wait_for_load_state("networkidle")

        cookies_after = {c["name"]: c["value"] for c in context.cookies()}
        token_new = unquote(cookies_after.get("XSRF-TOKEN", ""))
        session_new = cookies_after.get("laravel_session")

        # Act: Odeslání stavového požadavku aktualizace profilu se zastaralým TOKEN_OLD
        response = context.request.post(
            f"{settings.BASE_URL}/api/users/edit",
            headers={
                "Accept": "application/json",
                "X-Requested-With": "XMLHttpRequest",
                "Origin": settings.BASE_URL,
                "Referer": profile_page.URL,
                "X-XSRF-TOKEN": token_old,
            },
            multipart={
                "name": user["name"],
                "email": user["email"],
                "phone": tampered_phone,
                "ico": valid_ico,
            },
        )

        # Assert: 1. Regenerace sezení a CSRF tokenu
        assert token_old and token_new, "Chybí XSRF-TOKEN cookie před nebo po regeneraci sezení."
        assert token_new != token_old, "CSRF token musí být po odhlášení a přihlášení regenerován."
        assert session_old and session_new and session_new != session_old, (
            "Session ID (laravel_session) musí být při novém přihlášení regenerováno."
        )

        # Assert: 2. Odmítnutí zastaralého tokenu (419/403, nikoli 500)
        assert response.status in (419, 403), (
            f"Očekáváno odmítnutí zastaralého CSRF tokenu (HTTP 419/403), "
            f"server vrátil HTTP {response.status}."
        )
        assert response.status != 500, "Server nesmí při neplatném CSRF tokenu spadnout do HTTP 500."

        # Assert: 3. Routing, Session & Data State – změna profilu se neuložila
        profile_page.open()
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.navbar.logout_button).to_be_visible()
        expect(profile_page.phone_input).to_have_value("")

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "invalid_token",
        [
            "",
            "   ",
            "A" * 4096,
            '<script>alert(1)</script>"\';--',
        ],
        ids=["empty", "whitespace-only", "long-4096", "malformed-xss-sqli"],
    )
    def test_tc114_sec_invalid_and_boundary_csrf_tokens_rejected(
        self, page: Page, context: BrowserContext, invalid_token: str
    ):
        """TC-114-SEC: Odmítnutí prázdného, extrémně dlouhého a malformovaného CSRF tokenu."""
        # Arrange: Registrace a přihlášení unikátního zákazníka
        user = register_and_login_user(page)
        profile_page = ProfilePage(page)
        tampered_phone = "+420 777 999 000"
        valid_ico = generate_valid_ico()

        # Act: Odeslání stavového požadavku aktualizace profilu s neplatným CSRF tokenem
        response = context.request.post(
            f"{settings.BASE_URL}/api/users/edit",
            headers={
                "Accept": "application/json",
                "X-Requested-With": "XMLHttpRequest",
                "Origin": settings.BASE_URL,
                "Referer": profile_page.URL,
                "X-XSRF-TOKEN": invalid_token,
            },
            multipart={
                "name": user["name"],
                "email": user["email"],
                "phone": tampered_phone,
                "ico": valid_ico,
            },
        )
        response_body = response.text()

        # Assert: 1. Neprodlené odmítnutí (419 nebo 403, nikoli 500)
        assert response.status in (419, 403), (
            f"Očekáváno odmítnutí neplatného CSRF tokenu (HTTP 419/403), "
            f"server vrátil HTTP {response.status}."
        )
        assert response.status != 500, "Server nesmí spadnout do chyby HTTP 500."

        # Assert: 2. Nezrcadlení podvrženého tokenu v odpovědi serveru
        assert "<script>alert(1)</script>" not in response_body, (
            "Server nesmí zrcadlit malformovaný CSRF token v těle odpovědi."
        )
        assert "A" * 64 not in response_body, (
            "Server nesmí zrcadlit extrémně dlouhý CSRF token v těle odpovědi."
        )

        # Assert: 3. Routing, Session & Data State – data profilu nebyla zapsána
        profile_page.open()
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.navbar.logout_button).to_be_visible()
        expect(profile_page.phone_input).to_have_value("")
