"""
Automatizované E2E testy pro Modul 3: Zápis na kurz a Moje kurzy (Role: Zákazník).
=================================================================================
Pokrývá testovací případy:
- TC-27-ENR: Úspěšný zápis na kurz s platným telefonem a platným IČO
- TC-28-ENR: Úspěšný zápis na kurz bez vyplněného IČO
- TC-29-ENR: Zápis s neplatným IČO (chyba kontrolního součtu modulo 11)
- TC-30-ENR: Zápis s neplatným telefonem (méně než 9 číslic)
- TC-31-ENR: Zobrazení přehledu mých zapsaných kurzů a detailu lekcí
- TC-48-ENR: Zobrazení sekce Moje kurzy bez aktivních zápisů (Empty State)
- TC-52-ENR: Odmítnutí duplicitního zápisu na tentýž běh kurzu
- TC-53-ENR: Zamezení přístupu lektora k sekci „Moje kurzy“
- TC-54-ENR: Zobrazení všech zapsaných běhů téhož kurzu v „Moje kurzy“
- TC-92-ENR: Hraniční délky telefonního čísla (prázdný vstup, mezery, min-1, min, nadměrná délka)
- TC-93-ENR: Hraniční délky a okrajové případy validace IČO (7/9 číslic, mezery, úvodní nuly, modulo 11)
- TC-94-ENR: Neplatné formáty, trimming a XSS/speciální znaky v polích telefon a IČO
- TC-95-ENR: Idempotence odeslání registrace při rychlém dvojkliku a návratu tlačítkem Zpět
- TC-96-ENR: Souběžný zápis dvou zákazníků na poslední volné místo běhu (Race Condition)
- TC-97-ENR: Izolace dat zapsaných kurzů mezi různými zákazníky
"""

from pathlib import Path
import re
import uuid
import pytest
from playwright.sync_api import Browser, Page, expect
from pages.courses_page import CoursesPage
from pages.course_detail_page import CourseDetailPage
from pages.create_course_page import CreateCoursePage
from pages.create_iteration_page import CreateIterationPage
from pages.enrollment_page import EnrollmentPage
from pages.my_courses_page import MyCoursesPage
from pages.profile_page import ProfilePage
from helpers.auth_helpers import login_lecturer, logout_user, register_and_login_user
from utils.data_generator import generate_valid_ico, generate_invalid_ico

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
IMAGE_16_9 = str(PROJECT_ROOT / "data" / "test_image_16_9.bmp")


