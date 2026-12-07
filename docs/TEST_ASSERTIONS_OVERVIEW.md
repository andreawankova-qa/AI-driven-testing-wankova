# Přehled kontrol a assertů v automatizovaných testech (Test Assertions Overview)

> **Aktualizováno:** 2026-12-07 (synchronizováno z AST `tests/**/*.py`, Fáze 3)  
> **Pokrytí:** **7 doménových modulů** (`AUTH`, `CRS`, `ENR`, `LEC`, `PRF`, `SEC`, `NAV`) · **26 US (`US-01`–`US-26`)** · **120 / 120 TC** · **155 testovacích funkcí** · **1057× `expect(...)`** + **120× ne-UI `assert`**  
> **Živý interaktivní dashboard:** viz [`docs/test_assertions_dashboard.html`](test_assertions_dashboard.html)

---

## 📌 Strategie ověřování (3úrovňová validace stavu)

V projektu se striktně uplatňují pravidla `AGENTS.md` §6 a skillu `assertions`:
1. **Směrování (Routing):** `expect(page).to_have_url(...)` – ověří změnu nebo setrvání na URL adrese.
2. **Stav uživatelského sezení (Session):** `expect(navbar.logout_button).to_be_visible()` / `.not_to_be_visible()` – důkaz existence/zániku autorizační relace.
3. **Kontextová data & UI Feedback (Data State):** `expect(welcome_section).to_contain_text(...)`, konkrétní chybové hlášky (`email_error`, `ico_error`, `phone_error`, `validation_message`, `error_feedback`) a zachování zadaných hodnot.
4. **Bezpečnostní & API integrita:** ne-UI Python `assert` výhradně pro HTTP statusy, cookies/session rotaci, JS dialogy, `pageerror`, `checkValidity()` a rozměry viewportu.
5. **Zákaz anti-patternů:** 0× `time.sleep()`, 0× `wait_for_timeout()`, 0× `@pytest.mark.xfail`, 0× `assert`/`expect` v `pages/`.

---

## 📋 Souhrnná tabulka kontrol napříč všemi 7 moduly

