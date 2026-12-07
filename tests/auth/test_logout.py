"""
Automatizované E2E testy pro odhlášení a správu sezení (Authentication - Logout & Session).
========================================================================================
Architektura testů:
- Framework: Pytest + Playwright
- Vzor: Page Object Model (POM) + Shared Helpers (DRY)
- Markery: @pytest.mark.auth, @pytest.mark.smoke
"""

import re
import pytest
from playwright.sync_api import Page, expect
from helpers.auth_helpers import login_user, register_and_login_user
from pages.courses_page import CoursesPage
from pages.home_page import HomePage
from pages.profile_page import ProfilePage


@pytest.mark.auth
class TestLogoutAndSession:
    """Testovací sada pro životní cyklus odhlášení a stabilitu přihlašovací relace."""

    @pytest.mark.smoke
    def test_tc11_auth_login_and_logout_lifecycle(self, page: Page, test_user: dict):
        """TC-11-AUTH: E2E test kompletního životního cyklu (Login -> Logout -> kontrola Zpět a /profile)."""
        # 1. ARRANGE: Přihlášení přes sdílený helper a otevření privátního profilu
        courses_page = login_user(page, test_user["email"], test_user["password"])
        profile_page = ProfilePage(page)
        profile_page.open()
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.form).to_be_visible()

        # 2. ACT: Odhlášení z horní navigace
        courses_page.logout()

        # 3. ASSERT: Přesměrování na veřejnou stránku a zánik relace
        expect(courses_page.login_link).to_be_visible()
        expect(courses_page.logout_button).not_to_be_visible()
        expect(page).to_have_url(courses_page.URL)

        # Krok 2 (US-03 AK-4): Návrat tlačítkem Zpět a přímý pokus o otevření /profile nesmí zpřístupnit profil
        page.go_back()
        expect(courses_page.login_link).to_be_visible()
        expect(courses_page.logout_button).not_to_be_visible()
        expect(profile_page.form).not_to_be_visible()

        profile_page.open()
        expect(profile_page.navbar.login_link).to_be_visible()
        expect(profile_page.navbar.logout_button).not_to_be_visible()
        expect(page).not_to_have_url(profile_page.URL)
        expect(profile_page.form).not_to_be_visible()

    @pytest.mark.regression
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

    @pytest.mark.regression
    def test_tc78_auth_duplicate_logout_double_click_and_two_tabs(self, page: Page):
        """TC-78-AUTH: Duplicitní odhlášení (rychlý dvojklik a opakované odhlášení ve dvou záložkách)."""
        # =====================================================================
        # 1. ARRANGE (Přihlášený izolovaný uživatel v Záložce A na /home a Záložce B na /courses)
        # =====================================================================
        register_and_login_user(page)
        home_page_a = HomePage(page)
        expect(page).to_have_url(home_page_a.URL, timeout=10000)
        expect(home_page_a.navbar.logout_button).to_be_visible()

        statuses_a: list[int] = []
        page.on(
            "response",
            lambda r: statuses_a.append(r.status)
            if "/logout" in r.url and r.request.method == "POST"
            else None,
        )

        tab_b = page.context.new_page()
        try:
            courses_page_b = CoursesPage(tab_b)
            courses_page_b.open()
            expect(courses_page_b.navbar.logout_button).to_be_visible()

            statuses_b: list[int] = []
            tab_b.on(
                "response",
                lambda r: statuses_b.append(r.status)
                if "/logout" in r.url and r.request.method == "POST"
                else None,
            )

            # =================================================================
            # 2. ACT – Krok 1: Rychlý dvojklik na Odhlásit se v Záložce A
            # =================================================================
            public_url_pattern = re.compile(
                rf"^({re.escape(home_page_a.URL)}|{re.escape(courses_page_b.URL)})/?$"
            )
            home_page_a.navbar.logout_button.dblclick()

            expect(page).to_have_url(public_url_pattern, timeout=10000)
            expect(home_page_a.navbar.login_link).to_be_visible()
            expect(home_page_a.navbar.logout_button).not_to_be_visible()
            assert all(status < 500 for status in statuses_a), (
                f"Dvojklik na odhlášení v Záložce A způsobil HTTP 5xx: {statuses_a}"
            )

            # =================================================================
            # 2. ACT & 3. ASSERT – Krok 2: Odhlášení v Záložce B s již ukončenou relací
            # =================================================================
            with tab_b.expect_response(lambda r: "/logout" in r.url and r.request.method == "POST"):
                courses_page_b.logout()

            assert all(status < 500 and status != 419 for status in statuses_b), (
                f"Opakované odhlášení v Záložce B vrátilo chybu 500/419: {statuses_b}"
            )
            expect(tab_b).to_have_url(public_url_pattern, timeout=10000)
            expect(courses_page_b.navbar.login_link).to_be_visible()
            expect(courses_page_b.navbar.logout_button).not_to_be_visible()
        finally:
            tab_b.close()