@pytest.mark.enrollment
class TestCourseEnrollment:
    """Testovací sada pro nezávaznou registraci na běh kurzu a sekci Moje kurzy."""

    @pytest.mark.smoke
    def test_tc27_enr_successful_enrollment_with_ico_and_phone(self, page: Page):
        """TC-27-ENR: Úspěšný zápis na kurz s platným telefonem a platným IČO."""
        # 1. ARRANGE: Registrace izolovaného zákazníka (prevence datových kolizí při -n 4) a otevření formuláře zápisu
        register_and_login_user(page)
        course_detail = CourseDetailPage(page, course_id=1)
        course_detail.open()
        course_detail.click_first_enroll_button()

        enrollment_page = EnrollmentPage(page)
        expect(enrollment_page.form).to_be_visible()

        valid_ico = generate_valid_ico()
        valid_phone = "+420 777 123 456"

        # 2. ACT: Vyplnění platných údajů a odeslání nezávazné registrace
        enrollment_page.fill_enrollment_form(phone=valid_phone, ico=valid_ico)
        expect(enrollment_page.phone_input).to_have_value(valid_phone)
        expect(enrollment_page.ico_input).to_have_value(valid_ico)
        enrollment_page.submit()

        # 3. ASSERT: 3úrovňové ověření (Routing, Session, Data State a propsání do profilu)
        my_courses_page = MyCoursesPage(page)
        expect(page).to_have_url(my_courses_page.URL)
        expect(my_courses_page.navbar.logout_button).to_be_visible()
        expect(my_courses_page.section).to_be_visible()
        expect(my_courses_page.section).to_contain_text("Mé zapsané kurzy")
        expect(my_courses_page.get_course_card(1)).to_be_visible()

        # Ověření propsání zadaných údajů do profilu zákazníka (US-11 AK-7)
        profile_page = ProfilePage(page)
        profile_page.open()
        expect(profile_page.phone_input).to_have_value(valid_phone)
        expect(profile_page.ico_input).to_have_value(valid_ico)

    @pytest.mark.regression
    def test_tc28_enr_successful_enrollment_without_ico(self, page: Page):
        """TC-28-ENR: Úspěšný zápis na kurz bez vyplněného IČO (IČO je nepovinné)."""
        # 1. ARRANGE: Registrace izolovaného zákazníka a přechod do formuláře zápisu
        register_and_login_user(page)
        course_detail = CourseDetailPage(page, course_id=1)
        course_detail.open()
        course_detail.click_first_enroll_button()

        enrollment_page = EnrollmentPage(page)
        expect(enrollment_page.form).to_be_visible()

        valid_phone = "777123456"

        # 2. ACT: Vyplnění pouze telefonu (IČO nepovinné) a odeslání
        enrollment_page.fill_enrollment_form(phone=valid_phone, ico="")
        expect(enrollment_page.phone_input).to_have_value(valid_phone)
        expect(enrollment_page.ico_input).to_have_value("")
        enrollment_page.submit()

        # 3. ASSERT: Přesměrování do Moje kurzy a zobrazení zapsaných kurzů
        my_courses_page = MyCoursesPage(page)
        expect(page).to_have_url(my_courses_page.URL)
        expect(my_courses_page.navbar.logout_button).to_be_visible()
        expect(my_courses_page.section).to_be_visible()
        expect(my_courses_page.get_course_card(1)).to_be_visible()

    @pytest.mark.regression
    def test_tc29_enr_invalid_ico_validation(self, authenticated_customer_page: Page):
        """TC-29-ENR: Zápis s neplatným IČO (chyba kontrolního součtu modulo 11)."""
        # 1. ARRANGE: Předpřihlášený zákazník ze storage_state
        page = authenticated_customer_page
        course_detail = CourseDetailPage(page, course_id=1)
        course_detail.open()
        course_detail.click_first_enroll_button()

        enrollment_page = EnrollmentPage(page)
        expect(enrollment_page.form).to_be_visible()

        phone_value = "777123456"
        invalid_ico = generate_invalid_ico()

        # 2. ACT
        enrollment_page.fill_enrollment_form(phone=phone_value, ico=invalid_ico)
        enrollment_page.submit()

        # 3. ASSERT: Uživatel zůstává na formuláři s chybou IČO a zachovanými hodnotami
        expect(page).to_have_url(re.compile(r".*/courses/\d+/register$"))
        expect(enrollment_page.navbar.logout_button).to_be_visible()
        expect(enrollment_page.form).to_be_visible()
        expect(enrollment_page.ico_error).to_be_visible()
        expect(enrollment_page.ico_error).to_contain_text(
            re.compile(r"ičo|ico|neplatn|platn|chyb|valid|číslic", re.IGNORECASE)
        )
        expect(enrollment_page.phone_input).to_have_value(phone_value)
        expect(enrollment_page.ico_input).to_have_value(invalid_ico)

    @pytest.mark.regression
    def test_tc30_enr_short_phone_validation(self, authenticated_customer_page: Page):
        """TC-30-ENR: Zápis s neplatným telefonem (méně než 9 číslic)."""
        # 1. ARRANGE: Předpřihlášený zákazník ze storage_state
        page = authenticated_customer_page
        course_detail = CourseDetailPage(page, course_id=1)
        course_detail.open()
        course_detail.click_first_enroll_button()

        enrollment_page = EnrollmentPage(page)
        expect(enrollment_page.form).to_be_visible()

        short_phone = "12345"
        valid_ico = generate_valid_ico()

        # 2. ACT
        enrollment_page.fill_enrollment_form(phone=short_phone, ico=valid_ico)
        enrollment_page.submit()

        # 3. ASSERT: Formulář se neodešle, zobrazí se chyba telefonu a hodnoty zůstanou zachovány
        expect(page).to_have_url(re.compile(r".*/courses/\d+/register$"))
        expect(enrollment_page.navbar.logout_button).to_be_visible()
        expect(enrollment_page.form).to_be_visible()
        expect(enrollment_page.phone_error).to_be_visible()
        expect(enrollment_page.phone_error).to_contain_text(
            re.compile(r"telefon|phone|číslic|délk|neplatn|platn|chyb|valid", re.IGNORECASE)
        )
        expect(enrollment_page.phone_input).to_have_value(short_phone)
        expect(enrollment_page.ico_input).to_have_value(valid_ico)

    @pytest.mark.smoke
    def test_tc31_enr_my_courses_overview_display(self, authenticated_customer_page: Page):
        """TC-31-ENR: Zobrazení přehledu mých zapsaných kurzů a detailu lekcí."""
        # 1. ARRANGE: Otevření sekce Moje kurzy pro předpřihlášeného studenta ze storage_state
        page = authenticated_customer_page
        my_courses_page = MyCoursesPage(page)
        my_courses_page.open()

        # 2. ASSERT: 3úrovňové ověření (Routing, Session, Data State)
        # Routing & Session (AK-1)
        expect(page).to_have_url(my_courses_page.URL)
        expect(my_courses_page.navbar.logout_button).to_be_visible()
        expect(my_courses_page.header).to_be_visible()
        expect(my_courses_page.title).to_have_text("Mé zapsané kurzy")

        # Karta zapsaného kurzu a její atributy: název, popis, cena, obrázek (AK-2, AK-3)
        expect(my_courses_page.primary_course_card).to_be_visible()
        expect(my_courses_page.course_name).to_be_visible()
        expect(my_courses_page.course_description).to_be_visible()
        expect(my_courses_page.course_price).to_be_visible()
        expect(my_courses_page.course_price).to_contain_text("Kč")
        expect(my_courses_page.course_image).to_be_visible()

        # Organizační údaje lekcí běhu kurzu: data, den, čas, místo (AK-4, AK-5, AK-6)
        expect(my_courses_page.date_time_from).to_be_visible()
        expect(my_courses_page.date_time_from).to_contain_text("První lekce:")

        expect(my_courses_page.date_time_to).to_be_visible()
        expect(my_courses_page.date_time_to).to_contain_text("Poslední lekce:")

        expect(my_courses_page.day_information).to_be_visible()
        expect(my_courses_page.day_information).to_contain_text("Kdy:")

        expect(my_courses_page.place_information).to_be_visible()
        expect(my_courses_page.place_information).to_contain_text("Kde:")

        # Přechod na detail daného kurzu (AK-7)
        my_courses_page.click_course_detail()
        course_detail = CourseDetailPage(page, course_id=1)
        expect(page).to_have_url(course_detail.URL)
        expect(course_detail.container).to_be_visible()