| Test Case ID | Modul | Testovací soubor & Metoda | `expect` | `assert` | Ověřovaný scénář |
| :--- | :---: | :--- | :---: | :---: | :--- |
| **`TC-01-AUTH`** | `AUTH` | `tests/auth/test_register.py`<br>`test_tc01_auth_register_page_navigation_links` | 6 | 0 | Přímé odkazy na přihlášení a obnovu hesla na registrační stránce (US-01 AK-8). |
| **`TC-01-AUTH`** | `AUTH` | `tests/auth/test_register.py`<br>`test_tc01_auth_registration_and_subsequent_login_with_enter_key` | 3 | 0 | Registrace nového uživatele, odhlášení a následné přihlášení klávesou Enter. |
| **`TC-01-AUTH`** | `AUTH` | `tests/auth/test_register.py`<br>`test_tc01_auth_successful_registration_and_password_masking` | 6 | 0 | Úspěšná registrace nového uživatele a kontrola maskování hesel. |
| **`TC-02-AUTH`** | `AUTH` | `tests/auth/test_register.py`<br>`test_tc02_auth_registration_duplicate_email` | 3 | 0 | Negativní test registrace – pokus o registraci s již obsazeným e-mailem. |
| **`TC-03-AUTH`** | `AUTH` | `tests/auth/test_register.py`<br>`test_tc03_auth_registration_password_mismatch_and_empty_confirmation` | 3 | 0 | Negativní test registrace – neshoda hesel a prázdné potvrzení. |
| **`TC-04-AUTH`** | `AUTH` | `tests/auth/test_register.py`<br>`test_tc04_auth_registration_invalid_email_format` | 3 | 1 | Negativní test registrace – neplatný formát e-mailové adresy. |
| **`TC-04-AUTH`** | `AUTH` | `tests/auth/test_register.py`<br>`test_tc04_auth_registration_required_fields_validation` | 7 | 0 | Validace povinných polí při odeslání prázdného formuláře. |
| **`TC-04-AUTH`** | `AUTH` | `tests/auth/test_register.py`<br>`test_tc04_auth_registration_short_password` | 3 | 0 | Negativní test registrace – heslo kratší než 8 znaků. |
| **`TC-05-AUTH`** | `AUTH` | `tests/auth/test_register.py`<br>`test_tc05_auth_email_normalization_on_registration` | 6 | 1 | Normalizace e-mailu (ořezání mezer, case-insensitive). |
| **`TC-06-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc06_auth_form_ui_elements_state` | 5 | 0 | Kontrola výchozího stavu UI prvků přihlašovacího formuláře. |
| **`TC-06-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc06_auth_lecturer_successful_login_and_rights` | 7 | 0 | Úspěšné přihlášení lektora a ověření lektorských práv (přidat kurz). |
| **`TC-06-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc06_auth_successful_login_variants` | 5 | 0 | Ověření úspěšného přihlášení uživatele (Happy Path a jeho varianty). |
| **`TC-06-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc06_auth_title_and_password_masking` | 2 | 0 | Kontrola metadat stránky (<title>) a bezpečnostního maskování hesla. |
| **`TC-07-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc07_auth_invalid_and_incomplete_login_credentials` | 3 | 0 | Negativní a validační test pro chybné či neúplné přihlašovací údaje. |
| **`TC-08-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc08_auth_invalid_email_format_validation` | 3 | 0 | Data-driven ověření zamezení odeslání při neplatných formátech e-mailu (ze souboru data/invalid_emails.json). |
| **`TC-09-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc09_auth_login_email_case_and_whitespace_tolerance` | 3 | 0 | Přihlášení s tolerancí mezer a velikosti písmen v e-mailu. |
| **`TC-10-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc10_auth_keyboard_navigation_tab_and_enter` | 3 | 0 | Navigace klávesnicí (Tab + Enter) ve formuláři. |
| **`TC-11-AUTH`** | `AUTH` | `tests/auth/test_logout.py`<br>`test_tc11_auth_login_and_logout_lifecycle` | 12 | 0 | E2E test kompletního životního cyklu (Login -> Logout -> kontrola Zpět a /profile). |
| **`TC-12-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc12_auth_forgot_password_request_submission` | 5 | 0 | Odeslání požadavku na obnovu zapomenutého hesla přímo přes Page Object (DRY princip). |
| **`TC-13-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc13_auth_forgot_password_invalid_or_empty_email_validation` | 6 | 1 | Žádost o reset s neplatným / prázdným e-mailem. |
| **`TC-14-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc14_auth_successful_password_reset_with_valid_token` | 4 | 0 | Úspěšná změna hesla pomocí platného tokenu. |
| **`TC-15-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc15_auth_password_reset_invalid_or_expired_token` | 4 | 0 | Pokus o změnu hesla s neplatným nebo expirovaným tokenem. |
| **`TC-16-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc16_auth_password_reset_mismatched_confirmation` | 3 | 0 | Změna hesla s neshodným potvrzením nového hesla. |
| **`TC-16-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc16_auth_password_reset_short_password` | 3 | 0 | Změna hesla s heslem nesplňujícím minimální délku 8 znaků. |
| **`TC-17-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc17_auth_email_verification_success` | 2 | 0 | Úspěšné ověření e-mailu přes platný odkaz. |
| **`TC-18-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc18_auth_email_verification_invalid_link` | 2 | 0 | Pokus o ověření e-mailu s neplatným odkazem. |
| **`TC-19-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc19_auth_resend_verification_email_rate_limit` | 4 | 0 | Znovuzaslání ověřovacího e-mailu a časový limit. |
| **`TC-20-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc20_auth_temporary_lockout_after_five_failed_logins` | 4 | 0 | Dočasná blokace po 5 neúspěšných pokusech o přihlášení. |
| **`TC-21-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc21_auth_reset_failed_login_counter_on_success` | 8 | 0 | Vynulování počítadla neúspěchů po úspěšném přihlášení. |
| **`TC-22-CRS`** | `CRS` | `tests/courses/test_courses.py`<br>`test_tc22_crs_catalog_display_for_guest` | 8 | 0 | Zobrazení katalogu kurzů pro nepřihlášeného návštěvníka. |
| **`TC-23-CRS`** | `CRS` | `tests/courses/test_courses.py`<br>`test_tc23_crs_course_card_attributes` | 12 | 2 | Ověření zobrazení atributů kurzu a fallback náhledového obrázku v katalogu. |
| **`TC-24-CRS`** | `CRS` | `tests/courses/test_courses.py`<br>`test_tc24_crs_course_detail_and_iterations_display` | 10 | 0 | Zobrazení detailu kurzu a seznamu vypsaných termínů. |
| **`TC-25-CRS`** | `CRS` | `tests/courses/test_courses.py`<br>`test_tc25_crs_enrollment_button_for_available_capacity` | 4 | 0 | Zobrazení tlačítka zápisu u termínu s volnou kapacitou pro přihlášeného zákazníka. |
| **`TC-26-CRS`** | `CRS` | `tests/courses/test_courses.py`<br>`test_tc26_crs_indication_when_capacity_full_or_unauthenticated` | 13 | 0 | Zamezení registrace a indikace plně obsazeného běhu i výzva pro nepřihlášeného. |
| **`TC-27-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc27_enr_successful_enrollment_with_ico_and_phone` | 9 | 0 | Úspěšný zápis na kurz s platným telefonem a platným IČO. |
| **`TC-28-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc28_enr_successful_enrollment_without_ico` | 6 | 0 | Úspěšný zápis na kurz bez vyplněného IČO (IČO je nepovinné). |
| **`TC-29-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc29_enr_invalid_ico_validation` | 8 | 0 | Zápis s neplatným IČO (chyba kontrolního součtu modulo 11). |
| **`TC-30-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc30_enr_short_phone_validation` | 8 | 0 | Zápis s neplatným telefonem (méně než 9 číslic). |
| **`TC-31-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc31_enr_my_courses_overview_display` | 20 | 0 | Zobrazení přehledu mých zapsaných kurzů a detailu lekcí. |
| **`TC-32-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc32_lec_create_course_with_16_9_aspect_ratio_image` | 11 | 1 | Vytvoření nového kurzu s náhledem s poměrem stran 16:9. |
| **`TC-33-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc33_lec_reject_invalid_aspect_ratio_image` | 5 | 0 | Odmítnutí náhledového obrázku s nevyhovujícím poměrem stran. |
| **`TC-34-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc34_lec_validation_required_fields_and_numeric_values` | 9 | 0 | Validace povinných polí a číselné kapacity/ceny kurzu. |
| **`TC-35-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc35_lec_add_iteration_button_hidden_for_non_lecturer` | 4 | 0 | RBAC skrytí tlačítka 'Přidat iteraci' (Vypsat termín) u karty kurzu pro hosta i zákazníka. |
| **`TC-35-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc35_lec_create_course_iteration_by_lecturer` | 7 | 0 | Úspěšné vypsání nového termínu kurzu lektorem. |
| **`TC-36-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc36_lec_validation_iteration_required_fields` | 6 | 0 | Validace povinných polí při vypsání termínu. |
| **`TC-37-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc37_lec_lecturer_interface_and_navigation` | 20 | 0 | Zobrazení detailu kurzu a ověření tabulky účastníků se sloupci Jméno, Email, Telefon a IČO. |
| **`TC-37-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc37_lec_participant_without_ico_displays_neuvedeno` | 13 | 0 | Zobrazení zástupné hodnoty 'Neuvedeno' v tabulce účastníků u studenta bez IČO (US-15 AK-3). |
| **`TC-38-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc38_lec_unauthorized_cannot_access_participants` | 4 | 2 | Zamezení přístupu k účastníkům pro zákazníka i nepřihlášeného návštěvníka. |
| **`TC-39-PRF`** | `PRF` | `tests/profile/test_profile.py`<br>`test_tc39_prf_personalized_welcome_dashboard` | 4 | 0 | Zobrazení personalizovaného uvítání na domovské nástěnce. |
| **`TC-40-PRF`** | `PRF` | `tests/profile/test_profile.py`<br>`test_tc40_prf_display_and_update_profile` | 8 | 0 | Předvyplnění údajů, úspěšná aktualizace profilu a přesměrování na /home. |
| **`TC-41-PRF`** | `PRF` | `tests/profile/test_profile.py`<br>`test_tc41_prf_ico_and_phone_validation_in_profile` | 7 | 0 | Validace formátu IČO a telefonu v profilu (izolované ověření obou polí). |
| **`TC-42-PRF`** | `PRF` | `tests/profile/test_profile.py`<br>`test_tc42_prf_duplicate_email_change_rejected` | 6 | 0 | Pokus o změnu e-mailu na již obsazenou adresu je odmítnut. |
| **`TC-43-SEC`** | `SEC` | `tests/security/test_security.py`<br>`test_tc43_sec_unauthenticated_private_url_access_blocked` | 11 | 0 | Přesměrování nepřihlášeného uživatele z privátních, zápisových a lektorských URL na katalog. |
| **`TC-44-SEC`** | `SEC` | `tests/security/test_security.py`<br>`test_tc44_sec_customer_cannot_access_lecturer_operations` | 6 | 0 | Zákaz lektorských UI tras pro uživatele v roli zákazníka. |
| **`TC-44-SEC`** | `SEC` | `tests/security/test_security.py`<br>`test_tc44_sec_customer_cannot_call_lecturer_post_api` | 1 | 1 | Zákaz lektorských POST API endpointů pro uživatele v roli zákazníka. |
| **`TC-45-SEC`** | `SEC` | `tests/security/test_security.py`<br>`test_tc45_sec_lecturer_cannot_enroll_as_customer` | 10 | 2 | Zákaz zápisu na kurz pro uživatele v roli lektora. |
| **`TC-46-SEC`** | `SEC` | `tests/security/test_security.py`<br>`test_tc46_sec_csrf_cookie_present_for_stateful_forms` | 3 | 3 | Ochrana formulářů CSRF tokenem (XSRF-TOKEN cookie a odmítnutí neplatného POST). |
| **`TC-47-SEC`** | `SEC` | `tests/security/test_security.py`<br>`test_tc47_sec_session_regeneration_on_login_and_logout` | 2 | 4 | Regenerace session ID při přihlášení a odhlášení (ochrana proti Session Fixation). |
| **`TC-48-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc48_enr_empty_state_my_courses_without_enrollments` | 6 | 0 | Zobrazení sekce Moje kurzy bez aktivních zápisů (Empty State). |
| **`TC-49-AUTH`** | `AUTH` | `tests/auth/test_register.py`<br>`test_tc49_auth_clear_validation_errors_when_navigating_from_login_to_register` | 10 | 0 | Vymazání validačních chyb při přechodu z přihlášení na registraci. |
| **`TC-50-AUTH`** | `AUTH` | `tests/auth/test_logout.py`<br>`test_tc50_auth_session_persists_after_page_reload` | 15 | 0 | Přetrvání přihlášení po obnovení stránky (F5 / reload). |
| **`TC-51-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc51_auth_clear_validation_errors_when_navigating_from_register_to_login` | 10 | 0 | Vymazání validačních chyb při přechodu z registrace na přihlášení. |
| **`TC-52-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc52_enr_reject_duplicate_enrollment_for_same_iteration` | 8 | 2 | Odmítnutí duplicitního zápisu na tentýž běh kurzu. |
| **`TC-53-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc53_enr_lecturer_cannot_access_my_courses` | 7 | 0 | Zamezení přístupu lektora k sekci Moje kurzy. |
| **`TC-54-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc54_enr_my_courses_displays_all_enrolled_runs_of_same_course` | 13 | 1 | Zobrazení všech zapsaných běhů téhož kurzu v Moje kurzy. |
| **`TC-55-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc55_lec_empty_participants_list_state` | 11 | 0 | Prázdný stav seznamu účastníků bez zapsaných studentů (Empty State). |
| **`TC-56-PRF`** | `PRF` | `tests/profile/test_profile.py`<br>`test_tc56_prf_required_name_email_and_email_format_validation` | 9 | 0 | Validace povinnosti jména/e-mailu a neplatného formátu e-mailu v profilu. |
| **`TC-57-SEC`** | `SEC` | `tests/security/test_security.py`<br>`test_tc57_sec_authenticated_user_redirected_from_auth_pages` | 7 | 0 | Přesměrování již přihlášeného uživatele z autentizačních stránek na /home. |
| **`TC-58-SEC`** | `SEC` | `tests/security/test_security.py`<br>`test_tc58_sec_maintenance_endpoints_blocked_for_unauthorized_users` | 0 | 2 | Zabezpečení servisních a údržbových funkcí před neautorizovaným přístupem. |
| **`TC-59-NAV`** | `NAV` | `tests/navigation/test_navigation.py`<br>`test_tc59_nav_kitner_external_link_display_and_redirect` | 15 | 0 | Zobrazení a přesměrování externího odkazu 'Kitner' v horní navigaci (US-20). |
| **`TC-60-NAV`** | `NAV` | `tests/navigation/test_navigation.py`<br>`test_tc60_nav_kitner_link_stability_in_error_and_session_transitions` | 10 | 0 | Stabilita odkazu 'Kitner' v chybových a přechodových stavech sezení (US-20). |
| **`TC-61-NAV`** | `NAV` | `tests/navigation/test_navigation.py`<br>`test_tc61_nav_login_form_footer_links` | 5 | 0 | Přímé odkazy na obnovu hesla a registraci z přihlašovací stránky (US-21). |
| **`TC-62-NAV`** | `NAV` | `tests/navigation/test_navigation.py`<br>`test_tc62_nav_login_links_functional_after_validation_error` | 13 | 0 | Funkčnost odkazů na registraci a obnovu hesla po validační chybě přihlášení (US-21). |
| **`TC-63-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc63_nav_loading_indicator_on_course_detail` | 6 | 0 | Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem na detailu kurzu (/courses/:id). |
| **`TC-63-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc63_nav_loading_indicator_on_courses_catalog` | 5 | 0 | Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem v katalogu kurzů (/courses). |
| **`TC-63-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc63_nav_loading_indicator_on_lecturer_participants` | 6 | 0 | Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem v seznamu účastníků (lektor). |
| **`TC-63-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc63_nav_loading_indicator_on_my_courses_and_profile` | 13 | 0 | Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem v Moje kurzy a na profilu. |
| **`TC-64-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc64_nav_loading_indicator_disappears_on_empty_my_courses` | 7 | 0 | Indikátor 'Loading...' zmizí a nezůstane viset při prázdném seznamu v Moje kurzy. |
| **`TC-64-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc64_nav_loading_indicator_replaced_by_error_state_on_server_error` | 5 | 0 | Přechod z indikátoru 'Loading...' do chybového stavu při chybě serveru (HTTP 500). |
| **`TC-65-NAV`** | `NAV` | `tests/navigation/test_navigation.py`<br>`test_tc65_nav_not_found_404_and_return_to_app` | 8 | 0 | Ošetření neexistující adresy (404) a návrat zpět do aplikace (US-23). |
| **`TC-66-NAV`** | `NAV` | `tests/navigation/test_mobile_navigation.py`<br>`test_tc66_nav_mobile_navigation_customer` | 19 | 0 | Přechody mezi sekcemi a odhlášení v mobilní navigaci (375×667 px) pro zákazníka. |
| **`TC-66-NAV`** | `NAV` | `tests/navigation/test_mobile_navigation.py`<br>`test_tc66_nav_mobile_navigation_guest` | 12 | 0 | Dostupnost mobilní navigace (375×667 px) a přechod na přihlášení pro hosta. |
| **`TC-66-NAV`** | `NAV` | `tests/navigation/test_mobile_navigation.py`<br>`test_tc66_nav_mobile_navigation_lecturer` | 18 | 0 | Přechody mezi sekcemi a odhlášení v mobilní navigaci (375×667 px) pro lektora. |
| **`TC-67-NAV`** | `NAV` | `tests/navigation/test_mobile_navigation.py`<br>`test_tc67_nav_guest_boundary_viewports_layout_and_rbac` | 19 | 0 | Hraniční šířky viewportu (320×568, 768×1024) – layout, klikatelnost a RBAC pro hosta. |
| **`TC-67-NAV`** | `NAV` | `tests/navigation/test_mobile_navigation.py`<br>`test_tc67_nav_lecturer_boundary_viewports_rbac_hides_my_courses` | 15 | 0 | Hraniční šířky viewportu (320×568 -> 768×1024) – zachování RBAC omezení pro lektora. |
| **`TC-68-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc68_nav_error_message_on_course_detail_network_abort` | 2 | 0 | Zobrazení srozumitelné chybové zprávy při výpadku sítě (abort) na detailu kurzu. |
| **`TC-68-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc68_nav_error_message_on_courses_get_500` | 2 | 0 | Zobrazení srozumitelné chybové zprávy při selhání načtení katalogu kurzů (GET HTTP 500). |
| **`TC-68-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc68_nav_error_message_on_profile_get_500` | 2 | 0 | Zobrazení srozumitelné chybové zprávy při selhání načtení uživatelského profilu (GET HTTP 500). |
| **`TC-69-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc69_nav_enrollment_post_error_no_false_success` | 5 | 2 | Ošetření chyby odeslání zápisu na kurz (HTTP 429 / abort) bez falešného potvrzení úspěchu. |
| **`TC-69-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc69_nav_profile_post_error_stays_on_form_with_error_message` | 5 | 1 | Ošetření chyby HTTP 500 při uložení profilu (POST) bez tichého přesměrování a falešného úspěchu. |
| **`TC-70-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc70_nav_unified_in_ui_feedback_course_enrollment` | 2 | 2 | Jednotná uživatelská zpětná vazba v DOM po zápisu na kurz bez window.alert(). |
| **`TC-70-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc70_nav_unified_in_ui_feedback_forgot_password` | 2 | 1 | Jednotná uživatelská zpětná vazba v DOM po žádosti o obnovu hesla bez window.alert(). |
| **`TC-70-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc70_nav_unified_in_ui_feedback_profile_update` | 5 | 1 | Jednotná uživatelská zpětná vazba v DOM po uložení profilu bez window.alert(). |
| **`TC-71-NAV`** | `NAV` | `tests/navigation/test_navigation.py`<br>`test_tc71_nav_consistent_browser_tab_title_across_pages` | 6 | 0 | Jednotný a konzistentní titulek záložky 'Testování' napříč stránkami (US-26). |
| **`TC-72-NAV`** | `NAV` | `tests/navigation/test_navigation.py`<br>`test_tc72_nav_consistent_tab_title_after_reload_and_error_states` | 6 | 0 | Konzistence titulku záložky 'Testování' po obnovení stránky a v chybových stavech (US-26). |
| **`TC-73-AUTH`** | `AUTH` | `tests/auth/test_register.py`<br>`test_tc73_auth_registration_exact_min_password_length_accepted` | 3 | 0 | Úspěšná registrace s heslem přesné minimální délky 8 znaků. |
| **`TC-73-AUTH`** | `AUTH` | `tests/auth/test_register.py`<br>`test_tc73_auth_registration_invalid_boundary_lengths_and_whitespace` | 4 | 1 | Odmítnutí mezerníkových a nadlimitních (max+1) vstupů při registraci. |
| **`TC-74-AUTH`** | `AUTH` | `tests/auth/test_register.py`<br>`test_tc74_auth_registration_invalid_email_formats_and_xss_name` | 7 | 2 | Neplatné formáty e-mailu a speciální/HTML znaky ve jménu při registraci. |
| **`TC-75-AUTH`** | `AUTH` | `tests/auth/test_register.py`<br>`test_tc75_auth_registration_double_click_idempotence` | 5 | 1 | Idempotence registrace při rychlém dvojkliku na odesílací tlačítko. |
| **`TC-76-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc76_auth_login_boundary_server_rejected_inputs` | 3 | 1 | Hraniční délky, mezery a neúplné vstupy odmítnuté serverem při přihlášení. |
| **`TC-76-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc76_auth_login_invalid_html5_email_formats` | 2 | 2 | Klientská HTML5 validace neplatných formátů e-mailu a XSS bez dialogu. |
| **`TC-77-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc77_auth_login_double_click_idempotence` | 4 | 1 | Idempotence přihlášení při rychlém dvojkliku na odesílací tlačítko. |
| **`TC-78-AUTH`** | `AUTH` | `tests/auth/test_logout.py`<br>`test_tc78_auth_duplicate_logout_double_click_and_two_tabs` | 7 | 2 | Duplicitní odhlášení (rychlý dvojklik a opakované odhlášení ve dvou záložkách). |
| **`TC-79-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc79_auth_forgot_password_invalid_html5_formats` | 2 | 2 | Klientská HTML5 validace neplatných formátů e-mailu a XSS bez dialogu. |
| **`TC-79-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc79_auth_forgot_password_normalized_email_accepted` | 1 | 1 | Normalizace platného e-mailu (trim + case-insensitive) při žádosti o reset hesla. |
| **`TC-79-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc79_auth_forgot_password_server_rejected_boundaries` | 3 | 1 | Odmítnutí mezerníkového a nadlimitního (max+1) e-mailu při žádosti o reset hesla. |
| **`TC-80-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc80_auth_forgot_password_nonexistent_email_neutral_response` | 3 | 1 | Žádost o obnovu hesla pro formálně platný neexistující e-mail. |
| **`TC-81-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc81_auth_forgot_password_duplicate_request_double_click_and_cooldown` | 3 | 1 | Duplicitní žádost o obnovu hesla (rychlý dvojklik a opakované odeslání). |
| **`TC-82-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc82_auth_password_reset_boundary_lengths_whitespace_and_special_chars` | 6 | 3 | Hraniční délky, prázdné/mezerníkové vstupy a speciální znaky při změně hesla. |
| **`TC-83-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc83_auth_password_reset_consumed_token_reuse_and_double_click` | 3 | 0 | Opakované použití spotřebovaného resetovacího tokenu a dvojklik při uložení. |
| **`TC-84-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc84_auth_password_reset_missing_or_malformed_token_in_url` | 1 | 1 | Změna hesla s chybějícím nebo malformovaným tokenem v URL. |
| **`TC-85-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc85_auth_email_verification_reopen_used_link_and_resend_for_verified_account` | 2 | 0 | Opakované otevření použitého ověřovacího odkazu a znovuzaslání pro ověřený účet. |
| **`TC-86-AUTH`** | `AUTH` | `tests/auth/test_password_reset.py`<br>`test_tc86_auth_email_verification_malformed_url_params_and_resend_cooldown` | 2 | 1 | Malformované parametry ověřovacího URL a hraniční časový limit znovuzaslání. |
| **`TC-87-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc87_auth_rate_limiting_boundary_fifth_attempt_and_lockout_blocks_valid_password` | 8 | 1 | Hraniční hodnoty rate limitingu (5. úspěšný pokus a blokace správného hesla). |
| **`TC-88-AUTH`** | `AUTH` | `tests/auth/test_login.py`<br>`test_tc88_auth_rate_limiting_resilience_normalization_reload_and_account_isolation` | 7 | 0 | Odolnost rate limitingu proti obcházení normalizací e-mailu, reloadem a izolace účtů. |
| **`TC-89-CRS`** | `CRS` | `tests/courses/test_courses.py`<br>`test_tc89_crs_hide_registration_prompt_and_boundary_prices_in_catalog` | 13 | 0 | Skrytí výzvy k registraci pro přihlášeného uživatele a hraniční zobrazení ceny v katalogu. |
| **`TC-90-CRS`** | `CRS` | `tests/courses/test_courses.py`<br>`test_tc90_crs_course_detail_boundary_and_negative_states` | 11 | 0 | Hraniční a negativní stavy detailu kurzu (kurz bez termínů, skrytí CTA, neexistující ID). |
| **`TC-91-CRS`** | `CRS` | `tests/courses/test_courses.py`<br>`test_tc91_crs_boundary_last_slot_and_direct_full_enrollment_block` | 15 | 2 | Hraniční kapacita (poslední volné místo) a zamezení přímého zápisu na plný běh přes URL. |
| **`TC-92-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc92_enr_phone_exact_min_nine_digits_accepted` | 7 | 1 | Platný 9místný telefon (přesná dolní hranice min = 9) projde a dokončí zápis. |
| **`TC-92-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc92_enr_phone_invalid_boundary_lengths` | 5 | 2 | Neplatné hraniční délky telefonního čísla jsou odmítnuty bez HTTP 500. |
| **`TC-93-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc93_enr_ico_invalid_boundary_lengths` | 6 | 2 | Neplatné hraniční délky IČO (7, 9, 256 číslic) jsou odmítnuty bez HTTP 500. |
| **`TC-93-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc93_enr_ico_valid_edge_cases_persisted` | 4 | 1 | Platné hraniční IČO (úvodní nuly, modulo 11 = 0) projde a uloží se do profilu. |
| **`TC-93-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc93_enr_ico_whitespace_only_treated_as_optional` | 4 | 1 | IČO složené pouze z mezer se po oříznutí chová jako nepovinné prázdné pole. |
| **`TC-94-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc94_enr_invalid_formats_and_xss_rejected` | 5 | 2 | Neplatné formáty a XSS vstupy v polích telefon/IČO jsou odmítnuty bez dialogu. |
| **`TC-94-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc94_enr_valid_phone_and_ico_trimming` | 6 | 1 | Oříznutí úvodních a koncových mezer u platného telefonu a IČO při zápisu. |
| **`TC-95-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc95_enr_submit_idempotency_on_double_click_and_back` | 9 | 4 | Idempotence odeslání registrace při rychlém dvojkliku a návratu tlačítkem Zpět. |
| **`TC-96-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc96_enr_concurrent_enrollment_last_slot_race_condition` | 2 | 2 | Souběžný zápis dvou zákazníků na poslední volné místo běhu (Race Condition). |
| **`TC-97-ENR`** | `ENR` | `tests/enrollment/test_enrollment.py`<br>`test_tc97_enr_my_courses_data_isolation_between_customers` | 18 | 2 | Izolace dat zapsaných kurzů mezi různými zákazníky. |
| **`TC-98-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc98_lec_course_boundary_lengths_and_numeric_limits` | 5 | 1 | Hraniční délky, prázdné vstupy a limity kapacity/ceny kurzu. |
| **`TC-99-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc99_lec_image_aspect_ratio_tolerance_and_invalid_format` | 9 | 1 | Hraniční tolerance poměru stran 16:9 a neplatný formát/velikost obrázku. |
| **`TC-100-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc100_lec_duplicate_course_submit_double_click_and_back` | 7 | 4 | Duplicitní odeslání formuláře kurzu při rychlém dvojkliku a návratu Zpět. |
| **`TC-101-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc101_lec_course_special_chars_trimming_and_xss_sanitization` | 10 | 3 | Sanitizace speciálních znaků, trimming mezer a XSS v názvu a popisu kurzu. |
| **`TC-102-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc102_lec_iteration_invalid_dates_and_single_day_boundary` | 7 | 0 | Neplatné formáty a logika dat a času při vypsání běhu kurzu. |
| **`TC-103-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc103_lec_iteration_location_boundary_spaces_and_xss` | 9 | 2 | Hraniční délky, mezery a XSS sanitizace pole místo/forma výuky. |
| **`TC-104-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc104_lec_duplicate_iteration_double_click_and_resubmit` | 8 | 2 | Duplicitní vypsání běhu kurzu (dvojklik, reload, shodný termín). |
| **`TC-105-LEC`** | `LEC` | `tests/lecturer/test_lecturer.py`<br>`test_tc105_lec_invalid_iteration_id_and_special_chars_in_participants` | 6 | 5 | Neplatné/neexistující ID běhu a bezpečné zobrazení speciálních znaků v tabulce. |
| **`TC-106-PRF`** | `PRF` | `tests/profile/test_profile.py`<br>`test_tc106_prf_long_name_and_html_escaping_on_home` | 6 | 1 | Hraniční dlouhé jméno a escapování speciálních/HTML znaků v uvítání na /home. |
| **`TC-107-PRF`** | `PRF` | `tests/profile/test_profile.py`<br>`test_tc107_prf_clear_optional_ico_and_phone_keep_own_email` | 9 | 0 | Vymazání nepovinných polí (IČO, telefon) a uložení beze změny vlastního e-mailu. |
| **`TC-108-PRF`** | `PRF` | `tests/profile/test_profile.py`<br>`test_tc108_prf_invalid_boundary_lengths_and_whitespace` | 5 | 1 | Hraniční délky a pouze mezery v polích uživatelského profilu (odmítnutí neplatných hodnot). |
| **`TC-108-PRF`** | `PRF` | `tests/profile/test_profile.py`<br>`test_tc108_prf_valid_boundary_ico_and_phone` | 6 | 0 | Platné hraniční hodnoty IČO s úvodní nulou (00216208) a 9místný telefon (777123456). |
| **`TC-109-PRF`** | `PRF` | `tests/profile/test_profile.py`<br>`test_tc109_prf_email_trimming_on_save` | 4 | 0 | Oříznutí okrajových mezer (trim) u e-mailu při uložení profilu. |
| **`TC-109-PRF`** | `PRF` | `tests/profile/test_profile.py`<br>`test_tc109_prf_invalid_formats_rejected` | 5 | 0 | Neplatné formáty e-mailu, nečíselného IČO a telefonu s písmeny jsou odmítnuty. |
| **`TC-109-PRF`** | `PRF` | `tests/profile/test_profile.py`<br>`test_tc109_prf_name_trimming_and_xss_escaping` | 7 | 1 | Oříznutí okrajových mezer (trim) a bezpečné escapování XSS ve jménu profilu. |
| **`TC-110-PRF`** | `PRF` | `tests/profile/test_profile.py`<br>`test_tc110_prf_double_click_and_back_resubmit_idempotent` | 12 | 2 | Duplicitní uložení profilu (rychlý dvojklik a opakované odeslání po Zpět) je idempotentní. |
| **`TC-110-PRF`** | `PRF` | `tests/profile/test_profile.py`<br>`test_tc110_prf_duplicate_email_case_insensitive_rejected` | 6 | 0 | Obsazený e-mail v jiném case je odmítnut s chybovou hláškou (case-insensitive unikátnost). |
| **`TC-111-SEC`** | `SEC` | `tests/security/test_security.py`<br>`test_tc111_sec_private_operation_rejected_after_logout_in_other_tab` | 9 | 1 | Odmítnutí privátní operace po ukončení sezení v jiné záložce (souběh sezení). |
| **`TC-112-SEC`** | `SEC` | `tests/security/test_security.py`<br>`test_tc112_sec_rbac_url_resilience_and_lecturer_maintenance_blocked` | 2 | 3 | Odolnost RBAC guardů vůči neplatným/dlouhým URL parametrům a zákaz servisních endpointů pro lektora. |
| **`TC-113-SEC`** | `SEC` | `tests/security/test_security.py`<br>`test_tc113_sec_stale_csrf_token_rejected_after_session_regeneration` | 5 | 5 | Odmítnutí znovupoužitého (zastaralého) CSRF tokenu po regeneraci sezení. |
| **`TC-114-SEC`** | `SEC` | `tests/security/test_security.py`<br>`test_tc114_sec_invalid_and_boundary_csrf_tokens_rejected` | 3 | 4 | Odmítnutí prázdného, extrémně dlouhého a malformovaného CSRF tokenu. |
| **`TC-115-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc115_nav_concurrent_navigation_during_loading_no_stale_overwrite` | 13 | 0 | Souběžná navigace mezi datovými stránkami během načítání (race condition u 'Loading...'). |
| **`TC-116-NAV`** | `NAV` | `tests/navigation/test_navigation.py`<br>`test_tc116_nav_not_found_404_on_whitespace_and_extreme_long_url` | 6 | 3 | Ošetření extrémně dlouhé a mezerové neexistující URL cesty (404 – BVA). |
| **`TC-117-NAV`** | `NAV` | `tests/navigation/test_navigation.py`<br>`test_tc117_nav_invalid_course_id_and_xss_payload_in_url_404` | 6 | 4 | Neplatný formát ID v URL a speciální znaky / XSS payload v neexistující adrese. |
| **`TC-118-NAV`** | `NAV` | `tests/navigation/test_mobile_navigation.py`<br>`test_tc118_nav_mobile_menu_double_click_and_auto_close_after_navigation` | 18 | 0 | Opakované přepínání (dvojklik) mobilního menu a automatické zavření po navigaci. |
| **`TC-119-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc119_nav_profile_form_retry_after_server_500_preserves_data` | 13 | 2 | Zotavení a opakované odeslání formuláře po chybě serveru (retry se zachováním dat). |
| **`TC-120-NAV`** | `NAV` | `tests/navigation/test_loading_and_errors.py`<br>`test_tc120_nav_non_json_and_empty_server_error_responses_handled_gracefully` | 8 | 3 | Ošetření nevalidní (non-JSON HTML 502 a prázdné 500) chybové odpovědi serveru. |
