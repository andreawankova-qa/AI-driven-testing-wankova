"""
Automatizované E2E testy pro Modul 5: Profil a domovská nástěnka (User Profile & Dashboard).
========================================================================================
Pokrývá testovací případy:
- TC-39-PRF: Zobrazení personalizovaného uvítání na domovské nástěnce
- TC-40-PRF: Úspěšná aktualizace údajů profilu (jméno, IČO, telefon)
- TC-41-PRF: Validace formátu IČO a telefonu v profilu
- TC-42-PRF: Pokus o změnu e-mailu na již obsazenou adresu
- TC-56-PRF: Validace povinnosti jména/e-mailu a neplatného formátu e-mailu v profilu
- TC-106-PRF: Hraniční dlouhé jméno a escapování speciálních/HTML znaků v uvítání na /home
- TC-107-PRF: Vymazání nepovinných polí (IČO, telefon) a uložení beze změny vlastního e-mailu
- TC-108-PRF: Hraniční délky a pouze mezery v polích uživatelského profilu
- TC-109-PRF: Neplatné formáty e-mailu/telefonu/IČO, trimming a XSS v poli jména
- TC-110-PRF: Duplicitní uložení profilu (dvojklik, Zpět) a obsazený e-mail v jiném case
"""

import re
import pytest
from playwright.sync_api import Page, expect
from pages.courses_page import CoursesPage
from pages.home_page import HomePage
from pages.profile_page import ProfilePage
from helpers.auth_helpers import login_user, logout_user, register_and_login_user
from utils.data_generator import (
    generate_valid_ico,
    generate_invalid_ico,
    generate_random_user,
    generate_random_email,
)