@pytest.mark.enrollment
class TestMyCoursesOverview:
    """Testovací sada pro přehled a zobrazení sekce Moje kurzy (US-12)."""

    @pytest.mark.regression
    def test_tc48_enr_empty_state_my_courses_without_enrollments(self, page: Page):
        """TC-48-ENR: Zobrazení sekce Moje kurzy bez aktivních zápisů (Empty State)."""
        # =====================================================================
        # 1. ARRANGE: Registrace a přihlášení nového uživatele bez zapsaných kurzů
        # =====================================================================
        register_and_login_user(page)
        my_courses_page = MyCoursesPage(page)

        # =====================================================================
        # 2. ACT: Přechod do sekce Moje kurzy přes horní navigaci
        # =====================================================================
        my_courses_page.navbar.click_my_courses()

        # =====================================================================
        # 3. ASSERT: 3úrovňová validace (Routing, Session, Data State - Empty)
        # =====================================================================
        # Úroveň 1: Routing
        expect(page).to_have_url(my_courses_page.URL)

        # Úroveň 2: Session
        expect(my_courses_page.navbar.logout_button).to_be_visible()

        # Úroveň 3: Data State / UI Feedback (zobrazení sekce a absence kurzových karet)
        expect(my_courses_page.section).to_be_visible()
        expect(my_courses_page.header).to_be_visible()
        expect(my_courses_page.title).to_have_text("Mé zapsané kurzy")
        expect(my_courses_page.course_cards).to_have_count(0)
        expect(my_courses_page.section).to_contain_text(
            re.compile(r"nemáte|žádn|prázdn|nejsou|nezapsán|zapsaných\s+kurzů", re.IGNORECASE)
        )

    @pytest.mark.regression
    def test_tc52_enr_reject_duplicate_enrollment_for_same_iteration(self, page: Page):
        """TC-52-ENR: Odmítnutí duplicitního zápisu na tentýž běh kurzu."""
        # 1. ARRANGE: Registrace izolovaného zákazníka a první platný zápis na volný běh kurzu
        register_and_login_user(page)

        course_detail = CourseDetailPage(page, course_id=1)
        available_iterations = course_detail.get_available_iterations(min_free_slots=2)
        assert available_iterations, "Kurz 1 nemá žádný volný běh s alespoň 2 místy pro TC-52-ENR."
        iteration_id = available_iterations[0]["id"]

        valid_ico = generate_valid_ico()
        valid_phone = "+420 777 123 456"

        enrollment_page = EnrollmentPage(page)
        enrollment_page.open(iteration_id)
        expect(enrollment_page.form).to_be_visible()
        enrollment_page.fill_enrollment_form(phone=valid_phone, ico=valid_ico)
        enrollment_page.submit()

        my_courses_page = MyCoursesPage(page)
        expect(page).to_have_url(my_courses_page.URL)
        expect(my_courses_page.navbar.logout_button).to_be_visible()
        count_after_first_enrollment = course_detail.get_iteration_users_count(iteration_id)

        # 2. ACT: Opakované otevření formuláře a odeslání duplicitního zápisu na tentýž běh
        enrollment_page.open(iteration_id)
        expect(enrollment_page.form).to_be_visible()
        enrollment_page.fill_enrollment_form(phone=valid_phone, ico=valid_ico)
        enrollment_page.submit()

        # 3. ASSERT: 3úrovňové ověření odmítnutí duplicitního zápisu (US-11 AK-6)
        expect(page).to_have_url(enrollment_page.get_url(iteration_id))
        expect(enrollment_page.navbar.logout_button).to_be_visible()
        expect(enrollment_page.form).to_be_visible()
        expect(enrollment_page.form).to_contain_text(
            re.compile(r"již|přihlášen|zapsán|duplicit", re.IGNORECASE)
        )

        count_after_duplicate_attempt = course_detail.get_iteration_users_count(iteration_id)
        assert count_after_duplicate_attempt == count_after_first_enrollment, (
            f"Obsazenost běhu {iteration_id} se po duplicitním zápisu zvýšila "
            f"z {count_after_first_enrollment} na {count_after_duplicate_attempt}."
        )

    @pytest.mark.regression
    def test_tc53_enr_lecturer_cannot_access_my_courses(self, authenticated_lecturer_page: Page):
        """TC-53-ENR: Zamezení přístupu lektora k sekci Moje kurzy."""
        # 1. ARRANGE: Předpřihlášený lektor ze storage_state a ověření ustáleného stavu rozhraní
        page = authenticated_lecturer_page
        courses_page = CoursesPage(page)
        courses_page.open()
        expect(page).to_have_url(courses_page.URL)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(courses_page.add_course_button).to_be_visible()

        # 2. ACT & ASSERT (Navigace): Položka „Moje kurzy“ se lektorovi v navigaci nezobrazuje
        expect(courses_page.navbar.my_courses_link).not_to_be_visible()

        # 3. ACT & ASSERT (Přímá URL): Přímý přístup lektora na /my-courses musí být odmítnut
        my_courses_page = MyCoursesPage(page)
        my_courses_page.open()
        expect(my_courses_page.navbar.logout_button).to_be_visible()
        expect(page).not_to_have_url(my_courses_page.URL)
        expect(my_courses_page.section).not_to_be_visible()

    @pytest.mark.regression
    def test_tc54_enr_my_courses_displays_all_enrolled_runs_of_same_course(self, page: Page):
        """TC-54-ENR: Zobrazení všech zapsaných běhů téhož kurzu v Moje kurzy."""
        # 1. ARRANGE: Registrace izolovaného zákazníka a zápis na dva různé běhy téhož kurzu
        register_and_login_user(page)

        course_detail = CourseDetailPage(page, course_id=1)
        distinct_iterations = course_detail.get_distinct_available_iterations(
            count=2, min_free_slots=1
        )
        assert len(distinct_iterations) == 2, (
            "Kurz 1 nemá alespoň 2 volné běhy s odlišnými termíny pro TC-54-ENR."
        )
        first_iteration, second_iteration = distinct_iterations[0], distinct_iterations[1]

        valid_ico = generate_valid_ico()
        valid_phone = "+420 777 123 456"
        enrollment_page = EnrollmentPage(page)
        my_courses_page = MyCoursesPage(page)

        # Zápis na první běh (Běh A)
        enrollment_page.open(first_iteration["id"])
        expect(enrollment_page.form).to_be_visible()
        enrollment_page.fill_enrollment_form(phone=valid_phone, ico=valid_ico)
        enrollment_page.submit()
        expect(page).to_have_url(my_courses_page.URL)

        # Zápis na druhý odlišný běh téhož kurzu (Běh B)
        enrollment_page.open(second_iteration["id"])
        expect(enrollment_page.form).to_be_visible()
        enrollment_page.fill_enrollment_form(phone=valid_phone, ico=valid_ico)
        enrollment_page.submit()
        expect(page).to_have_url(my_courses_page.URL)

        # 2. ACT: Otevření přehledu Moje kurzy přes horní navigaci
        my_courses_page.navbar.click_my_courses()

        # 3. ASSERT: 3úrovňové ověření (Routing, Session, Data State — zobrazení obou běhů)
        expect(page).to_have_url(my_courses_page.URL)
        expect(my_courses_page.navbar.logout_button).to_be_visible()
        expect(my_courses_page.section).to_be_visible()
        expect(my_courses_page.title).to_have_text("Mé zapsané kurzy")
        expect(my_courses_page.date_time_div).to_have_count(2)
        expect(my_courses_page.date_time_from).to_have_count(2)
        expect(my_courses_page.date_time_to).to_have_count(2)
        expect(my_courses_page.day_information).to_have_count(2)
        expect(my_courses_page.place_information).to_have_count(2)


