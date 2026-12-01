"""
Automatizované E2E testy pro indikátor načítání a ošetření chyb komunikace se serverem (Modul 7 – US-22, US-25).
===============================================================================================================
Architektura testů:
- Framework: Pytest + Playwright
- Vzor: Page Object Model (POM)
- Markery: @pytest.mark.navigation, @pytest.mark.smoke, @pytest.mark.regression
- Pokrytí: TC-63-NAV, TC-64-NAV, TC-68-NAV, TC-69-NAV, TC-70-NAV, TC-115-NAV, TC-119-NAV, TC-120-NAV
"""

import pytest
from playwright.sync_api import Page, Route, expect

from config.settings import settings
from helpers.auth_helpers import login_lecturer, login_user, register_and_login_user
from pages.course_detail_page import CourseDetailPage
from pages.courses_page import CoursesPage
from pages.enrollment_page import EnrollmentPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.home_page import HomePage
from pages.my_courses_page import MyCoursesPage
from pages.participants_page import ParticipantsPage
from pages.profile_page import ProfilePage
from utils.data_generator import generate_valid_ico


class _DeferredRouteGate:
    """Deterministická brána pro zadržení a následné uvolnění API požadavku přes page.route() bez time.sleep()."""

    def __init__(self, page: Page, url_pattern: str, method: str = "GET"):
        self.page = page
        self.url_pattern = url_pattern
        self.method = method
        self._released = False
        self._pending: list[Route] = []

    def _handler(self, route: Route) -> None:
        if not self._released and route.request.method == self.method:
            self._pending.append(route)
        else:
            route.continue_()

    def __enter__(self) -> "_DeferredRouteGate":
        self.page.route(self.url_pattern, self._handler)
        return self

    def release(self) -> None:
        """Uvolní všechny zadržené požadavky a propustí případné následující."""
        self._released = True
        for route in list(self._pending):
            route.continue_()
        self._pending.clear()

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.release()
        self.page.unroute(self.url_pattern, self._handler)