@pytest.mark.profile
class TestUserProfileAndDashboard:
    """Testovací sada pro domovskou nástěnku a profil uživatele."""

    @pytest.mark.smoke
    def test_tc39_prf_personalized_welcome_dashboard(
        self, authenticated_customer_page: Page, test_user: dict
    ):
        """TC-39-PRF: Zobrazení personalizovaného uvítání na domovské nástěnce."""
        # 1. ARRANGE & 2. ACT (Krok 1): Otevření domovské nástěnky s předpřihlášenou relací zákazníka
        page = authenticated_customer_page
        home_page = HomePage(page)
        courses_page = CoursesPage(page)
        home_page.open()

        # 3. ASSERT (Krok 1): Ověření personalizovaného uvítání a aktivní relace
        expect(page).to_have_url(home_page.URL)
        expect(home_page.navbar.logout_button).to_be_visible()
        expect(home_page.welcome_section).to_be_visible()
        expect(home_page.welcome_section).to_contain_text(test_user["name"])

        # 2. ACT & 3. ASSERT (Krok 2 – US-16 AK-2): Přechod z jiné stránky (/courses) přes odkaz „Domů“ v navigaci
        courses_page.open()
        expect(page).to_have_url(courses_page.URL)
        expect(home_page.navbar.home_link).to_be_visible()
        home_page.navbar.click_home()

        expect(page).to_have_url(home_page.URL)
        expect(home_page.navbar.logout_button).to_be_visible()
        expect(home_page.welcome_section).to_be_visible()
        expect(home_page.welcome_section).to_contain_text(test_user["name"])

    @pytest.mark.smoke
    def test_tc40_prf_display_and_update_profile(self, page: Page):
        """TC-40-PRF: Předvyplnění údajů, úspěšná aktualizace profilu a přesměrování na /home."""
        # 1. ARRANGE: Registrace a přihlášení izolovaného uživatele (prevence kolize sdíleného test_user)
        isolated_user = register_and_login_user(page)
        profile_page = ProfilePage(page)
        home_page = HomePage(page)
        profile_page.open()

        expect(profile_page.heading).to_be_visible()
        expect(profile_page.name_input).to_have_value(isolated_user["name"])
        expect(profile_page.email_input).to_have_value(isolated_user["email"])

        valid_ico = generate_valid_ico()
        valid_phone = "+420 777 999 888"

        # 2. ACT: Aktualizace údajů profilu a odeslání formuláře
        profile_page.update_profile(ico=valid_ico, phone=valid_phone)

        # 3. ASSERT: Routing, Session, potvrzovací hláška a perzistence uložených dat po návratu do profilu (US-17)
        expect(page).to_have_url(home_page.URL, timeout=10000)
        expect(home_page.navbar.logout_button).to_be_visible()
        expect(home_page.welcome_section).to_be_visible()
        expect(home_page.success_feedback).to_be_visible()
        page.wait_for_load_state("networkidle")

        profile_page.open()
        page.wait_for_load_state("networkidle")
        expect(profile_page.ico_input).to_have_value(valid_ico)
        expect(profile_page.phone_input).to_have_value(valid_phone)

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "ico_val, phone_val, expected_errors",
        [
            pytest.param(
                None,
                "777123456",
                [("ico_error", re.compile(r"ičo|ico|neplatn|platn|chyb|valid|číslic", re.IGNORECASE))],
                id="invalid-ico",
            ),
            pytest.param(
                "25596641",
                "123",
                [("phone_error", re.compile(r"telefon|phone|neplatn|platn|chyb|valid|číslic|délk", re.IGNORECASE))],
                id="short-phone",
            ),
            pytest.param(
                None,
                "123",
                [
                    ("ico_error", re.compile(r"ičo|ico|neplatn|platn|chyb|valid|číslic", re.IGNORECASE)),
                    ("phone_error", re.compile(r"telefon|phone|neplatn|platn|chyb|valid|číslic|délk", re.IGNORECASE)),
                ],
                id="invalid-ico-and-short-phone",
            ),
        ],
    )
    def test_tc41_prf_ico_and_phone_validation_in_profile(
        self, page: Page, ico_val, phone_val: str, expected_errors: list[tuple[str, re.Pattern]]
    ):
        """TC-41-PRF: Validace formátu IČO a telefonu v profilu (izolované i současné ověření obou polí)."""
        # 1. ARRANGE: Izolovaný zákazník pro bezpečný paralelní běh (-n 4)
        register_and_login_user(page)
        profile_page = ProfilePage(page)
        profile_page.open()
        target_ico = generate_invalid_ico() if ico_val is None else ico_val

        # 2. ACT
        profile_page.update_profile(ico=target_ico, phone=phone_val)

        # 3. ASSERT: Formulář zůstává na /profile se zobrazenými chybami u dotčených polí a zachovanými hodnotami
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.navbar.logout_button).to_be_visible()
        expect(profile_page.form).to_be_visible()
        for error_attr, expected_error in expected_errors:
            error_locator = getattr(profile_page, error_attr)
            expect(error_locator).to_be_visible()
            expect(error_locator).to_contain_text(expected_error)
        expect(profile_page.ico_input).to_have_value(target_ico)
        expect(profile_page.phone_input).to_have_value(phone_val)

    @pytest.mark.regression
    def test_tc42_prf_duplicate_email_change_rejected(
        self, page: Page, lecturer_user: dict
    ):
        """TC-42-PRF: Pokus o změnu e-mailu na již obsazenou adresu je odmítnut."""
        # 1. ARRANGE: Izolovaný zákazník pro bezpečný paralelní běh (-n 4)
        isolated_user = register_and_login_user(page)
        profile_page = ProfilePage(page)
        profile_page.open()

        # 2. ACT: Pokus o nastavení e-mailu existujícího lektora (s platným IČO/telefonem pro izolaci validace)
        profile_page.update_profile(
            email=lecturer_user["email"],
            ico=generate_valid_ico(),
            phone="+420 777 999 888",
        )

        # 3. ASSERT: Zůstává na /profile s chybou duplicitního e-mailu a e-mail nebyl přepsán
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.navbar.logout_button).to_be_visible()
        expect(profile_page.form).to_be_visible()
        expect(profile_page.email_error).to_be_visible()
        expect(profile_page.email_error).to_contain_text(
            re.compile(r"email|e-mail|taken|exist|obsazen|již|neplatn|chyb", re.IGNORECASE)
        )

        # Znovunačtení profilu ověří, že e-mail nebyl přepsán na cizí adresu
        profile_page.open()
        expect(profile_page.email_input).to_have_value(isolated_user["email"])

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "name_override, email_override, error_attr, expected_error",
        [
            pytest.param(
                "",
                None,
                "name_error",
                re.compile(r"jmén|name|povinn|required", re.IGNORECASE),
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
        name_override: str,
        email_override: str,
        error_attr: str,
        expected_error,
    ):
        """TC-56-PRF: Validace povinnosti jména/e-mailu a neplatného formátu e-mailu v profilu."""
        # 1. ARRANGE: Izolovaný zákazník, otevření profilu a ověření výchozích předvyplněných hodnot
        isolated_user = register_and_login_user(page)
        profile_page = ProfilePage(page)
        profile_page.open()
        expect(profile_page.form).to_be_visible()
        expect(profile_page.name_input).to_have_value(isolated_user["name"])
        expect(profile_page.email_input).to_have_value(isolated_user["email"])

        target_name = isolated_user["name"] if name_override is None else name_override
        target_email = isolated_user["email"] if email_override is None else email_override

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
        expect(profile_page.name_input).to_have_value(isolated_user["name"])
        expect(profile_page.email_input).to_have_value(isolated_user["email"])


@pytest.mark.profile
class TestUserProfileExtended:
    """Rozšířená regresní sada hraničních, validačních a bezpečnostních testů profilu (TC-106-PRF až TC-110-PRF)."""

    @pytest.fixture
    def isolated_user(self, page: Page) -> dict:
        """Zaregistruje a přihlásí čerstvého izolovaného uživatele pro bezpečnou modifikaci profilu."""
        return register_and_login_user(page)

    @pytest.mark.regression
    def test_tc106_prf_long_name_and_html_escaping_on_home(self, page: Page):
        """TC-106-PRF: Hraniční dlouhé jméno a escapování speciálních/HTML znaků v uvítání na /home."""
        # 1. ARRANGE: Vytvoření účtu s dlouhým jménem obsahujícím diakritiku, uvozovky a HTML tagy
        long_special_name = 'Řehoř "Tester" <b>VelmiDlouhéPříjmeníProOvěřeníLayoutuNástěnky</b>'
        user_data = generate_random_user()
        user_data["name"] = long_special_name
        register_and_login_user(page, user_data)
        logout_user(page)

        # 2. ACT: Přihlášení vytvořeným účtem a přechod na domovskou nástěnku /home přes navigaci „Domů“
        login_user(page, user_data["email"], user_data["password"])
        home_page = HomePage(page)
        home_page.navbar.click_home()
        page.wait_for_load_state("networkidle")

        # 3. ASSERT: Routing, Session, bezpečné escapování HTML a absence horizontálního přetečení
        expect(page).to_have_url(home_page.URL)
        expect(home_page.navbar.logout_button).to_be_visible()
        expect(home_page.navbar.home_link).to_be_visible()
        expect(home_page.welcome_section).to_be_visible()
        expect(home_page.welcome_section).to_contain_text(long_special_name)
        expect(home_page.welcome_html_tags).to_have_count(0)
        assert not home_page.has_horizontal_overflow(), (
            "Dlouhé jméno na /home způsobilo horizontální přetečení layoutu!"
        )

    @pytest.mark.regression
    def test_tc107_prf_clear_optional_ico_and_phone_keep_own_email(self, page: Page, isolated_user: dict):
        """TC-107-PRF: Vymazání nepovinných polí (IČO, telefon) a uložení beze změny vlastního e-mailu."""
        # 1. ARRANGE: Nejprve uložíme platné IČO a telefon, aby bylo co vymazat
        profile_page = ProfilePage(page)
        home_page = HomePage(page)
        profile_page.open()
        profile_page.update_profile(
            name=isolated_user["name"],
            email=isolated_user["email"],
            ico=generate_valid_ico(),
            phone="+420 777 123 456",
        )
        expect(page).to_have_url(home_page.URL, timeout=10000)

        profile_page.open()
        expect(profile_page.form).to_be_visible()

        # 2. ACT: Ponechání vlastního e-mailu beze změny a vymazání nepovinných polí IČO a Telefon
        profile_page.update_profile(
            name="Jan Novák",
            email=isolated_user["email"],
            ico="",
            phone="",
        )

        # 3. ASSERT: Routing, Session, potvrzovací hláška a perzistence vymazaných nepovinných polí po návratu do profilu
        expect(page).to_have_url(home_page.URL, timeout=10000)
        expect(home_page.navbar.logout_button).to_be_visible()
        expect(home_page.welcome_section).to_be_visible()
        expect(home_page.success_feedback).to_be_visible()

        profile_page.open()
        expect(profile_page.name_input).to_have_value("Jan Novák")
        expect(profile_page.email_input).to_have_value(isolated_user["email"])
        expect(profile_page.ico_input).to_have_value("")
        expect(profile_page.phone_input).to_have_value("")

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "name_override, email_override, ico_override, phone_override, error_attr, expected_error",
        [
            pytest.param(
                "   ",
                None,
                None,
                None,
                "name_error",
                re.compile(r"jmén|name|povinn|required", re.IGNORECASE),
                id="whitespace-name",
            ),
            pytest.param(
                None,
                "   ",
                None,
                None,
                "email_error",
                "Neplatný email",
                id="whitespace-email",
            ),
            pytest.param(
                None,
                None,
                "2559664",
                None,
                "ico_error",
                "Neplatné IČO",
                id="ico-7-digits",
            ),
            pytest.param(
                None,
                None,
                "255966410",
                None,
                "ico_error",
                "Neplatné IČO",
                id="ico-9-digits",
            ),
            pytest.param(
                None,
                None,
                None,
                "77712345",
                "phone_error",
                "Neplatné telefonní číslo",
                id="phone-8-digits",
            ),
            pytest.param(
                None,
                None,
                None,
                "7" * 30,
                "phone_error",
                "Neplatné telefonní číslo",
                id="phone-30-digits",
            ),
            pytest.param(
                "A" * 260,
                None,
                None,
                None,
                "name_error",
                re.compile(r"255|dlouh|jmén|name", re.IGNORECASE),
                id="name-over-255-chars",
            ),
        ],
    )
    def test_tc108_prf_invalid_boundary_lengths_and_whitespace(
        self,
        page: Page,
        isolated_user: dict,
        name_override: str,
        email_override: str,
        ico_override: str,
        phone_override: str,
        error_attr: str,
        expected_error,
    ):
        """TC-108-PRF: Hraniční délky a pouze mezery v polích uživatelského profilu (odmítnutí neplatných hodnot)."""
        # 1. ARRANGE: Otevření profilu a zachytávání HTTP statusů API
        api_statuses = []
        page.on(
            "response",
            lambda resp: api_statuses.append(resp.status) if "/api/users/edit" in resp.url else None,
        )

        profile_page = ProfilePage(page)
        profile_page.open()
        expect(profile_page.form).to_be_visible()

        target_name = isolated_user["name"] if name_override is None else name_override
        target_email = isolated_user["email"] if email_override is None else email_override
        target_ico = generate_valid_ico() if ico_override is None else ico_override
        target_phone = "+420 777 123 456" if phone_override is None else phone_override

        # 2. ACT: Vyplnění hraniční / neplatné hodnoty a odeslání formuláře
        profile_page.update_profile(
            name=target_name,
            email=target_email,
            ico=target_ico,
            phone=target_phone,
        )

        # 3. ASSERT: Žádná chyba 500, setrvání na /profile, aktivní session a konkrétní validační chyba
        assert all(status < 500 for status in api_statuses), (
            f"Server vrátil neočekávanou chybu 5xx: {api_statuses}"
        )
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.navbar.logout_button).to_be_visible()

        error_locator = getattr(profile_page, error_attr)
        expect(error_locator).to_be_visible()
        expect(error_locator).to_have_text(expected_error)

    @pytest.mark.regression
    def test_tc108_prf_valid_boundary_ico_and_phone(self, page: Page, isolated_user: dict):
        """TC-108-PRF: Platné hraniční hodnoty IČO s úvodní nulou (00216208) a 9místný telefon (777123456)."""
        # 1. ARRANGE: Otevření profilu přihlášeného uživatele
        profile_page = ProfilePage(page)
        home_page = HomePage(page)
        profile_page.open()
        expect(profile_page.form).to_be_visible()

        # 2. ACT: Uložení platného 8místného IČO s úvodní nulou a platného 9místného telefonu
        profile_page.update_profile(
            name=isolated_user["name"],
            email=isolated_user["email"],
            ico="00216208",
            phone="777123456",
        )

        # 3. ASSERT: Routing, Session a perzistence hraničních platných hodnot po návratu do profilu
        expect(page).to_have_url(home_page.URL, timeout=10000)
        expect(home_page.navbar.logout_button).to_be_visible()
        expect(home_page.welcome_section).to_be_visible()

        profile_page.open()
        expect(profile_page.ico_input).to_have_value("00216208")
        expect(profile_page.phone_input).to_have_value("777123456")

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "email_override, ico_override, phone_override, error_attr, expected_error",
        [
            pytest.param("jan@", None, None, "email_error", "Neplatný email", id="email-missing-domain"),
            pytest.param(
                "jan novak@example.com", None, None, "email_error", "Neplatný email", id="email-with-space"
            ),
            pytest.param("@example.com", None, None, "email_error", "Neplatný email", id="email-missing-local"),
            pytest.param(None, "ABCDEFGH", None, "ico_error", "Neplatné IČO", id="ico-non-numeric"),
            pytest.param(
                None,
                None,
                "+420 ABC 123 456",
                "phone_error",
                "Neplatné telefonní číslo",
                id="phone-with-letters",
            ),
        ],
    )
    def test_tc109_prf_invalid_formats_rejected(
        self,
        page: Page,
        isolated_user: dict,
        email_override: str,
        ico_override: str,
        phone_override: str,
        error_attr: str,
        expected_error: str,
    ):
        """TC-109-PRF: Neplatné formáty e-mailu, nečíselného IČO a telefonu s písmeny jsou odmítnuty."""
        # 1. ARRANGE: Otevření profilu přihlášeného uživatele
        profile_page = ProfilePage(page)
        profile_page.open()
        expect(profile_page.form).to_be_visible()

        target_email = isolated_user["email"] if email_override is None else email_override
        target_ico = generate_valid_ico() if ico_override is None else ico_override
        target_phone = "+420 777 123 456" if phone_override is None else phone_override

        # 2. ACT: Vyplnění neplatného formátu a pokus o uložení
        profile_page.update_profile(
            name=isolated_user["name"],
            email=target_email,
            ico=target_ico,
            phone=target_phone,
        )

        # 3. ASSERT: Routing (setrvání na /profile), Session a konkrétní chybová hláška u pole
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.navbar.logout_button).to_be_visible()

        error_locator = getattr(profile_page, error_attr)
        expect(error_locator).to_be_visible()
        expect(error_locator).to_have_text(expected_error)

    @pytest.mark.regression
    def test_tc109_prf_name_trimming_and_xss_escaping(self, page: Page, isolated_user: dict):
        """TC-109-PRF: Oříznutí okrajových mezer (trim) a bezpečné escapování XSS ve jménu profilu."""
        # 1. ARRANGE: Registrace detektoru JS dialogů a otevření profilu
        triggered_dialogs = []
        page.on("dialog", lambda dialog: (triggered_dialogs.append(dialog.message), dialog.dismiss()))

        profile_page = ProfilePage(page)
        home_page = HomePage(page)
        profile_page.open()
        expect(profile_page.form).to_be_visible()

        raw_name = '  Jan "Novák" <script>alert(1)</script>  '
        expected_trimmed_name = 'Jan "Novák" <script>alert(1)</script>'

        # 2. ACT: Uložení jména s okrajovými mezerami a XSS payloadem
        profile_page.update_profile(
            name=raw_name,
            email=isolated_user["email"],
            ico=generate_valid_ico(),
            phone="+420 777 123 456",
        )

        # 3. ASSERT: Routing, Session, žádné spuštění XSS, oříznutí mezer a escapování na /home i /profile
        expect(page).to_have_url(home_page.URL, timeout=10000)
        expect(home_page.navbar.logout_button).to_be_visible()

        home_page.open()
        expect(home_page.welcome_section).to_be_visible()
        expect(home_page.welcome_section).to_contain_text(expected_trimmed_name)
        expect(home_page.welcome_html_tags).to_have_count(0)
        assert not triggered_dialogs, f"Došlo ke spuštění XSS dialogu: {triggered_dialogs}"

        profile_page.open()
        expect(profile_page.name_input).to_have_value(expected_trimmed_name)

    @pytest.mark.regression
    def test_tc109_prf_email_trimming_on_save(self, page: Page, isolated_user: dict):
        """TC-109-PRF: Oříznutí okrajových mezer (trim) u e-mailu při uložení profilu."""
        # 1. ARRANGE: Otevření profilu a vygenerování unikátního nového e-mailu s okrajovými mezerami
        profile_page = ProfilePage(page)
        home_page = HomePage(page)
        profile_page.open()
        expect(profile_page.form).to_be_visible()

        new_email = generate_random_email("trim")

        # 2. ACT: Odeslání nového e-mailu s úvodními a koncovými mezerami
        profile_page.update_profile(
            name=isolated_user["name"],
            email=f"  {new_email}  ",
            ico=generate_valid_ico(),
            phone="+420 777 123 456",
        )

        # 3. ASSERT: Přesměrování na /home a uložení oříznutého e-mailu
        expect(page).to_have_url(home_page.URL, timeout=10000)
        expect(home_page.navbar.logout_button).to_be_visible()

        profile_page.open()
        expect(profile_page.email_input).to_have_value(new_email)

    @pytest.mark.regression
    def test_tc110_prf_duplicate_email_case_insensitive_rejected(
        self, page: Page, isolated_user: dict, lecturer_user: dict
    ):
        """TC-110-PRF: Obsazený e-mail v jiném case je odmítnut s chybovou hláškou (case-insensitive unikátnost)."""
        # 1. ARRANGE: Otevření profilu přihlášeného uživatele
        profile_page = ProfilePage(page)
        profile_page.open()
        expect(profile_page.form).to_be_visible()

        # 2. ACT: Pokus o změnu e-mailu na obsazenou adresu lektora v UPPERCASE
        profile_page.update_profile(
            name=isolated_user["name"],
            email=lecturer_user["email"].upper(),
            ico=generate_valid_ico(),
            phone="+420 777 123 456",
        )

        # 3. ASSERT: Setrvání na /profile, zobrazení chyby o obsazeném e-mailu a zachování původního e-mailu
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.navbar.logout_button).to_be_visible()
        expect(profile_page.email_error).to_be_visible()
        expect(profile_page.email_error).to_contain_text(
            re.compile(r"obsazen|taken|použit|exist", re.IGNORECASE)
        )

        profile_page.open()
        expect(profile_page.email_input).to_have_value(isolated_user["email"])

    @pytest.mark.regression
    def test_tc110_prf_double_click_and_back_resubmit_idempotent(self, page: Page, isolated_user: dict):
        """TC-110-PRF: Duplicitní uložení profilu (rychlý dvojklik a opakované odeslání po Zpět) je idempotentní."""
        # 1. ARRANGE: Otevření profilu a sledování HTTP statusů API
        api_statuses = []
        page.on(
            "response",
            lambda resp: api_statuses.append(resp.status) if "/api/users/edit" in resp.url else None,
        )

        profile_page = ProfilePage(page)
        home_page = HomePage(page)
        profile_page.open()
        expect(profile_page.form).to_be_visible()

        valid_ico = generate_valid_ico()
        valid_phone = "+420 777 123 456"
        updated_name = "Jan Novák Updated"

        # 2. ACT: Vyplnění platné změny jména, rychlý dvojklik na Uložit, pak Zpět a opětovné odeslání
        profile_page.fill_profile(
            name=updated_name,
            email=isolated_user["email"],
            ico=valid_ico,
            phone=valid_phone,
        )
        profile_page.double_click_save()

        expect(page).to_have_url(home_page.URL, timeout=10000)
        expect(home_page.navbar.logout_button).to_be_visible()
        page.wait_for_load_state("networkidle")

        page.go_back(wait_until="networkidle")
        expect(page).to_have_url(profile_page.URL)
        expect(profile_page.form).to_be_visible()
        profile_page.update_profile(
            name=updated_name,
            email=isolated_user["email"],
            ico=valid_ico,
            phone=valid_phone,
        )

        # 3. ASSERT: Routing, Session, žádná chyba serveru (500) a konzistentní data po návratu do profilu
        expect(page).to_have_url(home_page.URL, timeout=10000)
        expect(home_page.navbar.logout_button).to_be_visible()
        expect(home_page.welcome_section).to_be_visible()
        page.wait_for_load_state("networkidle")
        assert api_statuses, "Nebyl zaznamenán žádný požadavek POST /api/users/edit!"
        assert all(status < 500 for status in api_statuses), (
            f"Opakované odeslání profilu způsobilo chybu serveru 5xx: {api_statuses}"
        )

        profile_page.open()
        expect(profile_page.name_input).to_have_value(updated_name)
        expect(profile_page.email_input).to_have_value(isolated_user["email"])
        expect(profile_page.ico_input).to_have_value(valid_ico)
        expect(profile_page.phone_input).to_have_value(valid_phone)

