"""
Automatizované E2E testy pro Modul 4: Správa kurzů a výuky (Role: Lektor).
========================================================================
Pokrývá testovací případy:
- TC-32-LEC: Vytvoření nového kurzu lektorem s obrázkem 16:9
- TC-33-LEC: Odmítnutí náhledu kurzu s nevyhovujícím poměrem stran
- TC-34-LEC: Validace povinných polí a číselné kapacity/ceny
- TC-35-LEC: Úspěšné vypsání nového termínu kurzu lektorem
- TC-36-LEC: Validace povinných polí při vypsání termínu
- TC-37-LEC: Zobrazení tabulky přihlášených účastníků pro lektora
- TC-38-LEC: Zamezení přístupu k účastníkům pro zákazníka i nepřihlášeného návštěvníka
- TC-55-LEC: Prázdný stav seznamu účastníků bez zapsaných studentů (Empty State)
- TC-98-LEC: Hraniční délky, prázdné vstupy a limity kapacity/ceny kurzu
- TC-99-LEC: Hraniční tolerance poměru stran 16:9 a neplatný formát/velikost obrázku
- TC-100-LEC: Duplicitní odeslání formuláře kurzu při rychlém dvojkliku a návratu Zpět
- TC-101-LEC: Sanitizace speciálních znaků, trimming mezer a XSS v názvu a popisu kurzu
- TC-102-LEC: Neplatné formáty a logika dat a času při vypsání běhu kurzu
- TC-103-LEC: Hraniční délky, mezery a XSS sanitizace pole místo/forma výuky
- TC-104-LEC: Duplicitní vypsání běhu kurzu (dvojklik, reload, shodný termín)
- TC-105-LEC: Neplatné/neexistující ID běhu a bezpečné zobrazení speciálních znaků v tabulce
"""

from pathlib import Path
import json
import random
import re
import struct
import uuid
import pytest
from playwright.sync_api import Page, expect
from pages.courses_page import CoursesPage
from pages.create_course_page import CreateCoursePage
from pages.create_iteration_page import CreateIterationPage
from pages.course_detail_page import CourseDetailPage
from pages.participants_page import ParticipantsPage
from helpers.auth_helpers import login_user
from utils.data_generator import generate_random_password
from config.settings import settings

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
IMAGE_16_9 = str(PROJECT_ROOT / "data" / "test_image_16_9.bmp")
IMAGE_1_1 = str(PROJECT_ROOT / "data" / "test_image_1_1.bmp")


