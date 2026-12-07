"""
Automatizované E2E testy pro přihlašování (Authentication - Login).
===================================================================
Architektura testů:
- Framework: Pytest + Playwright
- Vzor: Page Object Model (POM) – veškeré lokátory jsou zapouzdřeny v Page objektech
- Data: Externí testovací data ze souboru data/invalid_emails.json (Data-driven testing)
- Markery: @pytest.mark.auth, @pytest.mark.smoke, @pytest.mark.regression
"""

import re
import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.courses_page import CoursesPage
from pages.create_course_page import CreateCoursePage
from utils.data_generator import load_json_data, generate_random_user
from helpers.auth_helpers import logout_user, register_and_login_user
from config.settings import settings


@pytest.mark.auth
class TestLogin:
    """Testovací sada pro ověření přihlašování a validace přihlašovacího formuláře."""

    # =========================================================================
    # 1. POZITIVNÍ SCÉNÁŘE (HAPPY PATH & JEHO VARIANTY)
    # =========================================================================

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "submit_method",
        [
            pytest.param("click", id="standard-click", marks=pytest.mark.smoke),
            pytest.param("enter_key", id="enter-key"),
        ],
    )
    def test_tc06_auth_successful_login_variants(
        self, page: Page, test_user: dict, submit_method: str
    ):
        """TC-06-AUTH: Ověření úspěšného přihlášení uživatele (Happy Path a jeho varianty)."""
        # 1. ARRANGE
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)

        login_page.open()
        expect(login_page.heading).to_be_visible()
        expect(login_page.heading).to_have_text("Přihlášení")

        # 2. ACT
        login_page.fill_email(test_user["email"])
        login_page.fill_password(test_user["password"])

        if submit_method == "enter_key":
            login_page.password_input.press("Enter")
        else:
            login_page.click_login()

        # 3. ASSERT
        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.logout_button).to_be_visible(timeout=5000)
        expect(courses_page.logout_button).to_have_text("Odhlásit se")

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "email_transformer",
        [
            pytest.param(lambda e: e.upper(), id="uppercase-email"),
            pytest.param(lambda e: f"  {e}  ", id="padded-whitespace"),
        ],
    )
    def test_tc09_auth_login_email_case_and_whitespace_tolerance(
        self, page: Page, test_user: dict, email_transformer
    ):
        """TC-09-AUTH: Přihlášení s tolerancí mezer a velikosti písmen v e-mailu."""
        # 1. ARRANGE
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)
        login_page.open()

        # 2. ACT
        email_to_use = email_transformer(test_user["email"])
        login_page.login(email_to_use, test_user["password"])

        # 3. ASSERT
        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.logout_button).to_be_visible(timeout=5000)
        expect(courses_page.logout_button).to_have_text("Odhlásit se")

    @pytest.mark.smoke
    @pytest.mark.lecturer
    def test_tc06_auth_lecturer_successful_login_and_rights(self, page: Page, lecturer_user: dict):
        """TC-06-AUTH: Úspěšné přihlášení lektora a ověření lektorských práv (přidat kurz)."""
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)

        login_page.open()
        login_page.login(lecturer_user["email"], lecturer_user["password"])

        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.logout_button).to_be_visible()

        expect(courses_page.courses_header).to_contain_text("Přidat kurz")
        expect(courses_page.add_course_button).to_be_visible()

        courses_page.add_course_button.click()
        create_course_page = CreateCoursePage(page)
        expect(page).to_have_url(create_course_page.URL)
        expect(create_course_page.form).to_be_visible()
        expect(create_course_page.name_input).to_be_visible()

    # =========================================================================
    # 2. NEGATIVNÍ A VALIDAČNÍ SCÉNÁŘE
    # =========================================================================

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "email, password, error_field, expected_error_text",
        [
            (
                settings.TEST_USER["email"],
                "SpatneHeslo123!",
                "email_error",
                re.compile(r"credentials|match", re.IGNORECASE),
            ),
            (
                "neexistujici_uzivatel_999@kitner.cz",
                "LibovolneHeslo123",
                "email_error",
                re.compile(r"credentials|match", re.IGNORECASE),
            ),
            (settings.TEST_USER["email"], "", "password_error", "The password field is required."),
        ],
        ids=[
            "invalid-password",
            "non-existent-user",
            "empty-password-required",
        ],
    )
    def test_tc07_auth_invalid_and_incomplete_login_credentials(
        self, page: Page, email: str, password: str, error_field: str, expected_error_text
    ):
        """TC-07-AUTH: Negativní a validační test pro chybné či neúplné přihlašovací údaje."""
        login_page = LoginPage(page)
        login_page.open()

        login_page.fill_email(email)
        login_page.fill_password(password)
        login_page.click_login()

        expect(page).to_have_url(login_page.URL)
        error_locator = getattr(login_page, error_field)
        expect(error_locator).to_be_visible(timeout=5000)
        expect(error_locator).to_have_text(expected_error_text)

    @pytest.mark.regression
    def test_tc08_auth_empty_login_form_validation(self, page: Page):
        """TC-08-AUTH: Odeslání prázdného přihlašovacího formuláře s ověřením chyb obou polí."""
        # 1. ARRANGE
        login_page = LoginPage(page)
        login_page.open()

        # 2. ACT
        login_page.click_login()

        # 3. ASSERT
        expect(page).to_have_url(login_page.URL)
        expect(login_page.email_error).to_be_visible(timeout=5000)
        expect(login_page.email_error).to_have_text("The email field is required.")
        expect(login_page.password_error).to_be_visible(timeout=5000)
        expect(login_page.password_error).to_have_text("The password field is required.")
        expect(login_page.navbar.login_link).to_be_visible()

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "item",
        load_json_data("invalid_emails.json"),
        ids=lambda item: item["scenario_id"],
    )
    def test_tc76_auth_invalid_email_format_validation(self, page: Page, item: dict):
        """TC-76-AUTH: Data-driven ověření zamezení odeslání při neplatných formátech e-mailu (ze souboru data/invalid_emails.json)."""
        # 1. ARRANGE
        login_page = LoginPage(page)
        login_page.open()

        # 2. ACT
        login_page.fill_email(item["email"])
        login_page.fill_password("PlatneHeslo123")
        login_page.click_login()

        # 3. ASSERT – Uživatel zůstává na /login a HTML5 validace odmítne neplatný formát e-mailu
        expect(page).to_have_url(login_page.URL)
        expect(login_page.login_button).to_be_visible()
        expect(login_page.navbar.login_link).to_be_visible()
        assert login_page.is_email_valid_html5() is False, (
            f"HTML5 validace měla odmítnout neplatný e-mail '{item['email']}'"
        )

    # =========================================================================
    # 3. UI A BEZPEČNOSTNÍ KONTROLY
    # =========================================================================

    @pytest.mark.regression
    def test_tc06_auth_title_and_password_masking(self, page: Page):
        """TC-06-AUTH: Kontrola metadat stránky (<title>) a bezpečnostního maskování hesla."""
        login_page = LoginPage(page)
        login_page.open()

        expect(page).to_have_title("Testování")
        expect(login_page.password_input).to_have_attribute("type", "password")

    @pytest.mark.regression
    def test_tc06_auth_form_ui_elements_state(self, page: Page):
        """TC-06-AUTH: Kontrola výchozího stavu UI prvků přihlašovacího formuláře."""
        login_page = LoginPage(page)
        login_page.open()

        expect(login_page.email_input).to_have_attribute("placeholder", "Email")
        expect(login_page.email_input).to_be_enabled()
        expect(login_page.password_input).to_be_enabled()
        expect(login_page.login_button).to_have_text("Přihlásit")
        expect(login_page.login_button).to_be_enabled()

    # =========================================================================
    # 4. OCHRANA PROTI ÚTOKŮM HRUBOU SILOU (RATE LIMITING - US-07)
    # =========================================================================

    @pytest.mark.regression
    def test_tc20_auth_temporary_lockout_after_five_failed_logins(self, page: Page):
        """TC-20-AUTH: Dočasná blokace po 5 neúspěšných pokusech o přihlášení."""
        # =====================================================================
        # 1. ARRANGE (Příprava izolovaného uživatele a Page Objectů)
        # =====================================================================
        login_page = LoginPage(page)
        user = generate_random_user(name_prefix="RateLimit P1")

        # Registrace a odhlášení nového uživatele
        register_and_login_user(page, user)
        logout_user(page)

        login_page.open()
        invalid_password = "ChybneHeslo999!"

        # =====================================================================
        # 2. ACT (5 neúspěšných pokusů za sebou)
        # =====================================================================
        for _ in range(5):
            with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"):
                login_page.login(user["email"], invalid_password)
            expect(login_page.email_error).to_be_visible()

        # 6. pokus o přihlášení
        with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"):
            login_page.login(user["email"], invalid_password)

        # =====================================================================
        # 3. ASSERT (3úrovňová validace: Routing + Session + Data State)
        # =====================================================================
        expect(page).to_have_url(login_page.URL)
        expect(login_page.email_error).to_be_visible()
        expect(login_page.email_error).to_contain_text(re.compile(r"Too many login attempts.*seconds", re.IGNORECASE))

    @pytest.mark.regression
    def test_tc21_auth_reset_failed_login_counter_on_success(self, page: Page):
        """TC-21-AUTH: Vynulování počítadla neúspěchů po úspěšném přihlášení."""
        # =====================================================================
        # 1. ARRANGE (Příprava izolovaného uživatele a Page Objectů)
        # =====================================================================
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)
        user = generate_random_user(name_prefix="RateReset P2")

        # Registrace a odhlášení nového uživatele
        register_and_login_user(page, user)
        logout_user(page)

        login_page.open()
        invalid_password = "ChybneHeslo999!"

        # =====================================================================
        # 2. ACT (3 neúspěšné pokusy + úspěšné přihlášení + odhlášení + 3 neúspěchy)
        # =====================================================================
        for _ in range(3):
            with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"):
                login_page.login(user["email"], invalid_password)
            expect(login_page.email_error).to_be_visible()

        # Úspěšné přihlášení vynuluje počítadlo neúspěchů
        login_page.login(user["email"], user["password"])
        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.logout_button).to_be_visible()

        # Odhlášení
        courses_page.logout()
        expect(courses_page.login_link).to_be_visible()

        # Další 3 neúspěšné pokusy (celkem 6 pokusů přerušených úspěchem)
        login_page.open()
        for _ in range(3):
            with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"):
                login_page.login(user["email"], invalid_password)
            expect(login_page.email_error).to_be_visible()

        # =====================================================================
        # 3. ASSERT (Uživatel není zablokován po celkových 6 neúspěších)
        # =====================================================================
        expect(page).to_have_url(login_page.URL)
        expect(login_page.email_error).to_be_visible()
        expect(login_page.email_error).not_to_contain_text(re.compile(r"Too many login attempts", re.IGNORECASE))

    @pytest.mark.regression
    def test_tc10_auth_keyboard_navigation_tab_and_enter(self, page: Page, test_user: dict):
        """TC-10-AUTH: Navigace klávesnicí (Tab + Enter) ve formuláři."""
        # =====================================================================
        # 1. ARRANGE
        # =====================================================================
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)
        login_page.open()

        # =====================================================================
        # 2. ACT
        # =====================================================================
        # 1. Zafokusovat e-mail a zadat text
        login_page.email_input.focus()
        page.keyboard.type(test_user["email"])

        # 2. Stisknout Tab pro přechod na heslo
        page.keyboard.press("Tab")
        expect(login_page.password_input).to_be_focused()

        # 3. Napsat heslo a odeslat klávesou Enter
        page.keyboard.type(test_user["password"])
        page.keyboard.press("Enter")

        # =====================================================================
        # 3. ASSERT
        # =====================================================================
        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.logout_button).to_be_visible()

    @pytest.mark.regression
    def test_tc51_auth_clear_validation_errors_when_navigating_from_register_to_login(self, page: Page):
        """TC-51-AUTH: Vymazání validačních chyb při přechodu z registrace na přihlášení."""
        # =====================================================================
        # 1. ARRANGE
        # =====================================================================
        register_page = RegisterPage(page)
        login_page = LoginPage(page)
        register_page.open()

        # =====================================================================
        # 2. ACT
        # =====================================================================
        # Odeslání prázdného registračního formuláře pro vyvolání validačních chyb
        register_page.click_register()
        expect(page).to_have_url(register_page.URL)
        expect(register_page.name_error).to_be_visible()
        expect(register_page.email_error).to_be_visible()
        expect(register_page.password_error).to_be_visible()

        # Přechod na přihlašovací stránku přes odkaz pod formulářem
        register_page.click_login_link()

        # =====================================================================
        # 3. ASSERT (Routing + Session + UI Feedback bez zbytkových chyb)
        # =====================================================================
        expect(page).to_have_url(login_page.URL)
        expect(login_page.heading).to_be_visible()
        expect(login_page.login_button).to_be_visible()
        expect(login_page.navbar.login_link).to_be_visible()

        # Předchozí validační chyby z registrace musí být vymazány
        expect(login_page.email_error).not_to_be_visible()
        expect(login_page.password_error).not_to_be_visible()

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "email_val, password_val, error_attr, expected_error",
        [
            pytest.param("   ", "   ", "email_error", "The email field is required.", id="whitespace-only"),
            pytest.param(None, "", "password_error", "The password field is required.", id="missing-password"),
            pytest.param("", None, "email_error", "The email field is required.", id="missing-email"),
            pytest.param(
                f"{'a' * 300}@example.com",
                "x" * 300,
                "email_error",
                re.compile(r"\S+"),
                id="over-max-length-300",
            ),
            pytest.param(
                None,
                "__PADDED__",
                "email_error",
                re.compile(r"credentials|match", re.IGNORECASE),
                id="padded-password-not-trimmed",
            ),
        ],
    )
    def test_tc76_auth_login_boundary_server_rejected_inputs(
        self,
        page: Page,
        test_user: dict,
        email_val,
        password_val,
        error_attr: str,
        expected_error,
    ):
        """TC-76-AUTH: Hraniční délky, mezery a neúplné vstupy odmítnuté serverem při přihlášení."""
        # 1. ARRANGE
        login_page = LoginPage(page)
        login_page.open()
        target_email = test_user["email"] if email_val is None else email_val
        if password_val is None:
            target_password = test_user["password"]
        elif password_val == "__PADDED__":
            target_password = f" {test_user['password']} "
        else:
            target_password = password_val

        # 2. ACT
        with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST") as resp:
            login_page.login(target_email, target_password)

        # 3. ASSERT
        assert resp.value.status < 500, f"Hraniční přihlašovací vstup způsobil HTTP {resp.value.status}"
        expect(page).to_have_url(login_page.URL)
        error_locator = getattr(login_page, error_attr)
        expect(error_locator).to_be_visible()
        expect(error_locator).to_contain_text(expected_error)

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "invalid_email",
        [
            pytest.param("neplatny-email", id="missing-at"),
            pytest.param("user @example.com", id="space-in-email"),
            pytest.param("<script>@example.com", id="xss-in-email"),
        ],
    )
    def test_tc76_auth_login_invalid_html5_email_formats(self, page: Page, invalid_email: str):
        """TC-76-AUTH: Klientská HTML5 validace neplatných formátů e-mailu a XSS bez dialogu."""
        # 1. ARRANGE
        login_page = LoginPage(page)
        dialogs: list[str] = []
        page.on("dialog", lambda d: (dialogs.append(d.message), d.dismiss()))
        login_page.open()

        # 2. ACT
        login_page.login(invalid_email, "PlatneHeslo123")

        # 3. ASSERT
        expect(page).to_have_url(login_page.URL)
        expect(login_page.login_button).to_be_visible()
        assert login_page.is_email_valid_html5() is False, (
            f"HTML5 validace měla odmítnout neplatný e-mail '{invalid_email}'"
        )
        assert dialogs == [], f"Neplatný e-mail s XSS spustil dialog: {dialogs}"

    @pytest.mark.regression
    def test_tc77_auth_login_double_click_idempotence(self, page: Page, test_user: dict):
        """TC-77-AUTH: Idempotence přihlášení při rychlém dvojkliku na odesílací tlačítko."""
        # =====================================================================
        # 1. ARRANGE
        # =====================================================================
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)
        login_statuses: list[int] = []
        page.on(
            "response",
            lambda r: login_statuses.append(r.status)
            if "/login" in r.url and r.request.method == "POST"
            else None,
        )
        login_page.open()

        # =====================================================================
        # 2. ACT – Vyplnění platných údajů a rychlý dvojklik na Přihlásit
        # =====================================================================
        login_page.fill_email(test_user["email"])
        login_page.fill_password(test_user["password"])
        login_page.double_click_login()

        # =====================================================================
        # 3. ASSERT – Routing + Session + Privátní navigace bez CSRF/500 chyby
        # =====================================================================
        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(courses_page.navbar.my_courses_link).to_be_visible()
        expect(courses_page.navbar.profile_link).to_be_visible()
        assert all(status < 500 and status != 419 for status in login_statuses), (
            f"Rychlý dvojklik při přihlášení vrátil chybový status: {login_statuses}"
        )

    @pytest.mark.regression
    def test_tc87_auth_rate_limiting_boundary_fifth_attempt_and_lockout_blocks_valid_password(self, page: Page):
        """TC-87-AUTH: Hraniční hodnoty rate limitingu (5. úspěšný pokus a blokace správného hesla)."""
        # =====================================================================
        # 1. ARRANGE (Izolovaný nově registrovaný účet s čistým počítadlem)
        # =====================================================================
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)
        user = generate_random_user(name_prefix="RateBVA P1")
        invalid_password = "Spatne123"

        register_and_login_user(page, user)
        logout_user(page)

        # =====================================================================
        # 2. ACT & ASSERT – Krok 1: 4 neúspěchy + 5. pokus se správným heslem (hranice max)
        # =====================================================================
        login_page.open()
        for _ in range(4):
            with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"):
                login_page.login(user["email"], invalid_password)
            expect(login_page.email_error).to_be_visible()

        login_page.login(user["email"], user["password"])
        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.navbar.logout_button).to_be_visible()

        # =====================================================================
        # 2. ACT – Krok 2: Odhlášení a 5 neúspěšných pokusů pro aktivaci blokace
        # =====================================================================
        logout_user(page)
        login_page.open()
        for _ in range(5):
            with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"):
                login_page.login(user["email"], invalid_password)
            expect(login_page.email_error).to_be_visible()

        # =====================================================================
        # 2. ACT & 3. ASSERT – Krok 3: Pokus se SPRÁVNÝM heslem během aktivní blokace
        # =====================================================================
        with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST") as blocked_resp:
            login_page.login(user["email"], user["password"])
        assert blocked_resp.value.status == 422, (
            f"Očekáván HTTP 422 při aktivní blokaci, získán {blocked_resp.value.status}"
        )
        expect(page).to_have_url(login_page.URL)
        expect(login_page.email_error).to_be_visible()
        expect(login_page.email_error).to_contain_text(
            re.compile(r"Too many login attempts.*\d+\s*seconds", re.IGNORECASE)
        )
        expect(login_page.navbar.login_link).to_be_visible()

        # =====================================================================
        # 2. ACT & 3. ASSERT – Krok 4: Vyčkání na odblokování a úspěšné přihlášení
        # =====================================================================
        lockout_text = login_page.email_error.inner_text()
        seconds_match = re.search(r"(\d+)\s*seconds?", lockout_text, re.IGNORECASE)
        assert seconds_match is not None, f"Z hlášky blokace nelze vyčíst počet sekund: '{lockout_text}'"
        lockout_seconds = int(seconds_match.group(1))
        assert lockout_seconds <= 90, (
            f"Doba blokace ({lockout_seconds}s) přesahuje rozumný limit testu (90s)."
        )

        # Čekání na vypršení serverové blokace přes Playwright wait_for_function (bez time.sleep)
        wait_ms = (lockout_seconds + 2) * 1000
        page.wait_for_function(
            "ms => (window.__tc87UnblockAt = window.__tc87UnblockAt || (Date.now() + ms)) && Date.now() >= window.__tc87UnblockAt",
            arg=wait_ms,
            timeout=wait_ms + 15000,
        )

        login_page.login(user["email"], user["password"])
        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.navbar.logout_button).to_be_visible()

    @pytest.mark.regression
    def test_tc88_auth_rate_limiting_resilience_normalization_reload_and_account_isolation(self, page: Page):
        """TC-88-AUTH: Odolnost rate limitingu proti obcházení normalizací e-mailu, reloadem a izolace účtů."""
        # =====================================================================
        # 1. ARRANGE (Dva nezávislé izolované účty)
        # =====================================================================
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)
        user_a = generate_random_user(name_prefix="RateIso A")
        user_b = generate_random_user(name_prefix="RateIso B")
        invalid_password = "Spatne123"

        register_and_login_user(page, user_a)
        logout_user(page)
        register_and_login_user(page, user_b)
        logout_user(page)

        # =====================================================================
        # 2. ACT – Krok 1: 3 pokusy (lowercase) + reload (F5) + 2 pokusy (UPPER) + 6. pokus (padded)
        # =====================================================================
        login_page.open()
        for _ in range(3):
            with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"):
                login_page.login(user_a["email"], invalid_password)
            expect(login_page.email_error).to_be_visible()

        page.reload(wait_until="networkidle")

        for _ in range(2):
            with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"):
                login_page.login(user_a["email"].upper(), invalid_password)
            expect(login_page.email_error).to_be_visible()

        with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"):
            login_page.login(f"  {user_a['email'].capitalize()}  ", invalid_password)

        # =====================================================================
        # 3. ASSERT – Krok 1: Rate limit nelze obejít velikostí písmen, mezerami ani reloadem
        # =====================================================================
        expect(page).to_have_url(login_page.URL)
        expect(login_page.email_error).to_be_visible()
        expect(login_page.email_error).to_contain_text(
            re.compile(r"Too many login attempts.*\d+\s*seconds", re.IGNORECASE)
        )

        # =====================================================================
        # 2. ACT & 3. ASSERT – Krok 2: Izolace účtů (druhý účet není zablokován)
        # =====================================================================
        login_page.login(user_b["email"], user_b["password"])
        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.navbar.logout_button).to_be_visible()




