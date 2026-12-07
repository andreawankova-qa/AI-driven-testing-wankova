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
from pages.create_course_page import CreateCoursePage
from pages.create_iteration_page import CreateIterationPage
from pages.course_detail_page import CourseDetailPage
from pages.courses_page import CoursesPage
from pages.enrollment_page import EnrollmentPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.participants_page import ParticipantsPage
from pages.register_page import RegisterPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage
from helpers.auth_helpers import login_user, login_lecturer, logout_user, register_and_login_user
from utils.data_generator import generate_valid_ico
from config.settings import settings


@pytest.mark.security
class TestSecurityAndAuthorization:
    """Testovací sada pro ověření RBAC oprávnění, ochrany privátních tras a integrity sezení."""

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "protected_path",
        [
            pytest.param("/profile", id="profile", marks=pytest.mark.smoke),
            pytest.param("/my-courses", id="my-courses"),
            pytest.param("/home", id="home"),
            pytest.param("/courses/create", id="courses-create"),
            pytest.param("/courses/1/create-iteration", id="create-iteration"),
            pytest.param("/courses/1/participants", id="participants"),
            pytest.param("/courses/1/register", id="register"),
        ],
    )
    def test_tc43_sec_unauthenticated_private_url_access_blocked(
        self, page: Page, protected_path: str
    ):
        """TC-43-SEC: Přesměrování nepřihlášeného uživatele z privátních, zápisových a lektorských URL na katalog."""
        # Arrange: Příprava Page Objectů pro nepřihlášeného návštěvníka (Guest)
        courses_page = CoursesPage(page)
        profile_page = ProfilePage(page)
        create_course_page = CreateCoursePage(page)
        create_iter_page = CreateIterationPage(page)
        enrollment_page = EnrollmentPage(page)
        participants_page = ParticipantsPage(page)
        home_page = HomePage(page)

        # Act: Přímý pokus o otevření chráněné URL bez přihlášení
        page.goto(f"{settings.BASE_URL}{protected_path}")
        page.wait_for_load_state("networkidle")

        # Assert: 1. Routing – přesměrování zpět na veřejný katalog kurzů (/courses)
        expect(page).to_have_url(courses_page.URL)
        # Assert: 2. Session – uživatel zůstává nepřihlášený
        expect(courses_page.navbar.login_link).to_be_visible()
        expect(courses_page.navbar.logout_button).not_to_be_visible()
        # Assert: 3. Data State / UI Feedback – zobrazen veřejný katalog a skryty chráněné formuláře/tabulky
        expect(courses_page.courses_header).to_be_visible()
        expect(courses_page.guest_registration_prompt).to_be_visible()
        expect(profile_page.form).not_to_be_visible()
        expect(create_course_page.form).not_to_be_visible()
        expect(create_iter_page.form).not_to_be_visible()
        expect(enrollment_page.form).not_to_be_visible()
        expect(participants_page.table).not_to_be_visible()
        expect(home_page.welcome_section).not_to_be_visible()

    @pytest.mark.regression
    def test_tc43_sec_unauthenticated_enrollment_post_api_blocked(
        self, page: Page, context: BrowserContext
    ):
        """TC-43-SEC: Zákaz neautentizovaného zápisu na kurz přes POST API pro nepřihlášeného hosta."""
        # Arrange: Nepřihlášený návštěvník (Guest) otevře veřejný katalog a získá případný CSRF token
        courses_page = CoursesPage(page)
        enrollment_page = EnrollmentPage(page)
        courses_page.open()
        page.wait_for_load_state("networkidle")
        expect(page).to_have_url(courses_page.URL)
        expect(courses_page.navbar.login_link).to_be_visible()

        cookies = {c["name"]: c["value"] for c in context.cookies()}
        xsrf_token = unquote(cookies.get("XSRF-TOKEN", ""))
        headers = {
            "Accept": "application/json",
            "X-Requested-With": "XMLHttpRequest",
            "Origin": settings.BASE_URL,
            "Referer": enrollment_page.get_url(1),
        }
        if xsrf_token:
            headers["X-XSRF-TOKEN"] = xsrf_token

        # Act: Přímý neautentizovaný zápisový požadavek POST /api/courses/enroll/1
        enroll_response = context.request.post(
            f"{settings.BASE_URL}/api/courses/enroll/1",
            headers=headers,
            data={
                "ico": generate_valid_ico(),
                "phone": "+420 600 111 222",
            },
        )

        # Assert: Backend musí neautentizovaný zápis odmítnout (HTTP 401/403/419) a uživatel zůstává nepřihlášen
        assert enroll_response.status in (401, 403, 419), (
            "Očekáváno odmítnutí neautentizovaného POST /api/courses/enroll/1 (HTTP 401/403/419), "
            f"server vrátil HTTP {enroll_response.status}."
        )
        expect(page).to_have_url(courses_page.URL)
        expect(courses_page.navbar.login_link).to_be_visible()
        expect(courses_page.navbar.logout_button).not_to_be_visible()

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "lecturer_path",
        [
            pytest.param("/courses/create", id="courses-create", marks=pytest.mark.smoke),
            pytest.param("/courses/1/create-iteration", id="create-iteration"),
            pytest.param("/courses/1/participants", id="participants"),
        ],
    )
    def test_tc44_sec_customer_cannot_access_lecturer_operations(
        self, page: Page, test_user: dict, lecturer_path: str
    ):
        """TC-44-SEC: Zákaz lektorských UI tras pro uživatele v roli zákazníka."""
        # Arrange: Přihlášení uživatele v roli zákazníka
        login_user(page, test_user["email"], test_user["password"])
        courses_page = CoursesPage(page)
        create_course_page = CreateCoursePage(page)
        create_iter_page = CreateIterationPage(page)
        participants_page = ParticipantsPage(page)

        # Act: Přímé otevření lektorské URL jako zákazník
        page.goto(f"{settings.BASE_URL}{lecturer_path}")
        page.wait_for_load_state("networkidle")

        # Assert: 1. Routing – přesměrování na katalog kurzů
        expect(page).to_have_url(courses_page.URL)
        # Assert: 2. Session – zákaznické sezení zůstává aktivní
        expect(courses_page.navbar.logout_button).to_be_visible()
        # Assert: 3. Data State / UI Feedback – zobrazen katalog a lektorské formuláře/tabulka jsou skryty
        expect(courses_page.courses_header).to_be_visible()
        expect(create_course_page.form).not_to_be_visible()
        expect(create_iter_page.form).not_to_be_visible()
        expect(participants_page.table).not_to_be_visible()

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "api_path, referer_path, payload",
        [
            pytest.param(
                "/api/courses",
                "/courses/create",
                {
                    "name": "Neautorizovany kurz",
                    "description": "Pokus o vytvoreni kurzu zakaznikem",
                    "capacity": "10",
                    "price": "1000",
                },
                id="post-courses",
            ),
            pytest.param(
                "/api/courses/1/iterations",
                "/courses/1/create-iteration",
                {
                    "timeFrom": "2026-12-01",
                    "timeTo": "2026-12-05",
                    "dayOfWeek": "Úterý",
                    "time": "18:00",
                    "location": "Online",
                },
                id="post-course-iterations",
            ),
        ],
    )
    def test_tc44_sec_customer_cannot_call_lecturer_post_api(
        self,
        page: Page,
        context: BrowserContext,
        test_user: dict,
        api_path: str,
        referer_path: str,
        payload: dict,
    ):
        """TC-44-SEC: Zákaz lektorských POST API endpointů pro uživatele v roli zákazníka."""
        # Arrange: Přihlášení uživatele v roli zákazníka a získání CSRF tokenu
        courses_page = login_user(page, test_user["email"], test_user["password"])
        cookies = {c["name"]: c["value"] for c in context.cookies()}
        xsrf_token = unquote(cookies.get("XSRF-TOKEN", ""))

        # Act: Pokus o přímé volání lektorského POST API jako zákazník
        api_response = context.request.post(
            f"{settings.BASE_URL}{api_path}",
            headers={
                "Accept": "application/json",
                "X-Requested-With": "XMLHttpRequest",
                "Origin": settings.BASE_URL,
                "Referer": f"{settings.BASE_URL}{referer_path}",
                "X-XSRF-TOKEN": xsrf_token,
            },
            data=payload,
        )

        # Assert: Backend musí požadavek zákazníka odmítnout (HTTP 403) a zachovat relaci
        assert api_response.status == 403, (
            f"Očekáváno zamítnutí POST {api_path} pro zákazníka (HTTP 403), "
            f"server vrátil HTTP {api_response.status}."
        )
        expect(courses_page.navbar.logout_button).to_be_visible()

    @pytest.mark.regression
    def test_tc45_sec_lecturer_cannot_enroll_as_customer(self, page: Page, context: BrowserContext):
        """TC-45-SEC: Zákaz zápisu na kurz pro uživatele v roli lektora."""
        # Arrange: Přihlášení lektora a vyhledání vypsaného běhu kurzu
        login_lecturer(page)
        course_detail = CourseDetailPage(page, course_id=1)
        enrollment_page = EnrollmentPage(page)

        available_iterations = course_detail.get_available_iterations()
        iterations = available_iterations or course_detail.get_iterations()
        assert iterations, "Kurz neobsahuje žádné vypsané termíny pro ověření RBAC."
        target_iteration_id = iterations[0]["id"]

        # Act 1 (UI detail): Otevření detailu kurzu jako lektor
        course_detail.open()
        page.wait_for_load_state("networkidle")

        # Assert 1 (UI detail): Pozitivní ověření načtení detailu a absence možnosti zákaznického zápisu
        expect(page).to_have_url(course_detail.URL)
        expect(course_detail.navbar.logout_button).to_be_visible()
        expect(course_detail.heading).to_be_visible()
        expect(course_detail.runs_heading).to_be_visible()

        target_iteration = course_detail.get_iteration(target_iteration_id)
        expect(target_iteration).to_be_visible()
        # Lektor u běhu vidí akci pro správu účastníků ("Přihlášení"), nikoli zákaznickou "Nezávazná registrace"
        iteration_action_button = course_detail.get_iteration_enroll_button(target_iteration)
        expect(iteration_action_button).to_have_text("Přihlášení")
        expect(iteration_action_button).not_to_contain_text("Nezávazná registrace")

        # Act 2 (API): Pokus o přímý zápis lektora na běh přes POST /api/courses/enroll/:id
        cookies = {c["name"]: c["value"] for c in context.cookies()}
        xsrf_token = unquote(cookies.get("XSRF-TOKEN", ""))
        enroll_response = context.request.post(
            f"{settings.BASE_URL}/api/courses/enroll/{target_iteration_id}",
            headers={
                "Accept": "application/json",
                "X-Requested-With": "XMLHttpRequest",
                "Origin": settings.BASE_URL,
                "Referer": enrollment_page.get_url(target_iteration_id),
                "X-XSRF-TOKEN": xsrf_token,
            },
            data={
                "ico": generate_valid_ico(),
                "phone": "+420 600 111 222",
            },
        )

        # Assert 2 (API): Backend musí zápis lektora odmítnout (HTTP 403)
        assert enroll_response.status == 403, (
            f"Očekáváno zamítnutí POST /api/courses/enroll/{target_iteration_id} pro lektora (HTTP 403), "
            f"server vrátil HTTP {enroll_response.status}."
        )

        # Act 3 (UI přímý přístup): Přímá navigace lektora na /courses/:id/register
        enrollment_page.open(target_iteration_id)
        page.wait_for_load_state("networkidle")

        # Assert 3 (UI přímý přístup): Pozitivní ustálení session a blokace registračního formuláře
        expect(enrollment_page.navbar.logout_button).to_be_visible()
        expect(page).not_to_have_url(enrollment_page.get_url(target_iteration_id))
        expect(enrollment_page.form).not_to_be_visible()

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "role, api_path, referer_path",
        [
            pytest.param("customer", "/api/users/edit", "/profile", id="users-edit", marks=pytest.mark.smoke),
            pytest.param("customer", "/api/courses/enroll/1", "/courses/1/register", id="courses-enroll"),
            pytest.param("lecturer", "/api/courses", "/courses/create", id="courses-create"),
        ],
    )
    def test_tc46_sec_csrf_cookie_present_for_stateful_forms(
        self,
        page: Page,
        context: BrowserContext,
        test_user: dict,
        role: str,
        api_path: str,
        referer_path: str,
    ):
        """TC-46-SEC: Ochrana formulářů CSRF tokenem (XSRF-TOKEN cookie a odmítnutí neplatného POST)."""
        # Arrange 1: Otevření přihlašovacího formuláře a ověření XSRF-TOKEN cookie
        login_page = LoginPage(page)
        login_page.open()
        page.wait_for_load_state("networkidle")
        expect(page).to_have_url(login_page.URL)
        expect(login_page.login_button).to_be_visible()

        cookies = {c["name"]: c["value"] for c in context.cookies()}
        xsrf_token = cookies.get("XSRF-TOKEN")
        assert xsrf_token is not None and xsrf_token.strip() != "", (
            f"Očekávána neprázdná XSRF-TOKEN cookie, nalezené cookies: {list(cookies.keys())}"
        )

        # Arrange 2: Přihlášení oprávněné role pro daný stavový endpoint a sestavení payloadu
        if role == "lecturer":
            courses_page = login_lecturer(page)
            payload = {
                "name": "CSRF Test Kurz",
                "description": "Pokus o vytvoření kurzu bez CSRF tokenu",
                "capacity": "10",
                "price": "1000",
            }
        else:
            courses_page = login_user(page, test_user["email"], test_user["password"])
            if api_path == "/api/users/edit":
                payload = {
                    "name": test_user["name"],
                    "email": test_user["email"],
                    "phone": "+420 777 000 111",
                    "ico": generate_valid_ico(),
                }
            else:
                payload = {
                    "ico": generate_valid_ico(),
                    "phone": "+420 777 000 111",
                }
        expect(courses_page.navbar.logout_button).to_be_visible()

        # Act: Odeslání stavového POST požadavku bez CSRF tokenu a s neplatným CSRF tokenem
        base_headers = {
            "Accept": "application/json",
            "X-Requested-With": "XMLHttpRequest",
            "Origin": settings.BASE_URL,
            "Referer": f"{settings.BASE_URL}{referer_path}",
        }
        missing_csrf_response = context.request.post(
            f"{settings.BASE_URL}{api_path}",
            headers=base_headers,
            multipart=payload,
        )
        invalid_csrf_response = context.request.post(
            f"{settings.BASE_URL}{api_path}",
            headers={**base_headers, "X-XSRF-TOKEN": "invalid-csrf-token-value"},
            multipart=payload,
        )

        # Assert: Server musí odmítnout požadavek bez i s neplatným CSRF tokenem (HTTP 419/403)
        assert missing_csrf_response.status in (419, 403), (
            f"Očekáváno odmítnutí POST {api_path} bez CSRF tokenu (HTTP 419/403), "
            f"server vrátil HTTP {missing_csrf_response.status}."
        )
        assert invalid_csrf_response.status in (419, 403), (
            f"Očekáváno odmítnutí POST {api_path} s neplatným CSRF tokenem (HTTP 419/403), "
            f"server vrátil HTTP {invalid_csrf_response.status}."
        )

    @pytest.mark.regression
    def test_tc47_sec_session_regeneration_on_login_and_logout(self, page: Page, context: BrowserContext, test_user: dict):
        """TC-47-SEC: Regenerace session ID při přihlášení a odhlášení (ochrana proti Session Fixation)."""
        # Arrange: Otevření úvodní stránky a zachycení session cookie před přihlášením
        login_page = LoginPage(page)
        login_page.open()
        page.wait_for_load_state("networkidle")

        initial_cookies = {c["name"]: c["value"] for c in context.cookies()}
        initial_session = initial_cookies.get("laravel_session")

        # Act 1: Přihlášení uživatele
        login_user(page, test_user["email"], test_user["password"])
        logged_in_cookies = {c["name"]: c["value"] for c in context.cookies()}
        logged_in_session = logged_in_cookies.get("laravel_session")

        # Assert 1: Session ID musí existovat před přihlášením a po přihlášení se regenerovat
        assert initial_session is not None, "Před přihlášením musí existovat úvodní laravel_session cookie"
        assert logged_in_session is not None, "Po přihlášení musí existovat laravel_session cookie"
        assert logged_in_session != initial_session, "Session ID musí být při přihlášení regenerováno"

        # Act 2: Odhlášení uživatele
        logout_user(page)
        page.wait_for_load_state("networkidle")
        logged_out_cookies = {c["name"]: c["value"] for c in context.cookies()}
        logged_out_session = logged_out_cookies.get("laravel_session")

        # Assert 2: UI potvrdí ukončení relace a laravel_session se po odhlášení regeneruje nebo smaže
        courses_page = CoursesPage(page)
        expect(courses_page.login_link).to_be_visible()
        expect(courses_page.logout_button).not_to_be_visible()
        assert logged_out_session != logged_in_session, (
            "Session ID (laravel_session) musí být po odhlášení regenerováno nebo smazáno."
        )

    @pytest.mark.regression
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

    @pytest.mark.regression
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
            "methodnotallowedhttpexception",
        )

        # Act & Assert: Odeslání GET i POST požadavku na servisní/údržbový endpoint
        for method in ("GET", "POST"):
            response = context.request.fetch(f"{settings.BASE_URL}{endpoint}", method=method)
            response_body = response.text()
            body_lower = response_body.lower()

            # Neautorizovaný přístup musí být odmítnut (401/403/404) bez citlivého výstupu
            assert response.status in (401, 403, 404), (
                f"[{role}] {method} servisní endpoint {endpoint} vrátil HTTP {response.status} "
                f"místo 401/403/404. Ukázka těla: {response_body[:160]!r}"
            )
            matched_indicators = [ind for ind in sensitive_indicators if ind in body_lower]
            assert not matched_indicators, (
                f"[{role}] {method} servisní endpoint {endpoint} vrátil citlivý/údržbový výstup "
                f"({matched_indicators})."
            )

    @pytest.mark.regression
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

    @pytest.mark.regression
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

    @pytest.mark.regression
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
