"""
Automatizované E2E testy pro Modul 5: Profil a domovská nástěnka (User Profile & Dashboard).
========================================================================================
Pokrývá testovací případy:
- TC-39-PRF: Zobrazení personalizovaného uvítání na domovské nástěnce
- TC-40-PRF: Úspěšná aktualizace údajů profilu (jméno, IČO, telefon)
- TC-41-PRF: Validace formátu IČO a telefonu v profilu
- TC-42-PRF: Pokus o změnu e-mailu na již obsazenou adresu
- TC-56-PRF: Validace povinnosti jména/e-mailu a neplatného formátu e-mailu v profilu
"""

import re
import pytest
from playwright.sync_api import Page, expect
from pages.home_page import HomePage
from pages.profile_page import ProfilePage
from helpers.auth_helpers import login_user
from utils.data_generator import generate_valid_ico, generate_invalid_ico


@pytest.mark.profile
class TestUserProfileAndDashboard:
    """Testovací sada pro domovskou nástěnku a profil uživatele."""

    @pytest.fixture(autouse=True)
    def setup_logged_in_user(self, page: Page, test_user: dict):
        """Přihlásí testovacího uživatele před každým testem."""
        login_user(page, test_user["email"], test_user["password"])

    @pytest.mark.smoke
    def test_tc39_prf_personalized_welcome_dashboard(self, page: Page, test_user: dict):
        """TC-39-PRF: Zobrazení personalizovaného uvítání na domovské nástěnce."""
        home_page = HomePage(page)
        home_page.open()

        expect(home_page.welcome_section).to_be_visible()
        expect(home_page.welcome_section).to_contain_text(test_user["name"])

    @pytest.mark.smoke
    def test_tc40_prf_display_and_update_profile(self, page: Page, test_user: dict):
        """TC-40-PRF: Předvyplnění údajů, úspěšná aktualizace profilu a přesměrování na /home."""
        profile_page = ProfilePage(page)
        home_page = HomePage(page)
        profile_page.open()

        expect(profile_page.heading).to_be_visible()
        expect(profile_page.name_input).to_have_value(test_user["name"])
        expect(profile_page.email_input).to_have_value(test_user["email"])

        valid_ico = generate_valid_ico()
        valid_phone = "+420 777 999 888"

        profile_page.update_profile(ico=valid_ico, phone=valid_phone)

        # US-17: Po uložení je uživatel přesměrován na domovskou stránku
        expect(page).to_have_url(home_page.URL, timeout=10000)
        expect(home_page.welcome_section).to_be_visible()
        page.wait_for_load_state("networkidle")

        # Ověření perzistence uložených dat po návratu do profilu
        profile_page.open()
        page.wait_for_load_state("networkidle")
        expect(profile_page.ico_input).to_have_value(valid_ico)
        expect(profile_page.phone_input).to_have_value(valid_phone)

    @pytest.mark.regression
    def test_tc41_prf_ico_and_phone_validation_in_profile(self, page: Page):
        """TC-41-PRF: Validace formátu IČO a telefonu v profilu."""
        profile_page = ProfilePage(page)
        profile_page.open()

        invalid_ico = generate_invalid_ico()
        profile_page.update_profile(ico=invalid_ico, phone="123")

        # Formulář zůstává zobrazen
        expect(profile_page.form).to_be_visible()

    @pytest.mark.regression
    def test_tc42_prf_duplicate_email_change_rejected(self, page: Page, test_user: dict, lecturer_user: dict):
        """TC-42-PRF: Pokus o změnu e-mailu na již obsazenou adresu je odmítnut."""
        profile_page = ProfilePage(page)
        profile_page.open()

        # Pokus o nastavení e-mailu existujícího lektora
        profile_page.email_input.fill(lecturer_user["email"])
        profile_page.save_button.click()

        # Znovunačtení profilu ověří, že e-mail nebyl přepsán na cizí adresu
        profile_page.open()
        expect(profile_page.email_input).to_have_value(test_user["email"])

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "name_override, email_override, error_attr, expected_error",
        [
            pytest.param(
                "",
                None,
                "name_error",
                re.compile(r"jmén|name|povinn|required", re.IGNORECASE),
                marks=pytest.mark.xfail(
                    reason=(
                        "BR-10 (US-17 AK-2): Aplikace nemá klientskou validaci povinnosti jména v profilu, "
                        "ignoruje HTTP 422 z POST /api/users/edit a tiše přesměruje uživatele na /home bez chyby"
                    ),
                    strict=True,
                ),
                id="empty-name",
            ),
            pytest.param(
                None,
                "",
                "email_error",
                "Neplatný email",
                id="empty-email",
            ),
            pytest.param(
                None,
                "neplatny-email-bez-zavinace",
                "email_error",
                "Neplatný email",
                id="invalid-email-format",
            ),
        ],
    )
    def test_tc56_prf_required_name_email_and_email_format_validation(
        self,
        page: Page,
        test_user: dict,
        name_override: str,
        email_override: str,
        error_attr: str,
        expected_error,
    ):
        """TC-56-PRF: Validace povinnosti jména/e-mailu a neplatného formátu e-mailu v profilu."""
        # 1. ARRANGE: Otevření profilu a ověření výchozích předvyplněných hodnot
        profile_page = ProfilePage(page)
        profile_page.open()
        expect(profile_page.form).to_be_visible()
        expect(profile_page.name_input).to_have_value(test_user["name"])
        expect(profile_page.email_input).to_have_value(test_user["email"])

        target_name = test_user["name"] if name_override is None else name_override
        target_email = test_user["email"] if email_override is None else email_override

        # 2. ACT: Vyplnění testované neplatné kombinace (s platným IČO/telefonem pro izolaci validace) a odeslání
        profile_page.update_profile(
            name=target_name,
            email=target_email,
            ico=generate_valid_ico(),
            phone="+420 777 999 888",
        )

        # 3. ASSERT: 3úrovňové ověření (Routing, Session, UI Feedback + zachování původních dat)
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.navbar.logout_button).to_be_visible()

        error_locator = getattr(profile_page, error_attr)
        expect(error_locator).to_be_visible()
        expect(error_locator).to_have_text(expected_error)

        # Ověření perzistence původních údajů uživatele na serveru
        profile_page.open()
        expect(profile_page.name_input).to_have_value(test_user["name"])
        expect(profile_page.email_input).to_have_value(test_user["email"])