def _create_bmp_image(file_path: Path, width: int, height: int) -> Path:
    """Vygeneruje validní monochromatický BMP obrázek o zadaných rozměrech pro BVA testy poměru stran."""
    row_size = ((width + 31) // 32) * 4
    img_size = row_size * height
    pixel_offset = 14 + 40 + 8
    file_size = pixel_offset + img_size
    header = struct.pack("<2sIHHI", b"BM", file_size, 0, 0, pixel_offset)
    dib = struct.pack("<IiiHHIIiiII", 40, width, height, 1, 1, 0, img_size, 2835, 2835, 2, 0)
    palette = b"\x00\x00\x00\x00\xff\xff\xff\x00"
    file_path.write_bytes(header + dib + palette + b"\x00" * img_size)
    return file_path


def _create_oversized_bmp_image(file_path: Path, width: int = 3200, height: int = 1800) -> Path:
    """Vygeneruje validní 24bitový 16:9 BMP obrázek překračující běžný limit velikosti (~17,3 MB)."""
    row_size = ((width * 3 + 3) // 4) * 4
    img_size = row_size * height
    pixel_offset = 14 + 40
    file_size = pixel_offset + img_size
    header = struct.pack("<2sIHHI", b"BM", file_size, 0, 0, pixel_offset)
    dib = struct.pack("<IiiHHIIiiII", 40, width, height, 1, 24, 0, img_size, 2835, 2835, 0, 0)
    file_path.write_bytes(header + dib + b"\x00" * img_size)
    return file_path


@pytest.mark.lecturer
class TestLecturerCourseManagement:
    """Testovací sada pro lektorské operace a správu kurzů."""

    @pytest.mark.smoke
    def test_tc32_lec_create_course_with_16_9_aspect_ratio_image(self, authenticated_lecturer_page: Page):
        """TC-32-LEC: Vytvoření nového kurzu s náhledem s poměrem stran 16:9."""
        # 1. ARRANGE: Přihlášený lektor (sdílený storage_state) a příprava unikátního názvu kurzu
        page = authenticated_lecturer_page
        courses_page = CoursesPage(page)
        create_page = CreateCoursePage(page)
        unique_course_name = f"Playwright Testování Pokročilý {generate_random_password(8)}"
        course_description = "Detailní kurz automatizace"

        create_page.open()
        expect(create_page.title).to_be_visible()
        expect(create_page.form).to_be_visible()

        # 2. ACT: Vyplnění formuláře s obrázkem 16:9 a odeslání
        create_page.fill_course_form(
            name=unique_course_name,
            description=course_description,
            capacity="15",
            price="14900",
            file_path=IMAGE_16_9,
        )

        expect(create_page.name_input).to_have_value(unique_course_name)
        expect(create_page.capacity_input).to_have_value("15")
        expect(create_page.price_input).to_have_value("14900")
        with page.expect_response(
            lambda r: r.request.method == "POST" and r.url.rstrip("/").endswith("/api/courses")
        ) as response_info:
            create_page.submit()

        # 3. ASSERT: 3úrovňové ověření (Routing, Session, Data State v katalogu)
        assert response_info.value.status == 201, (
            f"Očekáván HTTP 201 při vytvoření kurzu, vráceno: {response_info.value.status}"
        )
        expect(page).to_have_url(re.compile(r".*/courses/?$"))
        expect(courses_page.navbar.logout_button).to_be_visible()

        courses_page.open()
        expect(courses_page.courses_header).to_be_visible()
        created_course_card = courses_page.get_course_card_by_name(unique_course_name)
        expect(created_course_card).to_be_visible()
        expect(courses_page.get_card_name(created_course_card)).to_have_text(unique_course_name)
        expect(courses_page.get_card_description(created_course_card)).to_have_text(course_description)

    @pytest.mark.regression
    def test_tc33_lec_reject_invalid_aspect_ratio_image(self, authenticated_lecturer_page: Page):
        """TC-33-LEC: Odmítnutí náhledového obrázku s nevyhovujícím poměrem stran."""
        # 1. ARRANGE
        page = authenticated_lecturer_page
        create_page = CreateCoursePage(page)
        create_page.open()

        # 2. ACT
        create_page.fill_course_form(
            name="Kurz s chybným poměrem",
            description="Testovací popis",
            capacity="10",
            price="9900",
            file_path=IMAGE_1_1
        )
        create_page.submit()

        # 3. ASSERT: Podle US-13 má systém zůstat na formuláři s validační hláškou
        expect(page).to_have_url(create_page.URL)
        expect(create_page.navbar.logout_button).to_be_visible()
        expect(create_page.form).to_be_visible()
        expect(create_page.validation_message).to_be_visible()
        expect(create_page.validation_message).to_contain_text(
            re.compile(r"poměr|16:9|obráz|formát|neplatn|chyba|valid", re.IGNORECASE)
        )

    @pytest.mark.regression
    def test_tc34_lec_validation_required_fields_and_numeric_values(self, authenticated_lecturer_page: Page):
        """TC-34-LEC: Validace povinných polí a číselné kapacity/ceny kurzu."""
        # 1. ARRANGE
        page = authenticated_lecturer_page
        create_page = CreateCoursePage(page)
        create_page.open()

        # 2. ACT & ASSERT – Odeslání s prázdnými poli
        create_page.submit()
        expect(page).to_have_url(create_page.URL)
        expect(create_page.navbar.logout_button).to_be_visible()
        expect(create_page.form).to_be_visible()
        expect(create_page.validation_message).to_be_visible()
        expect(create_page.validation_message).to_contain_text(
            re.compile(r"povinn|chyba|neplatn|valid", re.IGNORECASE)
        )

        # 2. ACT & ASSERT – Pokus o nečíselné / záporné hodnoty (s platným názvem a popisem pro izolaci validace)
        create_page.fill_course_form(
            name="Testovací kurz pro validaci čísel",
            description="Validní popis kurzu pro izolaci validace kapacity a ceny",
            capacity="-5",
            price="zdarma",
            file_path=IMAGE_16_9,
        )
        create_page.submit()
        expect(page).to_have_url(create_page.URL)
        expect(create_page.navbar.logout_button).to_be_visible()
        expect(create_page.form).to_be_visible()
        expect(create_page.validation_message).to_be_visible()
        expect(create_page.validation_message).to_contain_text(
            re.compile(r"kapacit|cen|záporn|kladn|čísl", re.IGNORECASE)
        )

    @pytest.mark.smoke
    def test_tc35_lec_create_course_iteration_by_lecturer(self, authenticated_lecturer_page: Page):
        """TC-35-LEC: Úspěšné vypsání nového termínu kurzu lektorem."""
        # 1. ARRANGE: Přihlášený lektor, ověření tlačítka 'Přidat iteraci' u karty (US-14 AK-1) a unikátní termín
        page = authenticated_lecturer_page
        courses_page = CoursesPage(page)
        courses_page.open()
        expect(courses_page.primary_course_card).to_be_visible()
        expect(courses_page.primary_course_card).to_contain_text("Přidat iteraci")

        year = random.randint(2035, 2095)
        month = random.randint(1, 12)
        day = random.randint(1, 20)
        start_iso = f"{year}-{month:02d}-{day:02d}"
        end_iso = f"{year}-{month:02d}-{day + 5:02d}"
        display_start = f"Zahájení: {month}/{day}/{year}"
        display_end = f"Ukončení: {month}/{day + 5}/{year}"
        unique_location = f"Online (Google Meet) {uuid.uuid4().hex[:6]}"

        create_iter_page = CreateIterationPage(page)
        create_iter_page.open(course_id=1)

        expect(create_iter_page.form).to_be_visible()

        # 2. ACT: Vyplnění formuláře rozvrhu a uložení nového termínu s ověřením API odpovědi
        create_iter_page.fill_iteration_form(
            start_date=start_iso,
            end_date=end_iso,
            day="Úterý",
            time="18:00",
            location=unique_location,
        )
        with page.expect_response(
            lambda r: r.request.method == "POST" and "/iterations" in r.url
        ) as response_info:
            create_iter_page.submit()

        # 3. ASSERT: 3úrovňové ověření (API 201, Routing, Session, zobrazení konkrétní nové iterace)
        assert response_info.value.status == 201, (
            f"Očekáván HTTP 201 při vytvoření termínu, vráceno: {response_info.value.status}"
        )
        course_detail_page = CourseDetailPage(page, course_id=1)
        expect(page).to_have_url(course_detail_page.URL)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(course_detail_page.container).to_be_visible()
        expect(course_detail_page.heading).to_be_visible()

        course_detail_page.open(course_id=1)
        created_iteration = (
            course_detail_page.iterations
            .filter(has_text=display_start)
            .filter(has_text=display_end)
        )
        expect(created_iteration).to_be_visible()
        expect(created_iteration).to_contain_text("Kapacita: 0/")

    @pytest.mark.regression
    @pytest.mark.parametrize("role", ["guest", "customer"], ids=["guest", "customer"])
    def test_tc35_lec_add_iteration_button_hidden_for_non_lecturer(
        self, page: Page, test_user: dict, role: str
    ):
        """TC-35-LEC: RBAC skrytí tlačítka 'Přidat iteraci' (Vypsat termín) u karty kurzu pro hosta i zákazníka."""
        # 1. ARRANGE: Příprava uživatele bez lektorské role (Guest vs. Customer)
        if role == "customer":
            login_user(page, test_user["email"], test_user["password"])
        courses_page = CoursesPage(page)

        # 2. ACT: Otevření katalogu kurzů
        courses_page.open()

        # 3. ASSERT: Karta kurzu je zobrazena, ale akce 'Přidat iteraci' je vyhrazena pouze lektorům (US-14 AK-1)
        expect(page).to_have_url(courses_page.URL)
        expect(courses_page.courses_header).to_be_visible()
        expect(courses_page.primary_course_card).to_be_visible()
        expect(courses_page.primary_course_card).not_to_contain_text("Přidat iteraci")

    @pytest.mark.regression
    def test_tc36_lec_validation_iteration_required_fields(self, authenticated_lecturer_page: Page):
        """TC-36-LEC: Validace povinných polí při vypsání termínu."""
        # 1. ARRANGE
        page = authenticated_lecturer_page
        create_iter_page = CreateIterationPage(page)
        create_iter_page.open(course_id=1)

        expect(create_iter_page.form).to_be_visible()

        # 2. ACT: Pokus o odeslání prázdného formuláře
        create_iter_page.submit()

        # 3. ASSERT: Dle US-14 AK-3 má systém zůstat na formuláři s validační chybou
        expect(page).to_have_url(create_iter_page.URL_PATTERN)
        expect(create_iter_page.navbar.logout_button).to_be_visible()
        expect(create_iter_page.form).to_be_visible()
        expect(create_iter_page.validation_message).to_be_visible()
        expect(create_iter_page.validation_message).to_contain_text(
            re.compile(r"povinn|chyba|neplatn|valid|datum|čas", re.IGNORECASE)
        )


    @pytest.mark.smoke
    def test_tc37_lec_lecturer_interface_and_navigation(self, authenticated_lecturer_page: Page):
        """TC-37-LEC: Zobrazení detailu kurzu a ověření tabulky účastníků se sloupci Jméno, Email, Telefon a IČO."""
        # 1. ARRANGE: Přihlášený lektor a příprava Page Objectů
        page = authenticated_lecturer_page
        courses_page = CoursesPage(page)
        courses_page.open()
        course_detail_page = CourseDetailPage(page)
        participants_page = ParticipantsPage(page)

        # 2. ACT: Rozkliknutí detailu kurzu a přechod do seznamu účastníků běhu
        courses_page.click_course_detail()
        expect(course_detail_page.container).to_be_visible()
        expect(course_detail_page.runs_heading).to_be_visible()

        course_detail_page.click_iteration_participants()

        # 3. ASSERT: 3úrovňové ověření (Routing, Session, Data State / UI Feedback)
        # Routing & Session
        expect(page).to_have_url(participants_page.URL_PATTERN)
        expect(courses_page.navbar.logout_button).to_be_visible()

        # Záhlaví a tabulka účastníků
        expect(participants_page.header_title).to_be_visible()
        expect(participants_page.header_title).to_have_text("Seznam přihlášených")
        expect(participants_page.table).to_be_visible()

        # Sloupce tabulky: Jméno, Email, Telefon, IČO
        expect(participants_page.name_header).to_be_visible()
        expect(participants_page.name_header).to_contain_text("Jméno", ignore_case=True)

        expect(participants_page.email_header).to_be_visible()
        expect(participants_page.email_header).to_contain_text("Email", ignore_case=True)

        expect(participants_page.phone_header).to_be_visible()
        expect(participants_page.phone_header).to_contain_text("Telefon", ignore_case=True)

        expect(participants_page.ico_header).to_be_visible()
        expect(participants_page.ico_header).to_contain_text("IČO", ignore_case=True)

        # Skutečné zobrazení záznamů účastníků v tabulce (konkrétní buňky přes get_by_test_id bez indexu .first)
        expect(participants_page.primary_row).to_be_visible()
        expect(participants_page.primary_name).to_be_visible()
        expect(participants_page.primary_email).to_be_visible()
        expect(participants_page.primary_phone).to_be_visible()
        expect(participants_page.primary_ico).to_be_visible()

    @pytest.mark.regression
    def test_tc37_lec_participant_without_ico_displays_neuvedeno(self, authenticated_lecturer_page: Page):
        """TC-37-LEC: Zobrazení zástupné hodnoty 'Neuvedeno' v tabulce účastníků u studenta bez IČO (US-15 AK-3)."""
        # 1. ARRANGE: Přihlášený lektor a deterministická odpověď API se studentem s IČO i bez IČO
        page = authenticated_lecturer_page
        courses_page = CoursesPage(page)
        participants_page = ParticipantsPage(page)

        mock_participants = [
            {
                "name": "Student S IČO",
                "email": "student.ico@example.test",
                "phone": "+420777111222",
                "ico": "27082440",
            },
            {
                "name": "Student Bez IČO Null",
                "email": "student.noico.null@example.test",
                "phone": "+420777333444",
                "ico": None,
            },
            {
                "name": "Student Bez IČO Empty",
                "email": "student.noico.empty@example.test",
                "phone": "+420777555666",
                "ico": "",
            },
        ]
        page.route(
            "**/api/courses/iterations/1/enrolled",
            lambda route: route.fulfill(
                status=200,
                content_type="application/json",
                body=json.dumps(mock_participants),
            ),
        )

        # 2. ACT: Otevření seznamu přihlášených účastníků jako lektor
        participants_page.open(course_id=1)

        # 3. ASSERT: 3úrovňové ověření a kontrola 'Neuvedeno' u studentů bez IČO (US-15 AK-3)
        expect(page).to_have_url(participants_page.URL_PATTERN)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(participants_page.table).to_be_visible()
        expect(participants_page.rows).to_have_count(3)

        row_with_ico = participants_page.rows.filter(has_text="student.ico@example.test")
        expect(row_with_ico).to_be_visible()
        expect(row_with_ico).to_contain_text("27082440")
        expect(row_with_ico).not_to_contain_text("Neuvedeno")

        row_null_ico = participants_page.rows.filter(has_text="student.noico.null@example.test")
        expect(row_null_ico).to_be_visible()
        expect(row_null_ico).to_contain_text("Student Bez IČO Null")
        expect(row_null_ico).to_contain_text("Neuvedeno")

        row_empty_ico = participants_page.rows.filter(has_text="student.noico.empty@example.test")
        expect(row_empty_ico).to_be_visible()
        expect(row_empty_ico).to_contain_text("Student Bez IČO Empty")
        expect(row_empty_ico).to_contain_text("Neuvedeno")

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "role, expected_api_statuses",
        [
            pytest.param("customer", (403,), id="customer"),
            pytest.param("guest", (401, 403), id="guest"),
        ],
    )
    def test_tc38_lec_unauthorized_cannot_access_participants(
        self, page: Page, test_user: dict, role: str, expected_api_statuses: tuple[int, ...]
    ):
        """TC-38-LEC: Zamezení přístupu k účastníkům pro zákazníka i nepřihlášeného návštěvníka."""
        # 1. ARRANGE: Příprava uživatele podle role (Customer vs. Guest) a zachytávání JS chyb
        if role == "customer":
            login_user(page, test_user["email"], test_user["password"])

        courses_page = CoursesPage(page)
        participants_page = ParticipantsPage(page)
        page_errors: list[str] = []
        page.on("pageerror", lambda err: page_errors.append(str(err)))

        # 2. ACT: Přímý API dotaz na seznam účastníků a přímá navigace na /courses/1/participants
        api_response = page.request.get(
            f"{settings.BASE_URL}/api/courses/iterations/1/enrolled",
            headers={
                "Accept": "application/json",
                "X-Requested-With": "XMLHttpRequest",
                "Origin": settings.BASE_URL,
                "Referer": f"{settings.BASE_URL}/courses/1/participants",
            },
        )
        participants_page.open(course_id=1)
        page.wait_for_load_state("networkidle")

        # 3. ASSERT: Nejprve pozitivní ověření odmítnutí (API 403/401, redirect mimo /participants, bez JS crashe)
        assert api_response.status in expected_api_statuses, (
            f"Očekáván HTTP status {expected_api_statuses} pro roli '{role}' na "
            f"GET /api/courses/iterations/1/enrolled, vráceno: {api_response.status}"
        )
        expect(page).to_have_url(courses_page.URL)
        expect(courses_page.courses_header).to_be_visible()
        assert not page_errors, (
            f"Aplikace spadla s neošetřenou JS chybou při neoprávněném přístupu ({role}) "
            f"na /courses/1/participants: {page_errors}"
        )

        # Teprve po pozitivním ustálení stavu ověříme, že tabulka ani citlivé řádky účastníků nejsou zobrazeny
        expect(participants_page.table).not_to_be_visible()
        expect(participants_page.rows).to_have_count(0)

    @pytest.mark.regression
    def test_tc55_lec_empty_participants_list_state(self, authenticated_lecturer_page: Page):
        """TC-55-LEC: Prázdný stav seznamu účastníků bez zapsaných studentů (Empty State)."""
        # 1. ARRANGE: Přihlášený lektor a vypsání čerstvého běhu kurzu s 0 zapsanými studenty
        page = authenticated_lecturer_page
        courses_page = CoursesPage(page)
        create_iter_page = CreateIterationPage(page)
        course_detail_page = CourseDetailPage(page, course_id=1)
        participants_page = ParticipantsPage(page)

        year = random.randint(2035, 2095)
        month = random.randint(1, 12)
        day = random.randint(1, 28)
        iso_date = f"{year}-{month:02d}-{day:02d}"
        display_date = f"{month}/{day}/{year}"

        create_iter_page.open(course_id=1)
        expect(create_iter_page.form).to_be_visible()
        create_iter_page.fill_iteration_form(
            start_date=iso_date,
            end_date=iso_date,
            day="Úterý",
            time="18:00",
            location="Online (Empty State Test)",
        )
        create_iter_page.submit()

        expect(page).to_have_url(course_detail_page.URL)
        expect(course_detail_page.container).to_be_visible()

        # 2. ACT: Vyhledání nově vypsaného prázdného běhu (0/12) a přechod na seznam účastníků
        empty_iteration = course_detail_page.iterations.filter(has_text=display_date)
        expect(empty_iteration).to_be_visible()
        expect(empty_iteration).to_contain_text("Kapacita: 0/")
        course_detail_page.click_iteration_participants(empty_iteration)

        # 3. ASSERT: 3úrovňové ověření (Routing, Session, Data State / UI Feedback)
        expect(page).to_have_url(participants_page.URL_PATTERN)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(participants_page.section).to_be_visible()
        expect(participants_page.header_title).to_have_text("Seznam přihlášených")
        expect(participants_page.rows).to_have_count(0)
        expect(participants_page.empty_state_message).to_be_visible()

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "name, description, capacity, price",
        [
            pytest.param("   ", "   ", "", "", id="whitespace-and-empty"),
            pytest.param("BVA Test Kurz", "Validní popis kurzu", "0", "1000", id="zero-capacity"),
            pytest.param("BVA Test Kurz", "Validní popis kurzu", "10", "-1", id="negative-price"),
            pytest.param("BVA Test Kurz", "Validní popis kurzu", "10.5", "0", id="decimal-capacity-zero-price"),
            pytest.param("A" * 260, "B" * 10000, "1", "0", id="extreme-lengths-260-10000"),
        ],
    )
    def test_tc98_lec_course_boundary_lengths_and_numeric_limits(
        self, authenticated_lecturer_page: Page, name: str, description: str, capacity: str, price: str
    ):
        """TC-98-LEC: Hraniční délky, prázdné vstupy a limity kapacity/ceny kurzu."""
        # 1. ARRANGE: Přihlášený lektor a otevření formuláře pro vytvoření kurzu
        page = authenticated_lecturer_page
        courses_page = CoursesPage(page)
        create_page = CreateCoursePage(page)
        server_errors: list[tuple[int, str]] = []
        page.on(
            "response",
            lambda r: server_errors.append((r.status, r.url)) if r.status >= 500 else None,
        )

        # 2. ACT
        create_page.open()
        expect(create_page.form).to_be_visible()
        create_page.fill_course_form(
            name=name,
            description=description,
            capacity=capacity,
            price=price,
        )
        create_page.submit()

        # 3. ASSERT
        expect(page).to_have_url(create_page.URL)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(create_page.form).to_be_visible()
        expect(create_page.validation_message).to_be_visible()
        assert not server_errors, f"Server vrátil chybu 500 při hraničním vstupu kurzu: {server_errors}"

    @pytest.mark.regression
    def test_tc99_lec_image_aspect_ratio_tolerance_and_invalid_format(self, authenticated_lecturer_page: Page, tmp_path: Path):
        """TC-99-LEC: Hraniční tolerance poměru stran 16:9 a neplatný formát/velikost obrázku."""
        # 1. ARRANGE: Přihlášený lektor a příprava testovacích souborů v dočasném adresáři
        page = authenticated_lecturer_page
        courses_page = CoursesPage(page)
        create_page = CreateCoursePage(page)
        uid = uuid.uuid4().hex[:6]
        course_name = f"TC99 Validace Obrazku {uid}"

        invalid_txt = tmp_path / "dokument.txt"
        invalid_txt.write_text("Neobrazový obsah pro negativní test", encoding="utf-8")
        oversized_img = _create_oversized_bmp_image(tmp_path / "oversized_16_9.bmp")
        out_of_tolerance_img = _create_bmp_image(tmp_path / "ratio_out_1920x1150.bmp", 1920, 1150)
        within_tolerance_img = _create_bmp_image(tmp_path / "ratio_in_1920x1120.bmp", 1920, 1120)

        server_errors: list[tuple[int, str]] = []
        page.on(
            "response",
            lambda r: server_errors.append((r.status, r.url)) if r.status >= 500 else None,
        )

        # 2. ACT & ASSERT – Neobrazový soubor musí být odmítnut s validační hláškou bez chyby 500
        create_page.open()
        expect(create_page.form).to_be_visible()
        create_page.fill_course_form(
            name=course_name,
            description="Test validace typu, velikosti a poměru stran souboru",
            capacity="10",
            price="5000",
            file_path=str(invalid_txt),
        )
        create_page.submit()

        expect(page).to_have_url(create_page.URL)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(create_page.form).to_be_visible()
        expect(create_page.validation_message).to_be_visible()
        assert not server_errors, f"Server vrátil chybu 500 při neobrazovém souboru: {server_errors}"

        # Nadměrný 16:9 soubor (oversized image) musí být odmítnut s validační hláškou bez chyby 500
        create_page.upload_file(str(oversized_img))
        create_page.submit()
        expect(page).to_have_url(create_page.URL)
        expect(create_page.form).to_be_visible()
        expect(create_page.validation_message).to_be_visible()
        assert not server_errors, f"Server vrátil chybu 500 při nadměrném obrázku: {server_errors}"

        # Obrázek těsně mimo 5% toleranci 16:9 (1920x1150) musí být odmítnut
        create_page.upload_file(str(out_of_tolerance_img))
        create_page.submit()
        expect(page).to_have_url(create_page.URL)
        expect(create_page.validation_message).to_be_visible()

        # Obrázek těsně uvnitř 5% tolerance 16:9 (1920x1120) musí být přijat (HTTP 201) a kurz zobrazen v katalogu
        create_page.upload_file(str(within_tolerance_img))
        with page.expect_response(
            lambda r: r.request.method == "POST" and r.url.rstrip("/").endswith("/api/courses")
        ) as response_info:
            create_page.submit()

        assert response_info.value.status == 201, (
            f"Očekáván HTTP 201 pro obrázek 1920x1120 uvnitř 5% tolerance, vráceno: {response_info.value.status}"
        )
        expect(page).to_have_url(re.compile(r".*/courses/?$"))
        expect(courses_page.navbar.logout_button).to_be_visible()
        assert not server_errors, f"Server vrátil chybu 500: {server_errors}"

        courses_page.open()
        expect(courses_page.courses_header).to_be_visible()
        created_course_card = courses_page.get_course_card_by_name(course_name)
        expect(created_course_card).to_be_visible()
        expect(courses_page.get_card_name(created_course_card)).to_have_text(course_name)

    @pytest.mark.regression
    def test_tc100_lec_duplicate_course_submit_double_click_and_back(self, authenticated_lecturer_page: Page):
        """TC-100-LEC: Duplicitní odeslání formuláře kurzu při rychlém dvojkliku a návratu Zpět."""
        # 1. ARRANGE: Přihlášený lektor a příprava unikátního názvu kurzu
        page = authenticated_lecturer_page
        courses_page = CoursesPage(page)
        create_page = CreateCoursePage(page)
        unique_name = f"Playwright Idempotence Test {uuid.uuid4().hex[:8]}"

        post_statuses: list[int] = []
        page.on(
            "response",
            lambda r: post_statuses.append(r.status)
            if r.request.method == "POST" and r.url.rstrip("/").endswith("/api/courses")
            else None,
        )

        # 2. ACT: Vyplnění formuláře a rychlý dvojklik na tlačítko 'Vytvořit kurz'
        create_page.open()
        expect(create_page.form).to_be_visible()
        create_page.fill_course_form(
            name=unique_name,
            description="Popis kurzu pro ověření idempotence dvojkliku",
            capacity="10",
            price="5000",
            file_path=IMAGE_16_9,
        )
        with page.expect_response(
            lambda r: r.request.method == "POST" and r.url.rstrip("/").endswith("/api/courses")
        ) as response_info:
            create_page.double_click_submit()

        # 3. ASSERT: 3úrovňové ověření (API 201, Routing, Session, právě 1 POST bez chyby 500)
        assert response_info.value.status == 201, f"Očekáván HTTP 201, vráceno: {response_info.value.status}"
        expect(page).to_have_url(re.compile(r".*/courses/?$"))
        expect(courses_page.navbar.logout_button).to_be_visible()
        assert all(status < 500 for status in post_statuses), f"Server vrátil 500: {post_statuses}"
        assert len(post_statuses) == 1, f"Dvojklik vyvolal více než jeden POST /api/courses: {post_statuses}"

        # Krok 3: Návrat tlačítkem Zpět v prohlížeči přímo z /courses (před courses_page.open())
        page.go_back(wait_until="networkidle")
        expect(page).to_have_url(create_page.URL)
        expect(create_page.form).to_be_visible()
        expect(create_page.name_input).to_have_value("")
        expect(courses_page.navbar.logout_button).to_be_visible()
        assert len(post_statuses) == 1, f"Návrat Zpět vyvolal duplicitní POST /api/courses: {post_statuses}"

        # Krok 2 / zpětná kontrola v katalogu: právě jeden nově založený záznam kurzu
        courses_page.open()
        expect(courses_page.course_names.filter(has_text=unique_name)).to_have_count(1)

    @pytest.mark.regression
    def test_tc101_lec_course_special_chars_trimming_and_xss_sanitization(self, authenticated_lecturer_page: Page):
        """TC-101-LEC: Sanitizace speciálních znaků, trimming mezer a XSS v názvu a popisu kurzu."""
        # 1. ARRANGE: Přihlášený lektor a příprava XSS/diakritických dat s okrajovými mezerami
        page = authenticated_lecturer_page
        courses_page = CoursesPage(page)
        create_page = CreateCoursePage(page)

        uid = uuid.uuid4().hex[:6]
        raw_name = f'  Kurz {uid} "QA & AI" <script>alert(1)</script>  '
        expected_name = raw_name.strip()
        raw_desc = f"  Popis {uid} s diakritikou ěščřžýáíé a <b>tagem</b>  "
        expected_desc = raw_desc.strip()

        triggered_dialogs: list[str] = []
        page.on("dialog", lambda d: (triggered_dialogs.append(d.message), d.dismiss()))

        # 2. ACT: Odeslání formuláře se speciálními znaky a přechod na katalog i detail kurzu
        create_page.open()
        expect(create_page.form).to_be_visible()
        create_page.fill_course_form(
            name=raw_name,
            description=raw_desc,
            capacity="12",
            price="9900",
            file_path=IMAGE_16_9,
        )
        with page.expect_response(
            lambda r: r.request.method == "POST" and r.url.rstrip("/").endswith("/api/courses")
        ) as response_info:
            create_page.submit()

        # 3. ASSERT: 3úrovňové ověření v katalogu (Routing, Session, trimming + bezpečné escapování)
        assert response_info.value.status == 201, f"Očekáván HTTP 201, vráceno: {response_info.value.status}"
        created_id = response_info.value.json().get("id")
        assert created_id is not None, "Odpověď POST /api/courses neobsahovala ID vytvořeného kurzu."

        expect(page).to_have_url(re.compile(r".*/courses/?$"))
        expect(courses_page.navbar.logout_button).to_be_visible()

        courses_page.open()
        expect(courses_page.course_names.filter(has_text=uid)).to_have_count(1)
        expect(courses_page.course_names.filter(has_text=uid)).to_have_text(expected_name)
        expect(courses_page.course_descriptions.filter(has_text=uid)).to_have_text(expected_desc)

        # Ověření na detailu nově vytvořeného kurzu
        course_detail_page = CourseDetailPage(page, course_id=created_id)
        course_detail_page.open()
        expect(page).to_have_url(course_detail_page.URL)
        expect(course_detail_page.container).to_be_visible()
        expect(course_detail_page.heading).to_have_text(expected_name)
        expect(course_detail_page.description).to_have_text(expected_desc)
        assert not triggered_dialogs, f"Byl spuštěn XSS JavaScript dialog: {triggered_dialogs}"

    @pytest.mark.regression
    def test_tc102_lec_iteration_invalid_dates_and_single_day_boundary(self, authenticated_lecturer_page: Page):
        """TC-102-LEC: Neplatné formáty a logika dat a času při vypsání běhu kurzu."""
        # 1. ARRANGE: Přihlášený lektor a otevření formuláře vypsání termínu
        page = authenticated_lecturer_page
        courses_page = CoursesPage(page)
        create_iter_page = CreateIterationPage(page)
        course_detail_page = CourseDetailPage(page, course_id=1)

        # 2. ACT & ASSERT – Scénář A: Konec před začátkem (2026-12-20 -> 2026-12-01) musí být odmítnut
        create_iter_page.open(course_id=1)
        expect(create_iter_page.form).to_be_visible()
        create_iter_page.fill_iteration_form(
            start_date="2026-12-20",
            end_date="2026-12-01",
            day="Úterý",
            time="18:00",
            location="Online",
        )
        create_iter_page.submit()

        expect(page).to_have_url(create_iter_page.URL_PATTERN)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(create_iter_page.form).to_be_visible()
        expect(create_iter_page.validation_message).to_be_visible()

        # Scénář B: Neplatný formát data/času (31.02.2026 / abc, čas 25:99) musí být odmítnut
        for invalid_start, invalid_end, invalid_time in (
            ("31.02.2026", "31.02.2026", "25:99"),
            ("abc", "abc", "25:99"),
        ):
            create_iter_page.open(course_id=1)
            expect(create_iter_page.form).to_be_visible()
            create_iter_page.fill_iteration_form(day="Úterý", location="Online")
            create_iter_page.fill_raw_invalid_schedule(
                start_date=invalid_start,
                end_date=invalid_end,
                time=invalid_time,
            )
            create_iter_page.submit()
            expect(page).to_have_url(create_iter_page.URL_PATTERN)
            expect(courses_page.navbar.logout_button).to_be_visible()
            expect(create_iter_page.form).to_be_visible()
            expect(create_iter_page.validation_message).to_be_visible()

        # Scénář C: Hraniční jednodenní běh (datum_konec == datum_zacatek) musí být uložen (HTTP 201) a zobrazen
        year = random.randint(2035, 2095)
        month = random.randint(1, 12)
        day = random.randint(1, 28)
        single_day_iso = f"{year}-{month:02d}-{day:02d}"
        display_start = f"Zahájení: {month}/{day}/{year}"
        display_end = f"Ukončení: {month}/{day}/{year}"
        unique_location = f"Praha {uuid.uuid4().hex[:6]}"

        create_iter_page.open(course_id=1)
        expect(create_iter_page.form).to_be_visible()
        create_iter_page.fill_iteration_form(
            start_date=single_day_iso,
            end_date=single_day_iso,
            day="Úterý",
            time="09:00",
            location=unique_location,
        )
        with page.expect_response(
            lambda r: r.request.method == "POST" and "/iterations" in r.url
        ) as response_info:
            create_iter_page.submit()

        assert response_info.value.status == 201, (
            f"Očekáván HTTP 201 pro jednodenní běh, vráceno: {response_info.value.status}"
        )
        expect(page).to_have_url(course_detail_page.URL)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(course_detail_page.container).to_be_visible()
        course_detail_page.open(course_id=1)
        single_day_iteration = (
            course_detail_page.iterations
            .filter(has_text=display_start)
            .filter(has_text=display_end)
        )
        expect(single_day_iteration).to_be_visible()

    @pytest.mark.regression
    def test_tc103_lec_iteration_location_boundary_spaces_and_xss(self, authenticated_lecturer_page: Page):
        """TC-103-LEC: Hraniční délky, mezery a XSS sanitizace pole místo/forma výuky."""
        # 1. ARRANGE: Přihlášený lektor a otevření formuláře vypsání termínu
        page = authenticated_lecturer_page
        courses_page = CoursesPage(page)
        create_iter_page = CreateIterationPage(page)
        course_detail_page = CourseDetailPage(page, course_id=1)

        server_errors: list[tuple[int, str]] = []
        triggered_dialogs: list[str] = []
        page.on(
            "response",
            lambda r: server_errors.append((r.status, r.url)) if r.status >= 500 else None,
        )
        page.on("dialog", lambda d: (triggered_dialogs.append(d.message), d.dismiss()))

        # 2. ACT & ASSERT – Scénář A: Pole Místo složené pouze z mezer musí být odmítnuto
        create_iter_page.open(course_id=1)
        expect(create_iter_page.form).to_be_visible()
        create_iter_page.fill_iteration_form(
            start_date="2026-12-15",
            end_date="2026-12-20",
            day="Úterý",
            time="18:00",
            location="   ",
        )
        create_iter_page.submit()

        expect(page).to_have_url(create_iter_page.URL_PATTERN)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(create_iter_page.form).to_be_visible()
        expect(create_iter_page.validation_message).to_be_visible()

        # Scénář B: Extrémní délka pole Místo (260 znaků) bez chyby 500
        create_iter_page.fill_iteration_form(location="M" * 260)
        create_iter_page.submit()
        expect(page).to_have_url(create_iter_page.URL_PATTERN)
        expect(create_iter_page.validation_message).to_be_visible()
        assert not server_errors, f"Server vrátil chybu 500 při dlouhém poli Místo: {server_errors}"

        # Scénář C: Speciální znaky a XSS tag s okrajovými mezerami – unikátní datum a ověření trim/escapingu v DOM
        year = random.randint(2035, 2095)
        month = random.randint(1, 12)
        day = random.randint(1, 20)
        start_iso = f"{year}-{month:02d}-{day:02d}"
        end_iso = f"{year}-{month:02d}-{day + 3:02d}"
        display_start = f"Zahájení: {month}/{day}/{year}"
        display_end = f"Ukončení: {month}/{day + 3}/{year}"
        uid = uuid.uuid4().hex[:6]
        raw_location = f'  Učebna "A" {uid} <script>alert(1)</script>  '
        expected_location = raw_location.strip()

        create_iter_page.fill_iteration_form(
            start_date=start_iso,
            end_date=end_iso,
            day="Úterý",
            time="18:00",
            location=raw_location,
        )
        with page.expect_response(
            lambda r: r.request.method == "POST" and "/iterations" in r.url
        ) as response_info:
            create_iter_page.submit()

        assert response_info.value.status == 201, (
            f"Očekáván HTTP 201 pro uložení místa se speciálními znaky, vráceno: {response_info.value.status}"
        )
        expect(page).to_have_url(course_detail_page.URL)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(course_detail_page.container).to_be_visible()

        course_detail_page.open(course_id=1)
        xss_iteration = (
            course_detail_page.iterations
            .filter(has_text=display_start)
            .filter(has_text=display_end)
        )
        expect(xss_iteration).to_be_visible()
        expect(xss_iteration).to_contain_text(expected_location)
        expect(xss_iteration).not_to_contain_text(raw_location)
        expect(course_detail_page.get_iteration_script_tags(xss_iteration)).to_have_count(0)
        assert not triggered_dialogs, f"Byl spuštěn XSS JavaScript dialog: {triggered_dialogs}"

    @pytest.mark.regression
    def test_tc104_lec_duplicate_iteration_double_click_and_resubmit(self, authenticated_lecturer_page: Page):
        """TC-104-LEC: Duplicitní vypsání běhu kurzu (dvojklik, reload, shodný termín)."""
        # 1. ARRANGE: Přihlášený lektor a vygenerování unikátního budoucího termínu
        page = authenticated_lecturer_page
        courses_page = CoursesPage(page)
        create_iter_page = CreateIterationPage(page)
        course_detail_page = CourseDetailPage(page, course_id=1)

        year = random.randint(2035, 2095)
        month = random.randint(1, 12)
        day = random.randint(1, 20)
        start_iso = f"{year}-{month:02d}-{day:02d}"
        end_iso = f"{year}-{month:02d}-{day + 5:02d}"
        display_start = f"Zahájení: {month}/{day}/{year}"
        display_end = f"Ukončení: {month}/{day + 5}/{year}"
        unique_location = f"Online Meet {uuid.uuid4().hex[:8]}"

        post_statuses: list[int] = []
        page.on(
            "response",
            lambda r: post_statuses.append(r.status)
            if r.request.method == "POST" and "/iterations" in r.url
            else None,
        )

        # 2. ACT – Krok 1 & 2: Rychlý dvojklik při vypsání nového termínu
        create_iter_page.open(course_id=1)
        expect(create_iter_page.form).to_be_visible()
        create_iter_page.fill_iteration_form(
            start_date=start_iso,
            end_date=end_iso,
            day="Pondělí",
            time="17:00",
            location=unique_location,
        )
        with page.expect_response(
            lambda r: r.request.method == "POST" and "/iterations" in r.url
        ) as iter_response_info:
            create_iter_page.double_click_submit()

        # 3. ASSERT – Dvojklik vytvoří právě jeden běh bez chyby 500
        assert iter_response_info.value.status == 201, (
            f"Očekáván HTTP 201, vráceno: {iter_response_info.value.status}"
        )
        expect(page).to_have_url(course_detail_page.URL)
        expect(courses_page.navbar.logout_button).to_be_visible()
        course_detail_page.open(course_id=1)
        matching_iterations = course_detail_page.iterations.filter(has_text=display_start).filter(
            has_text=display_end
        )
        expect(matching_iterations).to_have_count(1)
        assert all(status < 500 for status in post_statuses), f"Server vrátil 500: {post_statuses}"

        # Krok 3: Opakované odeslání zcela totožného termínu musí zabránit vzniku duplicity
        create_iter_page.open(course_id=1)
        expect(create_iter_page.form).to_be_visible()
        create_iter_page.fill_iteration_form(
            start_date=start_iso,
            end_date=end_iso,
            day="Pondělí",
            time="17:00",
            location=unique_location,
        )
        create_iter_page.submit()

        expect(page).to_have_url(create_iter_page.URL_PATTERN)
        expect(create_iter_page.validation_message).to_be_visible()
        course_detail_page.open(course_id=1)
        expect(matching_iterations).to_have_count(1)

    @pytest.mark.regression
    def test_tc105_lec_invalid_iteration_id_and_special_chars_in_participants(self, authenticated_lecturer_page: Page):
        """TC-105-LEC: Neplatné/neexistující ID běhu a bezpečné zobrazení speciálních znaků v tabulce."""
        # 1. ARRANGE: Přihlášený lektor a zachytávání JS chyb, XSS dialogů a HTTP 500
        page = authenticated_lecturer_page
        courses_page = CoursesPage(page)
        participants_page = ParticipantsPage(page)

        page_errors: list[str] = []
        server_errors: list[tuple[int, str]] = []
        triggered_dialogs: list[str] = []
        page.on("pageerror", lambda err: page_errors.append(str(err)))
        page.on(
            "response",
            lambda r: server_errors.append((r.status, r.url)) if r.status >= 500 else None,
        )
        page.on("dialog", lambda d: (triggered_dialogs.append(d.message), d.dismiss()))

        # 2. ACT & ASSERT – Neexistující ID běhu (999999) musí zobrazit srozumitelnou 404 / chybu
        participants_page.open_by_id("999999")
        page.wait_for_load_state("networkidle")
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(participants_page.error_or_not_found_message).to_be_visible()
        assert not page_errors, f"Aplikace spadla s JS chybou pro ID 999999: {page_errors}"
        assert not server_errors, f"Server vrátil chybu 500 pro ID 999999: {server_errors}"

        # Nečíselné ID běhu (abc) musí zobrazit srozumitelnou 404 / chybu bez pádu aplikace
        participants_page.open_by_id("abc")
        page.wait_for_load_state("networkidle")
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(participants_page.error_or_not_found_message).to_be_visible()
        assert not page_errors, f"Aplikace spadla s JS chybou pro ID abc: {page_errors}"
        assert not server_errors, f"Server vrátil chybu 500 pro ID abc: {server_errors}"

        # Platný běh: deterministický účastník se speciálními znaky a HTML tagem bez XSS v DOM
        special_name = 'Jan "Tester" <img src=x>'
        mock_participants = [
            {
                "name": special_name,
                "email": "jan.tester.xss@example.test",
                "phone": "+420777888999",
                "ico": "25596641",
            }
        ]
        page.route(
            "**/api/courses/iterations/1/enrolled",
            lambda route: route.fulfill(
                status=200,
                content_type="application/json",
                body=json.dumps(mock_participants),
            ),
        )
        participants_page.open(course_id=1)
        expect(page).to_have_url(participants_page.URL_PATTERN)
        expect(courses_page.navbar.logout_button).to_be_visible()
        expect(participants_page.table).to_be_visible()
        expect(participants_page.primary_row).to_be_visible()
        expect(participants_page.primary_name).to_have_text(special_name)
        expect(participants_page.table_html_tags).to_have_count(0)
        assert not triggered_dialogs, f"Byl spuštěn XSS dialog v tabulce účastníků: {triggered_dialogs}"
