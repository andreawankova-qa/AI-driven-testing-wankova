"""
Automatizované E2E testy pro obnovu zapomenutého hesla (Authentication - Password Reset).
========================================================================================
Architektura testů:
- Framework: Pytest + Playwright
- Vzor: Page Object Model (POM)
- Markery: @pytest.mark.auth, @pytest.mark.regression
"""

import re
import pytest
from playwright.sync_api import Page, expect
from config.settings import settings
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage
from pages.email_verification_page import EmailVerificationPage
from pages.login_page import LoginPage
from pages.courses_page import CoursesPage
from helpers.auth_helpers import register_and_login_user, logout_user


@pytest.mark.auth
class TestPasswordReset:
    """Testovací sada pro ověření toku obnovy zapomenutého hesla a ověření e-mailu."""

    @pytest.mark.regression
    def test_tc12_auth_forgot_password_request_submission(self, page: Page, lecturer_user: dict):
        """TC-12-AUTH: Odeslání požadavku na obnovu zapomenutého hesla přímo přes Page Object (DRY princip)."""
        # 1. ARRANGE
        forgot_password_page = ForgotPasswordPage(page)
        forgot_password_page.open()

        expect(forgot_password_page.info_text).to_be_visible()
        expect(forgot_password_page.info_text).to_contain_text("Zapoměli jste své heslo?")

        # 2. ACT
        forgot_password_page.request_password_reset(lecturer_user["email"])

        # 3. ASSERT: Routing a potvrzující zpětná vazba v UI (US-04 / US-25)
        expect(page).to_have_url(forgot_password_page.URL)
        expect(forgot_password_page.submit_button).to_be_visible()
        expect(forgot_password_page.success_feedback).to_be_visible()

    @pytest.mark.regression
    def test_tc13_auth_forgot_password_invalid_or_empty_email_validation(self, page: Page):
        """TC-13-AUTH: Žádost o reset s neplatným / prázdným e-mailem."""
        # 1. ARRANGE
        forgot_password_page = ForgotPasswordPage(page)
        forgot_password_page.open()

        # 2. ACT & ASSERT – 1. Prázdný e-mail
        forgot_password_page.submit()
        expect(page).to_have_url(forgot_password_page.URL)
        expect(forgot_password_page.email_error).to_be_visible()
        expect(forgot_password_page.email_error).to_contain_text(
            re.compile(r"required|povinn|email", re.IGNORECASE)
        )

        # 2. ACT & ASSERT – 2. Neplatný formát e-mailu
        invalid_email = "neplatny-email-bez-zavinace"
        forgot_password_page.fill_email(invalid_email)
        forgot_password_page.submit()
        expect(page).to_have_url(forgot_password_page.URL)
        expect(forgot_password_page.submit_button).to_be_visible()
        expect(forgot_password_page.email_input).to_have_value(invalid_email)
        assert forgot_password_page.is_email_valid_html5() is False, (
            f"HTML5 validace měla odmítnout neplatný e-mail '{invalid_email}'."
        )

    # =========================================================================
    # 2. DOKONČENÍ ZMĚNY HESLA POMOCÍ TOKENU (US-05)
    # =========================================================================

    @pytest.mark.regression
    def test_tc14_auth_successful_password_reset_with_valid_token(self, page: Page):
        """TC-14-AUTH: Úspěšná změna hesla pomocí platného tokenu."""
        # 1. ARRANGE (Izolovaný uživatel místo hardcoded e-mailu)
        user = register_and_login_user(page)
        logout_user(page)

        reset_page = ResetPasswordPage(page)
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)
        new_password = "NoveBezpecneHeslo123!"
        target_email = user["email"]

        # Otevření stránky resetu s platným tokenem
        reset_page.open(token="valid_sample_token_xyz123", email=target_email)

        # Ověření zobrazení formuláře pro zadání nového hesla
        expect(reset_page.password_input).to_be_visible()
        expect(reset_page.password_again_input).to_be_visible()
        expect(reset_page.submit_button).to_be_visible()

        # 2. ACT: Odeslání nového hesla
        reset_page.reset_password(password=new_password, password_again=new_password)

        # 3. ASSERT: Routing + zpráva o úspěšné změně + následné přihlášení novým heslem
        expect(page).to_have_url(login_page.URL, timeout=10000)
        expect(login_page.success_feedback).to_be_visible()
        expect(login_page.heading).to_be_visible()
        expect(login_page.heading).to_have_text("Přihlášení")
        expect(login_page.email_input).to_be_visible()
        expect(login_page.login_button).to_be_visible()
        expect(login_page.navbar.logout_button).not_to_be_visible()
        expect(login_page.email_error).not_to_be_visible()
        expect(login_page.password_error).not_to_be_visible()

        # Následné přihlášení novým heslem
        login_page.login(target_email, new_password)
        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.navbar.logout_button).to_be_visible()

    @pytest.mark.regression
    def test_tc15_auth_password_reset_invalid_or_expired_token(self, page: Page):
        """TC-15-AUTH: Pokus o změnu hesla s neplatným nebo expirovaným tokenem."""
        # 1. ARRANGE
        reset_page = ResetPasswordPage(page)

        # 2. ACT: Otevření stránky resetu s neplatným tokenem
        reset_page.open(token="neplatny_nebo_expirovany_token_404", email=settings.TEST_USER["email"])

        # 3. ASSERT: Konkrétní hlášení o neplatném/expirovaném tokenu (nikoliv obecná 404 na BR-03)
        expect(reset_page.page_container).to_be_visible()
        expect(reset_page.page_container).to_contain_text(
            re.compile(r"neplatn|expiro|invalid|token", re.IGNORECASE)
        )
        expect(reset_page.form).not_to_be_visible()
        expect(reset_page.password_input).not_to_be_visible()

    @pytest.mark.regression
    def test_tc16_auth_password_reset_mismatched_confirmation(self, page: Page):
        """TC-16-AUTH: Změna hesla s neshodným potvrzením nového hesla."""
        # 1. ARRANGE
        reset_page = ResetPasswordPage(page)
        reset_page.open(token="valid_sample_token_xyz123", email=settings.TEST_USER["email"])

        expect(reset_page.password_input).to_be_visible()
        expect(reset_page.password_again_input).to_be_visible()

        # 2. ACT
        reset_page.reset_password(password="PrvniHeslo123!", password_again="DruheOdlišneHeslo456!")

        # 3. ASSERT: Routing + konkrétní validační chyba neshody hesel
        expect(page).to_have_url(re.compile(r".*/reset-password.*"))
        expect(reset_page.form).to_be_visible()
        expect(reset_page.password_error).to_be_visible()
        expect(reset_page.password_error).to_contain_text(
            re.compile(r"match|confirm|shod|stejn", re.IGNORECASE)
        )

    @pytest.mark.regression
    def test_tc16_auth_password_reset_short_password(self, page: Page):
        """TC-16-AUTH: Změna hesla s heslem nesplňujícím minimální délku 8 znaků."""
        # 1. ARRANGE
        reset_page = ResetPasswordPage(page)
        reset_page.open(token="valid_sample_token_xyz123", email=settings.TEST_USER["email"])

        expect(reset_page.password_input).to_be_visible()
        expect(reset_page.password_again_input).to_be_visible()

        # 2. ACT
        reset_page.reset_password(password="12345", password_again="12345")

        # 3. ASSERT: Routing + konkrétní validační chyba minimální délky
        expect(page).to_have_url(re.compile(r".*/reset-password.*"))
        expect(reset_page.form).to_be_visible()
        expect(reset_page.password_error).to_be_visible()
        expect(reset_page.password_error).to_contain_text(
            re.compile(r"8|characters|znak|krátk|min", re.IGNORECASE)
        )

    # =========================================================================
    # 3. OVĚŘENÍ E-MAILOVÉ ADRESY (EMAIL VERIFICATION - US-06)
    # =========================================================================

    @pytest.mark.regression
    def test_tc17_auth_email_verification_success(self, page: Page):
        """TC-17-AUTH: Úspěšné ověření e-mailu přes platný odkaz."""
        verify_page = EmailVerificationPage(page)
        verify_page.open_verification_link(token="platny_verifikacni_token_123")

        # Ověření zobrazení potvrzující zprávy o úspěšném ověření (nejen prázdného kontejneru)
        expect(verify_page.container).to_be_visible()
        expect(verify_page.container).to_contain_text(re.compile(r"ověř|úspěš|potvrz", re.IGNORECASE))

    @pytest.mark.regression
    def test_tc18_auth_email_verification_invalid_link(self, page: Page):
        """TC-18-AUTH: Pokus o ověření e-mailu s neplatným odkazem."""
        verify_page = EmailVerificationPage(page)
        verify_page.open_verification_link(token="neplatny_token_xyz")

        # Ověření zamítnutí a zobrazení chybové informace o neplatném odkazu
        expect(verify_page.container).to_be_visible()
        expect(verify_page.container).to_contain_text(re.compile(r"neplatn|expiro|chyb", re.IGNORECASE))

    @pytest.mark.regression
    def test_tc19_auth_resend_verification_email_rate_limit(self, page: Page):
        """TC-19-AUTH: Znovuzaslání ověřovacího e-mailu a časový limit."""
        # 1. ARRANGE – Registrace a přihlášení izolovaného neověřeného uživatele
        register_and_login_user(page)
        verify_page = EmailVerificationPage(page)
        verify_page.open_prompt()

        # 2. ACT & ASSERT – Krok 1–2: Výzva k ověření a první znovuzaslání
        expect(verify_page.container).to_be_visible()
        expect(verify_page.container).to_contain_text(re.compile(r"odeslat|ověř|e-mail", re.IGNORECASE))
        expect(verify_page.resend_button).to_be_visible()
        verify_page.click_resend()
        expect(verify_page.success_feedback).to_be_visible()

        # 3. ACT & ASSERT – Krok 3: Okamžité 2. kliknutí na znovuzaslání (rate limit / HTTP 429)
        with page.expect_response(lambda r: "email" in r.url and r.request.method == "POST") as rate_resp:
            verify_page.click_resend()
        assert rate_resp.value.status in (422, 429), (
            f"Očekáván HTTP 429/422 při okamžitém opakovaném odeslání, získán {rate_resp.value.status}"
        )
        expect(verify_page.container).to_contain_text(
            re.compile(r"limit|počk|sekund|wait|too many|throttl", re.IGNORECASE)
        )

    # =========================================================================
    # 4. ROZŠÍŘENÉ HRANIČNÍ, NEGATIVNÍ A BEZPEČNOSTNÍ SCÉNÁŘE (TC-79 až TC-86)
    # =========================================================================

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "email_input, expected_error",
        [
            pytest.param("   ", "The email field is required.", id="whitespace-only"),
            pytest.param(f"{'a' * 250}@example.com", re.compile(r"\S+"), id="over-max-length-256"),
        ],
    )
    def test_tc79_auth_forgot_password_server_rejected_boundaries(
        self, page: Page, email_input: str, expected_error
    ):
        """TC-79-AUTH: Odmítnutí mezerníkového a nadlimitního (max+1) e-mailu při žádosti o reset hesla."""
        # 1. ARRANGE
        forgot_page = ForgotPasswordPage(page)
        forgot_page.open()

        # 2. ACT
        with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST") as resp:
            forgot_page.request_password_reset(email_input)

        # 3. ASSERT
        assert resp.value.status < 500, f"Hraniční e-mail způsobil HTTP {resp.value.status}"
        expect(page).to_have_url(forgot_page.URL)
        expect(forgot_page.email_error).to_be_visible()
        expect(forgot_page.email_error).to_contain_text(expected_error)

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "invalid_email",
        [
            pytest.param("student@", id="missing-domain"),
            pytest.param("student kitner@example.com", id="space-in-email"),
            pytest.param("<script>@example.com", id="xss-in-email"),
        ],
    )
    def test_tc79_auth_forgot_password_invalid_html5_formats(self, page: Page, invalid_email: str):
        """TC-79-AUTH: Klientská HTML5 validace neplatných formátů e-mailu a XSS bez dialogu."""
        # 1. ARRANGE
        forgot_page = ForgotPasswordPage(page)
        dialogs: list[str] = []
        page.on("dialog", lambda d: (dialogs.append(d.message), d.dismiss()))
        forgot_page.open()

        # 2. ACT
        forgot_page.request_password_reset(invalid_email)

        # 3. ASSERT
        expect(page).to_have_url(forgot_page.URL)
        expect(forgot_page.submit_button).to_be_visible()
        assert forgot_page.is_email_valid_html5() is False, (
            f"HTML5 validace měla odmítnout neplatný e-mail '{invalid_email}'"
        )
        assert dialogs == [], f"Neplatný e-mail s XSS spustil dialog: {dialogs}"

    @pytest.mark.regression
    def test_tc79_auth_forgot_password_normalized_email_accepted(self, page: Page):
        """TC-79-AUTH: Normalizace platného e-mailu (trim + case-insensitive) při žádosti o reset hesla."""
        # 1. ARRANGE (Izolovaný registrovaný účet, aby test nebyl ovlivněn cooldownem)
        user = register_and_login_user(page)
        logout_user(page)
        forgot_page = ForgotPasswordPage(page)
        forgot_page.open()

        # 2. ACT
        normalized_input = f"  {user['email'].upper()}  "
        with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST") as ok_resp:
            forgot_page.request_password_reset(normalized_input)

        # 3. ASSERT
        assert ok_resp.value.status < 500, (
            f"Normalizovaný platný e-mail způsobil chybu serveru HTTP {ok_resp.value.status}"
        )
        expect(forgot_page.success_feedback).to_be_visible()

    @pytest.mark.regression
    def test_tc80_auth_forgot_password_nonexistent_email_neutral_response(self, page: Page):
        """TC-80-AUTH: Žádost o obnovu hesla pro formálně platný neexistující e-mail."""
        # =====================================================================
        # 1. ARRANGE
        # =====================================================================
        forgot_page = ForgotPasswordPage(page)
        forgot_page.open()

        # =====================================================================
        # 2. ACT
        # =====================================================================
        with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST") as resp_info:
            forgot_page.request_password_reset("neexistujici.ucet@example.com")

        # =====================================================================
        # 3. ASSERT (Bez HTTP 500 a bez odhalení neexistence účtu – OWASP)
        # =====================================================================
        assert resp_info.value.status < 500, f"Očekávána odpověď bez HTTP 500, získán {resp_info.value.status}"
        expect(page).to_have_url(forgot_page.URL)
        expect(forgot_page.section).not_to_contain_text(re.compile(r"can't find a user", re.IGNORECASE))
        expect(forgot_page.success_feedback).to_be_visible()

    @pytest.mark.regression
    def test_tc81_auth_forgot_password_duplicate_request_double_click_and_cooldown(
        self, page: Page
    ):
        """TC-81-AUTH: Duplicitní žádost o obnovu hesla (rychlý dvojklik a opakované odeslání)."""
        # =====================================================================
        # 1. ARRANGE (Izolovaný registrovaný účet s čistým 60s cooldownem)
        # =====================================================================
        user = register_and_login_user(page)
        logout_user(page)

        forgot_page = ForgotPasswordPage(page)
        statuses: list[int] = []
        page.on(
            "response",
            lambda r: statuses.append(r.status)
            if "/forgot-password" in r.url and r.request.method == "POST"
            else None,
        )
        forgot_page.open()

        # =====================================================================
        # 2. ACT – Krok 1: Rychlý dvojklik na odeslání
        # =====================================================================
        forgot_page.fill_email(user["email"])
        with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST"):
            forgot_page.double_click_submit()

        # Krok 2: Okamžité druhé odeslání v rámci 60s cooldownu
        with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST"):
            forgot_page.request_password_reset(user["email"])

        # =====================================================================
        # 3. ASSERT – Žádné HTTP 500 a aktivní ochrana proti zahlcení (cooldown)
        # =====================================================================
        assert all(status < 500 for status in statuses), (
            f"Duplicitní žádost o reset hesla způsobila HTTP 5xx: {statuses}"
        )
        expect(page).to_have_url(forgot_page.URL)
        expect(forgot_page.email_error).to_be_visible()
        expect(forgot_page.email_error).to_contain_text(re.compile(r"wait|sekund|počk|throttl", re.IGNORECASE))

    @pytest.mark.regression
    def test_tc82_auth_password_reset_boundary_lengths_whitespace_and_special_chars(self, page: Page):
        """TC-82-AUTH: Hraniční délky, prázdné/mezerníkové vstupy a speciální znaky při změně hesla."""
        # =====================================================================
        # 1. ARRANGE (Izolovaný uživatel místo sdíleného test_user)
        # =====================================================================
        user = register_and_login_user(page)
        logout_user(page)

        reset_page = ResetPasswordPage(page)
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)
        reset_page.open_with_path_token(token="valid_sample_token_xyz123", email=user["email"])
        expect(reset_page.form).to_be_visible()

        # =====================================================================
        # 2. ACT & ASSERT – Krok 1: Prázdná pole
        # =====================================================================
        with page.expect_response(lambda r: "/reset-password" in r.url and r.request.method == "POST") as empty_resp:
            reset_page.reset_password(password="", password_again="")
        assert empty_resp.value.status == 422, f"Očekáván HTTP 422 pro prázdná pole, získán {empty_resp.value.status}"
        expect(reset_page.password_error).to_be_visible()
        expect(reset_page.password_error).to_have_text("The password field is required.")

        # =====================================================================
        # 2. ACT & ASSERT – Krok 2: Pouze 8 mezer
        # =====================================================================
        with page.expect_response(lambda r: "/reset-password" in r.url and r.request.method == "POST") as ws_resp:
            reset_page.reset_password(password="        ", password_again="        ")
        assert ws_resp.value.status == 422, f"Očekáván HTTP 422 pro mezerníkové heslo, získán {ws_resp.value.status}"
        expect(reset_page.password_error).to_be_visible()
        expect(reset_page.password_error).to_have_text("The password field is required.")

        # =====================================================================
        # 2. ACT & ASSERT – Krok 3: Překročení max + 1 (256 znaků)
        # =====================================================================
        long_password = "A" * 256
        with page.expect_response(lambda r: "/reset-password" in r.url and r.request.method == "POST") as max_resp:
            reset_page.reset_password(password=long_password, password_again=long_password)
        assert max_resp.value.status < 500, f"Heslo 256 znaků způsobilo HTTP {max_resp.value.status}"
        expect(page).to_have_url(re.compile(r".*/password-reset.*"))
        expect(reset_page.password_error).to_be_visible()

        # =====================================================================
        # 2. ACT & 3. ASSERT – Krok 4: Přesné min (8 znaků se speciálními znaky) + přihlášení
        # =====================================================================
        reset_page.reset_password(password="Hěslo!12", password_again="Hěslo!12")
        expect(page).to_have_url(login_page.URL, timeout=10000)

        login_page.login(user["email"], "Hěslo!12")
        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.navbar.logout_button).to_be_visible()

    @pytest.mark.regression
    def test_tc83_auth_password_reset_consumed_token_reuse_and_double_click(self, page: Page):
        """TC-83-AUTH: Opakované použití spotřebovaného resetovacího tokenu a dvojklik při uložení."""
        # =====================================================================
        # 1. ARRANGE (Izolovaný uživatel místo sdíleného test_user)
        # =====================================================================
        user = register_and_login_user(page)
        logout_user(page)

        reset_page = ResetPasswordPage(page)
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)
        token = "single_use_token_sample_83"

        reset_statuses: list[int] = []
        page.on(
            "response",
            lambda r: reset_statuses.append(r.status)
            if "/reset-password" in r.url and r.request.method == "POST"
            else None,
        )

        reset_page.open_with_path_token(token=token, email=user["email"])
        expect(reset_page.form).to_be_visible()

        # =====================================================================
        # 2. ACT & ASSERT – Krok 1: Rychlý dvojklik při uložení nového hesla bez HTTP 500
        # =====================================================================
        reset_page.password_input.fill("NoveHeslo123!")
        reset_page.password_again_input.fill("NoveHeslo123!")
        reset_page.double_click_submit()

        expect(page).to_have_url(login_page.URL, timeout=10000)
        assert reset_statuses and all(status < 500 for status in reset_statuses), (
            f"Dvojklik při resetu hesla způsobil HTTP 5xx: {reset_statuses}"
        )

        # =====================================================================
        # 2. ACT & ASSERT – Krok 2: Zamítnutí původního (starého) hesla
        # =====================================================================
        login_page.login(user["email"], user["password"])
        expect(page).to_have_url(login_page.URL)
        expect(login_page.email_error).to_be_visible()

        # =====================================================================
        # 2. ACT & 3. ASSERT – Krok 3: Zamítnutí spotřebovaného tokenu a přihlášení novým heslem
        # =====================================================================
        reset_page.open_with_path_token(token=token, email=user["email"])
        reset_page.reset_password(password="DalsiHeslo456!", password_again="DalsiHeslo456!")
        expect(reset_page.error_message).to_be_visible()

        login_page.open()
        login_page.login(user["email"], "NoveHeslo123!")
        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.navbar.logout_button).to_be_visible()

    @pytest.mark.regression
    def test_tc84_auth_password_reset_missing_or_malformed_token_in_url(self, page: Page):
        """TC-84-AUTH: Změna hesla s chybějícím nebo malformovaným tokenem v URL."""
        # =====================================================================
        # 1. ARRANGE
        # =====================================================================
        reset_page = ResetPasswordPage(page)
        dialogs: list[str] = []
        page.on("dialog", lambda d: (dialogs.append(d.message), d.dismiss()))

        # =====================================================================
        # 2. ACT & 3. ASSERT – Všechny malformované tokeny bezpečně odmítnuty bez HTTP 500 a XSS
        # =====================================================================
        for malformed_token in ["", "x" * 500, "<script>alert(1)</script>"]:
            reset_page.open_with_path_token(token=malformed_token)
            assert reset_page.last_response is not None, (
                f"Chybí HTTP odpověď pro malformovaný token '{malformed_token[:30]}'"
            )
            assert reset_page.last_response.status < 500, (
                f"Malformovaný token '{malformed_token[:30]}' způsobil HTTP {reset_page.last_response.status}"
            )
            assert dialogs == [], f"Malformovaný token '{malformed_token[:30]}' spustil XSS dialog: {dialogs}"
            expect(reset_page.page_container).to_be_visible()
            expect(reset_page.page_container).to_contain_text(
                re.compile(r"404|neplatn|expiro|chyb|nenalezen|invalid", re.IGNORECASE)
            )

    @pytest.mark.regression
    def test_tc85_auth_email_verification_reopen_used_link_and_resend_for_verified_account(self, page: Page):
        """TC-85-AUTH: Opakované otevření použitého ověřovacího odkazu a znovuzaslání pro ověřený účet."""
        # =====================================================================
        # 1. ARRANGE & 2. ACT – Krok 1: Opakované otevření použitého odkazu
        # =====================================================================
        verify_page = EmailVerificationPage(page)
        verify_page.open_verification_link(token="pouzity_verifikacni_token_85")

        # =====================================================================
        # 3. ASSERT – Krok 1: Bez HTTP 500 + informace o již ověřeném účtu
        # =====================================================================
        assert verify_page.last_response is not None, "Chybí HTTP odpověď pro použitý ověřovací odkaz."
        assert verify_page.last_response.status < 500, (
            f"Opakované otevření ověřovacího odkazu způsobilo HTTP {verify_page.last_response.status}"
        )
        expect(verify_page.container).to_be_visible()
        expect(verify_page.container).to_contain_text(
            re.compile(r"již ověř|ověřeno|potvrzen|domovsk", re.IGNORECASE)
        )

        # =====================================================================
        # 2. ACT & 3. ASSERT – Krok 2: Pro ověřený účet nelze znovu odeslat ověřovací e-mail
        # =====================================================================
        verify_page.open_prompt()
        assert verify_page.last_response is not None, "Chybí HTTP odpověď pro /email/verify."
        assert verify_page.last_response.status < 500, (
            f"Otevření /email/verify pro ověřený účet způsobilo HTTP {verify_page.last_response.status}"
        )
        expect(verify_page.container).to_be_visible()
        expect(verify_page.resend_button).not_to_be_visible()

    @pytest.mark.regression
    def test_tc86_auth_email_verification_malformed_url_params_and_resend_cooldown(self, page: Page):
        """TC-86-AUTH: Malformované parametry ověřovacího URL a hraniční časový limit znovuzaslání."""
        # =====================================================================
        # 1. ARRANGE (Přihlášený neověřený uživatel)
        # =====================================================================
        register_and_login_user(page)
        verify_page = EmailVerificationPage(page)
        dialogs: list[str] = []
        page.on("dialog", lambda d: (dialogs.append(d.message), d.dismiss()))

        # =====================================================================
        # 2. ACT & 3. ASSERT – Krok 1: Malformované ověřovací URL (bez HTTP 500 a XSS)
        # =====================================================================
        for query in ["id=1&hash=corrupted_hash", "token=<script>alert(1)</script>"]:
            verify_page.open_verification_with_query(query=query)
            assert verify_page.last_response is not None, (
                f"Chybí HTTP odpověď pro malformovaný parametr '{query}'"
            )
            assert verify_page.last_response.status < 500, (
                f"Malformovaný ověřovací parametr '{query}' způsobil HTTP {verify_page.last_response.status}"
            )
            assert dialogs == [], f"Malformovaný ověřovací parametr '{query}' spustil XSS: {dialogs}"
            expect(verify_page.container).to_be_visible()
            expect(verify_page.container).to_contain_text(
                re.compile(r"neplatn|expiro|chyb|invalid|podpis", re.IGNORECASE)
            )

        # =====================================================================
        # 2. ACT & 3. ASSERT – Krok 2: Znovuzaslání po uplynutí 60s cooldownu (bez time.sleep)
        # =====================================================================
        verify_page.open_prompt()
        expect(verify_page.resend_button).to_be_visible()
        verify_page.click_resend()
        expect(verify_page.success_feedback).to_be_visible()

        cooldown_ms = 62000
        page.wait_for_function(
            "ms => (window.__tc86CooldownEnd = window.__tc86CooldownEnd || (Date.now() + ms)) && Date.now() >= window.__tc86CooldownEnd",
            arg=cooldown_ms,
            timeout=cooldown_ms + 15000,
        )

        verify_page.click_resend()
        expect(verify_page.success_feedback).to_be_visible()


