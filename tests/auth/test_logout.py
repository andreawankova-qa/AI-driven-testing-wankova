"""
Automatizované E2E testy pro odhlášení a správu sezení (Authentication - Logout & Session).
========================================================================================
Architektura testů:
- Framework: Pytest + Playwright
- Vzor: Page Object Model (POM) + Shared Helpers (DRY)
- Markery: @pytest.mark.auth, @pytest.mark.smoke
"""

import pytest
from playwright.sync_api import Page, expect
from helpers.auth_helpers import login_user
from pages.profile_page import ProfilePage


@pytest.mark.auth
class TestLogoutAndSession:
    """Testovací sada pro životní cyklus odhlášení a stabilitu přihlašovací relace."""

    @pytest.mark.smoke
    def test_tc11_auth_login_and_logout_lifecycle(self, page: Page, test_user: dict):
        """TC-11-AUTH: E2E test kompletního životního cyklu (Login -> Logout)."""
        # 1. Přihlášení přes sdílený helper (DRY princip)
        courses_page = login_user(page, test_user["email"], test_user["password"])

        # 2. Odhlášení
        courses_page.logout()

        # 3. Ověření ukončení relace (nejprve pozitivní indikátor ustálení nového stavu)
        expect(courses_page.login_link).to_be_visible()
        expect(courses_page.logout_button).not_to_be_visible()

    @pytest.mark.smoke
    def test_tc50_auth_session_persists_after_page_reload(self, page: Page, test_user: dict):
        """TC-50-AUTH: Přetrvání přihlášení po obnovení stránky (F5 / reload)."""
        # =====================================================================
        # 1. ARRANGE
        # =====================================================================
        courses_page = login_user(page, test_user["email"], test_user["password"])
        profile_page = ProfilePage(page)

        # =====================================================================
        # 2. ACT (Obnovení katalogu, přechod do privátní sekce a druhé obnovení)
        # =====================================================================
        page.reload()

        # =====================================================================
        # 3. ASSERT (Routing + Session + UI dle role po prvním reloadu)
        # =====================================================================
        expect(page).to_have_url(courses_page.URL)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(courses_page.navbar.my_courses_link).to_be_visible()
        expect(courses_page.navbar.profile_link).to_be_visible()
        expect(courses_page.navbar.home_link).to_be_visible()
        expect(courses_page.navbar.login_link).not_to_be_visible()

        # Přechod do privátní sekce (/profile) a opětovné obnovení stránky (F5)
        courses_page.navbar.click_profile()
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.heading).to_be_visible()

        page.reload()

        # Ověření zachování relace a dat uživatele i po reloadu privátní sekce
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.navbar.logout_button).to_be_visible()
        expect(profile_page.navbar.my_courses_link).to_be_visible()
        expect(profile_page.navbar.profile_link).to_be_visible()
        expect(profile_page.navbar.login_link).not_to_be_visible()
        expect(profile_page.heading).to_be_visible()
        expect(profile_page.email_input).to_have_value(test_user["email"])

