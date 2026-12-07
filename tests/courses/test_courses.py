"""
Automatizované E2E testy pro Modul 2: Katalog a detail kurzů (Courses Catalog).
=============================================================================
Pokrývá testovací případy:
- TC-22-CRS: Zobrazení katalogu kurzů pro nepřihlášeného návštěvníka
- TC-23-CRS: Ověření zobrazení atributů kurzu v katalogu (cena, kapacita, náhled)
- TC-24-CRS: Zobrazení detailu kurzu a seznamu vypsaných termínů
- TC-25-CRS: Zobrazení tlačítka zápisu u termínu s volnou kapacitou
- TC-26-CRS: Zamezení registrace a indikace plně obsazeného běhu
- TC-89-CRS: Skrytí výzvy k registraci pro přihlášeného uživatele a hraniční zobrazení ceny v katalogu
- TC-90-CRS: Hraniční a negativní stavy detailu kurzu (kurz bez termínů, skrytí CTA, neexistující ID)
- TC-91-CRS: Hraniční kapacita (poslední volné místo) a zamezení přímého zápisu na plný běh přes URL
"""

from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import re
import uuid
import pytest
from playwright.sync_api import Page, expect
from pages.courses_page import CoursesPage
from pages.course_detail_page import CourseDetailPage
from pages.create_course_page import CreateCoursePage
from pages.create_iteration_page import CreateIterationPage
from pages.enrollment_page import EnrollmentPage
from pages.my_courses_page import MyCoursesPage
from pages.not_found_page import NotFoundPage
from helpers.auth_helpers import login_lecturer, login_user, logout_user, register_and_login_user
from utils.data_generator import generate_valid_ico

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
IMAGE_16_9 = str(PROJECT_ROOT / "data" / "test_image_16_9.bmp")


