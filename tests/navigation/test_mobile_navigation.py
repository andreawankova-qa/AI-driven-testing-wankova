"""
Automatizované E2E testy pro responzivní a mobilní navigaci (Modul 7 – US-24).
==============================================================================
Architektura testů:
- Framework: Pytest + Playwright
- Vzor: Page Object Model (POM) + MobileNavbarComponent
- Markery: @pytest.mark.navigation, @pytest.mark.regression
"""

from typing import List, Optional
import pytest
from playwright.sync_api import Page, expect
from pages.components.mobile_navbar import MobileNavbarComponent
from pages.courses_page import CoursesPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_courses_page import MyCoursesPage
from pages.profile_page import ProfilePage


def _assert_box_within_viewport(box: Optional[dict], viewport_width: int, element_label: str) -> None:
    """Ověří, že geometrický bounding box prvku má nenulové rozměry a není oříznut mimo šířku viewportu."""
    assert box is not None, f"Prvek '{element_label}' nemá platný bounding box."
    assert box["width"] > 0 and box["height"] > 0, (
        f"Prvek '{element_label}' má nulové rozměry: {box}."
    )
    assert box["x"] >= 0, (
        f"Prvek '{element_label}' přesahuje levý okraj viewportu (x={box['x']})."
    )
    assert box["x"] + box["width"] <= viewport_width + 1, (
        f"Prvek '{element_label}' je oříznut za pravým okrajem viewportu "
        f"(right={box['x'] + box['width']}, viewport_width={viewport_width})."
    )


def _assert_no_vertical_overlap(boxes: List[dict], context_label: str) -> None:
    """Ověří, že se položky v mobilním menu vzájemně vertikálně nepřekrývají."""
    assert len(boxes) >= 2, (
        f"Očekávány alespoň 2 položky v mobilním menu ({context_label}), nalezeno: {len(boxes)}."
    )
    sorted_boxes = sorted(boxes, key=lambda item: item["y"])
    for prev_box, next_box in zip(sorted_boxes, sorted_boxes[1:]):
        prev_bottom = prev_box["y"] + prev_box["height"]
        assert prev_bottom <= next_box["y"] + 1, (
            f"Položky mobilního menu se překrývají ({context_label}): "
            f"spodní okraj {prev_bottom} > horní okraj další položky {next_box['y']}."
        )


def _assert_no_horizontal_overlap(
    left_box: Optional[dict],
    right_box: Optional[dict],
    context_label: str,
) -> None:
    """Ověří, že se dva prvky v horní liště (např. odkaz Kitner a hamburger menu) nepřekrývají."""
    assert left_box is not None and right_box is not None, (
        f"Chybí bounding box pro kontrolu překryvu ({context_label})."
    )
    left_right_edge = left_box["x"] + left_box["width"]
    assert left_right_edge <= right_box["x"] + 1, (
        f"Prvky horní lišty se horizontálně překrývají ({context_label}): "
        f"pravý okraj levého prvku {left_right_edge} > levý okraj pravého prvku {right_box['x']}."
    )


