"""
Automatizované E2E testy pro modul Registrace (Authentication - Registration).
=============================================================================
Architektura testů:
- Framework: Pytest + Playwright
- Vzor: Page Object Model (POM) – zapouzdření všech elementů do stránek
- Helpers: Sdílené akce z helpers/auth_helpers.py (DRY)
- Utility: utils.data_generator pro dynamická testovací data
- Markery: @pytest.mark.auth, @pytest.mark.smoke, @pytest.mark.regression
"""

import re
import pytest
from playwright.sync_api import Page, expect
from pages.register_page import RegisterPage
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.courses_page import CoursesPage
from pages.home_page import HomePage
from helpers.auth_helpers import logout_user
from utils.data_generator import generate_random_user, generate_random_email


@pytest.mark.auth
class TestRegistration:
    """Testovací sada pro ověření registrace uživatelů a validace polí."""

    @pytest.mark.smoke
    def test_tc01_auth_successful_registration_and_password_masking(self, page: Page):
        """TC-01-AUTH: Úspěšná registrace nového uživatele a kontrola maskování hesel."""
        register_page = RegisterPage(page)
        home_page = HomePage(page)
        new_user = generate_random_user()

        register_page.open()

        # Bezpečnostní kontrola typu password
        expect(register_page.password_input).to_have_attribute("type", "password")
        expect(register_page.password_again_input).to_have_attribute("type", "password")

        # Registrace
        register_page.register(
            name=new_user["name"],
            email=new_user["email"],
            password=new_user["password"],
            password_again=new_user["password"]
        )

        # Ověření uvítání na /home přes HomePage model
        expect(page).to_have_url(home_page.URL, timeout=10000)
        expect(home_page.welcome_section).to_be_visible()
        expect(home_page.welcome_section).to_contain_text(f"Vítej uživateli {new_user['name']}!")

        # Ověření přihlášeného stavu přes sdílenou navbar komponentu
        expect(home_page.navbar.logout_button).to_be_visible()

    @pytest.mark.regression
    def test_tc01_auth_register_page_navigation_links(self, page: Page):
        """TC-01-AUTH: Přímé odkazy na přihlášení a obnovu hesla na registrační stránce (US-01 AK-8)."""
        # 1. ARRANGE
        register_page = RegisterPage(page)
        login_page = LoginPage(page)
        forgot_password_page = ForgotPasswordPage(page)

        # 2. ACT & ASSERT – Odkaz na přihlášení (/register -> /login)
        register_page.open()
        expect(register_page.login_link).to_be_visible()
        expect(register_page.forgot_password_link).to_be_visible()
        register_page.click_login_link()
        expect(page).to_have_url(login_page.URL)
        expect(login_page.login_button).to_be_visible()

        # 2. ACT & ASSERT – Odkaz na obnovu hesla (/register -> /forgot-password)
        register_page.open()
        register_page.forgot_password_link.click()
        expect(page).to_have_url(forgot_password_page.URL)
        expect(forgot_password_page.submit_button).to_be_visible()

    @pytest.mark.regression
    def test_tc04_auth_registration_required_fields_validation(self, page: Page):
        """TC-04-AUTH: Validace povinných polí při odeslání prázdného formuláře."""
        register_page = RegisterPage(page)
        register_page.open()
        register_page.click_register()

        expect(page).to_have_url(register_page.URL)
        expect(register_page.name_error).to_be_visible()
        expect(register_page.name_error).to_have_text("The name field is required.")

        expect(register_page.email_error).to_be_visible()
        expect(register_page.email_error).to_have_text("The email field is required.")

        expect(register_page.password_error).to_be_visible()
        expect(register_page.password_error).to_have_text("The password field is required.")

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "password_again_value, scenario_id",
        [
            ("ZcelaJineHeslo999", "different-password"),
            ("", "empty-password-again"),
        ],
        ids=["different-password", "empty-password-again"]
    )
    def test_tc03_auth_registration_password_mismatch_and_empty_confirmation(
        self, page: Page, password_again_value: str, scenario_id: str
    ):
        """TC-03-AUTH: Negativní test registrace – neshoda hesel a prázdné potvrzení."""
        register_page = RegisterPage(page)
        test_email = generate_random_email(prefix=f"mismatch_{scenario_id}")

        register_page.open()
        register_page.register(
            name="Test Potvrzeni Hesla",
            email=test_email,
            password="HesloPrvni123",
            password_again=password_again_value
        )

        expect(page).to_have_url(register_page.URL)
        expect(register_page.password_error).to_be_visible()
        expect(register_page.password_error).to_have_text("The password field confirmation does not match.")

    @pytest.mark.regression
    def test_tc04_auth_registration_short_password(self, page: Page):
        """TC-04-AUTH: Negativní test registrace – heslo kratší než 8 znaků."""
        register_page = RegisterPage(page)
        test_email = generate_random_email(prefix="short")

        register_page.open()
        register_page.register(
            name="Kratke Heslo",
            email=test_email,
            password="1234567",
            password_again="1234567"
        )

        expect(page).to_have_url(register_page.URL)
        expect(register_page.password_error).to_be_visible()
        expect(register_page.password_error).to_have_text("The password field must be at least 8 characters.")

    @pytest.mark.regression
    def test_tc04_auth_registration_invalid_email_format(self, page: Page):
        """TC-04-AUTH: Negativní test registrace – neplatný formát e-mailové adresy."""
        register_page = RegisterPage(page)
        register_page.open()

        # Pokus o odeslání registrace s e-mailem bez zavináče a domény
        register_page.register(
            name="Neplatny Email",
            email="neplatny_email_bez_zavinace",
            password="PlatneHeslo123",
            password_again="PlatneHeslo123"
        )

        # Formulář se neodešle (zůstává na URL registrace)
        expect(page).to_have_url(register_page.URL)
        expect(register_page.register_button).to_be_visible()
        # Ověření klientské HTML5 validace pole typu email
        expect(register_page.email_input).to_have_attribute("type", "email")
        is_valid = register_page.is_email_valid_html5()
        assert is_valid is False

    @pytest.mark.regression
    def test_tc02_auth_registration_duplicate_email(self, page: Page, lecturer_user: dict):
        """TC-02-AUTH: Negativní test registrace – pokus o registraci s již obsazeným e-mailem."""
        register_page = RegisterPage(page)
        register_page.open()

        register_page.register(
            name="Duplicitni Lektor",
            email=lecturer_user["email"],
            password="PlatneHeslo123",
            password_again="PlatneHeslo123"
        )

        expect(page).to_have_url(register_page.URL)
        expect(register_page.email_error).to_be_visible()
        expect(register_page.email_error).to_have_text("The email has already been taken.")

    @pytest.mark.regression
    def test_tc01_auth_registration_and_subsequent_login_with_enter_key(self, page: Page):
        """TC-01-AUTH: Registrace nového uživatele, odhlášení a následné přihlášení klávesou Enter."""
        register_page = RegisterPage(page)
        home_page = HomePage(page)
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)

        new_user = generate_random_user(name_prefix="Novy Student")

        # 1. Registrace
        register_page.open()
        register_page.register(new_user["name"], new_user["email"], new_user["password"], new_user["password"])
        expect(page).to_have_url(home_page.URL, timeout=10000)

        # 2. Odhlášení přes sdílený helper (DRY)
        logout_user(page)

        # 3. Přihlášení přes Enter
        login_page.open()
        login_page.fill_email(new_user["email"])
        login_page.fill_password(new_user["password"])
        login_page.password_input.press("Enter")

        # 4. Ověření
        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.logout_button).to_be_visible()

    @pytest.mark.regression
    def test_tc05_auth_email_normalization_on_registration(self, page: Page):
        """TC-05-AUTH: Normalizace e-mailu (ořezání mezer, case-insensitive)."""
        # =====================================================================
        # 1. ARRANGE
        # =====================================================================
        register_page = RegisterPage(page)
        home_page = HomePage(page)
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)

        base_user = generate_random_user(name_prefix="Normalizace User")
        clean_email = base_user["email"].lower()
        padded_email = f"  {clean_email.upper()}  "

        # =====================================================================
        # 2. ACT
        # =====================================================================
        # 1. Registrace s mezerami a velkými písmeny
        register_page.open()
        register_page.register(
            name=base_user["name"],
            email=padded_email,
            password=base_user["password"],
            password_again=base_user["password"]
        )
        expect(page).to_have_url(home_page.URL, timeout=10000)

        # 2. Odhlášení
        logout_user(page)

        # 3. Přihlášení s čistým malým e-mailem bez mezer
        login_page.open()
        login_page.login(clean_email, base_user["password"])

        # =====================================================================
        # 3. ASSERT – Přihlášení normalizovaným e-mailem
        # =====================================================================
        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.logout_button).to_be_visible()

        # =====================================================================
        # 4. ACT & ASSERT – Duplicitní registrace v jiném case musí být zamítnuta
        # =====================================================================
        logout_user(page)
        mixed_case_email = "".join(
            ch.upper() if idx % 2 == 0 else ch.lower() for idx, ch in enumerate(clean_email)
        )
        register_page.open()
        with page.expect_response(lambda r: "/register" in r.url and r.request.method == "POST") as dup_resp:
            register_page.register(
                name="Duplicitni Case User",
                email=mixed_case_email,
                password=base_user["password"],
                password_again=base_user["password"],
            )

        assert dup_resp.value.status == 422, (
            f"Očekáván HTTP 422 pro duplicitní case-insensitive registraci, získán HTTP {dup_resp.value.status}."
        )
        expect(page).to_have_url(register_page.URL)
        expect(register_page.email_error).to_be_visible()
        expect(register_page.email_error).to_contain_text(
            re.compile(r"taken|exist|již|registrov", re.IGNORECASE)
        )

    @pytest.mark.regression
    def test_tc49_auth_clear_validation_errors_when_navigating_from_login_to_register(self, page: Page):
        """TC-49-AUTH: Vymazání validačních chyb při přechodu z přihlášení na registraci."""
        # =====================================================================
        # 1. ARRANGE
        # =====================================================================
        login_page = LoginPage(page)
        register_page = RegisterPage(page)
        login_page.open()

        # =====================================================================
        # 2. ACT
        # =====================================================================
        # Odeslání prázdného přihlašovacího formuláře pro vyvolání validačních chyb
        login_page.click_login()
        expect(page).to_have_url(login_page.URL)
        expect(login_page.email_error).to_be_visible()
        expect(login_page.password_error).to_be_visible()

        # Přechod na registrační stránku přes odkaz pod formulářem
        login_page.click_register_link()

        # =====================================================================
        # 3. ASSERT (Routing + Session + UI Feedback bez zbytkových chyb)
        # =====================================================================
        expect(page).to_have_url(register_page.URL)
        expect(register_page.register_form).to_be_visible()
        expect(register_page.name_input).to_be_visible()
        expect(register_page.navbar.login_link).to_be_visible()

        # Předchozí validační chyby z přihlášení musí být vymazány
        expect(register_page.name_error).not_to_be_visible()
        expect(register_page.email_error).not_to_be_visible()
        expect(register_page.password_error).not_to_be_visible()

    @pytest.mark.regression
    def test_tc73_auth_registration_whitespace_only_rejected(self, page: Page):
        """TC-73-AUTH: Odmítnutí mezerníkových vstupů ve všech povinných polích při registraci."""
        # 1. ARRANGE
        register_page = RegisterPage(page)
        register_page.open()

        # 2. ACT
        with page.expect_response(lambda r: "/register" in r.url and r.request.method == "POST") as resp:
            register_page.register(
                name="   ",
                email="   ",
                password="        ",
                password_again="        ",
            )

        # 3. ASSERT
        assert resp.value.status < 500, f"Registrace s mezerami způsobila HTTP {resp.value.status}"
        expect(page).to_have_url(register_page.URL)
        expect(register_page.register_form).to_be_visible()
        expect(register_page.name_error).to_have_text("The name field is required.")
        expect(register_page.email_error).to_have_text("The email field is required.")
        expect(register_page.password_error).to_be_visible()
        expect(register_page.password_error).to_have_text("The password field is required.")

    @pytest.mark.regression
    def test_tc73_auth_registration_over_max_length_rejected(self, page: Page):
        """TC-73-AUTH: Odmítnutí nadlimitních (max+1, 256 znaků) vstupů při registraci."""
        # 1. ARRANGE
        register_page = RegisterPage(page)
        register_page.open()

        # 2. ACT
        with page.expect_response(lambda r: "/register" in r.url and r.request.method == "POST") as resp:
            register_page.register(
                name="A" * 256,
                email=f"{'a' * 250}@example.com",
                password="P" * 256,
                password_again="P" * 256,
            )

        # 3. ASSERT
        assert resp.value.status < 500, f"Registrace s nadlimitním vstupem způsobila HTTP {resp.value.status}"
        expect(page).to_have_url(register_page.URL)
        expect(register_page.register_form).to_be_visible()
        expect(register_page.name_error).to_have_text(re.compile(r"255|greater", re.IGNORECASE))
        expect(register_page.email_error).to_have_text(re.compile(r"255|greater", re.IGNORECASE))

    @pytest.mark.regression
    def test_tc73_auth_registration_exact_min_password_length_accepted(self, page: Page):
        """TC-73-AUTH: Úspěšná registrace s heslem přesné minimální délky 8 znaků."""
        # 1. ARRANGE
        register_page = RegisterPage(page)
        home_page = HomePage(page)
        new_user = generate_random_user(name_prefix="BVA Student")
        register_page.open()

        # 2. ACT
        register_page.register(
            name=new_user["name"],
            email=new_user["email"],
            password="Heslo123",
            password_again="Heslo123",
        )

        # 3. ASSERT
        expect(page).to_have_url(home_page.URL, timeout=10000)
        expect(home_page.navbar.logout_button).to_be_visible()
        expect(home_page.welcome_section).to_contain_text(new_user["name"])

    @pytest.mark.regression
    def test_tc74_auth_registration_invalid_email_formats_and_xss_name(self, page: Page):
        """TC-74-AUTH: Neplatné formáty e-mailu a speciální/HTML znaky ve jménu při registraci."""
        # =====================================================================
        # 1. ARRANGE
        # =====================================================================
        register_page = RegisterPage(page)
        home_page = HomePage(page)
        dialogs: list[str] = []
        page.on("dialog", lambda d: (dialogs.append(d.message), d.dismiss()))
        register_page.open()

        # =====================================================================
        # 2. ACT & ASSERT – Krok 1a: Klientsky neplatné formáty e-mailu
        # =====================================================================
        for invalid_email in ["jan@", "jan novak@example.com", "jan@@example.com"]:
            register_page.register(
                name="Jan Novák",
                email=invalid_email,
                password="PlatneHeslo123",
                password_again="PlatneHeslo123",
            )
            expect(page).to_have_url(register_page.URL)
            expect(register_page.register_button).to_be_visible()
            assert register_page.is_email_valid_html5() is False, (
                f"HTML5 validace měla odmítnout neplatný e-mail '{invalid_email}'"
            )

        # =====================================================================
        # 2. ACT & ASSERT – Krok 2: XSS/HTML payload a diakritika ve jménu
        # =====================================================================
        xss_name = "Jan <script>alert(1)</script> Dvořák"
        xss_email = generate_random_email(prefix="xss_name")
        register_page.register(
            name=xss_name,
            email=xss_email,
            password="PlatneHeslo123",
            password_again="PlatneHeslo123",
        )
        expect(page).to_have_url(home_page.URL, timeout=10000)
        expect(home_page.navbar.logout_button).to_be_visible()
        expect(home_page.welcome_section).to_contain_text(xss_name)
        assert dialogs == [], f"XSS payload spustil JavaScript dialog: {dialogs}"

        logout_user(page)

        # =====================================================================
        # 2. ACT & ASSERT – Krok 1b: Neplatný formát e-mailu bez TLD (jan@example)
        # =====================================================================
        register_page.open()
        email_without_tld = generate_random_email(prefix="jan").split("@")[0] + "@example"
        register_page.register(
            name="Jan Novák",
            email=email_without_tld,
            password="PlatneHeslo123",
            password_again="PlatneHeslo123",
        )
        expect(page).to_have_url(register_page.URL)
        expect(register_page.email_error).to_be_visible()

    @pytest.mark.regression
    def test_tc75_auth_registration_double_click_idempotence(self, page: Page):
        """TC-75-AUTH: Idempotence registrace při rychlém dvojkliku na odesílací tlačítko."""
        # =====================================================================
        # 1. ARRANGE
        # =====================================================================
        register_page = RegisterPage(page)
        home_page = HomePage(page)
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)

        new_user = generate_random_user(name_prefix="Karel Dvojklik")
        register_statuses: list[int] = []
        page.on(
            "response",
            lambda r: register_statuses.append(r.status)
            if "/register" in r.url and r.request.method == "POST"
            else None,
        )

        register_page.open()

        # =====================================================================
        # 2. ACT – Vyplnění formuláře a rychlý dvojklik na tlačítko registrace
        # =====================================================================
        register_page.fill_name(new_user["name"])
        register_page.fill_email(new_user["email"])
        register_page.fill_password(new_user["password"])
        register_page.fill_password_again(new_user["password"])
        register_page.double_click_register()

        # =====================================================================
        # 3. ASSERT – Přesměrování, sezení, bez HTTP 500 a následné přihlášení
        # =====================================================================
        expect(page).to_have_url(home_page.URL, timeout=10000)
        expect(home_page.navbar.logout_button).to_be_visible()
        expect(home_page.welcome_section).to_contain_text(new_user["name"])
        assert all(status < 500 for status in register_statuses), (
            f"Rychlý dvojklik při registraci způsobil HTTP 5xx: {register_statuses}"
        )

        # Ověření, že novým účtem se lze po odhlášení korektně přihlásit
        logout_user(page)
        login_page.open()
        login_page.login(new_user["email"], new_user["password"])

        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.navbar.logout_button).to_be_visible()