@pytest.mark.courses
class TestCoursesCatalog:
    """Testovací sada pro katalog kurzů a detail vypsaných běhů."""

    @pytest.mark.smoke
    def test_tc22_crs_catalog_display_for_guest(self, page: Page):
        """TC-22-CRS: Zobrazení katalogu kurzů pro nepřihlášeného návštěvníka."""
        courses_page = CoursesPage(page)
        courses_page.open()

        # Ověření zobrazení záhlaví a karet kurzů
        expect(courses_page.courses_header).to_be_visible()
        expect(courses_page.primary_course_card).to_be_visible()
        expect(courses_page.course_card_items).not_to_have_count(0)

        # Ověření přítomnosti výzvy k registraci pod katalogem pro nepřihlášeného (US-08 AK-5)
        expect(page).to_have_url(courses_page.URL)
        expect(courses_page.navbar.login_link).to_be_visible()
        expect(courses_page.guest_registration_prompt).to_be_visible()
        expect(courses_page.guest_registration_link).to_be_visible()
        expect(courses_page.guest_registration_link).to_have_attribute("href", "/register")

    @pytest.mark.regression
    def test_tc23_crs_course_card_attributes(self, page: Page):
        """TC-23-CRS: Ověření zobrazení atributů kurzu a fallback náhledového obrázku v katalogu."""
        # 1. ARRANGE: Nalezení unikátního kurzu bez nahraného obrázku pro ověření fallbacku (US-08 AK-3)
        courses_page = CoursesPage(page)
        all_courses = courses_page.get_all_courses_api()
        name_counts = Counter(c.get("name") for c in all_courses)
        no_image_course = next(
            (
                c
                for c in reversed(all_courses)
                if not c.get("uploaded_file") and name_counts[c.get("name")] == 1
            ),
            None,
        )
        assert no_image_course is not None, (
            "V katalogu nebyl nalezen žádný unikátní kurz bez nahraného náhledového obrázku."
        )

        # 2. ACT: Otevření katalogu kurzů
        courses_page.open()

        # 3. ASSERT: Kontrola primární karty (název, popis, cena, kapacita, obrázek)
        expect(page).to_have_url(courses_page.URL)
        card = courses_page.primary_course_card
        expect(card).to_be_visible()
        expect(courses_page.get_card_name(card)).to_be_visible()
        expect(courses_page.get_card_description(card)).to_be_visible()
        expect(courses_page.get_card_price(card)).to_be_visible()
        expect(courses_page.get_card_capacity(card)).to_be_visible()
        expect(courses_page.get_card_image(card)).to_be_visible()
        detail_button = courses_page.get_card_detail_button(card)
        expect(detail_button).to_be_visible()
        expect(detail_button).to_be_enabled()

        # Cena obsahuje měnu a je zaokrouhlena na celé koruny bez desetinné části (US-08 AK-2)
        expect(courses_page.get_card_price(card)).to_have_text(
            re.compile(r"^Cena:\s*\d+(?:[\s\u00a0]\d{3})*\s*Kč$")
        )

        # Fallback výchozího obrázku u kurzu bez nahraného souboru (US-08 AK-3, naturalWidth > 0)
        no_image_card = courses_page.get_course_card_by_name(no_image_course["name"])
        expect(no_image_card).to_be_visible()
        fallback_image = courses_page.get_card_image(no_image_card)
        expect(fallback_image).to_be_visible()
        expect(fallback_image).to_have_attribute("src", re.compile(r".+"))
        expect(fallback_image).to_have_js_property("complete", True)
        natural_width = fallback_image.evaluate("el => el.naturalWidth")
        assert natural_width > 0, (
            f"Výchozí fallback obrázek kurzu '{no_image_course['name']}' se nenačetl "
            f"(naturalWidth={natural_width})."
        )

        # Ověření funkčního přechodu na detail kurzu z karty v katalogu (US-08 AK-4)
        courses_page.click_course_detail(card)
        course_detail = CourseDetailPage(page, course_id=1)
        expect(page).to_have_url(course_detail.URL)
        expect(course_detail.container).to_be_visible()

    @pytest.mark.smoke
    def test_tc24_crs_course_detail_and_iterations_display(self, page: Page):
        """TC-24-CRS: Zobrazení detailu kurzu a seznamu vypsaných termínů."""
        # 1. ARRANGE & ACT: Přechod z katalogu na detail kurzu (US-08 AK-4)
        courses_page = CoursesPage(page)
        courses_page.open()
        courses_page.click_course_detail()

        # 2. ASSERT: 3úrovňové ověření detailu kurzu a jeho atributů (US-09 AK-1, AK-2, AK-3, AK-4)
        course_detail = CourseDetailPage(page, course_id=1)
        expect(page).to_have_url(course_detail.URL)
        expect(course_detail.navbar.login_link).to_be_visible()

        # Název, popis, obrázek a cena kurzu
        expect(course_detail.heading).to_be_visible()
        expect(course_detail.description).to_be_visible()
        expect(course_detail.image).to_be_visible()
        expect(course_detail.price).to_be_visible()
        expect(course_detail.price).to_contain_text("Kč")

        # Sekce běhů kurzu a organizační údaje (zahájení, ukončení, poměr obsazenosti)
        expect(course_detail.runs_heading).to_be_visible()
        expect(course_detail.primary_iteration).to_be_visible()
        expect(course_detail.primary_iteration).to_contain_text("Zahájení:")
        expect(course_detail.primary_iteration).to_contain_text("Ukončení:")
        expect(course_detail.primary_iteration).to_contain_text(re.compile(r"Kapacita:\s*\d+/\d+"))

        # Výzva k přihlášení/registraci pro nepřihlášeného návštěvníka (US-09 AK-4)
        expect(course_detail.guest_registration_prompt).to_be_visible()

    @pytest.mark.smoke
    def test_tc25_crs_enrollment_button_for_available_capacity(self, page: Page, test_user: dict):
        """TC-25-CRS: Zobrazení tlačítka zápisu u termínu s volnou kapacitou pro přihlášeného zákazníka."""
        # 1. ARRANGE: Přihlášení zákazníka a přechod na detail kurzu
        login_user(page, test_user["email"], test_user["password"])

        course_detail = CourseDetailPage(page, course_id=1)
        course_detail.open()

        # 2. ACT & ASSERT: Ověření tlačítka zápisu u vypsaného běhu s volnou kapacitou
        expect(course_detail.available_run_enroll_button).to_be_visible()
        expect(course_detail.available_run_enroll_button).to_have_text("Nezávazná registrace")

        # Kliknutí na tlačítko a ověření přesměrování do objednávkového formuláře
        course_detail.click_first_enroll_button()
        enrollment_page = EnrollmentPage(page)
        expect(page).to_have_url(re.compile(r".*/courses/\d+/register.*"))
        expect(enrollment_page.form).to_be_visible()

    @pytest.mark.regression
    def test_tc26_crs_indication_when_capacity_full_or_unauthenticated(self, page: Page, test_user: dict):
        """TC-26-CRS: Zamezení registrace a indikace plně obsazeného běhu i výzva pro nepřihlášeného."""
        # 1. ARRANGE: Vytvoření izolovaného kurzu s kapacitou 1 a 1 běhu zaplněného na 1/1
        courses_page = login_lecturer(page)
        unique_suffix = uuid.uuid4().hex[:8]
        course_name = f"AUTOTEST TC26 Full {unique_suffix}"

        create_course_page = CreateCoursePage(page)
        create_course_page.open()
        create_course_page.fill_course_form(
            name=course_name,
            description="Izolovaný kurz pro test plné kapacity TC-26-CRS",
            capacity="1",
            price="1200",
            file_path=IMAGE_16_9,
        )
        with page.expect_response(
            lambda r: r.url.endswith("/api/courses") and r.request.method == "POST"
        ):
            create_course_page.submit()
        expect(courses_page.courses_header).to_be_visible()

        course_id = courses_page.find_course_id_by_name(course_name)
        course_detail = CourseDetailPage(page, course_id=course_id)
        create_iter_page = CreateIterationPage(page)

        create_iter_page.open(course_id=course_id)
        create_iter_page.fill_iteration_form(
            start_date="2026-12-01",
            end_date="2026-12-05",
            day="Pondělí",
            time="18:00",
            location="Online",
        )
        with page.expect_response(
            lambda r: "/api/courses" in r.url and r.request.method == "POST"
        ):
            create_iter_page.submit()
        expect(course_detail.container).to_be_visible()

        iteration_id = course_detail.get_iterations()[0]["id"]
        logout_user(page)

        # Zaplnění běhu prvním zákazníkem na plnou kapacitu 1/1
        register_and_login_user(page)
        enrollment_page = EnrollmentPage(page)
        my_courses_page = MyCoursesPage(page)
        page.on("dialog", lambda dialog: dialog.accept())

        enrollment_page.open(iteration_id)
        enrollment_page.fill_enrollment_form(phone="+420777111222", ico=generate_valid_ico())
        with page.expect_response(
            lambda r: f"/api/courses/enroll/{iteration_id}" in r.url and r.request.method == "POST"
        ):
            enrollment_page.submit()
        expect(page).to_have_url(my_courses_page.URL)
        logout_user(page)

        # 2. ACT & ASSERT (Krok 1): Nepřihlášený návštěvník vidí výzvu k registraci a nemá tlačítko zápisu
        course_detail.open()
        full_iteration = course_detail.get_iteration(1)
        expect(page).to_have_url(course_detail.URL)
        expect(course_detail.navbar.login_link).to_be_visible()
        expect(course_detail.guest_registration_prompt).to_be_visible()
        expect(full_iteration).to_be_visible()
        expect(course_detail.get_iteration_enroll_button(full_iteration)).not_to_be_visible()

        # 3. ACT & ASSERT (Krok 2): Přihlášený zákazník na detailu kurzu vidí plný běh (1/1) bez tlačítka registrace
        login_user(page, test_user["email"], test_user["password"])
        course_detail.open()
        expect(page).to_have_url(course_detail.URL)
        expect(course_detail.navbar.logout_button).to_be_visible()
        expect(full_iteration).to_be_visible()
        expect(full_iteration).to_contain_text(re.compile(r"Kapacita:\s*1/1"))
        expect(full_iteration).to_contain_text(
            re.compile(r"plně\s+obsazen|kapacita\s+naplněn|obsazeno|plný", re.IGNORECASE)
        )
        expect(course_detail.get_iteration_enroll_button(full_iteration)).not_to_be_visible()

    @pytest.mark.regression
    def test_tc89_crs_hide_registration_prompt_and_boundary_prices_in_catalog(
        self, page: Page, test_user: dict
    ):
        """TC-89-CRS: Skrytí výzvy k registraci pro přihlášeného uživatele a hraniční zobrazení ceny v katalogu."""
        # 1. ARRANGE: Přihlášení zákazníka a vyhledání kurzů s desetinnou a nulovou cenou v katalogu
        courses_page = login_user(page, test_user["email"], test_user["password"])
        decimal_course = courses_page.find_course_with_decimal_price()
        zero_course = courses_page.find_course_with_zero_price()
        expected_rounded_price = int(
            Decimal(str(decimal_course["price"])).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
        )

        # 2. ACT: Otevření katalogu kurzů jako přihlášený zákazník
        courses_page.open()

        # 3. ASSERT: 3úrovňové ověření (Routing, Session, Data State / UI Feedback)
        expect(page).to_have_url(courses_page.URL)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(courses_page.courses_header).to_be_visible()
        expect(courses_page.primary_course_card).to_be_visible()
        expect(courses_page.course_card_items).not_to_have_count(0)

        # Výzva k registraci pod katalogem se přihlášenému uživateli nezobrazuje (US-08 AK-5)
        expect(courses_page.guest_registration_prompt).not_to_be_visible()
        expect(courses_page.guest_registration_link).not_to_be_visible()

        # Hraniční zobrazení desetinné ceny (zaokrouhlena matematicky na celé koruny bez desetinných míst)
        decimal_card = courses_page.get_course_card_by_name(decimal_course["name"])
        expect(decimal_card).to_be_visible()
        decimal_price_locator = courses_page.get_card_price(decimal_card)
        expect(decimal_price_locator).to_have_text(f"Cena: {expected_rounded_price} Kč")
        expect(decimal_price_locator).not_to_contain_text(".")
        expect(decimal_price_locator).not_to_contain_text(",")

        # Hraniční zobrazení ceny 0 Kč bez chyby (US-08 AK-2)
        zero_card = courses_page.get_course_card_by_name(zero_course["name"])
        expect(zero_card).to_be_visible()
        expect(courses_page.get_card_price(zero_card)).to_have_text("Cena: 0 Kč")

    @pytest.mark.regression
    def test_tc90_crs_course_detail_boundary_and_negative_states(
        self, page: Page, test_user: dict
    ):
        """TC-90-CRS: Hraniční a negativní stavy detailu kurzu (kurz bez termínů, skrytí CTA, neexistující ID)."""
        # 1. ARRANGE: Přihlášení zákazníka a nalezení platného kurzu bez vypsaných termínů (0 běhů)
        login_user(page, test_user["email"], test_user["password"])
        empty_course_id = CourseDetailPage(page).find_course_without_iterations()
        course_detail = CourseDetailPage(page, course_id=empty_course_id)
        not_found_page = NotFoundPage(page)

        # 2. ACT & ASSERT (Část 1): Detail kurzu bez vypsaných termínů a skrytí výzvy k registraci
        course_detail.open()
        expect(page).to_have_url(course_detail.URL)
        expect(course_detail.navbar.logout_button).to_be_visible()
        expect(course_detail.container).to_be_visible()
        expect(course_detail.heading).to_be_visible()
        expect(course_detail.description).to_be_visible()
        expect(course_detail.price).to_be_visible()
        expect(course_detail.runs_heading).to_be_visible()
        expect(course_detail.iterations).to_have_count(0)
        expect(course_detail.guest_registration_prompt).not_to_be_visible()

        # 3. ACT & ASSERT (Část 2): Neexistující ID kurzu /courses/999999 -> bez HTTP 500, srozumitelná 404 s návratem
        server_errors: list[int] = []
        page.on(
            "response",
            lambda r: server_errors.append(r.status) if "999999" in r.url and r.status >= 500 else None,
        )
        status = not_found_page.open_with_status("/courses/999999")
        assert status is not None and status < 500, (
            f"Stránka /courses/999999 vrátila chybu serveru HTTP {status}."
        )
        assert not server_errors, (
            f"Požadavek pro /courses/999999 vrátil chybu serveru HTTP {server_errors}."
        )
        expect(not_found_page.not_found_message).to_be_visible()
        expect(not_found_page.return_link).to_be_visible()

    @pytest.mark.regression
    def test_tc91_crs_boundary_last_slot_and_direct_full_enrollment_block(self, page: Page):
        """TC-91-CRS: Hraniční kapacita (poslední volné místo) a zamezení přímého zápisu na plný běh přes URL."""
        # 1. ARRANGE: Izolovaný kurz s kapacitou 1 a 2 běhy (Běh A: 0/1 = poslední volné místo, Běh B: 1/1 = plný)
        courses_page = login_lecturer(page)
        unique_suffix = uuid.uuid4().hex[:8]
        course_name = f"AUTOTEST TC91 Cap1 {unique_suffix}"

        create_course_page = CreateCoursePage(page)
        create_course_page.open()
        create_course_page.fill_course_form(
            name=course_name,
            description="Izolovaný kurz pro test hraniční kapacity TC-91-CRS",
            capacity="1",
            price="1500",
            file_path=IMAGE_16_9,
        )
        with page.expect_response(
            lambda r: r.url.endswith("/api/courses") and r.request.method == "POST"
        ):
            create_course_page.submit()
        expect(courses_page.courses_header).to_be_visible()

        course_id = courses_page.find_course_id_by_name(course_name)
        course_detail = CourseDetailPage(page, course_id=course_id)
        create_iter_page = CreateIterationPage(page)

        # Vypsání Běhu A (zůstane s posledním volným místem 0/1)
        create_iter_page.open(course_id=course_id)
        create_iter_page.fill_iteration_form(
            start_date="2026-12-01",
            end_date="2026-12-05",
            day="Pondělí",
            time="18:00",
            location="Online A",
        )
        with page.expect_response(
            lambda r: "/api/courses" in r.url and r.request.method == "POST"
        ):
            create_iter_page.submit()
        expect(course_detail.container).to_be_visible()

        # Vypsání Běhu B (bude zaplněn prvním zákazníkem na 1/1)
        create_iter_page.open(course_id=course_id)
        create_iter_page.fill_iteration_form(
            start_date="2026-12-10",
            end_date="2026-12-15",
            day="Úterý",
            time="18:00",
            location="Online B",
        )
        with page.expect_response(
            lambda r: "/api/courses" in r.url and r.request.method == "POST"
        ):
            create_iter_page.submit()
        expect(course_detail.container).to_be_visible()

        iterations = course_detail.get_iterations()
        iter_a_id = iterations[0]["id"]
        iter_b_id = iterations[1]["id"]
        logout_user(page)

        # Zaplnění Běhu B prvním zákazníkem na 1/1 (plná kapacita)
        register_and_login_user(page)
        enrollment_page = EnrollmentPage(page)
        my_courses_page = MyCoursesPage(page)
        page.on("dialog", lambda dialog: dialog.accept())

        enrollment_page.open(iter_b_id)
        enrollment_page.fill_enrollment_form(phone="+420777111222", ico=generate_valid_ico())
        with page.expect_response(
            lambda r: f"/api/courses/enroll/{iter_b_id}" in r.url and r.request.method == "POST"
        ):
            enrollment_page.submit()
        expect(page).to_have_url(my_courses_page.URL)
        logout_user(page)

        # Registrace druhého zákazníka pro samotné ověření BVA scénáře
        register_and_login_user(page)

        # 2. ACT & ASSERT (Krok 1): Běh A s posledním volným místem (0/1) má tlačítko registrace a přesměruje
        course_detail.open()
        expect(page).to_have_url(course_detail.URL)
        expect(course_detail.navbar.logout_button).to_be_visible()

        iteration_a = course_detail.get_iteration(1)
        iteration_b = course_detail.get_iteration(2)
        expect(iteration_a).to_be_visible()
        expect(iteration_a).to_contain_text(re.compile(r"Kapacita:\s*0/1"))
        enroll_btn_a = course_detail.get_iteration_enroll_button(iteration_a)
        expect(enroll_btn_a).to_be_visible()
        expect(enroll_btn_a).to_have_text("Nezávazná registrace")

        # Běh B je plný (1/1) a v UI tlačítko registrace nezobrazuje
        expect(iteration_b).to_be_visible()
        expect(iteration_b).to_contain_text(re.compile(r"Kapacita:\s*1/1"))
        expect(course_detail.get_iteration_enroll_button(iteration_b)).not_to_be_visible()

        # Kliknutí na registraci u Běhu A přesměruje do objednávkového formuláře
        enroll_btn_a.click()
        expect(page).to_have_url(enrollment_page.get_url(iter_a_id))
        expect(enrollment_page.form).to_be_visible()

        # 3. ACT & ASSERT (Krok 2): Přímý pokus o zápis na plně obsazený Běh B (1/1) přes URL
        enrollment_page.open(iter_b_id)
        enrollment_page.fill_enrollment_form(phone="+420777333444", ico=generate_valid_ico())
        with page.expect_response(
            lambda r: f"/api/courses/enroll/{iter_b_id}" in r.url and r.request.method == "POST"
        ) as enroll_resp_info:
            enrollment_page.submit()

        enroll_response = enroll_resp_info.value
        users_count_after = course_detail.get_iteration_users_count(iter_b_id)

        assert enroll_response.status >= 400, (
            f"Backend měl zamítnout zápis na plný běh {iter_b_id} (1/1), "
            f"ale vrátil HTTP {enroll_response.status}."
        )
        assert users_count_after == 1, (
            f"Kapacita plného běhu {iter_b_id} byla překročena na {users_count_after}/1."
        )
        expect(page).not_to_have_url(my_courses_page.URL)
        expect(enrollment_page.form).to_contain_text(
            re.compile(r"kapacit|plně\s+obsazen|obsazen|plný", re.IGNORECASE)
        )