@pytest.mark.navigation
class TestMobileNavigation:
    """Testovací sada pro dostupnost, layout a RBAC omezení mobilní navigace (US-24)."""

    @pytest.mark.regression
    def test_tc66_nav_mobile_navigation_and_section_transitions(
        self,
        page: Page,
        test_user: dict,
        lecturer_user: dict,
    ):
        """TC-66-NAV: Dostupnost navigace a přechod mezi sekcemi na mobilních zařízeních (375×667 px)."""
        # =====================================================================
        # 1. ARRANGE (Příprava mobilního viewportu 375×667 px a Page Objectů)
        # =====================================================================
        mobile_navbar = MobileNavbarComponent(page)
        courses_page = CoursesPage(page)
        login_page = LoginPage(page)
        my_courses_page = MyCoursesPage(page)
        home_page = HomePage(page)
        profile_page = ProfilePage(page)

        mobile_navbar.set_viewport(
            MobileNavbarComponent.MOBILE_VIEWPORT["width"],
            MobileNavbarComponent.MOBILE_VIEWPORT["height"],
        )

        # =====================================================================
        # 2. ACT & ASSERT – Krok 1: Host na mobilním rozlišení (375×667 px)
        # =====================================================================
        courses_page.open()
        expect(page).to_have_url(courses_page.URL)
        expect(courses_page.courses_header).to_be_visible()
        expect(mobile_navbar.kitner_link).to_be_visible()
        expect(mobile_navbar.kitner_link).to_have_text("Kitner")
        expect(mobile_navbar.kitner_link).to_have_attribute("href", "https://kitner.cz/")
        expect(mobile_navbar.hamburger_menu).to_be_visible()
        expect(mobile_navbar.links_container).not_to_be_visible()

        mobile_navbar.toggle_menu()
        expect(mobile_navbar.links_container).to_be_visible()
        expect(mobile_navbar.guest_courses_link).to_be_visible()
        expect(mobile_navbar.login_link).to_be_visible()

        # =====================================================================
        # 3. ACT & ASSERT – Krok 2: Přechod na přihlášení a přihlášení zákazníka
        # =====================================================================
        mobile_navbar.click_login()
        expect(page).to_have_url(login_page.URL)
        expect(login_page.login_button).to_be_visible()

        login_page.login(test_user["email"], test_user["password"])
        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.courses_header).to_be_visible()
        expect(mobile_navbar.hamburger_menu).to_be_visible()

        # =====================================================================
        # 4. ACT & ASSERT – Krok 3: Zákazník – přechod do všech sekcí z mobilního menu
        # =====================================================================
        mobile_navbar.open_menu()
        expect(mobile_navbar.links_container).to_be_visible()
        expect(mobile_navbar.courses_link).to_be_visible()
        expect(mobile_navbar.my_courses_link).to_be_visible()
        expect(mobile_navbar.home_link).to_be_visible()
        expect(mobile_navbar.profile_link).to_be_visible()
        expect(mobile_navbar.logout_button).to_be_visible()

        # Přechod do Moje kurzy
        mobile_navbar.click_my_courses()
        expect(page).to_have_url(my_courses_page.URL)
        expect(my_courses_page.title).to_be_visible()
        expect(my_courses_page.title).to_have_text("Mé zapsané kurzy")

        # Přechod na Domů
        mobile_navbar.open_menu()
        mobile_navbar.click_home()
        expect(page).to_have_url(home_page.URL)
        expect(home_page.welcome_section).to_be_visible()
        expect(home_page.welcome_section).to_contain_text(test_user["name"])

        # Přechod do Profilu
        mobile_navbar.open_menu()
        mobile_navbar.click_profile()
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.heading).to_be_visible()
        expect(profile_page.email_input).to_have_value(test_user["email"])

        # Návrat na Přehled kurzů a odhlášení z mobilního menu
        mobile_navbar.open_menu()
        mobile_navbar.click_courses()
        expect(page).to_have_url(courses_page.URL)
        expect(courses_page.courses_header).to_be_visible()

        mobile_navbar.open_menu()
        mobile_navbar.click_logout()
        expect(mobile_navbar.logout_button).not_to_be_visible(timeout=10000)
        expect(courses_page.courses_header).to_be_visible()
        expect(mobile_navbar.links_container).not_to_be_visible()
        mobile_navbar.open_menu()
        expect(mobile_navbar.login_link).to_be_visible()
        expect(mobile_navbar.logout_button).not_to_be_visible()

        # =====================================================================
        # 5. ACT & ASSERT – Krok 4: Lektor – dostupnost sekcí v mobilním menu
        # =====================================================================
        mobile_navbar.click_login()
        expect(page).to_have_url(login_page.URL)
        login_page.login(lecturer_user["email"], lecturer_user["password"])

        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.courses_header).to_be_visible()
        expect(courses_page.add_course_button).to_be_visible()
        expect(courses_page.add_course_button).to_have_text("Přidat kurz")

        mobile_navbar.open_menu()
        expect(mobile_navbar.links_container).to_be_visible()
        expect(mobile_navbar.courses_link).to_be_visible()
        expect(mobile_navbar.home_link).to_be_visible()
        expect(mobile_navbar.profile_link).to_be_visible()
        expect(mobile_navbar.logout_button).to_be_visible()

        # Přechod lektora do Domů a Profilu přes mobilní menu
        mobile_navbar.click_home()
        expect(page).to_have_url(home_page.URL)
        expect(home_page.welcome_section).to_be_visible()
        expect(home_page.welcome_section).to_contain_text("Vítej uživateli")

        mobile_navbar.open_menu()
        mobile_navbar.click_profile()
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.heading).to_be_visible()
        expect(profile_page.email_input).to_have_value(lecturer_user["email"])

        # Návrat do katalogu a odhlášení lektora
        mobile_navbar.open_menu()
        mobile_navbar.click_courses()
        expect(page).to_have_url(courses_page.URL)
        expect(courses_page.add_course_button).to_be_visible()

        mobile_navbar.open_menu()
        mobile_navbar.click_logout()
        expect(mobile_navbar.logout_button).not_to_be_visible(timeout=10000)
        expect(courses_page.courses_header).to_be_visible()
        expect(mobile_navbar.links_container).not_to_be_visible()
        mobile_navbar.open_menu()
        expect(mobile_navbar.login_link).to_be_visible()
        expect(mobile_navbar.logout_button).not_to_be_visible()

    @pytest.mark.regression
    def test_tc67_nav_guest_boundary_viewports_layout_and_rbac(self, page: Page):
        """TC-67-NAV: Hraniční šířky viewportu (320×568, 768×1024) – layout, klikatelnost a RBAC pro hosta."""
        # =====================================================================
        # 1. ARRANGE (Nastavení hraničně úzké šířky 320×568 px)
        # =====================================================================
        mobile_navbar = MobileNavbarComponent(page)
        courses_page = CoursesPage(page)
        login_page = LoginPage(page)

        narrow_width = MobileNavbarComponent.NARROW_MOBILE_VIEWPORT["width"]
        narrow_height = MobileNavbarComponent.NARROW_MOBILE_VIEWPORT["height"]
        tablet_width = MobileNavbarComponent.TABLET_BREAKPOINT_VIEWPORT["width"]
        tablet_height = MobileNavbarComponent.TABLET_BREAKPOINT_VIEWPORT["height"]

        mobile_navbar.set_viewport(narrow_width, narrow_height)

        # =====================================================================
        # 2. ACT (Otevření aplikace jako host a rozbalení mobilního menu na 320×568)
        # =====================================================================
        courses_page.open()
        expect(page).to_have_url(courses_page.URL)
        expect(courses_page.courses_header).to_be_visible()

        mobile_navbar.toggle_menu()

        # =====================================================================
        # 3. ASSERT (Geometrie bez překryvu/oříznutí + RBAC hosta na 320×568)
        # =====================================================================
        expect(mobile_navbar.links_container).to_be_visible()
        expect(mobile_navbar.kitner_link).to_be_visible()
        expect(mobile_navbar.hamburger_menu).to_be_visible()
        expect(mobile_navbar.guest_courses_link).to_be_visible()
        expect(mobile_navbar.login_link).to_be_visible()

        # RBAC: Nepřihlášený návštěvník nevidí privátní položky navigace
        expect(mobile_navbar.my_courses_link).not_to_be_visible()
        expect(mobile_navbar.home_link).not_to_be_visible()
        expect(mobile_navbar.profile_link).not_to_be_visible()
        expect(mobile_navbar.logout_button).not_to_be_visible()

        # Geometrická kontrola na 320×568 px
        kitner_box = mobile_navbar.get_bounding_box(mobile_navbar.kitner_link)
        hamburger_box = mobile_navbar.get_bounding_box(mobile_navbar.hamburger_menu)
        links_box = mobile_navbar.get_bounding_box(mobile_navbar.links_container)
        item_boxes = mobile_navbar.get_menu_item_boxes()

        _assert_box_within_viewport(kitner_box, narrow_width, "Kitner (320px)")
        _assert_box_within_viewport(hamburger_box, narrow_width, "Hamburger (320px)")
        _assert_box_within_viewport(links_box, narrow_width, "Mobilní menu (320px)")
        _assert_no_horizontal_overlap(kitner_box, hamburger_box, "Horní lišta 320px")
        _assert_no_vertical_overlap(item_boxes, "Mobilní menu hosta 320px")

        # =====================================================================
        # 4. ACT & ASSERT (Přechod na tabletový zlom 768×1024 a ověření klikatelnosti)
        # =====================================================================
        mobile_navbar.set_viewport(tablet_width, tablet_height)
        mobile_navbar.open_menu()

        expect(mobile_navbar.links_container).to_be_visible()
        expect(mobile_navbar.guest_courses_link).to_be_visible()
        expect(mobile_navbar.login_link).to_be_visible()
        expect(mobile_navbar.my_courses_link).not_to_be_visible()
        expect(mobile_navbar.profile_link).not_to_be_visible()
        expect(mobile_navbar.logout_button).not_to_be_visible()

        tablet_kitner_box = mobile_navbar.get_bounding_box(mobile_navbar.kitner_link)
        tablet_hamburger_box = mobile_navbar.get_bounding_box(mobile_navbar.hamburger_menu)
        tablet_item_boxes = mobile_navbar.get_menu_item_boxes()

        _assert_box_within_viewport(tablet_kitner_box, tablet_width, "Kitner (768px)")
        _assert_box_within_viewport(tablet_hamburger_box, tablet_width, "Hamburger (768px)")
        _assert_no_horizontal_overlap(tablet_kitner_box, tablet_hamburger_box, "Horní lišta 768px")
        _assert_no_vertical_overlap(tablet_item_boxes, "Mobilní menu hosta 768px")

        # Ověření reálné klikatelnosti odkazu v mobilním menu
        mobile_navbar.click_login()
        expect(page).to_have_url(login_page.URL)
        expect(login_page.login_button).to_be_visible()

    @pytest.mark.regression
    @pytest.mark.xfail(
        strict=True,
        reason=(
            "BR-07 – Product Bug (US-24 / US-12 AK-1): Mobilní navigace pro roli Lektor na hraničních šířkách "
            "320×568 px i 768×1024 px zobrazuje neoprávněnou zákaznickou položku 'Moje kurzy' (/my-courses)."
        ),
    )
    def test_tc67_nav_lecturer_boundary_viewports_rbac_hides_my_courses(
        self,
        page: Page,
        lecturer_user: dict,
    ):
        """TC-67-NAV: Hraniční šířky viewportu (320×568 -> 768×1024) – zachování RBAC omezení pro lektora."""
        # =====================================================================
        # 1. ARRANGE (Nastavení hraniční šířky 320×568 px a přihlášení lektora)
        # =====================================================================
        mobile_navbar = MobileNavbarComponent(page)
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)

        narrow_width = MobileNavbarComponent.NARROW_MOBILE_VIEWPORT["width"]
        narrow_height = MobileNavbarComponent.NARROW_MOBILE_VIEWPORT["height"]
        tablet_width = MobileNavbarComponent.TABLET_BREAKPOINT_VIEWPORT["width"]
        tablet_height = MobileNavbarComponent.TABLET_BREAKPOINT_VIEWPORT["height"]

        mobile_navbar.set_viewport(narrow_width, narrow_height)
        login_page.open()
        login_page.login(lecturer_user["email"], lecturer_user["password"])

        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.courses_header).to_be_visible()
        expect(courses_page.add_course_button).to_be_visible()

        # =====================================================================
        # 2. ACT & ASSERT (Kontrola mobilní navigace lektora na 320×568 px)
        # =====================================================================
        mobile_navbar.open_menu()
        expect(mobile_navbar.links_container).to_be_visible()
        expect(mobile_navbar.courses_link).to_be_visible()
        expect(mobile_navbar.home_link).to_be_visible()
        expect(mobile_navbar.profile_link).to_be_visible()
        expect(mobile_navbar.logout_button).to_be_visible()

        # Geometrie na 320×568 px bez oříznutí a překryvu
        _assert_box_within_viewport(
            mobile_navbar.get_bounding_box(mobile_navbar.links_container),
            narrow_width,
            "Mobilní menu lektora (320px)",
        )
        _assert_no_vertical_overlap(
            mobile_navbar.get_menu_item_boxes(),
            "Mobilní menu lektora 320px",
        )

        # RBAC: Lektor nesmí v mobilní navigaci vidět zákaznickou sekci 'Moje kurzy'
        expect(mobile_navbar.my_courses_link).not_to_be_visible()

        # =====================================================================
        # 3. ACT & ASSERT (Změna šířky na 768×1024 px – stabilita položek a RBAC)
        # =====================================================================
        mobile_navbar.set_viewport(tablet_width, tablet_height)
        mobile_navbar.open_menu()

        expect(mobile_navbar.links_container).to_be_visible()
        expect(mobile_navbar.courses_link).to_be_visible()
        expect(mobile_navbar.home_link).to_be_visible()
        expect(mobile_navbar.profile_link).to_be_visible()
        expect(mobile_navbar.logout_button).to_be_visible()

        _assert_box_within_viewport(
            mobile_navbar.get_bounding_box(mobile_navbar.links_container),
            tablet_width,
            "Mobilní menu lektora (768px)",
        )
        _assert_no_vertical_overlap(
            mobile_navbar.get_menu_item_boxes(),
            "Mobilní menu lektora 768px",
        )
        expect(mobile_navbar.my_courses_link).not_to_be_visible()

    @pytest.mark.regression
    @pytest.mark.xfail(
        strict=True,
        reason=(
            "Product Bug (US-24/TC-118-NAV): Po kliknutí na položku mobilního menu ('Moje kurzy') a přechodu "
            "na /my-courses se rozbalené mobilní menu (navigation_links_div) automaticky nezavře a zůstává viditelné."
        ),
    )
    def test_tc118_nav_mobile_menu_double_click_and_auto_close_after_navigation(
        self,
        page: Page,
        test_user: dict,
    ):
        """TC-118-NAV: Opakované přepínání (dvojklik) mobilního menu a automatické zavření po navigaci."""
        # Arrange – přihlášený zákazník v mobilním rozlišení 375×667 px
        mobile_navbar = MobileNavbarComponent(page)
        login_page = LoginPage(page)
        courses_page = CoursesPage(page)
        my_courses_page = MyCoursesPage(page)
        profile_page = ProfilePage(page)

        mobile_navbar.set_viewport(
            MobileNavbarComponent.MOBILE_VIEWPORT["width"],
            MobileNavbarComponent.MOBILE_VIEWPORT["height"],
        )
        login_page.open()
        login_page.login(test_user["email"], test_user["password"])

        expect(page).to_have_url(courses_page.URL, timeout=10000)
        expect(courses_page.courses_header).to_be_visible()
        expect(mobile_navbar.hamburger_menu).to_be_visible()
        expect(mobile_navbar.links_container).not_to_be_visible()

        # Act & Assert 1 – rychlý dvojklik na hamburger menu nezablokuje přepínání
        mobile_navbar.double_toggle_menu()
        expect(mobile_navbar.links_container).not_to_be_visible()

        mobile_navbar.toggle_menu()
        expect(mobile_navbar.links_container).to_be_visible()
        expect(mobile_navbar.my_courses_link).to_be_visible()
        expect(mobile_navbar.profile_link).to_be_visible()
        expect(mobile_navbar.logout_button).to_be_visible()

        # Act & Assert 2 – kliknutí na 'Moje kurzy' přejde na /my-courses a automaticky zavře menu
        mobile_navbar.click_my_courses()
        expect(page).to_have_url(my_courses_page.URL)
        expect(my_courses_page.title).to_be_visible()
        expect(my_courses_page.title).to_have_text("Mé zapsané kurzy")
        expect(mobile_navbar.links_container).not_to_be_visible()

        # Act & Assert 3 – otevření menu, přechod na 'Profil' (/profile) a automatické zavření menu
        mobile_navbar.toggle_menu()
        expect(mobile_navbar.links_container).to_be_visible()
        mobile_navbar.click_profile()
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.heading).to_be_visible()
        expect(profile_page.email_input).to_have_value(test_user["email"])
        expect(mobile_navbar.links_container).not_to_be_visible()