@pytest.mark.enrollment
class TestCourseEnrollmentBoundaries:
    """Hraniční, validační, souběhové a izolační testy pro zápis na kurz a Moje kurzy."""

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "phone_value",
        [
            pytest.param("", id="empty"),
            pytest.param("         ", id="whitespace"),
            pytest.param("12345678", id="min-1-eight-digits"),
            pytest.param("7" * 256, id="over-max-256"),
        ],
    )
    def test_tc92_enr_phone_invalid_boundary_lengths(self, page: Page, phone_value: str):
        """TC-92-ENR: Neplatné hraniční délky telefonního čísla jsou odmítnuty bez HTTP 500."""
        # 1. ARRANGE
        register_and_login_user(page)
        course_detail = CourseDetailPage(page, course_id=1)
        available_iterations = course_detail.get_available_iterations(min_free_slots=1)
        assert available_iterations, "Kurz 1 nemá žádný volný běh pro TC-92-ENR."
        iteration_id = available_iterations[0]["id"]

        enroll_server_errors: list[int] = []
        page.on(
            "response",
            lambda r: enroll_server_errors.append(r.status)
            if "/api/courses/enroll" in r.url and r.status >= 500
            else None,
        )

        enrollment_page = EnrollmentPage(page)
        enrollment_page.open(iteration_id)
        expect(enrollment_page.form).to_be_visible()

        # 2. ACT
        enrollment_page.fill_enrollment_form(phone=phone_value, ico="25596641")
        enrollment_page.submit()

        # 3. ASSERT
        expect(page).to_have_url(enrollment_page.get_url(iteration_id))
        expect(enrollment_page.navbar.logout_button).to_be_visible()
        expect(enrollment_page.form).to_be_visible()
        expect(enrollment_page.phone_error).to_be_visible()
        assert not enroll_server_errors, (
            f"Backend vrátil chybu serveru HTTP {enroll_server_errors} pro telefon délky {len(phone_value)}."
        )

    @pytest.mark.regression
    def test_tc92_enr_phone_exact_min_nine_digits_accepted(self, page: Page):
        """TC-92-ENR: Platný 9místný telefon (přesná dolní hranice min = 9) projde a dokončí zápis."""
        # 1. ARRANGE
        register_and_login_user(page)
        course_detail = CourseDetailPage(page, course_id=1)
        available_iterations = course_detail.get_available_iterations(min_free_slots=1)
        assert available_iterations, "Kurz 1 nemá žádný volný běh pro TC-92-ENR."
        iteration_id = available_iterations[0]["id"]

        enrollment_page = EnrollmentPage(page)
        enrollment_page.open(iteration_id)
        expect(enrollment_page.form).to_be_visible()

        # 2. ACT
        valid_min_phone = "777123456"
        enrollment_page.fill_enrollment_form(phone=valid_min_phone, ico="25596641")
        expect(enrollment_page.phone_input).to_have_value(valid_min_phone)
        enrollment_page.submit()

        # 3. ASSERT
        my_courses_page = MyCoursesPage(page)
        expect(page).to_have_url(my_courses_page.URL)
        expect(my_courses_page.navbar.logout_button).to_be_visible()
        expect(my_courses_page.section).to_be_visible()
        expect(my_courses_page.get_course_card(1)).to_be_visible()
        expect(my_courses_page.title).to_have_text("Mé zapsané kurzy")

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "invalid_ico",
        [
            pytest.param("2559664", id="seven-digits"),
            pytest.param("255966410", id="nine-digits"),
            pytest.param("2" * 256, id="over-max-256"),
        ],
    )
    def test_tc93_enr_ico_invalid_boundary_lengths(self, page: Page, invalid_ico: str):
        """TC-93-ENR: Neplatné hraniční délky IČO (7, 9, 256 číslic) jsou odmítnuty bez HTTP 500."""
        # 1. ARRANGE
        register_and_login_user(page)
        course_detail = CourseDetailPage(page, course_id=1)
        available_iterations = course_detail.get_available_iterations(min_free_slots=1)
        assert available_iterations, "Kurz 1 nemá žádný volný běh pro TC-93-ENR."
        iteration_id = available_iterations[0]["id"]

        enroll_server_errors: list[int] = []
        page.on(
            "response",
            lambda r: enroll_server_errors.append(r.status)
            if "/api/courses/enroll" in r.url and r.status >= 500
            else None,
        )

        enrollment_page = EnrollmentPage(page)
        enrollment_page.open(iteration_id)
        expect(enrollment_page.form).to_be_visible()

        # 2. ACT
        enrollment_page.fill_enrollment_form(phone="777123456", ico=invalid_ico)
        enrollment_page.submit()

        # 3. ASSERT
        expect(page).to_have_url(enrollment_page.get_url(iteration_id))
        expect(enrollment_page.navbar.logout_button).to_be_visible()
        expect(enrollment_page.form).to_be_visible()
        expect(enrollment_page.ico_error).to_be_visible()
        expect(enrollment_page.ico_error).to_have_text("Neplatné IČO")
        assert not enroll_server_errors, (
            f"Backend vrátil HTTP {enroll_server_errors} pro IČO délky {len(invalid_ico)}."
        )

    @pytest.mark.regression
    def test_tc93_enr_ico_whitespace_only_treated_as_optional(self, page: Page):
        """TC-93-ENR: IČO složené pouze z mezer se po oříznutí chová jako nepovinné prázdné pole."""
        # 1. ARRANGE
        register_and_login_user(page)
        course_detail = CourseDetailPage(page, course_id=1)
        available_iterations = course_detail.get_available_iterations(min_free_slots=1)
        assert available_iterations, "Kurz 1 nemá žádný volný běh pro TC-93-ENR."

        enrollment_page = EnrollmentPage(page)
        enrollment_page.open(available_iterations[0]["id"])
        expect(enrollment_page.form).to_be_visible()

        # 2. ACT
        enrollment_page.fill_enrollment_form(phone="777123456", ico="        ")
        enrollment_page.submit()

        # 3. ASSERT
        my_courses_page = MyCoursesPage(page)
        expect(page).to_have_url(my_courses_page.URL)
        expect(my_courses_page.navbar.logout_button).to_be_visible()
        expect(my_courses_page.section).to_be_visible()
        expect(my_courses_page.get_course_card(1)).to_be_visible()

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "valid_ico",
        [
            pytest.param("00216208", id="leading-zeros"),
            pytest.param("27082440", id="mod11-check-zero"),
        ],
    )
    def test_tc93_enr_ico_valid_edge_cases_persisted(self, page: Page, valid_ico: str):
        """TC-93-ENR: Platné hraniční IČO (úvodní nuly, modulo 11 = 0) projde a uloží se do profilu."""
        # 1. ARRANGE
        register_and_login_user(page)
        course_detail = CourseDetailPage(page, course_id=1)
        available_iterations = course_detail.get_available_iterations(min_free_slots=1)
        assert available_iterations, "Kurz 1 nemá žádný volný běh pro TC-93-ENR."

        enrollment_page = EnrollmentPage(page)
        my_courses_page = MyCoursesPage(page)
        profile_page = ProfilePage(page)

        enrollment_page.open(available_iterations[0]["id"])
        expect(enrollment_page.form).to_be_visible()

        # 2. ACT
        enrollment_page.fill_enrollment_form(phone="777123456", ico=valid_ico)
        enrollment_page.submit()

        # 3. ASSERT
        expect(page).to_have_url(my_courses_page.URL)
        expect(my_courses_page.navbar.logout_button).to_be_visible()
        expect(my_courses_page.section).to_be_visible()
        expect(my_courses_page.get_course_card(1)).to_be_visible()
        profile_page.open()
        expect(profile_page.ico_input).to_have_value(valid_ico)

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "phone_value, ico_value, error_attr",
        [
            pytest.param("777abcdef", "25596641", "phone_error", id="phone-letters"),
            pytest.param("++420777123456", "25596641", "phone_error", id="phone-double-plus"),
            pytest.param("<script>alert(1)</script>", "25596641", "phone_error", id="phone-xss"),
            pytest.param("777123456", "ABCDEFGH", "ico_error", id="ico-letters"),
            pytest.param("777123456", "255 966 41", "ico_error", id="ico-inner-spaces"),
            pytest.param("777123456", "<script>12345678</script>", "ico_error", id="ico-xss"),
        ],
    )
    def test_tc94_enr_invalid_formats_and_xss_rejected(
        self, page: Page, phone_value: str, ico_value: str, error_attr: str
    ):
        """TC-94-ENR: Neplatné formáty a XSS vstupy v polích telefon/IČO jsou odmítnuty bez dialogu."""
        # 1. ARRANGE
        register_and_login_user(page)
        course_detail = CourseDetailPage(page, course_id=1)
        available_iterations = course_detail.get_available_iterations(min_free_slots=1)
        assert available_iterations, "Kurz 1 nemá žádný volný běh pro TC-94-ENR."
        iteration_id = available_iterations[0]["id"]

        triggered_dialogs: list[str] = []
        page.on("dialog", lambda d: (triggered_dialogs.append(d.message), d.dismiss()))

        enrollment_page = EnrollmentPage(page)
        enrollment_page.open(iteration_id)
        expect(enrollment_page.form).to_be_visible()

        # 2. ACT
        enrollment_page.fill_enrollment_form(phone=phone_value, ico=ico_value)
        enrollment_page.submit()

        # 3. ASSERT
        expect(page).to_have_url(enrollment_page.get_url(iteration_id))
        expect(enrollment_page.navbar.logout_button).to_be_visible()
        expect(enrollment_page.form).to_be_visible()
        expect(getattr(enrollment_page, error_attr)).to_be_visible()
        assert not triggered_dialogs, f"Spustil se neočekávaný XSS dialog: {triggered_dialogs}"

    @pytest.mark.regression
    def test_tc94_enr_valid_phone_and_ico_trimming(self, page: Page):
        """TC-94-ENR: Oříznutí úvodních a koncových mezer u platného telefonu a IČO při zápisu."""
        # 1. ARRANGE
        register_and_login_user(page)
        course_detail = CourseDetailPage(page, course_id=1)
        available_iterations = course_detail.get_available_iterations(min_free_slots=1)
        assert available_iterations, "Kurz 1 nemá žádný volný běh pro TC-94-ENR."

        enrollment_page = EnrollmentPage(page)
        enrollment_page.open(available_iterations[0]["id"])
        expect(enrollment_page.form).to_be_visible()

        # 2. ACT
        enrollment_page.fill_enrollment_form(phone="  +420777123456  ", ico="  25596641  ")
        enrollment_page.submit()

        # 3. ASSERT
        my_courses_page = MyCoursesPage(page)
        expect(page).to_have_url(my_courses_page.URL)
        expect(my_courses_page.navbar.logout_button).to_be_visible()
        expect(my_courses_page.section).to_be_visible()
        expect(my_courses_page.get_course_card(1)).to_be_visible()

        profile_page = ProfilePage(page)
        profile_page.open()
        expect(profile_page.phone_input).to_have_value("+420777123456")
        expect(profile_page.ico_input).to_have_value("25596641")

    @pytest.mark.regression
    def test_tc95_enr_submit_idempotency_on_double_click_and_back(self, page: Page):
        """TC-95-ENR: Idempotence odeslání registrace při rychlém dvojkliku a návratu tlačítkem Zpět."""
        # 1. ARRANGE: Registrace izolovaného zákazníka a příprava volného běhu kurzu
        register_and_login_user(page)

        course_detail = CourseDetailPage(page, course_id=1)
        available_iterations = course_detail.get_available_iterations(min_free_slots=3)
        assert available_iterations, "Kurz 1 nemá žádný volný běh s alespoň 3 místy pro TC-95-ENR."
        iteration_id = available_iterations[0]["id"]
        count_before = course_detail.get_iteration_users_count(iteration_id)

        enroll_statuses: list[int] = []
        page.on(
            "response",
            lambda r: enroll_statuses.append(r.status) if "/api/courses/enroll" in r.url else None,
        )

        enrollment_page = EnrollmentPage(page)
        enrollment_page.open(iteration_id)
        expect(enrollment_page.form).to_be_visible()

        # 2. ACT: Vyplnění platných údajů a rychlý dvojklik na tlačítko odeslání
        enrollment_page.fill_enrollment_form(phone="777123456", ico="25596641")
        enrollment_page.double_submit()

        # 3. ASSERT: Právě jeden zápis, žádné HTTP 500 a obsazenost +1
        my_courses_page = MyCoursesPage(page)
        expect(page).to_have_url(my_courses_page.URL)
        expect(my_courses_page.navbar.logout_button).to_be_visible()
        expect(my_courses_page.section).to_be_visible()
        expect(my_courses_page.course_cards).to_have_count(1)
        page.wait_for_load_state("networkidle")

        assert all(status < 500 for status in enroll_statuses), (
            f"Odeslání registrace skončilo chybou serveru: {enroll_statuses}"
        )
        count_after_dblclick = course_detail.get_iteration_users_count(iteration_id)
        assert count_after_dblclick == count_before + 1, (
            f"Po dvojkliku vzrostla obsazenost běhu {iteration_id} z {count_before} na "
            f"{count_after_dblclick} (očekáváno přesně {count_before + 1})."
        )

        # 4. ACT & ASSERT (Návrat zpět a pokus o opakované odeslání): Duplicitní zápis musí být odmítnut
        page.go_back()
        enrollment_page.open(iteration_id)
        expect(enrollment_page.form).to_be_visible()
        enrollment_page.fill_enrollment_form(phone="777123456", ico="25596641")
        enrollment_page.submit()

        expect(page).to_have_url(enrollment_page.get_url(iteration_id))
        expect(enrollment_page.form).to_be_visible()
        expect(enrollment_page.form).to_contain_text(
            re.compile(r"již|přihlášen|zapsán|duplicit", re.IGNORECASE)
        )
        count_after_resubmit = course_detail.get_iteration_users_count(iteration_id)
        assert count_after_resubmit == count_before + 1, (
            f"Opakované odeslání po návratu zvýšilo obsazenost na {count_after_resubmit}."
        )

    @pytest.mark.regression
    def test_tc96_enr_concurrent_enrollment_last_slot_race_condition(self, browser: Browser):
        """TC-96-ENR: Souběžný zápis dvou zákazníků na poslední volné místo běhu (Race Condition)."""
        context_a = browser.new_context()
        context_b = browser.new_context()
        try:
            page_a = context_a.new_page()
            page_b = context_b.new_page()

            statuses_a: list[int] = []
            statuses_b: list[int] = []
            page_a.on(
                "response",
                lambda r: statuses_a.append(r.status) if "/api/courses/enroll" in r.url else None,
            )
            page_b.on(
                "response",
                lambda r: statuses_b.append(r.status) if "/api/courses/enroll" in r.url else None,
            )

            # 1. ARRANGE: Vytvoření izolovaného kurzu s kapacitou 1 a 1 volným během (0/1)
            courses_page = login_lecturer(page_a)
            unique_suffix = uuid.uuid4().hex[:8]
            course_name = f"AUTOTEST TC96 Race {unique_suffix}"
            capacity = 1

            create_course_page = CreateCoursePage(page_a)
            create_course_page.open()
            create_course_page.fill_course_form(
                name=course_name,
                description="Izolovaný kurz pro test souběžného zápisu TC-96-ENR",
                capacity=str(capacity),
                price="1500",
                file_path=IMAGE_16_9,
            )
            with page_a.expect_response(
                lambda r: r.url.endswith("/api/courses") and r.request.method == "POST"
            ):
                create_course_page.submit()
            expect(courses_page.courses_header).to_be_visible()

            course_id = courses_page.find_course_id_by_name(course_name)
            course_detail_setup = CourseDetailPage(page_a, course_id=course_id)
            create_iter_page = CreateIterationPage(page_a)

            create_iter_page.open(course_id=course_id)
            create_iter_page.fill_iteration_form(
                start_date="2026-12-01",
                end_date="2026-12-05",
                day="Pondělí",
                time="18:00",
                location="Online",
            )
            with page_a.expect_response(
                lambda r: "/api/courses" in r.url and r.request.method == "POST"
            ):
                create_iter_page.submit()
            expect(course_detail_setup.container).to_be_visible()

            iteration_id = course_detail_setup.get_iterations()[0]["id"]
            logout_user(page_a)

            # Dva nezávislí zákazníci na stejném běhu s přesně 1 posledním volným místem
            register_and_login_user(page_a)
            register_and_login_user(page_b)

            enrollment_a = EnrollmentPage(page_a)
            enrollment_b = EnrollmentPage(page_b)

            enrollment_a.open(iteration_id)
            expect(enrollment_a.form).to_be_visible()
            enrollment_a.fill_enrollment_form(phone="777111222", ico="25596641")

            enrollment_b.open(iteration_id)
            expect(enrollment_b.form).to_be_visible()
            enrollment_b.fill_enrollment_form(phone="777333444", ico="27082440")

            # 2. ACT: Souběžné odeslání obou registračních formulářů na poslední volné místo
            with page_a.expect_response(lambda r: "/api/courses/enroll" in r.url), page_b.expect_response(
                lambda r: "/api/courses/enroll" in r.url
            ):
                enrollment_a.submit()
                enrollment_b.submit()

            page_a.wait_for_load_state("networkidle")
            page_b.wait_for_load_state("networkidle")

            # 3. ASSERT: Kapacita nesmí být překročena — právě jeden zápis uspěje a druhý je odmítnut
            course_detail = CourseDetailPage(page_a, course_id=course_id)
            final_count = course_detail.get_iteration_users_count(iteration_id)
            assert final_count == capacity, (
                f"Kapacita běhu {iteration_id} byla překročena: obsazenost je {final_count}/{capacity} "
                f"(API statusy A={statuses_a}, B={statuses_b})."
            )

            success_count = sum(1 for s in (statuses_a + statuses_b) if s == 200)
            assert success_count == 1, (
                f"Očekáván právě 1 úspěšný zápis (HTTP 200), ale uspělo {success_count} "
                f"(A={statuses_a}, B={statuses_b})."
            )

            rejected_page, rejected_enrollment = (
                (page_a, enrollment_a) if 200 not in statuses_a else (page_b, enrollment_b)
            )
            my_courses_rejected = MyCoursesPage(rejected_page)
            expect(rejected_page).not_to_have_url(my_courses_rejected.URL)
            expect(rejected_enrollment.form).to_contain_text(
                re.compile(r"kapacit|plně\s+obsazen|obsazen|plný", re.IGNORECASE)
            )
        finally:
            context_a.close()
            context_b.close()

    @pytest.mark.regression
    def test_tc97_enr_my_courses_data_isolation_between_customers(self, browser: Browser):
        """TC-97-ENR: Izolace dat zapsaných kurzů mezi různými zákazníky."""
        context_a = browser.new_context()
        context_b = browser.new_context()
        try:
            page_a = context_a.new_page()
            page_b = context_b.new_page()

            # 1. ARRANGE: Zákazník A se zapíše pouze na Kurz 1, Zákazník B pouze na Kurz 2
            register_and_login_user(page_a)
            course_1_detail = CourseDetailPage(page_a, course_id=1)
            course_1_iterations = course_1_detail.get_available_iterations(min_free_slots=1)
            assert course_1_iterations, "Kurz 1 nemá žádný volný běh pro TC-97-ENR."

            enrollment_a = EnrollmentPage(page_a)
            enrollment_a.open(course_1_iterations[0]["id"])
            expect(enrollment_a.form).to_be_visible()
            enrollment_a.fill_enrollment_form(phone="777111222", ico="25596641")
            enrollment_a.submit()

            my_courses_a = MyCoursesPage(page_a)
            expect(page_a).to_have_url(my_courses_a.URL)

            register_and_login_user(page_b)
            course_2_detail = CourseDetailPage(page_b, course_id=2)
            course_2_iterations = course_2_detail.get_available_iterations(min_free_slots=1)
            assert course_2_iterations, "Kurz 2 nemá žádný volný běh pro TC-97-ENR."

            enrollment_b = EnrollmentPage(page_b)
            enrollment_b.open(course_2_iterations[0]["id"])
            expect(enrollment_b.form).to_be_visible()
            enrollment_b.fill_enrollment_form(phone="777333444", ico="27082440")
            enrollment_b.submit()

            my_courses_b = MyCoursesPage(page_b)
            expect(page_b).to_have_url(my_courses_b.URL)

            # 2. ACT: Oba zákazníci otevřou sekci Moje kurzy přes horní navigaci
            my_courses_a.navbar.click_my_courses()
            my_courses_b.navbar.click_my_courses()

            # 3. ASSERT: 3úrovňové ověření přísné izolace zapsaných kurzů pro oba zákazníky
            # Zákazník A vidí výhradně Kurz 1 (nikoli Kurz 2)
            expect(page_a).to_have_url(my_courses_a.URL)
            expect(my_courses_a.navbar.logout_button).to_be_visible()
            expect(my_courses_a.section).to_be_visible()
            expect(my_courses_a.title).to_have_text("Mé zapsané kurzy")
            expect(my_courses_a.course_cards).to_have_count(1)
            expect(my_courses_a.get_course_card(1)).to_be_visible()
            expect(my_courses_a.get_course_card(2)).not_to_be_visible()

            # Zákazník B vidí výhradně Kurz 2 (nikoli Kurz 1)
            expect(page_b).to_have_url(my_courses_b.URL)
            expect(my_courses_b.navbar.logout_button).to_be_visible()
            expect(my_courses_b.section).to_be_visible()
            expect(my_courses_b.title).to_have_text("Mé zapsané kurzy")
            expect(my_courses_b.course_cards).to_have_count(1)
            expect(my_courses_b.get_course_card(2)).to_be_visible()
            expect(my_courses_b.get_course_card(1)).not_to_be_visible()
        finally:
            context_a.close()
            context_b.close()

