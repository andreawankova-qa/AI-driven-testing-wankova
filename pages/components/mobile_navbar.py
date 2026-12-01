"""
Komponenta responzivní a mobilní navigace (MobileNavbar) pro úzké a hraniční viewporty.
Dědí ze sdílené komponenty NavbarComponent a doplňuje lokátory i akce pro mobilní menu.
"""

from typing import List, Optional
from playwright.sync_api import Page, Locator
from pages.components.navbar import NavbarComponent


class MobileNavbarComponent(NavbarComponent):
    """Reprezentace horní navigační lišty v mobilním a responzivním zobrazení."""

    MOBILE_VIEWPORT = {"width": 375, "height": 667}
    NARROW_MOBILE_VIEWPORT = {"width": 320, "height": 568}
    TABLET_BREAKPOINT_VIEWPORT = {"width": 768, "height": 1024}

    def __init__(self, page: Page):
        super().__init__(page)
        self.inner_container: Locator = self.container.get_by_test_id("navigation_container")
        self.kitner_link: Locator = self.container.get_by_test_id("navigation_home_link")
        self.links_container: Locator = self.container.get_by_test_id("navigation_links_div")
        self.hamburger_menu: Locator = self.container.get_by_test_id("hamburger_menu")
        # Pro nepřihlášeného návštěvníka má odkaz na katalog text "Kurzy"
        self.guest_courses_link: Locator = self.container.get_by_test_id("courses_link").filter(
            has_text="Kurzy"
        )
        # Položky seznamu v rozbalovacím mobilním menu pro kontrolu layoutu bez indexů
        self.menu_items: Locator = self.links_container.get_by_role("listitem")

    def set_viewport(self, width: int, height: int):
        """Nastaví rozměry viewportu prohlížeče."""
        self.page.set_viewport_size({"width": width, "height": height})
        return self

    def toggle_menu(self):
        """Klikne na tlačítko hamburger menu (rozbalí nebo sbalí mobilní navigaci)."""
        self.hamburger_menu.click()
        return self

    def double_toggle_menu(self):
        """Provede rychlý dvojklik na tlačítko hamburger menu pro test stability přepínání."""
        self.hamburger_menu.dblclick()
        return self

    def open_menu(self):
        """Otevře mobilní navigaci, pokud je zobrazen hamburger a seznam odkazů je skrytý."""
        if self.hamburger_menu.is_visible() and not self.links_container.is_visible():
            self.hamburger_menu.click()
        return self

    def get_bounding_box(self, locator: Locator) -> Optional[dict]:
        """Vrátí geometrické souřadnice a rozměry zadaného prvku."""
        return locator.bounding_box()

    def get_menu_item_boxes(self) -> List[dict]:
        """Vrátí seznam bounding boxů všech položek seznamu v mobilním menu."""
        boxes: List[dict] = []
        for item in self.menu_items.all():
            box = item.bounding_box()
            if box is not None:
                boxes.append(box)
        return boxes