@pytest.mark.navigation
class TestLoadingAndErrors:
    """Testovací sada pro indikátor načítání 'Loading...' (US-22) a zpětnou vazbu / chyby komunikace (US-25)."""

    # ------------------------------------------------------------------
    # US-22: Indikátor načítání "Loading..." (TC-63-NAV, TC-64-NAV)
    # ------------------------------------------------------------------

    @pytest.mark.regression
    def test_tc63_nav_loading_indicator_on_courses_catalog(self, page: Page):
        """TC-63-NAV: Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem v katalogu kurzů (/courses)."""
        # Arrange
        courses_page = CoursesPage(page)

        with _DeferredRouteGate(page, "**/api/courses") as gate:
            # Act – otevření stránky a vyčkání na odeslání GET /api/courses
            with page.expect_request("**/api/courses"):
                courses_page.navigate_dom_loaded(courses_page.URL)

            # Assert – během načítání je viditelný indikátor Loading...
            expect(page).to_have_url(courses_page.URL)
            expect(courses_page.loading_indicator).to_be_visible()

            # Act – uvolnění API odpovědi
            gate.release()

            # Assert – indikátor zmizí a nahradí jej obsah katalogu
            expect(courses_page.courses_header).to_be_visible()
            expect(courses_page.primary_course_card).to_be_visible()
            expect(courses_page.loading_indicator).not_to_be_visible()

    @pytest.mark.regression
    def test_tc63_nav_loading_indicator_on_course_detail(self, page: Page):
        """TC-63-NAV: Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem na detailu kurzu (/courses/:id)."""
        # Arrange
        course_detail_page = CourseDetailPage(page, course_id=1)

        with _DeferredRouteGate(page, "**/api/courses/1/iterations") as gate:
            # Act – otevření detailu kurzu a vyčkání na odeslání GET /api/courses/1/iterations
            with page.expect_request("**/api/courses/1/iterations"):
                course_detail_page.navigate_dom_loaded(course_detail_page.URL)

            # Assert – indikátor Loading... je viditelný před dokončením odpovědi
            expect(page).to_have_url(course_detail_page.URL)
            expect(course_detail_page.loading_indicator).to_be_visible()

            # Act – uvolnění API odpovědi
            gate.release()

            # Assert – indikátor zmizí a je nahrazen obsahem detailu kurzu
            expect(course_detail_page.container).to_be_visible()
            expect(course_detail_page.heading).to_be_visible()
            expect(course_detail_page.runs_heading).to_be_visible()
            expect(course_detail_page.loading_indicator).not_to_be_visible()

    @pytest.mark.regression
    def test_tc63_nav_loading_indicator_on_my_courses_and_profile(self, page: Page, test_user: dict):
        """TC-63-NAV: Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem v Moje kurzy a na profilu."""
        # Arrange – přihlášení zákazníka
        login_user(page, test_user["email"], test_user["password"])
        my_courses_page = MyCoursesPage(page)
        profile_page = ProfilePage(page)

        with _DeferredRouteGate(page, "**/api/courses/my") as gate:
            # Act – otevření /my-courses a vyčkání na odeslání GET /api/courses/my
            with page.expect_request("**/api/courses/my"):
                my_courses_page.navigate_dom_loaded(my_courses_page.URL)

            # Assert – zobrazení indikátoru Loading...
            expect(page).to_have_url(my_courses_page.URL)
            expect(my_courses_page.loading_indicator).to_be_visible()

            # Act – uvolnění API odpovědi
            gate.release()

            # Assert – nahrazení indikátoru obsahem sekce Moje kurzy
            expect(my_courses_page.navbar.logout_button).to_be_visible()
            expect(my_courses_page.section).to_be_visible()
            expect(my_courses_page.title).to_have_text("Mé zapsané kurzy")
            expect(my_courses_page.loading_indicator).not_to_be_visible()

        with _DeferredRouteGate(page, "**/api/user") as gate:
            # Act – otevření /profile a vyčkání na odeslání GET /api/user
            with page.expect_request("**/api/user"):
                profile_page.navigate_dom_loaded(profile_page.URL)

            # Assert – zobrazení indikátoru Loading...
            expect(page).to_have_url(profile_page.URL)
            expect(profile_page.loading_indicator).to_be_visible()

            # Act – uvolnění API odpovědi
            gate.release()

            # Assert – nahrazení indikátoru formulářem profilu
            expect(profile_page.navbar.logout_button).to_be_visible()
            expect(profile_page.heading).to_be_visible()
            expect(profile_page.form).to_be_visible()
            expect(profile_page.email_input).to_have_value(test_user["email"])
            expect(profile_page.loading_indicator).not_to_be_visible()

    @pytest.mark.regression
    def test_tc63_nav_loading_indicator_on_lecturer_participants(self, page: Page):
        """TC-63-NAV: Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem v seznamu účastníků (lektor)."""
        # Arrange – přihlášení lektora
        login_lecturer(page)
        participants_page = ParticipantsPage(page)
        participants_url = f"{settings.BASE_URL}/courses/1/participants"

        with _DeferredRouteGate(page, "**/api/courses/iterations/1/enrolled") as gate:
            # Act – otevření seznamu účastníků a vyčkání na odeslání GET požadavku
            with page.expect_request("**/api/courses/iterations/1/enrolled"):
                participants_page.navigate_dom_loaded(participants_url)

            # Assert – zobrazení indikátoru Loading...
            expect(page).to_have_url(participants_page.URL_PATTERN)
            expect(participants_page.loading_indicator).to_be_visible()

            # Act – uvolnění API odpovědi
            gate.release()

            # Assert – indikátor zmizí a je nahrazen tabulkou účastníků
            expect(participants_page.navbar.logout_button).to_be_visible()
            expect(participants_page.header_title).to_have_text("Seznam přihlášených")
            expect(participants_page.table).to_be_visible()
            expect(participants_page.loading_indicator).not_to_be_visible()

    @pytest.mark.regression
    def test_tc64_nav_loading_indicator_disappears_on_empty_my_courses(self, page: Page):
        """TC-64-NAV: Indikátor 'Loading...' zmizí a nezůstane viset při prázdném seznamu v Moje kurzy."""
        # Arrange – nový zákazník s 0 zapsanými kurzy
        register_and_login_user(page)
        my_courses_page = MyCoursesPage(page)

        with _DeferredRouteGate(page, "**/api/courses/my") as gate:
            # Act – otevření /my-courses a vyčkání na odeslání GET /api/courses/my
            with page.expect_request("**/api/courses/my"):
                my_courses_page.navigate_dom_loaded(my_courses_page.URL)

            # Assert – zobrazení Loading... během načítání
            expect(page).to_have_url(my_courses_page.URL)
            expect(my_courses_page.loading_indicator).to_be_visible()

            # Act – uvolnění API odpovědi s prázdným polem kurzů
            gate.release()

            # Assert – Loading... zmizí a nahradí jej obsah prázdného stavu (0 karet)
            expect(my_courses_page.navbar.logout_button).to_be_visible()
            expect(my_courses_page.section).to_be_visible()
            expect(my_courses_page.title).to_have_text("Mé zapsané kurzy")
            expect(my_courses_page.course_cards).to_have_count(0)
            expect(my_courses_page.loading_indicator).not_to_be_visible()

    @pytest.mark.regression
    @pytest.mark.xfail(
        strict=True,
        reason="BR-15 – Product Bug (US-22/TC-64-NAV): Při HTTP 500 na GET /api/courses zmizí Loading..., ale není nahrazen chybovým stavem (zobrazí se prázdný katalog).",
    )
    def test_tc64_nav_loading_indicator_replaced_by_error_state_on_server_error(self, page: Page):
        """TC-64-NAV: Při chybě načtení (HTTP 500) indikátor 'Loading...' zmizí a je nahrazen chybovým stavem."""
        # Arrange – simulace HTTP 500 při načítání katalogu kurzů
        courses_page = CoursesPage(page)

        def fail_courses_api(route: Route):
            route.fulfill(
                status=500,
                content_type="application/json",
                body='{"message": "Internal Server Error"}',
            )

        page.route("**/api/courses", fail_courses_api)

        try:
            # Act – otevření /courses při výpadku API
            courses_page.open()

            # Assert – indikátor Loading... nezůstane viset a je nahrazen chybovým stavem v UI
            expect(page).to_have_url(courses_page.URL)
            expect(courses_page.loading_indicator).not_to_be_visible()
            expect(courses_page.error_feedback).to_be_visible()
        finally:
            page.unroute("**/api/courses", fail_courses_api)

    # ------------------------------------------------------------------
    # US-25: Chyby komunikace se serverem a zpětná vazba (TC-68, TC-69, TC-70)
    # ------------------------------------------------------------------

    @pytest.mark.regression
    @pytest.mark.xfail(
        strict=True,
        reason="BR-15 – Product Bug (US-25/TC-68-NAV): Při HTTP 500 na GET /api/courses aplikace nezobrazuje chybovou zprávu, pouze prázdný katalog.",
    )
    def test_tc68_nav_error_message_on_courses_get_500(self, page: Page):
        """TC-68-NAV: Zobrazení srozumitelné chybové zprávy při selhání načtení katalogu kurzů (GET HTTP 500)."""
        # Arrange
        courses_page = CoursesPage(page)

        def fail_courses_api(route: Route):
            route.fulfill(
                status=500,
                content_type="application/json",
                body='{"message": "Internal Server Error"}',
            )

        page.route("**/api/courses", fail_courses_api)

        try:
            # Act
            courses_page.open()

            # Assert
            expect(page).to_have_url(courses_page.URL)
            expect(courses_page.error_feedback).to_be_visible()
        finally:
            page.unroute("**/api/courses", fail_courses_api)

    @pytest.mark.regression
    @pytest.mark.xfail(
        strict=True,
        reason="BR-15 – Product Bug (US-25/TC-68-NAV): Při výpadku sítě (abort) na detailu kurzu aplikace vykreslí prázdnou bílou obrazovku bez chybové zprávy.",
    )
    def test_tc68_nav_error_message_on_course_detail_network_abort(self, page: Page):
        """TC-68-NAV: Zobrazení srozumitelné chybové zprávy při výpadku sítě (abort) na detailu kurzu."""
        # Arrange
        course_detail_page = CourseDetailPage(page, course_id=1)

        def abort_detail_api(route: Route):
            route.abort()

        page.route("**/api/courses/1/iterations", abort_detail_api)

        try:
            # Act
            course_detail_page.open()

            # Assert
            expect(page).to_have_url(course_detail_page.URL)
            expect(course_detail_page.error_feedback).to_be_visible()
        finally:
            page.unroute("**/api/courses/1/iterations", abort_detail_api)

    @pytest.mark.regression
    @pytest.mark.xfail(
        strict=True,
        reason="BR-15 – Product Bug (US-25/TC-68-NAV): Při HTTP 500 na GET /api/user aplikace tiše přesměruje z /profile na /courses bez chybové zprávy.",
    )
    def test_tc68_nav_error_message_on_profile_get_500(self, page: Page, test_user: dict):
        """TC-68-NAV: Zobrazení srozumitelné chybové zprávy při selhání načtení uživatelského profilu (GET HTTP 500)."""
        # Arrange
        login_user(page, test_user["email"], test_user["password"])
        profile_page = ProfilePage(page)

        def fail_user_api(route: Route):
            if route.request.method == "GET":
                route.fulfill(
                    status=500,
                    content_type="application/json",
                    body='{"message": "Internal Server Error"}',
                )
            else:
                route.continue_()

        page.route("**/api/user", fail_user_api)

        try:
            # Act
            profile_page.open()

            # Assert
            expect(page).to_have_url(profile_page.URL)
            expect(profile_page.error_feedback).to_be_visible()
        finally:
            page.unroute("**/api/user", fail_user_api)

    @pytest.mark.smoke
    @pytest.mark.xfail(
        strict=True,
        reason="BR-16 / BR-10 – Product Bug (US-25/TC-69-NAV): Při HTTP 500 na POST /api/users/edit aplikace tiše přesměruje na /home bez chyby.",
    )
    def test_tc69_nav_profile_post_error_stays_on_form_with_error_message(self, page: Page):
        """TC-69-NAV: Ošetření chyby HTTP 500 při uložení profilu (POST) bez tichého přesměrování a falešného úspěchu."""
        # Arrange – čerstvý zákazník na /profile + simulace HTTP 500 pro POST /api/users/edit
        register_and_login_user(page)
        profile_page = ProfilePage(page)
        profile_page.open()
        expect(profile_page.form).to_be_visible()

        dialogs: list[tuple[str, str]] = []
        page.on("dialog", lambda d: (dialogs.append((d.type, d.message)), d.accept()))

        def fail_profile_edit(route: Route):
            if route.request.method in ("POST", "PUT", "PATCH"):
                route.fulfill(
                    status=500,
                    content_type="application/json",
                    body='{"message": "Internal Server Error"}',
                )
            else:
                route.continue_()

        page.route("**/api/users/edit", fail_profile_edit)

        try:
            # Act – odeslání platně vyplněného profilu
            profile_page.update_profile(phone="777123456", ico=generate_valid_ico())

            # Assert – uživatel zůstává na /profile, vidí chybu a neobjeví se falešný úspěch
            expect(page).to_have_url(profile_page.URL)
            expect(profile_page.form).to_be_visible()
            expect(profile_page.error_feedback).to_be_visible()
            expect(profile_page.success_feedback).not_to_be_visible()
            assert not dialogs, f"Neočekávaný nativní dialog při chybě POST: {dialogs}"
        finally:
            page.unroute("**/api/users/edit", fail_profile_edit)

    @pytest.mark.smoke
    @pytest.mark.xfail(
        strict=True,
        reason="BR-16 – Product Bug (US-25/TC-69-NAV): Při HTTP 429 / síťovém výpadku zápisu na kurz aplikace nezobrazí chybu a zobrazí falešný alert 'proběhla úspěšná registrace'.",
    )
    @pytest.mark.parametrize(
        "failure_mode",
        ["http-429", "network-abort"],
        ids=["enrollment-post-429", "enrollment-post-abort"],
    )
    def test_tc69_nav_enrollment_post_error_no_false_success(self, page: Page, failure_mode: str):
        """TC-69-NAV: Ošetření chyby odeslání zápisu na kurz (HTTP 429 / abort) bez falešného potvrzení úspěchu."""
        # Arrange – čerstvý zákazník na formuláři zápisu na volný běh kurzu
        register_and_login_user(page)
        course_detail_page = CourseDetailPage(page, course_id=1)
        available_iterations = course_detail_page.get_available_iterations(min_free_slots=1)
        assert available_iterations, "Pro test TC-69-NAV nebyl nalezen žádný volný běh kurzu č. 1."
        iteration_id = available_iterations[0]["id"]

        enrollment_page = EnrollmentPage(page)
        enrollment_page.open(iteration_id)
        expect(enrollment_page.form).to_be_visible()

        dialogs: list[tuple[str, str]] = []
        page.on("dialog", lambda d: (dialogs.append((d.type, d.message)), d.accept()))

        pattern = f"**/api/courses/enroll/{iteration_id}"

        def fail_enrollment(route: Route):
            if route.request.method == "POST":
                if failure_mode == "http-429":
                    route.fulfill(
                        status=429,
                        content_type="application/json",
                        body='{"message": "Too Many Requests"}',
                    )
                else:
                    route.abort()
            else:
                route.continue_()

        page.route(pattern, fail_enrollment)

        try:
            # Act – odeslání platně vyplněného formuláře zápisu
            enrollment_page.fill_enrollment_form(phone="777123456", ico=generate_valid_ico())
            enrollment_page.submit()

            # Assert – uživatel zůstává na formuláři, vidí chybu v UI a nikdy nedostane falešný úspěch
            expect(page).to_have_url(enrollment_page.get_url(iteration_id))
            expect(enrollment_page.form).to_be_visible()
            expect(enrollment_page.error_feedback).to_be_visible()
            expect(enrollment_page.success_feedback).not_to_be_visible()
            assert not dialogs, f"Aplikace zobrazila falešný nativní dialog při selhání POST ({failure_mode}): {dialogs}"
        finally:
            page.unroute(pattern, fail_enrollment)

    @pytest.mark.regression
    @pytest.mark.xfail(
        strict=True,
        reason="BR-17 – Product Bug (US-25/TC-70-NAV): Profil a obnova hesla nezobrazují potvrzovací zpětnou vazbu v DOM; zápis na kurz používá nejednotný blokující window.alert().",
    )
    def test_tc70_nav_unified_in_ui_feedback_after_successful_form_submissions(self, page: Page):
        """TC-70-NAV: Jednotná uživatelská zpětná vazba v rozhraní (DOM) po úspěšném odeslání formulářů bez window.alert()."""
        # Arrange – nový zákazník pro test profilu a zápisu na kurz + sledování nativních dialogů
        new_user = register_and_login_user(page)
        dialogs: list[tuple[str, str]] = []
        page.on("dialog", lambda d: (dialogs.append((d.type, d.message)), d.accept()))

        profile_page = ProfilePage(page)
        home_page = HomePage(page)
        forgot_password_page = ForgotPasswordPage(page)

        # Act 1 – úspěšná aktualizace profilu
        profile_page.open()
        expect(profile_page.form).to_be_visible()
        profile_page.update_profile(phone="777123456", ico=generate_valid_ico())

        # Assert 1 – po přesměrování na /home musí být v DOM jednotná potvrzovací zpětná vazba bez window.alert()
        expect(page).to_have_url(home_page.URL)
        expect(home_page.navbar.logout_button).to_be_visible()
        expect(home_page.welcome_section).to_be_visible()
        expect(home_page.success_feedback).to_be_visible()
        assert not dialogs, f"Neočekávaný nativní dialog po uložení profilu: {dialogs}"

        # Act 2 – úspěšný zápis na volný běh kurzu
        course_detail_page = CourseDetailPage(page, course_id=1)
        available_iterations = course_detail_page.get_available_iterations(min_free_slots=1)
        assert available_iterations, "Pro test TC-70-NAV nebyl nalezen žádný volný běh kurzu č. 1."
        iteration_id = available_iterations[0]["id"]

        enrollment_page = EnrollmentPage(page)
        enrollment_page.open(iteration_id)
        enrollment_page.fill_enrollment_form(phone="777123456", ico=generate_valid_ico())
        enrollment_page.submit()

        # Assert 2 – potvrzení v DOM bez blokujícího window.alert()
        my_courses_page = MyCoursesPage(page)
        expect(page).to_have_url(my_courses_page.URL)
        expect(my_courses_page.success_feedback).to_be_visible()
        assert not dialogs, f"Zápis na kurz použil nativní blokující dialog místo DOM zpětné vazby: {dialogs}"

        # Act 3 – odeslání žádosti o obnovu hesla pro nepřihlášeného uživatele
        my_courses_page.navbar.click_logout()
        expect(my_courses_page.navbar.login_link).to_be_visible()

        forgot_password_page.open()
        forgot_password_page.request_password_reset(new_user["email"])

        # Assert 3 – jednotná potvrzovací zpětná vazba v DOM bez window.alert()
        expect(page).to_have_url(forgot_password_page.URL)
        expect(forgot_password_page.success_feedback).to_be_visible()
        assert not dialogs, f"Obnova hesla použila nativní blokující dialog: {dialogs}"

    @pytest.mark.regression
    def test_tc115_nav_concurrent_navigation_during_loading_no_stale_overwrite(
        self, page: Page, test_user: dict
    ):
        """TC-115-NAV: Souběžná navigace mezi datovými stránkami během načítání (race condition u 'Loading...')."""
        # Arrange – přihlášený zákazník startuje na /home, aby klik na Kurzy spustil nový GET /api/courses
        login_user(page, test_user["email"], test_user["password"])
        home_page = HomePage(page)
        courses_page = CoursesPage(page)
        my_courses_page = MyCoursesPage(page)
        profile_page = ProfilePage(page)

        home_page.open()
        expect(home_page.welcome_section).to_be_visible()

        with _DeferredRouteGate(page, "**/api/courses") as courses_gate, _DeferredRouteGate(
            page, "**/api/courses/my"
        ) as my_courses_gate:
            # Act 1 – klik na Přehled kurzů a ověření stavu Loading... před dokončením odpovědi
            with page.expect_request("**/api/courses"):
                home_page.navbar.click_courses()

            expect(page).to_have_url(courses_page.URL)
            expect(courses_page.loading_indicator).to_be_visible()

            # Act 2 – rychlé přepnutí na Moje kurzy a vzápětí na Profil ještě během načítání katalogu
            courses_page.navbar.click_my_courses()
            my_courses_page.navbar.click_profile()

            # Vyčkání na načtení cílové stránky Profil před opožděným doručením odpovědi z /courses
            expect(page).to_have_url(profile_page.URL)
            expect(profile_page.heading).to_be_visible()
            expect(profile_page.form).to_be_visible()

            # Act 3 – opožděné uvolnění zadržených požadavků z /courses a /my-courses
            courses_gate.release()
            my_courses_gate.release()
            page.wait_for_load_state("networkidle")

            # Assert – Routing, Session i Data State patří výhradně profilu a Loading... nezůstane zaseknutý
            expect(page).to_have_url(profile_page.URL)
            expect(profile_page.navbar.logout_button).to_be_visible()
            expect(profile_page.heading).to_be_visible()
            expect(profile_page.form).to_be_visible()
            expect(profile_page.email_input).to_have_value(test_user["email"])
            expect(profile_page.loading_indicator).not_to_be_visible()
            expect(courses_page.courses_header).not_to_be_visible()

    @pytest.mark.smoke
    @pytest.mark.xfail(
        strict=True,
        reason=(
            "BR-16 / BR-10 – Product Bug (US-25/TC-119-NAV): Při HTTP 500 na POST /api/users/edit "
            "aplikace tiše přesměruje z /profile na /home bez chybové zprávy a ztratí vyplněná data (retry není možný)."
        ),
    )
    def test_tc119_nav_profile_form_retry_after_server_500_preserves_data(self, page: Page):
        """TC-119-NAV: Zotavení a opakované odeslání formuláře po chybě serveru (retry se zachováním dat)."""
        # Arrange – nový zákazník na /profile + simulace HTTP 500 pro 1. odeslání formuláře
        register_and_login_user(page)
        profile_page = ProfilePage(page)
        profile_page.open()
        expect(profile_page.form).to_be_visible()

        updated_name = "Jan Novák Upravený"
        updated_phone = "+420 777 111 222"
        valid_ico = generate_valid_ico()

        dialogs: list[tuple[str, str]] = []
        page.on("dialog", lambda d: (dialogs.append((d.type, d.message)), d.accept()))

        def fail_profile_edit(route: Route):
            if route.request.method in ("POST", "PUT", "PATCH"):
                route.fulfill(
                    status=500,
                    content_type="application/json",
                    body='{"message": "Internal Server Error"}',
                )
            else:
                route.continue_()

        page.route("**/api/users/edit", fail_profile_edit)
        route_active = True

        try:
            # Act 1 – 1. pokus o uložení profilu při chybě HTTP 500 (včetně platného IČO pro klientskou validaci)
            profile_page.update_profile(name=updated_name, phone=updated_phone, ico=valid_ico)

            # Assert 1 – setrvání na /profile, chyba zobrazena, data zachována a tlačítko zůstává aktivní
            expect(page).to_have_url(profile_page.URL)
            expect(profile_page.form).to_be_visible()
            expect(profile_page.error_feedback).to_be_visible()
            expect(profile_page.name_input).to_have_value(updated_name)
            expect(profile_page.phone_input).to_have_value(updated_phone)
            expect(profile_page.ico_input).to_have_value(valid_ico)
            expect(profile_page.save_button).to_be_enabled()
            assert not dialogs, f"Neočekávaný nativní dialog při chybě HTTP 500: {dialogs}"

            # Act 2 – zrušení simulace chyby a opakované odeslání (retry)
            page.unroute("**/api/users/edit", fail_profile_edit)
            route_active = False
            profile_page.save_button.click()

            # Assert 2 – původní chyba zmizí, zobrazí se potvrzení v DOM bez window.alert() a data jsou uložena
            expect(profile_page.error_feedback).not_to_be_visible()
            expect(profile_page.success_feedback).to_be_visible()
            assert not dialogs, f"Neočekávaný nativní dialog po úspěšném retry profilu: {dialogs}"

            profile_page.open()
            expect(profile_page.form).to_be_visible()
            expect(profile_page.name_input).to_have_value(updated_name)
            expect(profile_page.phone_input).to_have_value(updated_phone)
        finally:
            if route_active:
                page.unroute("**/api/users/edit", fail_profile_edit)

    @pytest.mark.regression
    @pytest.mark.xfail(
        strict=True,
        reason=(
            "BR-15 / BR-16 – Product Bug (US-25/TC-120-NAV): Při HTTP 502 s text/html tělem na GET /api/courses "
            "aplikace nezobrazí chybovou zprávu (jen prázdný katalog); při prázdném HTTP 500 na POST /api/users/edit "
            "tiše přesměruje bez zobrazení chyby."
        ),
    )
    def test_tc120_nav_non_json_and_empty_server_error_responses_handled_gracefully(
        self, page: Page
    ):
        """TC-120-NAV: Ošetření nevalidní (non-JSON HTML 502 a prázdné 500) chybové odpovědi serveru."""
        # Arrange – přihlášený uživatel + zachytávání neošetřených JS výjimek a nativních dialogů
        register_and_login_user(page)
        courses_page = CoursesPage(page)
        profile_page = ProfilePage(page)

        page_errors: list[str] = []
        page.on("pageerror", lambda exc: page_errors.append(str(exc)))
        dialogs: list[tuple[str, str]] = []
        page.on("dialog", lambda d: (dialogs.append((d.type, d.message)), d.accept()))

        def fail_courses_html_502(route: Route):
            if route.request.method == "GET":
                route.fulfill(
                    status=502,
                    content_type="text/html",
                    body="<html><body><h1>502 Bad Gateway</h1></body></html>",
                )
            else:
                route.continue_()

        def fail_profile_empty_500(route: Route):
            if route.request.method in ("POST", "PUT", "PATCH"):
                route.fulfill(
                    status=500,
                    content_type="text/plain",
                    body="",
                )
            else:
                route.continue_()

        # Act & Assert 1 – GET /api/courses vrací HTTP 502 s HTML tělem
        page.route("**/api/courses", fail_courses_html_502)
        try:
            courses_page.open()
            expect(page).to_have_url(courses_page.URL)
            expect(courses_page.loading_indicator).not_to_be_visible()
            expect(courses_page.error_feedback).to_be_visible()
            assert not page_errors, f"Neošetřená JS výjimka při 502 HTML odpovědi: {page_errors}"
        finally:
            page.unroute("**/api/courses", fail_courses_html_502)

        # Act & Assert 2 – POST /api/users/edit vrací HTTP 500 s prázdným tělem
        profile_page.open()
        expect(profile_page.form).to_be_visible()

        page.route("**/api/users/edit", fail_profile_empty_500)
        try:
            profile_page.update_profile(phone="777222333", ico=generate_valid_ico())
            expect(page).to_have_url(profile_page.URL)
            expect(profile_page.form).to_be_visible()
            expect(profile_page.error_feedback).to_be_visible()
            expect(profile_page.success_feedback).not_to_be_visible()
            assert not dialogs, f"Neočekávaný nativní dialog při prázdné 500 odpovědi: {dialogs}"
            assert not page_errors, f"Neošetřená JS výjimka při prázdné 500 odpovědi: {page_errors}"
        finally:
            page.unroute("**/api/users/edit", fail_profile_empty_500)
