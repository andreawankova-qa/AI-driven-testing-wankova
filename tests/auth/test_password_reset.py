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
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage
from pages.email_verification_page import EmailVerificationPage
from pages.login_page import LoginPage
from helpers.auth_helpers import register_and_login_user, logout_user
from config.settings import settings


@pytest.mark.auth
class TestPasswordReset:
    """Testovací sada pro ověření toku obnovy zapomenutého hesla a ověření e-mailu."""

    @pytest.mark.regression
    def test_tc12_auth_forgot_password_request_submission(self, page: Page, lecturer_user: dict):
        """TC-12-AUTH: Odeslání požadavku na obnovu zapomenutého hesla přímo přes Page Object (DRY princip)."""
        forgot_password_page = ForgotPasswordPage(page)
        forgot_password_page.open()

        expect(forgot_password_page.info_text).to_be_visible()
        expect(forgot_password_page.info_text).to_contain_text("Zapoměli jste své heslo?")

        forgot_password_page.request_password_reset(lecturer_user["email"])

        expect(page).to_have_url(forgot_password_page.URL)
        expect(forgot_password_page.submit_button).to_be_visible()

    @pytest.mark.regression
    def test_tc13_auth_forgot_password_invalid_or_empty_email_validation(self, page: Page):
        """TC-13-AUTH: Žádost o reset s neplatným / prázdným e-mailem."""
        forgot_password_page = ForgotPasswordPage(page)
        forgot_password_page.open()

        # 1. Prázdný e-mail
        forgot_password_page.submit()
        expect(page).to_have_url(forgot_password_page.URL)

        # 2. Neplatný formát e-mailu
        forgot_password_page.fill_email("neplatny-email-bez-zavinace")
        forgot_password_page.submit()
        expect(page).to_have_url(forgot_password_page.URL)
        expect(forgot_password_page.submit_button).to_be_visible()

    # =========================================================================
    # 2. DOKONČENÍ ZMĚNY HESLA POMOCÍ TOKENU (US-05)
    # =========================================================================

    @pytest.mark.regression
    @pytest.mark.xfail(
        reason="BR-03: Chybějící klientské rozhraní formuláře pro nastavení nového hesla na /reset-password",
        strict=True
    )
    def test_tc14_auth_successful_password_reset_with_valid_token(self, page: Page):
        """TC-14-AUTH: Úspěšná změna hesla pomocí platného tokenu."""
        reset_page = ResetPasswordPage(page)
        login_page = LoginPage(page)

        # Otevření stránky resetu s platným tokenem
        reset_page.open(token="valid_sample_token_xyz123", email="tester@kitner.cz")

        # Ověření zobrazení formuláře pro zadání nového hesla
        expect(reset_page.password_input).to_be_visible()
        expect(reset_page.password_again_input).to_be_visible()
        expect(reset_page.submit_button).to_be_visible()

        # Odeslání nového hesla
        reset_page.reset_password(password="NoveBezpecneHeslo123!", password_again="NoveBezpecneHeslo123!")

        # Ověření přesměrování na login s potvrzením
        expect(page).to_have_url(login_page.URL, timeout=10000)

    @pytest.mark.regression
    def test_tc15_auth_password_reset_invalid_or_expired_token(self, page: Page):
        """TC-15-AUTH: Pokus o změnu hesla s neplatným nebo expirovaným tokenem."""
        reset_page = ResetPasswordPage(page)

        # Otevření stránky resetu s neplatným tokenem
        reset_page.open(token="neplatny_nebo_expirovany_token_404", email="tester@kitner.cz")

        # Systém musí zamezit přístupu k formuláři změny hesla
        expect(reset_page.form).not_to_be_visible()
        expect(reset_page.password_input).not_to_be_visible()

    @pytest.mark.regression
    @pytest.mark.xfail(
        reason="BR-03: Chybějící klientské rozhraní formuláře pro nastavení nového hesla na /reset-password",
        strict=True
    )
    def test_tc16_auth_password_reset_mismatched_confirmation(self, page: Page):
        """TC-16-AUTH: Změna hesla s neshodným potvrzením nového hesla."""
        reset_page = ResetPasswordPage(page)
        reset_page.open(token="valid_sample_token_xyz123", email="tester@kitner.cz")

        expect(reset_page.password_input).to_be_visible()
        expect(reset_page.password_again_input).to_be_visible()

        reset_page.reset_password(password="PrvniHeslo123!", password_again="DruheOdlišneHeslo456!")
        expect(reset_page.password_error).to_be_visible()

    @pytest.mark.regression
    @pytest.mark.xfail(
        reason="BR-03: Chybějící klientské rozhraní formuláře pro nastavení nového hesla na /reset-password",
        strict=True
    )
    def test_tc16_auth_password_reset_short_password(self, page: Page):
        """TC-16-AUTH: Změna hesla s heslem nesplňujícím minimální délku 8 znaků."""
        reset_page = ResetPasswordPage(page)
        reset_page.open(token="valid_sample_token_xyz123", email="tester@kitner.cz")

        expect(reset_page.password_input).to_be_visible()
        expect(reset_page.password_again_input).to_be_visible()

        reset_page.reset_password(password="12345", password_again="12345")
        expect(reset_page.password_error).to_be_visible()

    # =========================================================================
    # 3. OVĚŘENÍ E-MAILOVÉ ADRESY (EMAIL VERIFICATION - US-06)
    # =========================================================================

    @pytest.mark.regression
    @pytest.mark.xfail(
        reason="BR-05: Stránka /overeni-emailu vrací prázdný kontejner bez rozhraní pro potvrzení ověření e-mailu",
        strict=True,
    )
    def test_tc17_auth_email_verification_success(self, page: Page):
        """TC-17-AUTH: Úspěšné ověření e-mailu přes platný odkaz."""
        verify_page = EmailVerificationPage(page)
        verify_page.open_verification_link(token="platny_verifikacni_token_123")

        # Ověření zobrazení potvrzující zprávy o úspěšném ověření (nejen prázdného kontejneru)
        expect(verify_page.container).to_be_visible()
        expect(verify_page.container).to_contain_text(re.compile(r"ověř|úspěš|potvrz", re.IGNORECASE))

    @pytest.mark.regression
    @pytest.mark.xfail(
        reason="BR-05: Stránka /overeni-emailu vrací prázdný kontejner bez chybového hlášení pro neplatný token",
        strict=True,
    )
    def test_tc18_auth_email_verification_invalid_link(self, page: Page):
        """TC-18-AUTH: Pokus o ověření e-mailu s neplatným odkazem."""
        verify_page = EmailVerificationPage(page)
        verify_page.open_verification_link(token="neplatny_token_xyz")

        # Ověření zamítnutí a zobrazení chybové informace o neplatném odkazu
        expect(verify_page.container).to_be_visible()
        expect(verify_page.container).to_contain_text(re.compile(r"neplatn|expiro|chyb", re.IGNORECASE))

    @pytest.mark.regression
    @pytest.mark.xfail(
        reason="BR-05: Stránka /email/verify vrací prázdný kontejner bez UI pro znovuzaslání ověřovacího e-mailu",
        strict=True,
    )
    def test_tc19_auth_resend_verification_email_rate_limit(self, page: Page):
        """TC-19-AUTH: Znovuzaslání ověřovacího e-mailu a časový limit."""
        verify_page = EmailVerificationPage(page)
        verify_page.open_prompt()

        # Ověření zobrazení výzvy a obsahu pro znovuzaslání ověřovacího e-mailu
        expect(verify_page.container).to_be_visible()
        expect(verify_page.container).to_contain_text(re.compile(r"odeslat|ověř|e-mail", re.IGNORECASE))

    # =========================================================================
    # 4. ROZŠÍŘENÉ HRANIČNÍ, NEGATIVNÍ A BEZPEČNOSTNÍ SCÉNÁŘE (TC-79 až TC-86)
    # =========================================================================

    @pytest.mark.regression
    @pytest.mark.xfail(
        reason="Product Bug: Odeslání žádosti o reset hesla pro existující e-mail na /forgot-password vrací HTTP 500 (chyba SMTP autentizace) a nezobrazí potvrzení.",
        strict=True,
    )
    def test_tc79_auth_forgot_password_boundary_invalid_formats_and_normalization(
        self, page: Page
    ):
        """TC-79-AUTH: Hraniční délky, neplatné formáty a normalizace e-mailu při žádosti o reset hesla."""
        # =====================================================================
        # 1. ARRANGE (Izolovaný registrovaný účet, aby test nebyl ovlivněn cooldownem)
        # =====================================================================
        user = register_and_login_user(page)
        logout_user(page)

        forgot_page = ForgotPasswordPage(page)
        dialogs: list[str] = []
        page.on("dialog", lambda d: (dialogs.append(d.message), d.dismiss()))
        forgot_page.open()

        # =====================================================================
        # 2. ACT & ASSERT – Krok 1a: Pouze mezery
        # =====================================================================
        with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST") as ws_resp:
            forgot_page.request_password_reset("   ")
        assert ws_resp.value.status == 422, f"Očekáván HTTP 422 pro mezery, získán {ws_resp.value.status}"
        expect(page).to_have_url(forgot_page.URL)
        expect(forgot_page.email_error).to_be_visible()
        expect(forgot_page.email_error).to_have_text("The email field is required.")

        # =====================================================================
        # 2. ACT & ASSERT – Krok 1b: Neplatné formáty e-mailu bez XSS
        # =====================================================================
        for invalid_email in ["student@", "student kitner@example.com", "<script>@example.com"]:
            forgot_page.request_password_reset(invalid_email)
            expect(page).to_have_url(forgot_page.URL)
            expect(forgot_page.submit_button).to_be_visible()
            assert forgot_page.is_email_valid_html5() is False, (
                f"HTML5 validace měla odmítnout neplatný e-mail '{invalid_email}'"
            )
        assert dialogs == [], f"Neplatný e-mail s XSS spustil dialog: {dialogs}"

        # =====================================================================
        # 2. ACT & ASSERT – Krok 1c: Extrémně dlouhý e-mail (max + 1, > 255 znaků)
        # =====================================================================
        long_email = f"{'a' * 250}@example.com"
        with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST") as long_resp:
            forgot_page.request_password_reset(long_email)
        assert long_resp.value.status < 500, f"Dlouhý e-mail způsobil HTTP {long_resp.value.status}"
        expect(page).to_have_url(forgot_page.URL)
        expect(forgot_page.email_error).to_be_visible()

        # =====================================================================
        # 2. ACT & 3. ASSERT – Krok 2: Normalizace platného e-mailu (trim + case-insensitive)
        # =====================================================================
        normalized_input = f"  {user['email'].upper()}  "
        with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST") as ok_resp:
            forgot_page.request_password_reset(normalized_input)
        assert ok_resp.value.status < 500, (
            f"Normalizovaný platný e-mail způsobil chybu serveru HTTP {ok_resp.value.status}"
        )
        expect(forgot_page.success_feedback).to_be_visible()

    @pytest.mark.regression
    @pytest.mark.xfail(
        reason="Product Bug: /forgot-password vrací HTTP 422 'We can't find a user with that email address.' pro neexistující e-mail (OWASP enumerace účtů).",
        strict=True,
    )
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
    @pytest.mark.xfail(
        reason="Product Bug: První žádost o obnovu hesla na /forgot-password padá na HTTP 500 (chyba SMTP autentizace) při rychlém dvojkliku.",
        strict=True,
    )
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
    @pytest.mark.xfail(
        reason="Product Bug (BR-03 + SMTP 500): /forgot-password padá na HTTP 500 (nelze získat platný token) a formulář /password-reset/<token> nezobrazuje chyby neplatného tokenu.",
        strict=True,
    )
    def test_tc82_auth_password_reset_boundary_lengths_whitespace_and_special_chars(
        self, page: Page, test_user: dict
    ):
        """TC-82-AUTH: Hraniční délky, prázdné/mezerníkové vstupy a speciální znaky při změně hesla."""
        # =====================================================================
        # 1. ARRANGE
        # =====================================================================
        reset_page = ResetPasswordPage(page)
        login_page = LoginPage(page)
        reset_page.open_with_path_token(token="valid_sample_token_xyz123", email=test_user["email"])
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

        # =====================================================================
        # 2. ACT & 3. ASSERT – Krok 4: Přesné min (8 znaků se speciálními znaky a diakritikou)
        # =====================================================================
        reset_page.reset_password(password="Hěslo!12", password_again="Hěslo!12")
        expect(page).to_have_url(login_page.URL, timeout=10000)

    @pytest.mark.smoke
    @pytest.mark.xfail(
        reason="Product Bug (BR-03 + SMTP 500): Nelze získat platný jednorázový resetovací token (/forgot-password vrací HTTP 500) a UI /password-reset/<token> nezobrazuje chybu spotřebovaného tokenu.",
        strict=True,
    )
    def test_tc83_auth_password_reset_consumed_token_reuse_and_double_click(
        self, page: Page, test_user: dict
    ):
        """TC-83-AUTH: Opakované použití spotřebovaného resetovacího tokenu a dvojklik při uložení."""
        # =====================================================================
        # 1. ARRANGE
        # =====================================================================
        reset_page = ResetPasswordPage(page)
        login_page = LoginPage(page)
        token = "single_use_token_sample_83"
        reset_page.open_with_path_token(token=token, email=test_user["email"])
        expect(reset_page.form).to_be_visible()

        # =====================================================================
        # 2. ACT – Krok 1: Rychlý dvojklik při uložení nového hesla
        # =====================================================================
        reset_page.password_input.fill("NoveHeslo123!")
        reset_page.password_again_input.fill("NoveHeslo123!")
        reset_page.double_click_submit()

        # =====================================================================
        # 3. ASSERT – Přesměrování na login a zamítnutí opakovaného použití tokenu
        # =====================================================================
        expect(page).to_have_url(login_page.URL, timeout=10000)

        reset_page.open_with_path_token(token=token, email=test_user["email"])
        reset_page.reset_password(password="DalsiHeslo456!", password_again="DalsiHeslo456!")
        expect(reset_page.error_message).to_be_visible()

    @pytest.mark.regression
    @pytest.mark.xfail(
        reason="Product Bug: Chybějící/malformovaný token na /password-reset/ zobrazí prázdnou stránku bez 404/chybové hlášky a pro dlouhý token vykreslí formulář bez chyby neplatného odkazu.",
        strict=True,
    )
    def test_tc84_auth_password_reset_missing_or_malformed_token_in_url(self, page: Page):
        """TC-84-AUTH: Změna hesla s chybějícím nebo malformovaným tokenem v URL."""
        # =====================================================================
        # 1. ARRANGE
        # =====================================================================
        reset_page = ResetPasswordPage(page)
        dialogs: list[str] = []
        page.on("dialog", lambda d: (dialogs.append(d.message), d.dismiss()))

        # =====================================================================
        # 2. ACT & ASSERT – XSS a chybějící token nesmí spustit XSS ani HTTP 500
        # =====================================================================
        for malformed_token in ["", "x" * 500, "<script>alert(1)</script>"]:
            reset_page.open_with_path_token(token=malformed_token)
            assert dialogs == [], f"Malformovaný token '{malformed_token[:30]}' spustil XSS dialog: {dialogs}"

        # Očekává se bezpečné odmítnutí s viditelnou chybovou hláškou nebo 404 stránkou
        expect(reset_page.page_container).to_contain_text(
            re.compile(r"404|neplatn|expiro|chyb|nenalezen|invalid", re.IGNORECASE)
        )

    @pytest.mark.regression
    @pytest.mark.xfail(
        reason="BR-05: Stránky /overeni-emailu a /email/verify vrací prázdný kontejner bez rozhraní pro ověření e-mailu a znovuzaslání.",
        strict=True,
    )
    def test_tc85_auth_email_verification_reopen_used_link_and_resend_for_verified_account(self, page: Page):
        """TC-85-AUTH: Opakované otevření použitého ověřovacího odkazu a znovuzaslání pro ověřený účet."""
        # =====================================================================
        # 1. ARRANGE & 2. ACT
        # =====================================================================
        verify_page = EmailVerificationPage(page)
        verify_page.open_verification_link(token="pouzity_verifikacni_token_85")

        # =====================================================================
        # 3. ASSERT – Informace o již ověřeném účtu bez chyby 500
        # =====================================================================
        expect(verify_page.container).to_be_visible()
        expect(verify_page.container).to_contain_text(
            re.compile(r"již ověř|ověřeno|potvrzen|domovsk", re.IGNORECASE)
        )

    @pytest.mark.regression
    @pytest.mark.xfail(
        reason="BR-05: Stránky /overeni-emailu a /email/verify vrací prázdný kontejner bez validace malformovaných parametrů a bez UI pro znovuzaslání.",
        strict=True,
    )
    def test_tc86_auth_email_verification_malformed_url_params_and_resend_cooldown(self, page: Page):
        """TC-86-AUTH: Malformované parametry ověřovacího URL a hraniční časový limit znovuzaslání."""
        # =====================================================================
        # 1. ARRANGE
        # =====================================================================
        verify_page = EmailVerificationPage(page)
        dialogs: list[str] = []
        page.on("dialog", lambda d: (dialogs.append(d.message), d.dismiss()))

        # =====================================================================
        # 2. ACT – Otevření malformovaných ověřovacích URL (bez podpisu, s XSS)
        # =====================================================================
        for query in ["id=1&hash=corrupted_hash", "token=<script>alert(1)</script>"]:
            verify_page.open_verification_with_query(query=query)
            assert dialogs == [], f"Malformovaný ověřovací parametr '{query}' spustil XSS: {dialogs}"

        # =====================================================================
        # 3. ASSERT – Chybová hláška pro malformovaný odkaz (bez HTTP 500 a bez XSS)
        # =====================================================================
        expect(verify_page.container).to_be_visible()
        expect(verify_page.container).to_contain_text(
            re.compile(r"neplatn|expiro|chyb|invalid|podpis", re.IGNORECASE)
        )


