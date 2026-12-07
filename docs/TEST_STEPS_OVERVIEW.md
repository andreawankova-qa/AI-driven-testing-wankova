# 📋 Přehled automatizovaných testů (Test Steps & Checks Overview)

> **Automaticky vygenerovaná živá dokumentace testovací sady Playwright & Pytest.**  
> *Tento dokument mapuje všech **140** automatizovaných testů v projektu, jejich hierarchii, konkrétní uživatelské kroky, formulářové vstupy a veškeré prováděné kontroly (Web-First assertions).*

*Poslední aktualizace: **06. 12. 2026, 22:41:27** | Zdrojové testy: `tests/**/*.py`*

---

## 📊 Manažerský souhrn a metriky testovací sady

| Metrika | Hodnota | Poznámka |
| :--- | :---: | :--- |
| **Celkem automatizovaných testů (AT)** | **140** | Unikátní implementované testovací metody |
| **Pokrytých doménových modulů** | **7** | AUTH, CRS, ENR, LEC, NAV, PRF, SEC |
| **Kritické scénáře (Smoke / P1)** | **36** | `@pytest.mark.smoke` – rychlá regrese jádra |
| **Regresní a validační testy** | **104** | `@pytest.mark.regression` – edge cases, chyby, limity |
| **Evidované defekty (`xfail`)** | **0** | Očekávaně selhávající testy navázané na JIRA tickety |
| **Celkový počet akčních kroků** | **1192** | Navigace, kliknutí, formuláře, příprava |
| **Celkový počet ověření a kontrol** | **951** | Playwright `expect()` web-first aserce |

### 🧭 Rychlá navigace po modulech

- [🔐 **Autentizace a správa sezení (AUTH)**](#modul-auth) – `45 testů` (kroků: 298, kontrol: 246)
- [📚 **Katalog kurzů a detail běhů (CRS)**](#modul-crs) – `8 testů` (kroků: 71, kontrol: 70)
- [📝 **Zápis na kurz a Moje kurzy (ENR)**](#modul-enr) – `15 testů` (kroků: 160, kontrol: 138)
- [🎓 **Lektorská správa kurzů (LEC)**](#modul-lec) – `17 testů` (kroků: 168, kontrol: 141)
- [🧭 **Navigace a integrace stránek (NAV)**](#modul-nav) – `30 testů` (kroků: 298, kontrol: 220)
- [👤 **Uživatelský profil a nástěnka (PRF)**](#modul-prf) – `14 testů` (kroků: 100, kontrol: 85)
- [🛡️ **Bezpečnost, RBAC a architektura (SEC)**](#modul-sec) – `11 testů` (kroků: 97, kontrol: 51)

---

## 📑 Souhrnná tabulka všech testů

| ID testu | Název a cíl testu | Modul | Typ / Marker | Kroky | Kontroly | Soubor |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| [`TC-01-AUTH`](#tc-01-auth-sp-n-registrace-nov-ho-u-ivatele-a-kontrola-maskov-n-hesel) | Úspěšná registrace nového uživatele a kontrola maskování hesel. | `AUTH` | 🔥 Smoke | 5 | 6 | `tests/auth/test_register.py` |
| [`TC-01-AUTH`](#tc-01-auth-registrace-nov-ho-u-ivatele-odhl-en-a-n-sledn-p-ihl-en-kl-vesou-enter) | Registrace nového uživatele, odhlášení a následné přihlášení klávesou Enter. | `AUTH` | 🔥 Smoke | 12 | 3 | `tests/auth/test_register.py` |
| [`TC-02-AUTH`](#tc-02-auth-negativn-test-registrace-pokus-o-registraci-s-ji-obsazen-m-e-mailem) | Negativní test registrace – pokus o registraci s již obsazeným e-mailem. | `AUTH` | 🛡️ Regression | 3 | 3 | `tests/auth/test_register.py` |
| [`TC-03-AUTH`](#tc-03-auth-negativn-test-registrace-neshoda-hesel-a-pr-zdn-potvrzen) | Negativní test registrace – neshoda hesel a prázdné potvrzení. | `AUTH` | 🛡️ Regression | 4 | 3 | `tests/auth/test_register.py` |
| [`TC-04-AUTH`](#tc-04-auth-validace-povinn-ch-pol-p-i-odesl-n-pr-zdn-ho-formul-e) | Validace povinných polí při odeslání prázdného formuláře. | `AUTH` | 🛡️ Regression | 3 | 7 | `tests/auth/test_register.py` |
| [`TC-04-AUTH`](#tc-04-auth-negativn-test-registrace-heslo-krat-ne-8-znak) | Negativní test registrace – heslo kratší než 8 znaků. | `AUTH` | 🛡️ Regression | 4 | 3 | `tests/auth/test_register.py` |
| [`TC-04-AUTH`](#tc-04-auth-negativn-test-registrace-neplatn-form-t-e-mailov-adresy) | Negativní test registrace – neplatný formát e-mailové adresy. | `AUTH` | 🛡️ Regression | 4 | 4 | `tests/auth/test_register.py` |
| [`TC-05-AUTH`](#tc-05-auth-normalizace-e-mailu-o-ez-n-mezer-case-insensitive) | Normalizace e-mailu (ořezání mezer, case-insensitive). | `AUTH` | 🛡️ Regression | 12 | 3 | `tests/auth/test_register.py` |
| [`TC-06-AUTH`](#tc-06-auth-ov-en-sp-n-ho-p-ihl-en-u-ivatele-happy-path-a-jeho-varianty) | Ověření úspěšného přihlášení uživatele (Happy Path a jeho varianty). | `AUTH` | 🔥 Smoke | 9 | 5 | `tests/auth/test_login.py` |
| [`TC-06-AUTH`](#tc-06-auth-kontrola-metadat-str-nky-title-a-bezpe-nostn-ho-maskov-n-hesla) | Kontrola metadat stránky (<title>) a bezpečnostního maskování hesla. | `AUTH` | 🔥 Smoke | 2 | 2 | `tests/auth/test_login.py` |
| [`TC-06-AUTH`](#tc-06-auth-kontrola-v-choz-ho-stavu-ui-prvk-p-ihla-ovac-ho-formul-e) | Kontrola výchozího stavu UI prvků přihlašovacího formuláře. | `AUTH` | 🔥 Smoke | 2 | 5 | `tests/auth/test_login.py` |
| [`TC-07-AUTH`](#tc-07-auth-negativn-a-valida-n-test-pro-chybn-i-ne-pln-p-ihla-ovac-daje) | Negativní a validační test pro chybné či neúplné přihlašovací údaje. | `AUTH` | 🔥 Smoke | 6 | 3 | `tests/auth/test_login.py` |
| [`TC-08-AUTH`](#tc-08-auth-data-driven-ov-en-zamezen-odesl-n-p-i-neplatn-ch-form-tech-e-mailu-ze-souboru-data-invalid-emails-json) | Data-driven ověření zamezení odeslání při neplatných formátech e-mailu (ze souboru data/invalid_emails.json). | `AUTH` | 🛡️ Regression | 5 | 3 | `tests/auth/test_login.py` |
| [`TC-10-AUTH`](#tc-10-auth-navigace-kl-vesnic-tab-enter-ve-formul-i) | Navigace klávesnicí (Tab + Enter) ve formuláři. | `AUTH` | 🛡️ Regression | 8 | 3 | `tests/auth/test_login.py` |
| [`TC-11-AUTH`](#tc-11-auth-e2e-test-kompletn-ho-ivotn-ho-cyklu-login-logout) | E2E test kompletního životního cyklu (Login -> Logout). | `AUTH` | 🔥 Smoke | 2 | 2 | `tests/auth/test_logout.py` |
| [`TC-12-AUTH`](#tc-12-auth-odesl-n-po-adavku-na-obnovu-zapomenut-ho-hesla-p-mo-p-es-page-object-dry-princip) | Odeslání požadavku na obnovu zapomenutého hesla přímo přes Page Object (DRY princip). | `AUTH` | 🛡️ Regression | 3 | 4 | `tests/auth/test_password_reset.py` |
| [`TC-13-AUTH`](#tc-13-auth-dost-o-reset-s-neplatn-m-pr-zdn-m-e-mailem) | Žádost o reset s neplatným / prázdným e-mailem. | `AUTH` | 🛡️ Regression | 5 | 3 | `tests/auth/test_password_reset.py` |
| [`TC-14-AUTH`](#tc-14-auth-sp-n-zm-na-hesla-pomoc-platn-ho-tokenu) | Úspěšná změna hesla pomocí platného tokenu. | `AUTH` | 🛡️ Regression | 4 | 4 | `tests/auth/test_password_reset.py` |
| [`TC-15-AUTH`](#tc-15-auth-pokus-o-zm-nu-hesla-s-neplatn-m-nebo-expirovan-m-tokenem) | Pokus o změnu hesla s neplatným nebo expirovaným tokenem. | `AUTH` | 🛡️ Regression | 2 | 2 | `tests/auth/test_password_reset.py` |
| [`TC-16-AUTH`](#tc-16-auth-zm-na-hesla-s-neshodn-m-potvrzen-m-nov-ho-hesla) | Změna hesla s neshodným potvrzením nového hesla. | `AUTH` | 🛡️ Regression | 3 | 3 | `tests/auth/test_password_reset.py` |
| [`TC-16-AUTH`](#tc-16-auth-zm-na-hesla-s-heslem-nespl-uj-c-m-minim-ln-d-lku-8-znak) | Změna hesla s heslem nesplňujícím minimální délku 8 znaků. | `AUTH` | 🛡️ Regression | 3 | 3 | `tests/auth/test_password_reset.py` |
| [`TC-17-AUTH`](#tc-17-auth-sp-n-ov-en-e-mailu-p-es-platn-odkaz) | Úspěšné ověření e-mailu přes platný odkaz. | `AUTH` | 🛡️ Regression | 2 | 2 | `tests/auth/test_password_reset.py` |
| [`TC-18-AUTH`](#tc-18-auth-pokus-o-ov-en-e-mailu-s-neplatn-m-odkazem) | Pokus o ověření e-mailu s neplatným odkazem. | `AUTH` | 🛡️ Regression | 2 | 2 | `tests/auth/test_password_reset.py` |
| [`TC-19-AUTH`](#tc-19-auth-znovuzasl-n-ov-ovac-ho-e-mailu-a-asov-limit) | Znovuzaslání ověřovacího e-mailu a časový limit. | `AUTH` | 🛡️ Regression | 2 | 2 | `tests/auth/test_password_reset.py` |
| [`TC-20-AUTH`](#tc-20-auth-do-asn-blokace-po-5-ne-sp-n-ch-pokusech-o-p-ihl-en) | Dočasná blokace po 5 neúspěšných pokusech o přihlášení. | `AUTH` | 🔥 Smoke | 9 | 4 | `tests/auth/test_login.py` |
| [`TC-21-AUTH`](#tc-21-auth-vynulov-n-po-tadla-ne-sp-ch-po-sp-n-m-p-ihl-en) | Vynulování počítadla neúspěchů po úspěšném přihlášení. | `AUTH` | 🛡️ Regression | 14 | 8 | `tests/auth/test_login.py` |
| [`TC-49-AUTH`](#tc-49-auth-vymaz-n-valida-n-ch-chyb-p-i-p-echodu-z-p-ihl-en-na-registraci) | Vymazání validačních chyb při přechodu z přihlášení na registraci. | `AUTH` | 🛡️ Regression | 5 | 10 | `tests/auth/test_register.py` |
| [`TC-50-AUTH`](#tc-50-auth-p-etrv-n-p-ihl-en-po-obnoven-str-nky-f5-reload) | Přetrvání přihlášení po obnovení stránky (F5 / reload). | `AUTH` | 🔥 Smoke | 5 | 15 | `tests/auth/test_logout.py` |
| [`TC-51-AUTH`](#tc-51-auth-vymaz-n-valida-n-ch-chyb-p-i-p-echodu-z-registrace-na-p-ihl-en) | Vymazání validačních chyb při přechodu z registrace na přihlášení. | `AUTH` | 🛡️ Regression | 5 | 10 | `tests/auth/test_login.py` |
| [`TC-73-AUTH`](#tc-73-auth-hrani-n-d-lky-vstup-a-mezern-kov-hodnoty-p-i-registraci) | Hraniční délky vstupů a mezerníkové hodnoty při registraci. | `AUTH` | 🛡️ Regression | 10 | 18 | `tests/auth/test_register.py` |
| [`TC-74-AUTH`](#tc-74-auth-neplatn-form-ty-e-mailu-a-speci-ln-html-znaky-ve-jm-nu-p-i-registraci) | Neplatné formáty e-mailu a speciální/HTML znaky ve jménu při registraci. | `AUTH` | 🛡️ Regression | 14 | 9 | `tests/auth/test_register.py` |
| [`TC-75-AUTH`](#tc-75-auth-idempotence-registrace-p-i-rychl-m-dvojkliku-na-odes-lac-tla-tko) | Idempotence registrace při rychlém dvojkliku na odesílací tlačítko. | `AUTH` | 🛡️ Regression | 16 | 6 | `tests/auth/test_register.py` |
| [`TC-76-AUTH`](#tc-76-auth-hrani-n-d-lky-mezery-a-neplatn-form-ty-vstup-p-i-p-ihl-en) | Hraniční délky, mezery a neplatné formáty vstupů při přihlášení. | `AUTH` | 🛡️ Regression | 13 | 23 | `tests/auth/test_login.py` |
| [`TC-77-AUTH`](#tc-77-auth-idempotence-p-ihl-en-p-i-rychl-m-dvojkliku-na-odes-lac-tla-tko) | Idempotence přihlášení při rychlém dvojkliku na odesílací tlačítko. | `AUTH` | 🛡️ Regression | 8 | 5 | `tests/auth/test_login.py` |
| [`TC-78-AUTH`](#tc-78-auth-duplicitn-odhl-en-rychl-dvojklik-a-opakovan-odhl-en-ve-dvou-z-lo-k-ch) | Duplicitní odhlášení (rychlý dvojklik a opakované odhlášení ve dvou záložkách). | `AUTH` | 🛡️ Regression | 6 | 2 | `tests/auth/test_logout.py` |
| [`TC-79-AUTH`](#tc-79-auth-hrani-n-d-lky-neplatn-form-ty-a-normalizace-e-mailu-p-i-dosti-o-reset-hesla) | Hraniční délky, neplatné formáty a normalizace e-mailu při žádosti o reset hesla. | `AUTH` | 🛡️ Regression | 13 | 13 | `tests/auth/test_password_reset.py` |
| [`TC-80-AUTH`](#tc-80-auth-dost-o-obnovu-hesla-pro-form-ln-platn-neexistuj-c-e-mail) | Žádost o obnovu hesla pro formálně platný neexistující e-mail. | `AUTH` | 🛡️ Regression | 3 | 4 | `tests/auth/test_password_reset.py` |
| [`TC-81-AUTH`](#tc-81-auth-duplicitn-dost-o-obnovu-hesla-rychl-dvojklik-a-opakovan-odesl-n) | Duplicitní žádost o obnovu hesla (rychlý dvojklik a opakované odeslání). | `AUTH` | 🛡️ Regression | 9 | 4 | `tests/auth/test_password_reset.py` |
| [`TC-82-AUTH`](#tc-82-auth-hrani-n-d-lky-pr-zdn-mezern-kov-vstupy-a-speci-ln-znaky-p-i-zm-n-hesla) | Hraniční délky, prázdné/mezerníkové vstupy a speciální znaky při změně hesla. | `AUTH` | 🛡️ Regression | 8 | 9 | `tests/auth/test_password_reset.py` |
| [`TC-83-AUTH`](#tc-83-auth-opakovan-pou-it-spot-ebovan-ho-resetovac-ho-tokenu-a-dvojklik-p-i-ulo-en) | Opakované použití spotřebovaného resetovacího tokenu a dvojklik při uložení. | `AUTH` | 🔥 Smoke | 9 | 3 | `tests/auth/test_password_reset.py` |
| [`TC-84-AUTH`](#tc-84-auth-zm-na-hesla-s-chyb-j-c-m-nebo-malformovan-m-tokenem-v-url) | Změna hesla s chybějícím nebo malformovaným tokenem v URL. | `AUTH` | 🛡️ Regression | 5 | 2 | `tests/auth/test_password_reset.py` |
| [`TC-85-AUTH`](#tc-85-auth-opakovan-otev-en-pou-it-ho-ov-ovac-ho-odkazu-a-znovuzasl-n-pro-ov-en-et) | Opakované otevření použitého ověřovacího odkazu a znovuzaslání pro ověřený účet. | `AUTH` | 🛡️ Regression | 2 | 2 | `tests/auth/test_password_reset.py` |
| [`TC-86-AUTH`](#tc-86-auth-malformovan-parametry-ov-ovac-ho-url-a-hrani-n-asov-limit-znovuzasl-n) | Malformované parametry ověřovacího URL a hraniční časový limit znovuzaslání. | `AUTH` | 🛡️ Regression | 5 | 3 | `tests/auth/test_password_reset.py` |
| [`TC-87-AUTH`](#tc-87-auth-hrani-n-hodnoty-rate-limitingu-5-sp-n-pokus-a-blokace-spr-vn-ho-hesla) | Hraniční hodnoty rate limitingu (5. úspěšný pokus a blokace správného hesla). | `AUTH` | 🔥 Smoke | 15 | 9 | `tests/auth/test_login.py` |
| [`TC-88-AUTH`](#tc-88-auth-odolnost-rate-limitingu-proti-obch-zen-normalizac-e-mailu-reloadem-a-izolace-t) | Odolnost rate limitingu proti obcházení normalizací e-mailu, reloadem a izolace účtů. | `AUTH` | 🛡️ Regression | 17 | 7 | `tests/auth/test_login.py` |
| [`TC-22-CRS`](#tc-22-crs-zobrazen-katalogu-kurz-pro-nep-ihl-en-ho-n-v-t-vn-ka) | Zobrazení katalogu kurzů pro nepřihlášeného návštěvníka. | `CRS` | 🔥 Smoke | 2 | 4 | `tests/courses/test_courses.py` |
| [`TC-23-CRS`](#tc-23-crs-ov-en-zobrazen-atribut-kurzu-v-katalogu) | Ověření zobrazení atributů kurzu v katalogu. | `CRS` | 🛡️ Regression | 3 | 7 | `tests/courses/test_courses.py` |
| [`TC-24-CRS`](#tc-24-crs-zobrazen-detailu-kurzu-a-seznamu-vypsan-ch-term-n) | Zobrazení detailu kurzu a seznamu vypsaných termínů. | `CRS` | 🔥 Smoke | 4 | 10 | `tests/courses/test_courses.py` |
| [`TC-25-CRS`](#tc-25-crs-zobrazen-tla-tka-z-pisu-u-term-nu-s-volnou-kapacitou-pro-p-ihl-en-ho-z-kazn-ka) | Zobrazení tlačítka zápisu u termínu s volnou kapacitou pro přihlášeného zákazníka. | `CRS` | 🔥 Smoke | 5 | 4 | `tests/courses/test_courses.py` |
| [`TC-26-CRS`](#tc-26-crs-zamezen-registrace-a-indikace-pln-obsazen-ho-b-hu-i-v-zva-pro-nep-ihl-en-ho) | Zamezení registrace a indikace plně obsazeného běhu i výzva pro nepřihlášeného. | `CRS` | 🛡️ Regression | 4 | 4 | `tests/courses/test_courses.py` |
| [`TC-89-CRS`](#tc-89-crs-skryt-v-zvy-k-registraci-pro-p-ihl-en-ho-u-ivatele-a-hrani-n-zobrazen-ceny-v-katalogu) | Skrytí výzvy k registraci pro přihlášeného uživatele a hraniční zobrazení ceny v katalogu. | `CRS` | 🛡️ Regression | 8 | 13 | `tests/courses/test_courses.py` |
| [`TC-90-CRS`](#tc-90-crs-hrani-n-a-negativn-stavy-detailu-kurzu-kurz-bez-term-n-skryt-cta-neexistuj-c-id) | Hraniční a negativní stavy detailu kurzu (kurz bez termínů, skrytí CTA, neexistující ID). | `CRS` | 🛡️ Regression | 6 | 11 | `tests/courses/test_courses.py` |
| [`TC-91-CRS`](#tc-91-crs-hrani-n-kapacita-posledn-voln-m-sto-a-zamezen-p-m-ho-z-pisu-na-pln-b-h-p-es-url) | Hraniční kapacita (poslední volné místo) a zamezení přímého zápisu na plný běh přes URL. | `CRS` | 🛡️ Regression | 39 | 17 | `tests/courses/test_courses.py` |
| [`TC-27-ENR`](#tc-27-enr-sp-n-z-pis-na-kurz-s-platn-m-telefonem-a-platn-m-i-o) | Úspěšný zápis na kurz s platným telefonem a platným IČO. | `ENR` | 🔥 Smoke | 11 | 9 | `tests/enrollment/test_enrollment.py` |
| [`TC-28-ENR`](#tc-28-enr-sp-n-z-pis-na-kurz-bez-vypln-n-ho-i-o-i-o-je-nepovinn) | Úspěšný zápis na kurz bez vyplněného IČO (IČO je nepovinné). | `ENR` | 🛡️ Regression | 8 | 6 | `tests/enrollment/test_enrollment.py` |
| [`TC-29-ENR`](#tc-29-enr-z-pis-s-neplatn-m-i-o-chyba-kontroln-ho-sou-tu-modulo-11) | Zápis s neplatným IČO (chyba kontrolního součtu modulo 11). | `ENR` | 🛡️ Regression | 7 | 2 | `tests/enrollment/test_enrollment.py` |
| [`TC-30-ENR`](#tc-30-enr-z-pis-s-neplatn-m-telefonem-m-n-ne-9-slic) | Zápis s neplatným telefonem (méně než 9 číslic). | `ENR` | 🛡️ Regression | 6 | 2 | `tests/enrollment/test_enrollment.py` |
| [`TC-31-ENR`](#tc-31-enr-zobrazen-p-ehledu-m-ch-zapsan-ch-kurz-a-detailu-lekc) | Zobrazení přehledu mých zapsaných kurzů a detailu lekcí. | `ENR` | 🔥 Smoke | 4 | 20 | `tests/enrollment/test_enrollment.py` |
| [`TC-48-ENR`](#tc-48-enr-zobrazen-sekce-moje-kurzy-bez-aktivn-ch-z-pis-empty-state) | Zobrazení sekce Moje kurzy bez aktivních zápisů (Empty State). | `ENR` | 🛡️ Regression | 3 | 6 | `tests/enrollment/test_enrollment.py` |
| [`TC-52-ENR`](#tc-52-enr-odm-tnut-duplicitn-ho-z-pisu-na-tent-b-h-kurzu) | Odmítnutí duplicitního zápisu na tentýž běh kurzu. | `ENR` | 🛡️ Regression | 16 | 10 | `tests/enrollment/test_enrollment.py` |
| [`TC-53-ENR`](#tc-53-enr-zamezen-p-stupu-lektora-k-sekci-moje-kurzy) | Zamezení přístupu lektora k sekci Moje kurzy. | `ENR` | 🛡️ Regression | 3 | 7 | `tests/enrollment/test_enrollment.py` |
| [`TC-54-ENR`](#tc-54-enr-zobrazen-v-ech-zapsan-ch-b-h-t-ho-kurzu-v-moje-kurzy) | Zobrazení všech zapsaných běhů téhož kurzu v Moje kurzy. | `ENR` | 🛡️ Regression | 15 | 14 | `tests/enrollment/test_enrollment.py` |
| [`TC-92-ENR`](#tc-92-enr-hrani-n-d-lky-telefonn-ho-sla-pr-zdn-vstup-mezery-min-1-min-nadm-rn-d-lka) | Hraniční délky telefonního čísla (prázdný vstup, mezery, min-1, min, nadměrná délka). | `ENR` | 🛡️ Regression | 17 | 13 | `tests/enrollment/test_enrollment.py` |
| [`TC-93-ENR`](#tc-93-enr-hrani-n-d-lky-a-okrajov-p-pady-validace-i-o-7-9-slic-mezery-vodn-nuly-modulo-11) | Hraniční délky a okrajové případy validace IČO (7/9 číslic, mezery, úvodní nuly, modulo 11). | `ENR` | 🛡️ Regression | 26 | 19 | `tests/enrollment/test_enrollment.py` |
| [`TC-94-ENR`](#tc-94-enr-neplatn-form-ty-trimming-a-xss-speci-ln-znaky-v-pol-ch-telefon-a-i-o) | Neplatné formáty, trimming a XSS/speciální znaky v polích telefon a IČO. | `ENR` | 🛡️ Regression | 19 | 17 | `tests/enrollment/test_enrollment.py` |
| [`TC-95-ENR`](#tc-95-enr-idempotence-odesl-n-registrace-p-i-rychl-m-dvojkliku-a-n-vratu-tla-tkem-zp-t) | Idempotence odeslání registrace při rychlém dvojkliku a návratu tlačítkem Zpět. | `ENR` | 🛡️ Regression | 19 | 13 | `tests/enrollment/test_enrollment.py` |
| [`TC-96-ENR`](#tc-96-enr-soub-n-z-pis-dvou-z-kazn-k-na-posledn-voln-m-sto-b-hu-race-condition) | Souběžný zápis dvou zákazníků na poslední volné místo běhu (Race Condition). | `ENR` | 🛡️ Regression | 3 | 0 | `tests/enrollment/test_enrollment.py` |
| [`TC-97-ENR`](#tc-97-enr-izolace-dat-zapsan-ch-kurz-mezi-r-zn-mi-z-kazn-ky) | Izolace dat zapsaných kurzů mezi různými zákazníky. | `ENR` | 🛡️ Regression | 3 | 0 | `tests/enrollment/test_enrollment.py` |
| [`TC-32-LEC`](#tc-32-lec-vytvo-en-nov-ho-kurzu-s-n-hledem-s-pom-rem-stran-16-9) | Vytvoření nového kurzu s náhledem s poměrem stran 16:9. | `LEC` | 🔥 Smoke | 4 | 6 | `tests/lecturer/test_lecturer.py` |
| [`TC-33-LEC`](#tc-33-lec-odm-tnut-n-hledov-ho-obr-zku-s-nevyhovuj-c-m-pom-rem-stran) | Odmítnutí náhledového obrázku s nevyhovujícím poměrem stran. | `LEC` | 🛡️ Regression | 5 | 1 | `tests/lecturer/test_lecturer.py` |
| [`TC-34-LEC`](#tc-34-lec-validace-povinn-ch-pol-a-seln-kapacity-ceny-kurzu) | Validace povinných polí a číselné kapacity/ceny kurzu. | `LEC` | 🛡️ Regression | 7 | 2 | `tests/lecturer/test_lecturer.py` |
| [`TC-35-LEC`](#tc-35-lec-sp-n-vyps-n-nov-ho-term-nu-kurzu-lektorem) | Úspěšné vypsání nového termínu kurzu lektorem. | `LEC` | 🛡️ Regression | 6 | 5 | `tests/lecturer/test_lecturer.py` |
| [`TC-36-LEC`](#tc-36-lec-validace-povinn-ch-pol-p-i-vyps-n-term-nu) | Validace povinných polí při vypsání termínu. | `LEC` | 🛡️ Regression | 4 | 2 | `tests/lecturer/test_lecturer.py` |
| [`TC-37-LEC`](#tc-37-lec-sp-n-p-ihl-en-lektora-a-ov-en-lektorsk-ch-pr-v-p-idat-kurz) | Úspěšné přihlášení lektora a ověření lektorských práv (přidat kurz). | `LEC` | 🔥 Smoke | 5 | 7 | `tests/auth/test_login.py` |
| [`TC-37-LEC`](#tc-37-lec-zobrazen-detailu-kurzu-a-ov-en-tabulky-astn-k-se-sloupci-jm-no-email-telefon-a-i-o) | Zobrazení detailu kurzu a ověření tabulky účastníků se sloupci Jméno, Email, Telefon a IČO. | `LEC` | 🔥 Smoke | 5 | 20 | `tests/lecturer/test_lecturer.py` |
| [`TC-38-LEC`](#tc-38-lec-zamezen-p-stupu-k-lektorsk-m-operac-m-pro-b-n-ho-z-kazn-ka) | Zamezení přístupu k lektorským operacím pro běžného zákazníka. | `LEC` | 🔥 Smoke | 4 | 1 | `tests/lecturer/test_lecturer.py` |
| [`TC-55-LEC`](#tc-55-lec-pr-zdn-stav-seznamu-astn-k-bez-zapsan-ch-student-empty-state) | Prázdný stav seznamu účastníků bez zapsaných studentů (Empty State). | `LEC` | 🛡️ Regression | 14 | 12 | `tests/lecturer/test_lecturer.py` |
| [`TC-98-LEC`](#tc-98-lec-hrani-n-d-lky-pr-zdn-vstupy-a-limity-kapacity-ceny-kurzu) | Hraniční délky, prázdné vstupy a limity kapacity/ceny kurzu. | `LEC` | 🛡️ Regression | 13 | 12 | `tests/lecturer/test_lecturer.py` |
| [`TC-99-LEC`](#tc-99-lec-hrani-n-tolerance-pom-ru-stran-16-9-a-neplatn-form-t-velikost-obr-zku) | Hraniční tolerance poměru stran 16:9 a neplatný formát/velikost obrázku. | `LEC` | 🛡️ Regression | 16 | 10 | `tests/lecturer/test_lecturer.py` |
| [`test_tc100_lec_duplicate_course_submit_double_click_and_back`](#test-tc100-lec-duplicate-course-submit-double-click-and-back-tc-100-lec-duplicitn-odesl-n-formul-e-kurzu-p-i-rychl-m-dvojkliku-a-n-vratu-zp-t) | TC-100-LEC: Duplicitní odeslání formuláře kurzu při rychlém dvojkliku a návratu Zpět. | `LEC` | 🛡️ Regression | 12 | 11 | `tests/lecturer/test_lecturer.py` |
| [`test_tc101_lec_course_special_chars_trimming_and_xss_sanitization`](#test-tc101-lec-course-special-chars-trimming-and-xss-sanitization-tc-101-lec-sanitizace-speci-ln-ch-znak-trimming-mezer-a-xss-v-n-zvu-a-popisu-kurzu) | TC-101-LEC: Sanitizace speciálních znaků, trimming mezer a XSS v názvu a popisu kurzu. | `LEC` | 🛡️ Regression | 16 | 13 | `tests/lecturer/test_lecturer.py` |
| [`test_tc102_lec_iteration_invalid_dates_and_single_day_boundary`](#test-tc102-lec-iteration-invalid-dates-and-single-day-boundary-tc-102-lec-neplatn-form-ty-a-logika-dat-a-asu-p-i-vyps-n-b-hu-kurzu) | TC-102-LEC: Neplatné formáty a logika dat a času při vypsání běhu kurzu. | `LEC` | 🛡️ Regression | 8 | 7 | `tests/lecturer/test_lecturer.py` |
| [`test_tc103_lec_iteration_location_boundary_spaces_and_xss`](#test-tc103-lec-iteration-location-boundary-spaces-and-xss-tc-103-lec-hrani-n-d-lky-mezery-a-xss-sanitizace-pole-m-sto-forma-v-uky) | TC-103-LEC: Hraniční délky, mezery a XSS sanitizace pole místo/forma výuky. | `LEC` | 🛡️ Regression | 14 | 11 | `tests/lecturer/test_lecturer.py` |
| [`test_tc104_lec_duplicate_iteration_double_click_and_resubmit`](#test-tc104-lec-duplicate-iteration-double-click-and-resubmit-tc-104-lec-duplicitn-vyps-n-b-hu-kurzu-dvojklik-reload-shodn-term-n) | TC-104-LEC: Duplicitní vypsání běhu kurzu (dvojklik, reload, shodný termín). | `LEC` | 🛡️ Regression | 22 | 10 | `tests/lecturer/test_lecturer.py` |
| [`test_tc105_lec_invalid_iteration_id_and_special_chars_in_participants`](#test-tc105-lec-invalid-iteration-id-and-special-chars-in-participants-tc-105-lec-neplatn-neexistuj-c-id-b-hu-a-bezpe-n-zobrazen-speci-ln-ch-znak-v-tabulce) | TC-105-LEC: Neplatné/neexistující ID běhu a bezpečné zobrazení speciálních znaků v tabulce. | `LEC` | 🛡️ Regression | 13 | 11 | `tests/lecturer/test_lecturer.py` |
| [`TC-01-NAV`](#tc-01-nav-integra-n-test-p-echod-z-p-ehledu-kurz-na-p-ihl-en-a-n-vrat-zp-t) | Integrační test – přechod z přehledu kurzů na přihlášení a návrat zpět. | `NAV` | 🔥 Smoke | 5 | 3 | `tests/navigation/test_navigation.py` |
| [`TC-03-NAV`](#tc-03-nav-n-vratov-odkaz-p-ihl-sit-se-z-registra-n-str-nky-zp-t-na-p-ihl-en-register-login) | Návratový odkaz 'Přihlásit se' z registrační stránky zpět na přihlášení (/register -> /login). | `NAV` | 🔥 Smoke | 4 | 3 | `tests/navigation/test_navigation.py` |
| [`TC-59-NAV`](#tc-59-nav-zobrazen-a-p-esm-rov-n-extern-ho-odkazu-kitner-v-horn-navigaci-us-20) | Zobrazení a přesměrování externího odkazu 'Kitner' v horní navigaci (US-20). | `NAV` | 🔥 Smoke | 13 | 15 | `tests/navigation/test_navigation.py` |
| [`TC-60-NAV`](#tc-60-nav-stabilita-odkazu-kitner-v-chybov-ch-a-p-echodov-ch-stavech-sezen-us-20) | Stabilita odkazu 'Kitner' v chybových a přechodových stavech sezení (US-20). | `NAV` | 🛡️ Regression | 11 | 10 | `tests/navigation/test_navigation.py` |
| [`TC-61-NAV`](#tc-61-nav-p-m-odkazy-na-obnovu-hesla-a-registraci-z-p-ihla-ovac-str-nky-us-21) | Přímé odkazy na obnovu hesla a registraci z přihlašovací stránky (US-21). | `NAV` | 🔥 Smoke | 5 | 5 | `tests/navigation/test_navigation.py` |
| [`TC-62-NAV`](#tc-62-nav-funk-nost-odkaz-na-registraci-a-obnovu-hesla-po-valida-n-chyb-p-ihl-en-us-21) | Funkčnost odkazů na registraci a obnovu hesla po validační chybě přihlášení (US-21). | `NAV` | 🛡️ Regression | 10 | 13 | `tests/navigation/test_navigation.py` |
| [`TC-63-NAV`](#tc-63-nav-zobrazen-indik-toru-loading-a-jeho-nahrazen-obsahem-v-katalogu-kurz-courses) | Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem v katalogu kurzů (/courses). | `NAV` | 🛡️ Regression | 2 | 0 | `tests/navigation/test_loading_and_errors.py` |
| [`TC-63-NAV`](#tc-63-nav-zobrazen-indik-toru-loading-a-jeho-nahrazen-obsahem-na-detailu-kurzu-courses-id) | Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem na detailu kurzu (/courses/:id). | `NAV` | 🛡️ Regression | 2 | 0 | `tests/navigation/test_loading_and_errors.py` |
| [`TC-63-NAV`](#tc-63-nav-zobrazen-indik-toru-loading-a-jeho-nahrazen-obsahem-v-moje-kurzy-a-na-profilu) | Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem v Moje kurzy a na profilu. | `NAV` | 🛡️ Regression | 5 | 0 | `tests/navigation/test_loading_and_errors.py` |
| [`TC-63-NAV`](#tc-63-nav-zobrazen-indik-toru-loading-a-jeho-nahrazen-obsahem-v-seznamu-astn-k-lektor) | Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem v seznamu účastníků (lektor). | `NAV` | 🛡️ Regression | 4 | 0 | `tests/navigation/test_loading_and_errors.py` |
| [`TC-64-NAV`](#tc-64-nav-indik-tor-loading-zmiz-a-nez-stane-viset-p-i-pr-zdn-m-seznamu-v-moje-kurzy) | Indikátor 'Loading...' zmizí a nezůstane viset při prázdném seznamu v Moje kurzy. | `NAV` | 🛡️ Regression | 3 | 0 | `tests/navigation/test_loading_and_errors.py` |
| [`TC-64-NAV`](#tc-64-nav-p-i-chyb-na-ten-http-500-indik-tor-loading-zmiz-a-je-nahrazen-chybov-m-stavem) | Při chybě načtení (HTTP 500) indikátor 'Loading...' zmizí a je nahrazen chybovým stavem. | `NAV` | 🛡️ Regression | 4 | 0 | `tests/navigation/test_loading_and_errors.py` |
| [`TC-65-NAV`](#tc-65-nav-o-et-en-neexistuj-c-adresy-404-a-n-vrat-zp-t-do-aplikace-us-23) | Ošetření neexistující adresy (404) a návrat zpět do aplikace (US-23). | `NAV` | 🛡️ Regression | 7 | 8 | `tests/navigation/test_navigation.py` |
| [`TC-66-NAV`](#tc-66-nav-dostupnost-navigace-a-p-echod-mezi-sekcemi-na-mobiln-ch-za-zen-ch-375-667-px) | Dostupnost navigace a přechod mezi sekcemi na mobilních zařízeních (375×667 px). | `NAV` | 🛡️ Regression | 33 | 60 | `tests/navigation/test_mobile_navigation.py` |
| [`TC-67-NAV`](#tc-67-nav-hrani-n-ky-viewportu-320-568-768-1024-layout-klikatelnost-a-rbac-pro-hosta) | Hraniční šířky viewportu (320×568, 768×1024) – layout, klikatelnost a RBAC pro hosta. | `NAV` | 🛡️ Regression | 29 | 19 | `tests/navigation/test_mobile_navigation.py` |
| [`TC-67-NAV`](#tc-67-nav-hrani-n-ky-viewportu-320-568-768-1024-zachov-n-rbac-omezen-pro-lektora) | Hraniční šířky viewportu (320×568 -> 768×1024) – zachování RBAC omezení pro lektora. | `NAV` | 🛡️ Regression | 17 | 15 | `tests/navigation/test_mobile_navigation.py` |
| [`TC-68-NAV`](#tc-68-nav-zobrazen-srozumiteln-chybov-zpr-vy-p-i-selh-n-na-ten-katalogu-kurz-get-http-500) | Zobrazení srozumitelné chybové zprávy při selhání načtení katalogu kurzů (GET HTTP 500). | `NAV` | 🛡️ Regression | 4 | 0 | `tests/navigation/test_loading_and_errors.py` |
| [`TC-68-NAV`](#tc-68-nav-zobrazen-srozumiteln-chybov-zpr-vy-p-i-v-padku-s-t-abort-na-detailu-kurzu) | Zobrazení srozumitelné chybové zprávy při výpadku sítě (abort) na detailu kurzu. | `NAV` | 🛡️ Regression | 4 | 0 | `tests/navigation/test_loading_and_errors.py` |
| [`TC-68-NAV`](#tc-68-nav-zobrazen-srozumiteln-chybov-zpr-vy-p-i-selh-n-na-ten-u-ivatelsk-ho-profilu-get-http-500) | Zobrazení srozumitelné chybové zprávy při selhání načtení uživatelského profilu (GET HTTP 500). | `NAV` | 🛡️ Regression | 5 | 0 | `tests/navigation/test_loading_and_errors.py` |
| [`TC-69-NAV`](#tc-69-nav-o-et-en-chyby-http-500-p-i-ulo-en-profilu-post-bez-tich-ho-p-esm-rov-n-a-fale-n-ho-sp-chu) | Ošetření chyby HTTP 500 při uložení profilu (POST) bez tichého přesměrování a falešného úspěchu. | `NAV` | 🔥 Smoke | 8 | 1 | `tests/navigation/test_loading_and_errors.py` |
| [`TC-69-NAV`](#tc-69-nav-o-et-en-chyby-odesl-n-z-pisu-na-kurz-http-429-abort-bez-fale-n-ho-potvrzen-sp-chu) | Ošetření chyby odeslání zápisu na kurz (HTTP 429 / abort) bez falešného potvrzení úspěchu. | `NAV` | 🔥 Smoke | 12 | 2 | `tests/navigation/test_loading_and_errors.py` |
| [`TC-70-NAV`](#tc-70-nav-jednotn-u-ivatelsk-zp-tn-vazba-v-rozhran-dom-po-sp-n-m-odesl-n-formul-bez-window-alert) | Jednotná uživatelská zpětná vazba v rozhraní (DOM) po úspěšném odeslání formulářů bez window.alert(). | `NAV` | 🛡️ Regression | 19 | 14 | `tests/navigation/test_loading_and_errors.py` |
| [`TC-71-NAV`](#tc-71-nav-jednotn-a-konzistentn-titulek-z-lo-ky-testov-n-nap-str-nkami-us-26) | Jednotný a konzistentní titulek záložky 'Testování' napříč stránkami (US-26). | `NAV` | 🛡️ Regression | 18 | 6 | `tests/navigation/test_navigation.py` |
| [`TC-72-NAV`](#tc-72-nav-konzistence-titulku-z-lo-ky-testov-n-po-obnoven-str-nky-a-v-chybov-ch-stavech-us-26) | Konzistence titulku záložky 'Testování' po obnovení stránky a v chybových stavech (US-26). | `NAV` | 🛡️ Regression | 10 | 6 | `tests/navigation/test_navigation.py` |
| [`test_tc115_nav_concurrent_navigation_during_loading_no_stale_overwrite`](#test-tc115-nav-concurrent-navigation-during-loading-no-stale-overwrite-tc-115-nav-soub-n-navigace-mezi-datov-mi-str-nkami-b-hem-na-t-n-race-condition-u-loading) | TC-115-NAV: Souběžná navigace mezi datovými stránkami během načítání (race condition u 'Loading...'). | `NAV` | 🛡️ Regression | 7 | 1 | `tests/navigation/test_loading_and_errors.py` |
| [`test_tc116_nav_not_found_404_on_whitespace_and_extreme_long_url`](#test-tc116-nav-not-found-404-on-whitespace-and-extreme-long-url-tc-116-nav-o-et-en-extr-mn-dlouh-a-mezerov-neexistuj-c-url-cesty-404-bva) | TC-116-NAV: Ošetření extrémně dlouhé a mezerové neexistující URL cesty (404 – BVA). | `NAV` | 🛡️ Regression | 7 | 9 | `tests/navigation/test_navigation.py` |
| [`test_tc117_nav_invalid_course_id_and_xss_payload_in_url_404`](#test-tc117-nav-invalid-course-id-and-xss-payload-in-url-404-tc-117-nav-neplatn-form-t-id-v-url-a-speci-ln-znaky-xss-payload-v-neexistuj-c-adrese) | TC-117-NAV: Neplatný formát ID v URL a speciální znaky / XSS payload v neexistující adrese. | `NAV` | 🛡️ Regression | 11 | 10 | `tests/navigation/test_navigation.py` |
| [`test_tc118_nav_mobile_menu_double_click_and_auto_close_after_navigation`](#test-tc118-nav-mobile-menu-double-click-and-auto-close-after-navigation-tc-118-nav-opakovan-p-ep-n-n-dvojklik-mobiln-ho-menu-a-automatick-zav-en-po-navigaci) | TC-118-NAV: Opakované přepínání (dvojklik) mobilního menu a automatické zavření po navigaci. | `NAV` | 🛡️ Regression | 13 | 18 | `tests/navigation/test_mobile_navigation.py` |
| [`test_tc119_nav_profile_form_retry_after_server_500_preserves_data`](#test-tc119-nav-profile-form-retry-after-server-500-preserves-data-tc-119-nav-zotaven-a-opakovan-odesl-n-formul-e-po-chyb-serveru-retry-se-zachov-n-m-dat) | TC-119-NAV: Zotavení a opakované odeslání formuláře po chybě serveru (retry se zachováním dat). | `NAV` | 🔥 Smoke | 12 | 1 | `tests/navigation/test_loading_and_errors.py` |
| [`test_tc120_nav_non_json_and_empty_server_error_responses_handled_gracefully`](#test-tc120-nav-non-json-and-empty-server-error-responses-handled-gracefully-tc-120-nav-o-et-en-nevalidn-non-json-html-502-a-pr-zdn-500-chybov-odpov-di-serveru) | TC-120-NAV: Ošetření nevalidní (non-JSON HTML 502 a prázdné 500) chybové odpovědi serveru. | `NAV` | 🛡️ Regression | 14 | 1 | `tests/navigation/test_loading_and_errors.py` |
| [`TC-39-PRF`](#tc-39-prf-zobrazen-personalizovan-ho-uv-t-n-na-domovsk-n-st-nce) | Zobrazení personalizovaného uvítání na domovské nástěnce. | `PRF` | 🔥 Smoke | 2 | 2 | `tests/profile/test_profile.py` |
| [`TC-40-PRF`](#tc-40-prf-p-edvypln-n-daj-sp-n-aktualizace-profilu-a-p-esm-rov-n-na-home) | Předvyplnění údajů, úspěšná aktualizace profilu a přesměrování na /home. | `PRF` | 🔥 Smoke | 9 | 7 | `tests/profile/test_profile.py` |
| [`TC-41-PRF`](#tc-41-prf-validace-form-tu-i-o-a-telefonu-v-profilu) | Validace formátu IČO a telefonu v profilu. | `PRF` | 🛡️ Regression | 4 | 1 | `tests/profile/test_profile.py` |
| [`TC-42-PRF`](#tc-42-prf-pokus-o-zm-nu-e-mailu-na-ji-obsazenou-adresu-je-odm-tnut) | Pokus o změnu e-mailu na již obsazenou adresu je odmítnut. | `PRF` | 🛡️ Regression | 5 | 1 | `tests/profile/test_profile.py` |
| [`TC-56-PRF`](#tc-56-prf-validace-povinnosti-jm-na-e-mailu-a-neplatn-ho-form-tu-e-mailu-v-profilu) | Validace povinnosti jména/e-mailu a neplatného formátu e-mailu v profilu. | `PRF` | 🛡️ Regression | 7 | 9 | `tests/profile/test_profile.py` |
| [`test_tc106_prf_long_name_and_html_escaping_on_home`](#test-tc106-prf-long-name-and-html-escaping-on-home-tc-106-prf-hrani-n-dlouh-jm-no-a-escapov-n-speci-ln-ch-html-znak-v-uv-t-n-na-home) | TC-106-PRF: Hraniční dlouhé jméno a escapování speciálních/HTML znaků v uvítání na /home. | `PRF` | 🛡️ Regression | 9 | 7 | `tests/profile/test_profile.py` |
| [`test_tc107_prf_clear_optional_ico_and_phone_keep_own_email`](#test-tc107-prf-clear-optional-ico-and-phone-keep-own-email-tc-107-prf-vymaz-n-nepovinn-ch-pol-i-o-telefon-a-ulo-en-beze-zm-ny-vlastn-ho-e-mailu) | TC-107-PRF: Vymazání nepovinných polí (IČO, telefon) a uložení beze změny vlastního e-mailu. | `PRF` | 🛡️ Regression | 7 | 9 | `tests/profile/test_profile.py` |
| [`test_tc108_prf_invalid_boundary_lengths_and_whitespace`](#test-tc108-prf-invalid-boundary-lengths-and-whitespace-tc-108-prf-hrani-n-d-lky-a-pouze-mezery-v-pol-ch-u-ivatelsk-ho-profilu-odm-tnut-neplatn-ch-hodnot) | TC-108-PRF: Hraniční délky a pouze mezery v polích uživatelského profilu (odmítnutí neplatných hodnot). | `PRF` | 🛡️ Regression | 10 | 6 | `tests/profile/test_profile.py` |
| [`test_tc108_prf_valid_boundary_ico_and_phone`](#test-tc108-prf-valid-boundary-ico-and-phone-tc-108-prf-platn-hrani-n-hodnoty-i-o-s-vodn-nulou-00216208-a-9m-stn-telefon-777123456) | TC-108-PRF: Platné hraniční hodnoty IČO s úvodní nulou (00216208) a 9místný telefon (777123456). | `PRF` | 🛡️ Regression | 5 | 6 | `tests/profile/test_profile.py` |
| [`test_tc109_prf_email_trimming_on_save`](#test-tc109-prf-email-trimming-on-save-tc-109-prf-o-znut-okrajov-ch-mezer-trim-u-e-mailu-p-i-ulo-en-profilu) | TC-109-PRF: Oříznutí okrajových mezer (trim) u e-mailu při uložení profilu. | `PRF` | 🛡️ Regression | 6 | 4 | `tests/profile/test_profile.py` |
| [`test_tc109_prf_invalid_formats_rejected`](#test-tc109-prf-invalid-formats-rejected-tc-109-prf-neplatn-form-ty-e-mailu-ne-seln-ho-i-o-a-telefonu-s-p-smeny-jsou-odm-tnuty) | TC-109-PRF: Neplatné formáty e-mailu, nečíselného IČO a telefonu s písmeny jsou odmítnuty. | `PRF` | 🛡️ Regression | 7 | 5 | `tests/profile/test_profile.py` |
| [`test_tc109_prf_name_trimming_and_xss_escaping`](#test-tc109-prf-name-trimming-and-xss-escaping-tc-109-prf-o-znut-okrajov-ch-mezer-trim-a-bezpe-n-escapov-n-xss-ve-jm-nu-profilu) | TC-109-PRF: Oříznutí okrajových mezer (trim) a bezpečné escapování XSS ve jménu profilu. | `PRF` | 🛡️ Regression | 10 | 8 | `tests/profile/test_profile.py` |
| [`test_tc110_prf_double_click_and_back_resubmit_idempotent`](#test-tc110-prf-double-click-and-back-resubmit-idempotent-tc-110-prf-duplicitn-ulo-en-profilu-rychl-dvojklik-a-opakovan-odesl-n-po-zp-t-je-idempotentn) | TC-110-PRF: Duplicitní uložení profilu (rychlý dvojklik a opakované odeslání po Zpět) je idempotentní. | `PRF` | 🛡️ Regression | 15 | 14 | `tests/profile/test_profile.py` |
| [`test_tc110_prf_duplicate_email_case_insensitive_rejected`](#test-tc110-prf-duplicate-email-case-insensitive-rejected-tc-110-prf-obsazen-e-mail-v-jin-m-case-je-odm-tnut-s-chybovou-hl-kou-case-insensitive-unik-tnost) | TC-110-PRF: Obsazený e-mail v jiném case je odmítnut s chybovou hláškou (case-insensitive unikátnost). | `PRF` | 🛡️ Regression | 4 | 6 | `tests/profile/test_profile.py` |
| [`TC-43-SEC`](#tc-43-sec-p-esm-rov-n-nep-ihl-en-ho-u-ivatele-z-priv-tn-ch-url-na-katalog) | Přesměrování nepřihlášeného uživatele z privátních URL na katalog. | `SEC` | 🔥 Smoke | 4 | 3 | `tests/security/test_security.py` |
| [`TC-44-SEC`](#tc-44-sec-z-kaz-lektorsk-ch-operac-pro-u-ivatele-v-roli-z-kazn-ka) | Zákaz lektorských operací pro uživatele v roli zákazníka. | `SEC` | 🔥 Smoke | 4 | 1 | `tests/security/test_security.py` |
| [`TC-45-SEC`](#tc-45-sec-z-kaz-z-pisu-na-kurz-pro-u-ivatele-v-roli-lektora) | Zákaz zápisu na kurz pro uživatele v roli lektora. | `SEC` | 🛡️ Regression | 2 | 2 | `tests/security/test_security.py` |
| [`TC-46-SEC`](#tc-46-sec-ochrana-formul-csrf-tokenem-p-tomnost-xsrf-token) | Ochrana formulářů CSRF tokenem (přítomnost XSRF-TOKEN). | `SEC` | 🔥 Smoke | 6 | 1 | `tests/security/test_security.py` |
| [`TC-47-SEC`](#tc-47-sec-regenerace-session-id-p-i-p-ihl-en-a-odhl-en-ochrana-proti-session-fixation) | Regenerace session ID při přihlášení a odhlášení (ochrana proti Session Fixation). | `SEC` | 🛡️ Regression | 10 | 5 | `tests/security/test_security.py` |
| [`TC-57-SEC`](#tc-57-sec-p-esm-rov-n-ji-p-ihl-en-ho-u-ivatele-z-autentiza-n-ch-str-nek-na-home) | Přesměrování již přihlášeného uživatele z autentizačních stránek na /home. | `SEC` | 🛡️ Regression | 8 | 7 | `tests/security/test_security.py` |
| [`TC-58-SEC`](#tc-58-sec-zabezpe-en-servisn-ch-a-dr-bov-ch-funkc-p-ed-neautorizovan-m-p-stupem) | Zabezpečení servisních a údržbových funkcí před neautorizovaným přístupem. | `SEC` | 🔥 Smoke | 7 | 2 | `tests/security/test_security.py` |
| [`test_tc111_sec_private_operation_rejected_after_logout_in_other_tab`](#test-tc111-sec-private-operation-rejected-after-logout-in-other-tab-tc-111-sec-odm-tnut-priv-tn-operace-po-ukon-en-sezen-v-jin-z-lo-ce-soub-h-sezen) | TC-111-SEC: Odmítnutí privátní operace po ukončení sezení v jiné záložce (souběh sezení). | `SEC` | 🔥 Smoke | 22 | 10 | `tests/security/test_security.py` |
| [`test_tc112_sec_rbac_url_resilience_and_lecturer_maintenance_blocked`](#test-tc112-sec-rbac-url-resilience-and-lecturer-maintenance-blocked-tc-112-sec-odolnost-rbac-guard-v-i-neplatn-m-dlouh-m-url-parametr-m-a-z-kaz-servisn-ch-endpoint-pro-lektora) | TC-112-SEC: Odolnost RBAC guardů vůči neplatným/dlouhým URL parametrům a zákaz servisních endpointů pro lektora. | `SEC` | 🔥 Smoke | 10 | 3 | `tests/security/test_security.py` |
| [`test_tc113_sec_stale_csrf_token_rejected_after_session_regeneration`](#test-tc113-sec-stale-csrf-token-rejected-after-session-regeneration-tc-113-sec-odm-tnut-znovupou-it-ho-zastaral-ho-csrf-tokenu-po-regeneraci-sezen) | TC-113-SEC: Odmítnutí znovupoužitého (zastaralého) CSRF tokenu po regeneraci sezení. | `SEC` | 🔥 Smoke | 17 | 10 | `tests/security/test_security.py` |
| [`test_tc114_sec_invalid_and_boundary_csrf_tokens_rejected`](#test-tc114-sec-invalid-and-boundary-csrf-tokens-rejected-tc-114-sec-odm-tnut-pr-zdn-ho-extr-mn-dlouh-ho-a-malformovan-ho-csrf-tokenu) | TC-114-SEC: Odmítnutí prázdného, extrémně dlouhého a malformovaného CSRF tokenu. | `SEC` | 🛡️ Regression | 7 | 7 | `tests/security/test_security.py` |

---

## 🔍 Detailní rozpad kroků a kontrol jednotlivých testů

<a id="modul-auth"></a>
### 🔐 Modul: Autentizace a správa sezení (AUTH)

*Počet testů v modulu: **45** | Celkem akcí: **298** | Celkem kontrol: **246***

<a id="tc-01-auth-sp-n-registrace-nov-ho-u-ivatele-a-kontrola-maskov-n-hesel"></a>
#### `TC-01-AUTH`: Úspěšná registrace nového uživatele a kontrola maskování hesel.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc01_auth_successful_registration_and_password_masking()` |
| **Testovací třída** | `TestRegistration` |
| **Zdrojový soubor** | [`tests/auth/test_register.py:28`](tests/auth/test_register.py#L28) |
| **Pytest Markery** | `@auth`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page`
   `register_page = RegisterPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
3. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_user()` -> `new_user`
   `new_user = generate_random_user()`
4. **🌐 Navigace:** Otevření stránky `register_page`
   `register_page.open()`
5. **🔍 Kontrola:** Ověření HTML atributu prvku `register_page.password_input` ('type', 'password') — *(Bezpečnostní kontrola typu password)*
   `expect(register_page.password_input).to_have_attribute("type", "password")`
6. **🔍 Kontrola:** Ověření HTML atributu prvku `register_page.password_again_input` ('type', 'password')
   `expect(register_page.password_again_input).to_have_attribute("type", "password")`
7. **▶️ Krok:** Vyvolání akce `register_page.register()` — *(Registrace)*
   `register_page.register( name=new_user["name"], email=new_user["email"], password=new_user["password"], password_again=new_user["password"] )`
8. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL) — *(Ověření uvítání na /home přes HomePage model)*
   `expect(page).to_have_url(home_page.URL, timeout=10000)`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.welcome_section` na stránce
   `expect(home_page.welcome_section).to_be_visible()`
10. **🔍 Kontrola:** Ověření, že text prvku `home_page.welcome_section` obsahuje ...
   `expect(home_page.welcome_section).to_contain_text(f"Vítej uživateli {new_user['name']}!")`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.logout_button` na stránce — *(Ověření přihlášeného stavu přes sdílenou navbar komponentu)*
   `expect(home_page.navbar.logout_button).to_be_visible()`

<a id="tc-01-auth-registrace-nov-ho-u-ivatele-odhl-en-a-n-sledn-p-ihl-en-kl-vesou-enter"></a>
#### `TC-01-AUTH`: Registrace nového uživatele, odhlášení a následné přihlášení klávesou Enter.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc01_auth_registration_and_subsequent_login_with_enter_key()` |
| **Testovací třída** | `TestRegistration` |
| **Zdrojový soubor** | [`tests/auth/test_register.py:159`](tests/auth/test_register.py#L159) |
| **Pytest Markery** | `@auth`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page`
   `register_page = RegisterPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
4. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
5. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_user()` -> `new_user`
   `new_user = generate_random_user(name_prefix="Novy Student")`
6. **🌐 Navigace:** Otevření stránky `register_page` — *(1. Registrace)*
   `register_page.open()`
7. **▶️ Krok:** Vyvolání akce `register_page.register(new_user['name'], new_user['email'], new_user['password'], new_user['password'])`
   `register_page.register(new_user["name"], new_user["email"], new_user["password"], new_user["password"])`
8. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL)
   `expect(page).to_have_url(home_page.URL, timeout=10000)`
9. **🚪 Odhlášení:** Odhlášení uživatele z portálu — *(2. Odhlášení přes sdílený helper (DRY))*
   `logout_user(page)`
10. **🌐 Navigace:** Otevření stránky `login_page` — *(3. Přihlášení přes Enter)*
   `login_page.open()`
11. **✍️ Vstup:** Vyplnění pole `email` hodnotou new_user['email']
   `login_page.fill_email(new_user["email"])`
12. **✍️ Vstup:** Vyplnění pole `password` hodnotou new_user['password']
   `login_page.fill_password(new_user["password"])`
13. **⌨️ Klávesa:** Stisk klávesy 'Enter' v rámci `login_page.password_input`
   `login_page.password_input.press("Enter")`
14. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL) — *(4. Ověření)*
   `expect(page).to_have_url(courses_page.URL, timeout=10000)`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.logout_button` na stránce
   `expect(courses_page.logout_button).to_be_visible()`

<a id="tc-02-auth-negativn-test-registrace-pokus-o-registraci-s-ji-obsazen-m-e-mailem"></a>
#### `TC-02-AUTH`: Negativní test registrace – pokus o registraci s již obsazeným e-mailem.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc02_auth_registration_duplicate_email()` |
| **Testovací třída** | `TestRegistration` |
| **Zdrojový soubor** | [`tests/auth/test_register.py:142`](tests/auth/test_register.py#L142) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page`
   `register_page = RegisterPage(page)`
2. **🌐 Navigace:** Otevření stránky `register_page`
   `register_page.open()`
3. **▶️ Krok:** Vyvolání akce `register_page.register()`
   `register_page.register( name="Duplicitni Lektor", email=lecturer_user["email"], password="PlatneHeslo123", password_again="PlatneHeslo123" )`
4. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: register_page.URL)
   `expect(page).to_have_url(register_page.URL)`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.email_error` na stránce
   `expect(register_page.email_error).to_be_visible()`
6. **🔍 Kontrola:** Ověření přesného textu prvku `register_page.email_error` (očekáváno: 'The email has already been taken.')
   `expect(register_page.email_error).to_have_text("The email has already been taken.")`

<a id="tc-03-auth-negativn-test-registrace-neshoda-hesel-a-pr-zdn-potvrzen"></a>
#### `TC-03-AUTH`: Negativní test registrace – neshoda hesel a prázdné potvrzení.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc03_auth_registration_password_mismatch_and_empty_confirmation()` |
| **Testovací třída** | `TestRegistration` |
| **Zdrojový soubor** | [`tests/auth/test_register.py:82`](tests/auth/test_register.py#L82) |
| **Pytest Markery** | `@auth`, `@regression`, `@parametrize` |
| **Data-driven varianty** | Parametry: `'password_again_value, scenario_id'`, Scénáře: `['different-password', 'empty-password-again']` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page`
   `register_page = RegisterPage(page)`
2. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_email()` -> `test_email`
   `test_email = generate_random_email(prefix=f"mismatch_{scenario_id}")`
3. **🌐 Navigace:** Otevření stránky `register_page`
   `register_page.open()`
4. **▶️ Krok:** Vyvolání akce `register_page.register()`
   `register_page.register( name="Test Potvrzeni Hesla", email=test_email, password="HesloPrvni123", password_again=password_again_value )`
5. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: register_page.URL)
   `expect(page).to_have_url(register_page.URL)`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.password_error` na stránce
   `expect(register_page.password_error).to_be_visible()`
7. **🔍 Kontrola:** Ověření přesného textu prvku `register_page.password_error` (očekáváno: 'The password field confirmation does not match.')
   `expect(register_page.password_error).to_have_text("The password field confirmation does not match.")`

<a id="tc-04-auth-validace-povinn-ch-pol-p-i-odesl-n-pr-zdn-ho-formul-e"></a>
#### `TC-04-AUTH`: Validace povinných polí při odeslání prázdného formuláře.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc04_auth_registration_required_fields_validation()` |
| **Testovací třída** | `TestRegistration` |
| **Zdrojový soubor** | [`tests/auth/test_register.py:57`](tests/auth/test_register.py#L57) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page`
   `register_page = RegisterPage(page)`
2. **🌐 Navigace:** Otevření stránky `register_page`
   `register_page.open()`
3. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `register_page_register`
   `register_page.click_register()`
4. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: register_page.URL)
   `expect(page).to_have_url(register_page.URL)`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.name_error` na stránce
   `expect(register_page.name_error).to_be_visible()`
6. **🔍 Kontrola:** Ověření přesného textu prvku `register_page.name_error` (očekáváno: 'The name field is required.')
   `expect(register_page.name_error).to_have_text("The name field is required.")`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.email_error` na stránce
   `expect(register_page.email_error).to_be_visible()`
8. **🔍 Kontrola:** Ověření přesného textu prvku `register_page.email_error` (očekáváno: 'The email field is required.')
   `expect(register_page.email_error).to_have_text("The email field is required.")`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.password_error` na stránce
   `expect(register_page.password_error).to_be_visible()`
10. **🔍 Kontrola:** Ověření přesného textu prvku `register_page.password_error` (očekáváno: 'The password field is required.')
   `expect(register_page.password_error).to_have_text("The password field is required.")`

<a id="tc-04-auth-negativn-test-registrace-heslo-krat-ne-8-znak"></a>
#### `TC-04-AUTH`: Negativní test registrace – heslo kratší než 8 znaků.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc04_auth_registration_short_password()` |
| **Testovací třída** | `TestRegistration` |
| **Zdrojový soubor** | [`tests/auth/test_register.py:102`](tests/auth/test_register.py#L102) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page`
   `register_page = RegisterPage(page)`
2. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_email()` -> `test_email`
   `test_email = generate_random_email(prefix="short")`
3. **🌐 Navigace:** Otevření stránky `register_page`
   `register_page.open()`
4. **▶️ Krok:** Vyvolání akce `register_page.register()`
   `register_page.register( name="Kratke Heslo", email=test_email, password="12345", password_again="12345" )`
5. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: register_page.URL)
   `expect(page).to_have_url(register_page.URL)`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.password_error` na stránce
   `expect(register_page.password_error).to_be_visible()`
7. **🔍 Kontrola:** Ověření přesného textu prvku `register_page.password_error` (očekáváno: 'The password field must be at least 8 characters.')
   `expect(register_page.password_error).to_have_text("The password field must be at least 8 characters.")`

<a id="tc-04-auth-negativn-test-registrace-neplatn-form-t-e-mailov-adresy"></a>
#### `TC-04-AUTH`: Negativní test registrace – neplatný formát e-mailové adresy.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc04_auth_registration_invalid_email_format()` |
| **Testovací třída** | `TestRegistration` |
| **Zdrojový soubor** | [`tests/auth/test_register.py:120`](tests/auth/test_register.py#L120) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page`
   `register_page = RegisterPage(page)`
2. **🌐 Navigace:** Otevření stránky `register_page`
   `register_page.open()`
3. **▶️ Krok:** Vyvolání akce `register_page.register()` — *(Pokus o odeslání registrace s e-mailem bez zavináče a domény)*
   `register_page.register( name="Neplatny Email", email="neplatny_email_bez_zavinace", password="PlatneHeslo123", password_again="PlatneHeslo123" )`
4. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: register_page.URL) — *(Formulář se neodešle (zůstává na URL registrace))*
   `expect(page).to_have_url(register_page.URL)`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.register_button` na stránce
   `expect(register_page.register_button).to_be_visible()`
6. **🔍 Kontrola:** Ověření HTML atributu prvku `register_page.email_input` ('type', 'email') — *(Ověření klientské HTML5 validace pole typu email)*
   `expect(register_page.email_input).to_have_attribute("type", "email")`
7. **⚙️ Příprava:** Nastavení lokální proměnné `is_valid` = `register_page.email_input.evaluate('el => el.checkValidity()')`
   `is_valid = register_page.email_input.evaluate("el => el.checkValidity()")`
8. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert is_valid is False`
   `assert is_valid is False`

<a id="tc-05-auth-normalizace-e-mailu-o-ez-n-mezer-case-insensitive"></a>
#### `TC-05-AUTH`: Normalizace e-mailu (ořezání mezer, case-insensitive).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc05_auth_email_normalization_on_registration()` |
| **Testovací třída** | `TestRegistration` |
| **Zdrojový soubor** | [`tests/auth/test_register.py:187`](tests/auth/test_register.py#L187) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `register_page = RegisterPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
4. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
5. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_user()` -> `base_user`
   `base_user = generate_random_user(name_prefix="Normalizace User")`
6. **⚙️ Příprava:** Nastavení lokální proměnné `clean_email` = `base_user['email'].lower()`
   `clean_email = base_user["email"].lower()`
7. **⚙️ Příprava:** Nastavení lokální proměnné `padded_email` = `...`
   `padded_email = f"  {clean_email.upper()}  "`
8. **🌐 Navigace:** Otevření stránky `register_page` — *(===================================================================== | 2. ACT | ===================================================================== | 1. Registrace s mezerami a velkými písmeny)*
   `register_page.open()`
9. **▶️ Krok:** Vyvolání akce `register_page.register()`
   `register_page.register( name=base_user["name"], email=padded_email, password=base_user["password"], password_again=base_user["password"] )`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL)
   `expect(page).to_have_url(home_page.URL, timeout=10000)`
11. **🚪 Odhlášení:** Odhlášení uživatele z portálu — *(2. Odhlášení)*
   `logout_user(page)`
12. **🌐 Navigace:** Otevření stránky `login_page` — *(3. Přihlášení s čistým malým e-mailem bez mezer)*
   `login_page.open()`
13. **🔑 Autentizace:** Provedení přihlášení uživatele (clean_email, base_user['password'])
   `login_page.login(clean_email, base_user["password"])`
14. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL) — *(===================================================================== | 3. ASSERT | =====================================================================)*
   `expect(page).to_have_url(courses_page.URL, timeout=10000)`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.logout_button` na stránce
   `expect(courses_page.logout_button).to_be_visible()`

<a id="tc-06-auth-ov-en-sp-n-ho-p-ihl-en-u-ivatele-happy-path-a-jeho-varianty"></a>
#### `TC-06-AUTH`: Ověření úspěšného přihlášení uživatele (Happy Path a jeho varianty).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc06_auth_successful_login_variants()` |
| **Testovací třída** | `TestLogin` |
| **Zdrojový soubor** | [`tests/auth/test_login.py:42`](tests/auth/test_login.py#L42) |
| **Pytest Markery** | `@auth`, `@smoke`, `@parametrize` |
| **Data-driven varianty** | Parametry: `'email_transformer, submit_method, test_id'`, Scénáře: `['standard-click', 'enter-key', 'uppercase-email', ...]` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.heading` na stránce
   `expect(login_page.heading).to_be_visible()`
5. **🔍 Kontrola:** Ověření přesného textu prvku `login_page.heading` (očekáváno: 'Přihlášení')
   `expect(login_page.heading).to_have_text("Přihlášení")`
6. **⚙️ Příprava:** Nastavení lokální proměnné `email_to_use` = `email_transformer(test_user['email'])`
   `email_to_use = email_transformer(test_user["email"])`
7. **✍️ Vstup:** Vyplnění pole `email` hodnotou email_to_use
   `login_page.fill_email(email_to_use)`
8. **✍️ Vstup:** Vyplnění pole `password` hodnotou test_user['password']
   `login_page.fill_password(test_user["password"])`
9. **🔀 Větvení:** Podmíněná větev: pokud platí `submit_method ...`
   `if submit_method ...:`
  1. **⌨️ Klávesa:** Stisk klávesy 'Enter' v rámci `login_page.password_input`
     `login_page.password_input.press("Enter")`
   *Jinak:*
  1. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `login_page_login`
     `login_page.click_login()`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL, timeout=10000)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.logout_button` na stránce
   `expect(courses_page.logout_button).to_be_visible(timeout=5000)`
12. **🔍 Kontrola:** Ověření přesného textu prvku `courses_page.logout_button` (očekáváno: 'Odhlásit se')
   `expect(courses_page.logout_button).to_have_text("Odhlásit se")`

<a id="tc-06-auth-kontrola-metadat-str-nky-title-a-bezpe-nostn-ho-maskov-n-hesla"></a>
#### `TC-06-AUTH`: Kontrola metadat stránky (<title>) a bezpečnostního maskování hesla.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc06_auth_title_and_password_masking()` |
| **Testovací třída** | `TestLogin` |
| **Zdrojový soubor** | [`tests/auth/test_login.py:148`](tests/auth/test_login.py#L148) |
| **Pytest Markery** | `@auth`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
2. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
3. **🔍 Kontrola:** Ověření titulku webové stránky `<title>` (očekáváno: 'Testování - přihlášení')
   `expect(page).to_have_title("Testování - přihlášení")`
4. **🔍 Kontrola:** Ověření HTML atributu prvku `login_page.password_input` ('type', 'password')
   `expect(login_page.password_input).to_have_attribute("type", "password")`

<a id="tc-06-auth-kontrola-v-choz-ho-stavu-ui-prvk-p-ihla-ovac-ho-formul-e"></a>
#### `TC-06-AUTH`: Kontrola výchozího stavu UI prvků přihlašovacího formuláře.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc06_auth_form_ui_elements_state()` |
| **Testovací třída** | `TestLogin` |
| **Zdrojový soubor** | [`tests/auth/test_login.py:157`](tests/auth/test_login.py#L157) |
| **Pytest Markery** | `@auth`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
2. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
3. **🔍 Kontrola:** Ověření HTML atributu prvku `login_page.email_input` ('placeholder', 'Email')
   `expect(login_page.email_input).to_have_attribute("placeholder", "Email")`
4. **🔍 Kontrola:** Ověření, že prvek `login_page.email_input` je aktivní a povolený (enabled)
   `expect(login_page.email_input).to_be_enabled()`
5. **🔍 Kontrola:** Ověření, že prvek `login_page.password_input` je aktivní a povolený (enabled)
   `expect(login_page.password_input).to_be_enabled()`
6. **🔍 Kontrola:** Ověření přesného textu prvku `login_page.login_button` (očekáváno: 'Přihlásit')
   `expect(login_page.login_button).to_have_text("Přihlásit")`
7. **🔍 Kontrola:** Ověření, že prvek `login_page.login_button` je aktivní a povolený (enabled)
   `expect(login_page.login_button).to_be_enabled()`

<a id="tc-07-auth-negativn-a-valida-n-test-pro-chybn-i-ne-pln-p-ihla-ovac-daje"></a>
#### `TC-07-AUTH`: Negativní a validační test pro chybné či neúplné přihlašovací údaje.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc07_auth_invalid_and_incomplete_login_credentials()` |
| **Testovací třída** | `TestLogin` |
| **Zdrojový soubor** | [`tests/auth/test_login.py:107`](tests/auth/test_login.py#L107) |
| **Pytest Markery** | `@auth`, `@smoke`, `@parametrize` |
| **Data-driven varianty** | Parametry: `'email, password, error_field, expected_error_text'`, Scénáře: `['invalid-password', 'non-existent-user', 'empty-password-required', ...]` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
2. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
3. **✍️ Vstup:** Vyplnění pole `email` hodnotou email
   `login_page.fill_email(email)`
4. **✍️ Vstup:** Vyplnění pole `password` hodnotou password
   `login_page.fill_password(password)`
5. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `login_page_login`
   `login_page.click_login()`
6. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL)
   `expect(page).to_have_url(login_page.URL)`
7. **⚙️ Příprava:** Nastavení lokální proměnné `error_locator` = `getattr(login_page, error_field)`
   `error_locator = getattr(login_page, error_field)`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `error_locator` na stránce
   `expect(error_locator).to_be_visible(timeout=5000)`
9. **🔍 Kontrola:** Ověření přesného textu prvku `error_locator` (očekáváno: expected_error_text)
   `expect(error_locator).to_have_text(expected_error_text)`

<a id="tc-08-auth-data-driven-ov-en-zamezen-odesl-n-p-i-neplatn-ch-form-tech-e-mailu-ze-souboru-data-invalid-emails-json"></a>
#### `TC-08-AUTH`: Data-driven ověření zamezení odeslání při neplatných formátech e-mailu (ze souboru data/invalid_emails.json).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc08_auth_invalid_email_format_validation()` |
| **Testovací třída** | `TestLogin` |
| **Zdrojový soubor** | [`tests/auth/test_login.py:129`](tests/auth/test_login.py#L129) |
| **Pytest Markery** | `@auth`, `@regression`, `@parametrize` |
| **Data-driven varianty** | Parametry: `'item'`, Scénáře: `...` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
2. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
3. **✍️ Vstup:** Vyplnění pole `email` hodnotou item['email']
   `login_page.fill_email(item["email"])`
4. **✍️ Vstup:** Vyplnění pole `password` hodnotou 'PlatneHeslo123'
   `login_page.fill_password("PlatneHeslo123")`
5. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `login_page_login`
   `login_page.click_login()`
6. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL) — *(Uživatel musí zůstat nepřihlášen na přihlašovací stránce (formulář se neodešle / přihlášení neproběhne))*
   `expect(page).to_have_url(login_page.URL)`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.login_button` na stránce
   `expect(login_page.login_button).to_be_visible()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.navbar.login_link` na stránce
   `expect(login_page.navbar.login_link).to_be_visible()`

<a id="tc-10-auth-navigace-kl-vesnic-tab-enter-ve-formul-i"></a>
#### `TC-10-AUTH`: Navigace klávesnicí (Tab + Enter) ve formuláři.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc10_auth_keyboard_navigation_tab_and_enter()` |
| **Testovací třída** | `TestLogin` |
| **Zdrojový soubor** | [`tests/auth/test_login.py:256`](tests/auth/test_login.py#L256) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `login_page = LoginPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
4. **▶️ Krok:** Vyvolání akce `login_page.email_input.focus()` — *(===================================================================== | 2. ACT | ===================================================================== | 1. Zafokusovat e-mail a zadat text)*
   `login_page.email_input.focus()`
5. **✍️ Vstup:** Simulace psaní na klávesnici: test_user['email']
   `page.keyboard.type(test_user["email"])`
6. **⌨️ Klávesa:** Stisk klávesy 'Tab' v rámci `page.keyboard` — *(2. Stisknout Tab pro přechod na heslo)*
   `page.keyboard.press("Tab")`
7. **🔍 Kontrola:** Ověření fokusu na poli / prvku `login_page.password_input`
   `expect(login_page.password_input).to_be_focused()`
8. **✍️ Vstup:** Simulace psaní na klávesnici: test_user['password'] — *(3. Napsat heslo a odeslat klávesou Enter)*
   `page.keyboard.type(test_user["password"])`
9. **⌨️ Klávesa:** Stisk klávesy 'Enter' v rámci `page.keyboard`
   `page.keyboard.press("Enter")`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL) — *(===================================================================== | 3. ASSERT | =====================================================================)*
   `expect(page).to_have_url(courses_page.URL, timeout=10000)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.logout_button` na stránce
   `expect(courses_page.logout_button).to_be_visible()`

<a id="tc-11-auth-e2e-test-kompletn-ho-ivotn-ho-cyklu-login-logout"></a>
#### `TC-11-AUTH`: E2E test kompletního životního cyklu (Login -> Logout).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc11_auth_login_and_logout_lifecycle()` |
| **Testovací třída** | `TestLogoutAndSession` |
| **Zdrojový soubor** | [`tests/auth/test_logout.py:23`](tests/auth/test_logout.py#L23) |
| **Pytest Markery** | `@auth`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_user(page, test_user['email'], ...)` -> `courses_page` — *(1. Přihlášení přes sdílený helper (DRY princip))*
   `courses_page = login_user(page, test_user["email"], test_user["password"])`
2. **🚪 Odhlášení:** Odhlášení uživatele z portálu — *(2. Odhlášení)*
   `courses_page.logout()`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.login_link` na stránce — *(3. Ověření ukončení relace (nejprve pozitivní indikátor ustálení nového stavu))*
   `expect(courses_page.login_link).to_be_visible()`
4. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `courses_page.logout_button`
   `expect(courses_page.logout_button).not_to_be_visible()`

<a id="tc-12-auth-odesl-n-po-adavku-na-obnovu-zapomenut-ho-hesla-p-mo-p-es-page-object-dry-princip"></a>
#### `TC-12-AUTH`: Odeslání požadavku na obnovu zapomenutého hesla přímo přes Page Object (DRY princip).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc12_auth_forgot_password_request_submission()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:26`](tests/auth/test_password_reset.py#L26) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ForgotPasswordPage(page)` do proměnné `forgot_password_page`
   `forgot_password_page = ForgotPasswordPage(page)`
2. **🌐 Navigace:** Otevření stránky `forgot_password_page`
   `forgot_password_page.open()`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `forgot_password_page.info_text` na stránce
   `expect(forgot_password_page.info_text).to_be_visible()`
4. **🔍 Kontrola:** Ověření, že text prvku `forgot_password_page.info_text` obsahuje 'Zapoměli jste své heslo?'
   `expect(forgot_password_page.info_text).to_contain_text("Zapoměli jste své heslo?")`
5. **▶️ Krok:** Vyvolání akce `forgot_password_page.request_password_reset(lecturer_user['email'])`
   `forgot_password_page.request_password_reset(lecturer_user["email"])`
6. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: forgot_password_page.URL)
   `expect(page).to_have_url(forgot_password_page.URL)`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `forgot_password_page.submit_button` na stránce
   `expect(forgot_password_page.submit_button).to_be_visible()`

<a id="tc-13-auth-dost-o-reset-s-neplatn-m-pr-zdn-m-e-mailem"></a>
#### `TC-13-AUTH`: Žádost o reset s neplatným / prázdným e-mailem.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc13_auth_forgot_password_invalid_or_empty_email_validation()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:40`](tests/auth/test_password_reset.py#L40) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ForgotPasswordPage(page)` do proměnné `forgot_password_page`
   `forgot_password_page = ForgotPasswordPage(page)`
2. **🌐 Navigace:** Otevření stránky `forgot_password_page`
   `forgot_password_page.open()`
3. **▶️ Krok:** Vyvolání akce `forgot_password_page.submit()` — *(1. Prázdný e-mail)*
   `forgot_password_page.submit()`
4. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: forgot_password_page.URL)
   `expect(page).to_have_url(forgot_password_page.URL)`
5. **✍️ Vstup:** Vyplnění pole `email` hodnotou 'neplatny-email-bez-zavinace' — *(2. Neplatný formát e-mailu)*
   `forgot_password_page.fill_email("neplatny-email-bez-zavinace")`
6. **▶️ Krok:** Vyvolání akce `forgot_password_page.submit()`
   `forgot_password_page.submit()`
7. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: forgot_password_page.URL)
   `expect(page).to_have_url(forgot_password_page.URL)`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `forgot_password_page.submit_button` na stránce
   `expect(forgot_password_page.submit_button).to_be_visible()`

<a id="tc-14-auth-sp-n-zm-na-hesla-pomoc-platn-ho-tokenu"></a>
#### `TC-14-AUTH`: Úspěšná změna hesla pomocí platného tokenu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc14_auth_successful_password_reset_with_valid_token()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:60`](tests/auth/test_password_reset.py#L60) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ResetPasswordPage(page)` do proměnné `reset_page`
   `reset_page = ResetPasswordPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
3. **🌐 Navigace:** Otevření stránky `reset_page` — *(Otevření stránky resetu s platným tokenem)*
   `reset_page.open(token="valid_sample_token_xyz123", email="tester@kitner.cz")`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `reset_page.password_input` na stránce — *(Ověření zobrazení formuláře pro zadání nového hesla)*
   `expect(reset_page.password_input).to_be_visible()`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `reset_page.password_again_input` na stránce
   `expect(reset_page.password_again_input).to_be_visible()`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `reset_page.submit_button` na stránce
   `expect(reset_page.submit_button).to_be_visible()`
7. **▶️ Krok:** Vyvolání akce `reset_page.reset_password()` — *(Odeslání nového hesla)*
   `reset_page.reset_password(password="NoveBezpecneHeslo123!", password_again="NoveBezpecneHeslo123!")`
8. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL) — *(Ověření přesměrování na login s potvrzením)*
   `expect(page).to_have_url(login_page.URL, timeout=10000)`

<a id="tc-15-auth-pokus-o-zm-nu-hesla-s-neplatn-m-nebo-expirovan-m-tokenem"></a>
#### `TC-15-AUTH`: Pokus o změnu hesla s neplatným nebo expirovaným tokenem.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc15_auth_password_reset_invalid_or_expired_token()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:80`](tests/auth/test_password_reset.py#L80) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ResetPasswordPage(page)` do proměnné `reset_page`
   `reset_page = ResetPasswordPage(page)`
2. **🌐 Navigace:** Otevření stránky `reset_page` — *(Otevření stránky resetu s neplatným tokenem)*
   `reset_page.open(token="neplatny_nebo_expirovany_token_404", email="tester@kitner.cz")`
3. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `reset_page.form` — *(Systém musí zamezit přístupu k formuláři změny hesla)*
   `expect(reset_page.form).not_to_be_visible()`
4. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `reset_page.password_input`
   `expect(reset_page.password_input).not_to_be_visible()`

<a id="tc-16-auth-zm-na-hesla-s-neshodn-m-potvrzen-m-nov-ho-hesla"></a>
#### `TC-16-AUTH`: Změna hesla s neshodným potvrzením nového hesla.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc16_auth_password_reset_mismatched_confirmation()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:92`](tests/auth/test_password_reset.py#L92) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ResetPasswordPage(page)` do proměnné `reset_page`
   `reset_page = ResetPasswordPage(page)`
2. **🌐 Navigace:** Otevření stránky `reset_page`
   `reset_page.open(token="valid_sample_token_xyz123", email="tester@kitner.cz")`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `reset_page.password_input` na stránce
   `expect(reset_page.password_input).to_be_visible()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `reset_page.password_again_input` na stránce
   `expect(reset_page.password_again_input).to_be_visible()`
5. **▶️ Krok:** Vyvolání akce `reset_page.reset_password()`
   `reset_page.reset_password(password="PrvniHeslo123!", password_again="DruheOdlišneHeslo456!")`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `reset_page.password_error` na stránce
   `expect(reset_page.password_error).to_be_visible()`

<a id="tc-16-auth-zm-na-hesla-s-heslem-nespl-uj-c-m-minim-ln-d-lku-8-znak"></a>
#### `TC-16-AUTH`: Změna hesla s heslem nesplňujícím minimální délku 8 znaků.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc16_auth_password_reset_short_password()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:104`](tests/auth/test_password_reset.py#L104) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ResetPasswordPage(page)` do proměnné `reset_page`
   `reset_page = ResetPasswordPage(page)`
2. **🌐 Navigace:** Otevření stránky `reset_page`
   `reset_page.open(token="valid_sample_token_xyz123", email="tester@kitner.cz")`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `reset_page.password_input` na stránce
   `expect(reset_page.password_input).to_be_visible()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `reset_page.password_again_input` na stránce
   `expect(reset_page.password_again_input).to_be_visible()`
5. **▶️ Krok:** Vyvolání akce `reset_page.reset_password()`
   `reset_page.reset_password(password="12345", password_again="12345")`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `reset_page.password_error` na stránce
   `expect(reset_page.password_error).to_be_visible()`

<a id="tc-17-auth-sp-n-ov-en-e-mailu-p-es-platn-odkaz"></a>
#### `TC-17-AUTH`: Úspěšné ověření e-mailu přes platný odkaz.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc17_auth_email_verification_success()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:120`](tests/auth/test_password_reset.py#L120) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `EmailVerificationPage(page)` do proměnné `verify_page`
   `verify_page = EmailVerificationPage(page)`
2. **▶️ Krok:** Vyvolání akce `verify_page.open_verification_link()`
   `verify_page.open_verification_link(token="platny_verifikacni_token_123")`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `verify_page.container` na stránce — *(Ověření zobrazení potvrzující zprávy o úspěšném ověření (nejen prázdného kontejneru))*
   `expect(verify_page.container).to_be_visible()`
4. **🔍 Kontrola:** Ověření, že text prvku `verify_page.container` obsahuje re.compile('ověř|úspěš|potvrz', re.IGNORECASE)
   `expect(verify_page.container).to_contain_text(re.compile(r"ověř|úspěš|potvrz", re.IGNORECASE))`

<a id="tc-18-auth-pokus-o-ov-en-e-mailu-s-neplatn-m-odkazem"></a>
#### `TC-18-AUTH`: Pokus o ověření e-mailu s neplatným odkazem.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc18_auth_email_verification_invalid_link()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:130`](tests/auth/test_password_reset.py#L130) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `EmailVerificationPage(page)` do proměnné `verify_page`
   `verify_page = EmailVerificationPage(page)`
2. **▶️ Krok:** Vyvolání akce `verify_page.open_verification_link()`
   `verify_page.open_verification_link(token="neplatny_token_xyz")`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `verify_page.container` na stránce — *(Ověření zamítnutí a zobrazení chybové informace o neplatném odkazu)*
   `expect(verify_page.container).to_be_visible()`
4. **🔍 Kontrola:** Ověření, že text prvku `verify_page.container` obsahuje re.compile('neplatn|expiro|chyb', re.IGNORECASE)
   `expect(verify_page.container).to_contain_text(re.compile(r"neplatn|expiro|chyb", re.IGNORECASE))`

<a id="tc-19-auth-znovuzasl-n-ov-ovac-ho-e-mailu-a-asov-limit"></a>
#### `TC-19-AUTH`: Znovuzaslání ověřovacího e-mailu a časový limit.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc19_auth_resend_verification_email_rate_limit()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:140`](tests/auth/test_password_reset.py#L140) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `EmailVerificationPage(page)` do proměnné `verify_page`
   `verify_page = EmailVerificationPage(page)`
2. **▶️ Krok:** Vyvolání akce `verify_page.open_prompt()`
   `verify_page.open_prompt()`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `verify_page.container` na stránce — *(Ověření zobrazení výzvy a obsahu pro znovuzaslání ověřovacího e-mailu)*
   `expect(verify_page.container).to_be_visible()`
4. **🔍 Kontrola:** Ověření, že text prvku `verify_page.container` obsahuje re.compile('odeslat|ověř|e-mail', re.IGNORECASE)
   `expect(verify_page.container).to_contain_text(re.compile(r"odeslat|ověř|e-mail", re.IGNORECASE))`

<a id="tc-20-auth-do-asn-blokace-po-5-ne-sp-n-ch-pokusech-o-p-ihl-en"></a>
#### `TC-20-AUTH`: Dočasná blokace po 5 neúspěšných pokusech o přihlášení.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc20_auth_temporary_lockout_after_five_failed_logins()` |
| **Testovací třída** | `TestLogin` |
| **Zdrojový soubor** | [`tests/auth/test_login.py:173`](tests/auth/test_login.py#L173) |
| **Pytest Markery** | `@auth`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page` — *(===================================================================== | 1. ARRANGE (Příprava izolovaného uživatele a Page Objectů) | =====================================================================)*
   `login_page = LoginPage(page)`
2. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_user()` -> `user`
   `user = generate_random_user(name_prefix="RateLimit P1")`
3. **▶️ Krok:** Vyvolání akce `register_and_login_user(page, user)` — *(Registrace a odhlášení nového uživatele)*
   `register_and_login_user(page, user)`
4. **🚪 Odhlášení:** Odhlášení uživatele z portálu
   `logout_user(page)`
5. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
6. **⚙️ Příprava:** Nastavení lokální proměnné `invalid_password` = `'ChybneHeslo999!'`
   `invalid_password = "ChybneHeslo999!"`
7. **🔁 Cyklus:** Iterace kroků (`pro _ v range(5)`) — *(===================================================================== | 2. ACT (5 neúspěšných pokusů za sebou) | =====================================================================)*
   `for _ in range(5):`
  1. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user["email"], invalid_password)`
     `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user["email"], invalid_password)`
  2. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
     `expect(login_page.email_error).to_be_visible()`
8. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user["email"], invalid_password)` — *(6. pokus o přihlášení)*
   `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user["email"], invalid_password)`
9. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL) — *(===================================================================== | 3. ASSERT (3úrovňová validace: Routing + Session + Data State) | =====================================================================)*
   `expect(page).to_have_url(login_page.URL)`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
   `expect(login_page.email_error).to_be_visible()`
11. **🔍 Kontrola:** Ověření, že text prvku `login_page.email_error` obsahuje re.compile('Too many login attempts.*seconds', re.IGNORECASE)
   `expect(login_page.email_error).to_contain_text(re.compile(r"Too many login attempts.*seconds", re.IGNORECASE))`

<a id="tc-21-auth-vynulov-n-po-tadla-ne-sp-ch-po-sp-n-m-p-ihl-en"></a>
#### `TC-21-AUTH`: Vynulování počítadla neúspěchů po úspěšném přihlášení.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc21_auth_reset_failed_login_counter_on_success()` |
| **Testovací třída** | `TestLogin` |
| **Zdrojový soubor** | [`tests/auth/test_login.py:208`](tests/auth/test_login.py#L208) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page` — *(===================================================================== | 1. ARRANGE (Příprava izolovaného uživatele a Page Objectů) | =====================================================================)*
   `login_page = LoginPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_user()` -> `user`
   `user = generate_random_user(name_prefix="RateReset P2")`
4. **▶️ Krok:** Vyvolání akce `register_and_login_user(page, user)` — *(Registrace a odhlášení nového uživatele)*
   `register_and_login_user(page, user)`
5. **🚪 Odhlášení:** Odhlášení uživatele z portálu
   `logout_user(page)`
6. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
7. **⚙️ Příprava:** Nastavení lokální proměnné `invalid_password` = `'ChybneHeslo999!'`
   `invalid_password = "ChybneHeslo999!"`
8. **🔁 Cyklus:** Iterace kroků (`pro _ v range(3)`) — *(===================================================================== | 2. ACT (3 neúspěšné pokusy + úspěšné přihlášení + odhlášení + 3 neúspěchy) | =====================================================================)*
   `for _ in range(3):`
  1. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user["email"], invalid_password)`
     `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user["email"], invalid_password)`
  2. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
     `expect(login_page.email_error).to_be_visible()`
9. **🔑 Autentizace:** Provedení přihlášení uživatele (user['email'], user['password']) — *(Úspěšné přihlášení vynuluje počítadlo neúspěchů)*
   `login_page.login(user["email"], user["password"])`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL, timeout=10000)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.logout_button` na stránce
   `expect(courses_page.logout_button).to_be_visible()`
12. **🚪 Odhlášení:** Odhlášení uživatele z portálu — *(Odhlášení)*
   `courses_page.logout()`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.login_link` na stránce
   `expect(courses_page.login_link).to_be_visible()`
14. **🌐 Navigace:** Otevření stránky `login_page` — *(Další 3 neúspěšné pokusy (celkem 6 pokusů přerušených úspěchem))*
   `login_page.open()`
15. **🔁 Cyklus:** Iterace kroků (`pro _ v range(3)`)
   `for _ in range(3):`
  1. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user["email"], invalid_password)`
     `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user["email"], invalid_password)`
  2. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
     `expect(login_page.email_error).to_be_visible()`
16. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL) — *(===================================================================== | 3. ASSERT (Uživatel není zablokován po celkových 6 neúspěších) | =====================================================================)*
   `expect(page).to_have_url(login_page.URL)`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
   `expect(login_page.email_error).to_be_visible()`
18. **🔍 Kontrola:** Ověření, že text prvku `login_page.email_error` neobsahuje re.compile('Too many login attempts', re.IGNORECASE)
   `expect(login_page.email_error).not_to_contain_text(re.compile(r"Too many login attempts", re.IGNORECASE))`

<a id="tc-49-auth-vymaz-n-valida-n-ch-chyb-p-i-p-echodu-z-p-ihl-en-na-registraci"></a>
#### `TC-49-AUTH`: Vymazání validačních chyb při přechodu z přihlášení na registraci.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc49_auth_clear_validation_errors_when_navigating_from_login_to_register()` |
| **Testovací třída** | `TestRegistration` |
| **Zdrojový soubor** | [`tests/auth/test_register.py:228`](tests/auth/test_register.py#L228) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `login_page = LoginPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page`
   `register_page = RegisterPage(page)`
3. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
4. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `login_page_login` — *(===================================================================== | 2. ACT | ===================================================================== | Odeslání prázdného přihlašovacího formuláře pro vyvolání validačních chyb)*
   `login_page.click_login()`
5. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL)
   `expect(page).to_have_url(login_page.URL)`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
   `expect(login_page.email_error).to_be_visible()`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.password_error` na stránce
   `expect(login_page.password_error).to_be_visible()`
8. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `login_page_register_link` — *(Přechod na registrační stránku přes odkaz pod formulářem)*
   `login_page.click_register_link()`
9. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: register_page.URL) — *(===================================================================== | 3. ASSERT (Routing + Session + UI Feedback bez zbytkových chyb) | =====================================================================)*
   `expect(page).to_have_url(register_page.URL)`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.register_form` na stránce
   `expect(register_page.register_form).to_be_visible()`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.name_input` na stránce
   `expect(register_page.name_input).to_be_visible()`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.navbar.login_link` na stránce
   `expect(register_page.navbar.login_link).to_be_visible()`
13. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `register_page.name_error` — *(Předchozí validační chyby z přihlášení musí být vymazány)*
   `expect(register_page.name_error).not_to_be_visible()`
14. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `register_page.email_error`
   `expect(register_page.email_error).not_to_be_visible()`
15. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `register_page.password_error`
   `expect(register_page.password_error).not_to_be_visible()`

<a id="tc-50-auth-p-etrv-n-p-ihl-en-po-obnoven-str-nky-f5-reload"></a>
#### `TC-50-AUTH`: Přetrvání přihlášení po obnovení stránky (F5 / reload).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc50_auth_session_persists_after_page_reload()` |
| **Testovací třída** | `TestLogoutAndSession` |
| **Zdrojový soubor** | [`tests/auth/test_logout.py:36`](tests/auth/test_logout.py#L36) |
| **Pytest Markery** | `@auth`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_user(page, test_user['email'], ...)` -> `courses_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `courses_page = login_user(page, test_user["email"], test_user["password"])`
2. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
3. **🔄 Obnovení:** Obnovení aktuální stránky v prohlížeči (Reload / F5) — *(===================================================================== | 2. ACT (Obnovení katalogu, přechod do privátní sekce a druhé obnovení) | =====================================================================)*
   `page.reload()`
4. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL) — *(===================================================================== | 3. ASSERT (Routing + Session + UI dle role po prvním reloadu) | =====================================================================)*
   `expect(page).to_have_url(courses_page.URL)`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.my_courses_link` na stránce
   `expect(courses_page.navbar.my_courses_link).to_be_visible()`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.profile_link` na stránce
   `expect(courses_page.navbar.profile_link).to_be_visible()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.home_link` na stránce
   `expect(courses_page.navbar.home_link).to_be_visible()`
9. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `courses_page.navbar.login_link`
   `expect(courses_page.navbar.login_link).not_to_be_visible()`
10. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `courses_page.navbar_profile` — *(Přechod do privátní sekce (/profile) a opětovné obnovení stránky (F5))*
   `courses_page.navbar.click_profile()`
11. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: profile_page.URL)
   `expect(page).to_have_url(profile_page.URL)`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.heading` na stránce
   `expect(profile_page.heading).to_be_visible()`
13. **🔄 Obnovení:** Obnovení aktuální stránky v prohlížeči (Reload / F5)
   `page.reload()`
14. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: profile_page.URL) — *(Ověření zachování relace a dat uživatele i po reloadu privátní sekce)*
   `expect(page).to_have_url(profile_page.URL)`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.navbar.logout_button` na stránce
   `expect(profile_page.navbar.logout_button).to_be_visible()`
16. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.navbar.my_courses_link` na stránce
   `expect(profile_page.navbar.my_courses_link).to_be_visible()`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.navbar.profile_link` na stránce
   `expect(profile_page.navbar.profile_link).to_be_visible()`
18. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `profile_page.navbar.login_link`
   `expect(profile_page.navbar.login_link).not_to_be_visible()`
19. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.heading` na stránce
   `expect(profile_page.heading).to_be_visible()`
20. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.email_input` (očekáváno: test_user['email'])
   `expect(profile_page.email_input).to_have_value(test_user["email"])`

<a id="tc-51-auth-vymaz-n-valida-n-ch-chyb-p-i-p-echodu-z-registrace-na-p-ihl-en"></a>
#### `TC-51-AUTH`: Vymazání validačních chyb při přechodu z registrace na přihlášení.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc51_auth_clear_validation_errors_when_navigating_from_register_to_login()` |
| **Testovací třída** | `TestLogin` |
| **Zdrojový soubor** | [`tests/auth/test_login.py:287`](tests/auth/test_login.py#L287) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `register_page = RegisterPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
3. **🌐 Navigace:** Otevření stránky `register_page`
   `register_page.open()`
4. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `register_page_register` — *(===================================================================== | 2. ACT | ===================================================================== | Odeslání prázdného registračního formuláře pro vyvolání validačních chyb)*
   `register_page.click_register()`
5. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: register_page.URL)
   `expect(page).to_have_url(register_page.URL)`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.name_error` na stránce
   `expect(register_page.name_error).to_be_visible()`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.email_error` na stránce
   `expect(register_page.email_error).to_be_visible()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.password_error` na stránce
   `expect(register_page.password_error).to_be_visible()`
9. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `register_page_login_link` — *(Přechod na přihlašovací stránku přes odkaz pod formulářem)*
   `register_page.click_login_link()`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL) — *(===================================================================== | 3. ASSERT (Routing + Session + UI Feedback bez zbytkových chyb) | =====================================================================)*
   `expect(page).to_have_url(login_page.URL)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.heading` na stránce
   `expect(login_page.heading).to_be_visible()`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.login_button` na stránce
   `expect(login_page.login_button).to_be_visible()`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.navbar.login_link` na stránce
   `expect(login_page.navbar.login_link).to_be_visible()`
14. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `login_page.email_error` — *(Předchozí validační chyby z registrace musí být vymazány)*
   `expect(login_page.email_error).not_to_be_visible()`
15. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `login_page.password_error`
   `expect(login_page.password_error).not_to_be_visible()`

<a id="tc-73-auth-hrani-n-d-lky-vstup-a-mezern-kov-hodnoty-p-i-registraci"></a>
#### `TC-73-AUTH`: Hraniční délky vstupů a mezerníkové hodnoty při registraci.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc73_auth_registration_boundary_lengths_and_whitespace()` |
| **Testovací třída** | `TestRegistration` |
| **Zdrojový soubor** | [`tests/auth/test_register.py:263`](tests/auth/test_register.py#L263) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `register_page = RegisterPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
3. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_user()` -> `new_user`
   `new_user = generate_random_user(name_prefix="BVA Student")`
4. **🌐 Navigace:** Otevření stránky `register_page`
   `register_page.open()`
5. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/register" in r.url and r.request.method == "POST") as ws_resp: register_page.register( name="   ", email="   ", password="        ", password_again="        ", )` — *(===================================================================== | 2. ACT & ASSERT – Krok 1: Řetězce složené pouze z mezer | =====================================================================)*
   `with page.expect_response(lambda r: "/register" in r.url and r.request.method == "POST") as ws_resp: register_page.register( name="   ", email="   ", password="        ", password_again="        ", )`
6. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert ws_resp.value.status == 422, f"Očekáván HTTP 422 pro mezerníkové vstupy, získán {ws_resp.value.status}"` (Očekáváno: ...)
   `assert ws_resp.value.status == 422, f"Očekáván HTTP 422 pro mezerníkové vstupy, získán {ws_resp.value.status}"`
7. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: register_page.URL)
   `expect(page).to_have_url(register_page.URL)`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.name_error` na stránce
   `expect(register_page.name_error).to_be_visible()`
9. **🔍 Kontrola:** Ověření přesného textu prvku `register_page.name_error` (očekáváno: 'The name field is required.')
   `expect(register_page.name_error).to_have_text("The name field is required.")`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.email_error` na stránce
   `expect(register_page.email_error).to_be_visible()`
11. **🔍 Kontrola:** Ověření přesného textu prvku `register_page.email_error` (očekáváno: 'The email field is required.')
   `expect(register_page.email_error).to_have_text("The email field is required.")`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.password_error` na stránce
   `expect(register_page.password_error).to_be_visible()`
13. **🔍 Kontrola:** Ověření přesného textu prvku `register_page.password_error` (očekáváno: 'The password field is required.')
   `expect(register_page.password_error).to_have_text("The password field is required.")`
14. **⚙️ Příprava:** Nastavení lokální proměnné `long_name` = `...` — *(===================================================================== | 2. ACT & ASSERT – Krok 2: Překročení maximální délky (max + 1, 256+ znaků) | =====================================================================)*
   `long_name = "A" * 256`
15. **⚙️ Příprava:** Nastavení lokální proměnné `long_email` = `...`
   `long_email = f"{'a' * 250}@example.com"`
16. **⚙️ Příprava:** Nastavení lokální proměnné `long_password` = `...`
   `long_password = "P" * 256`
17. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/register" in r.url and r.request.method == "POST") as max_resp: register_page.register( name=long_name, email=long_email, password=long_password, password_again=long_password, )`
   `with page.expect_response(lambda r: "/register" in r.url and r.request.method == "POST") as max_resp: register_page.register( name=long_name, email=long_email, password=long_password, password_again=long_password, )`
18. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert max_resp.value.status < 500, f"Registrace nad max+1 způsobila chybu serveru HTTP {max_resp.value.status}"` (Očekáváno: ...)
   `assert max_resp.value.status < 500, f"Registrace nad max+1 způsobila chybu serveru HTTP {max_resp.value.status}"`
19. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: register_page.URL)
   `expect(page).to_have_url(register_page.URL)`
20. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.name_error` na stránce
   `expect(register_page.name_error).to_be_visible()`
21. **🔍 Kontrola:** Ověření, že text prvku `register_page.name_error` obsahuje re.compile('255|greater', re.IGNORECASE)
   `expect(register_page.name_error).to_contain_text(re.compile(r"255|greater", re.IGNORECASE))`
22. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.email_error` na stránce
   `expect(register_page.email_error).to_be_visible()`
23. **🔍 Kontrola:** Ověření, že text prvku `register_page.email_error` obsahuje re.compile('255|greater', re.IGNORECASE)
   `expect(register_page.email_error).to_contain_text(re.compile(r"255|greater", re.IGNORECASE))`
24. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.register_form` na stránce
   `expect(register_page.register_form).to_be_visible()`
25. **▶️ Krok:** Vyvolání akce `register_page.register()` — *(===================================================================== | 2. ACT & 3. ASSERT – Krok 3: Přesné min hesla (8 znaků, Heslo123) | =====================================================================)*
   `register_page.register( name=new_user["name"], email=new_user["email"], password="Heslo123", password_again="Heslo123", )`
26. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL)
   `expect(page).to_have_url(home_page.URL, timeout=10000)`
27. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.logout_button` na stránce
   `expect(home_page.navbar.logout_button).to_be_visible()`
28. **🔍 Kontrola:** Ověření, že text prvku `home_page.welcome_section` obsahuje new_user['name']
   `expect(home_page.welcome_section).to_contain_text(new_user["name"])`

<a id="tc-74-auth-neplatn-form-ty-e-mailu-a-speci-ln-html-znaky-ve-jm-nu-p-i-registraci"></a>
#### `TC-74-AUTH`: Neplatné formáty e-mailu a speciální/HTML znaky ve jménu při registraci.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc74_auth_registration_invalid_email_formats_and_xss_name()` |
| **Testovací třída** | `TestRegistration` |
| **Zdrojový soubor** | [`tests/auth/test_register.py:328`](tests/auth/test_register.py#L328) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `register_page = RegisterPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
3. **▶️ Krok:** Příkaz: `dialogs: list[str] = []`
   `dialogs: list[str] = []`
4. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (dialogs.append(d.message), d.dismiss()))`
5. **🌐 Navigace:** Otevření stránky `register_page`
   `register_page.open()`
6. **🔁 Cyklus:** Iterace kroků (`pro invalid_email v ['jan@', 'jan novak@example.com', 'jan@@example.com']`) — *(===================================================================== | 2. ACT & ASSERT – Krok 1a: Klientsky neplatné formáty e-mailu | =====================================================================)*
   `for invalid_email in ['jan@', 'jan novak@example.com', 'jan@@example.com']:`
  1. **▶️ Krok:** Vyvolání akce `register_page.register()`
     `register_page.register( name="Jan Novák", email=invalid_email, password="PlatneHeslo123", password_again="PlatneHeslo123", )`
  2. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: register_page.URL)
     `expect(page).to_have_url(register_page.URL)`
  3. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.register_button` na stránce
     `expect(register_page.register_button).to_be_visible()`
  4. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert register_page.is_email_valid_html5() is False, ( f"HTML5 validace měla odmítnout neplatný e-mail '{invalid_email}'" )` (Očekáváno: ...)
     `assert register_page.is_email_valid_html5() is False, ( f"HTML5 validace měla odmítnout neplatný e-mail '{invalid_email}'" )`
7. **⚙️ Příprava:** Nastavení lokální proměnné `xss_name` = `'Jan <script>alert(1)</script> Dvořák'` — *(===================================================================== | 2. ACT & ASSERT – Krok 2: XSS/HTML payload a diakritika ve jménu | =====================================================================)*
   `xss_name = "Jan <script>alert(1)</script> Dvořák"`
8. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_email()` -> `xss_email`
   `xss_email = generate_random_email(prefix="xss_name")`
9. **▶️ Krok:** Vyvolání akce `register_page.register()`
   `register_page.register( name=xss_name, email=xss_email, password="PlatneHeslo123", password_again="PlatneHeslo123", )`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL)
   `expect(page).to_have_url(home_page.URL, timeout=10000)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.logout_button` na stránce
   `expect(home_page.navbar.logout_button).to_be_visible()`
12. **🔍 Kontrola:** Ověření, že text prvku `home_page.welcome_section` obsahuje xss_name
   `expect(home_page.welcome_section).to_contain_text(xss_name)`
13. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert dialogs == [], f"XSS payload spustil JavaScript dialog: {dialogs}"` (Očekáváno: ...)
   `assert dialogs == [], f"XSS payload spustil JavaScript dialog: {dialogs}"`
14. **🚪 Odhlášení:** Odhlášení uživatele z portálu
   `logout_user(page)`
15. **🌐 Navigace:** Otevření stránky `register_page` — *(===================================================================== | 2. ACT & ASSERT – Krok 1b: Neplatný formát e-mailu bez TLD (jan@example) | =====================================================================)*
   `register_page.open()`
16. **⚙️ Příprava:** Nastavení lokální proměnné `email_without_tld` = `...`
   `email_without_tld = generate_random_email(prefix="jan").split("@")[0] + "@example"`
17. **▶️ Krok:** Vyvolání akce `register_page.register()`
   `register_page.register( name="Jan Novák", email=email_without_tld, password="PlatneHeslo123", password_again="PlatneHeslo123", )`
18. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: register_page.URL)
   `expect(page).to_have_url(register_page.URL)`
19. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.email_error` na stránce
   `expect(register_page.email_error).to_be_visible()`

<a id="tc-75-auth-idempotence-registrace-p-i-rychl-m-dvojkliku-na-odes-lac-tla-tko"></a>
#### `TC-75-AUTH`: Idempotence registrace při rychlém dvojkliku na odesílací tlačítko.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc75_auth_registration_double_click_idempotence()` |
| **Testovací třída** | `TestRegistration` |
| **Zdrojový soubor** | [`tests/auth/test_register.py:388`](tests/auth/test_register.py#L388) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `register_page = RegisterPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
4. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
5. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_user()` -> `new_user`
   `new_user = generate_random_user(name_prefix="Karel Dvojklik")`
6. **▶️ Krok:** Příkaz: `register_statuses: list[int] = []`
   `register_statuses: list[int] = []`
7. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda r: register_statuses.append(r.status) if "/register" in r.url and r.request.method == "POST" else None, )`
8. **🌐 Navigace:** Otevření stránky `register_page`
   `register_page.open()`
9. **✍️ Vstup:** Vyplnění pole `name` hodnotou new_user['name'] — *(===================================================================== | 2. ACT – Vyplnění formuláře a rychlý dvojklik na tlačítko registrace | =====================================================================)*
   `register_page.fill_name(new_user["name"])`
10. **✍️ Vstup:** Vyplnění pole `email` hodnotou new_user['email']
   `register_page.fill_email(new_user["email"])`
11. **✍️ Vstup:** Vyplnění pole `password` hodnotou new_user['password']
   `register_page.fill_password(new_user["password"])`
12. **✍️ Vstup:** Vyplnění pole `password_again` hodnotou new_user['password']
   `register_page.fill_password_again(new_user["password"])`
13. **▶️ Krok:** Vyvolání akce `register_page.double_click_register()`
   `register_page.double_click_register()`
14. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL) — *(===================================================================== | 3. ASSERT – Přesměrování, sezení, bez HTTP 500 a následné přihlášení | =====================================================================)*
   `expect(page).to_have_url(home_page.URL, timeout=10000)`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.logout_button` na stránce
   `expect(home_page.navbar.logout_button).to_be_visible()`
16. **🔍 Kontrola:** Ověření, že text prvku `home_page.welcome_section` obsahuje new_user['name']
   `expect(home_page.welcome_section).to_contain_text(new_user["name"])`
17. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert all(status < 500 for status in register_statuses), ( f"Rychlý dvojklik při registraci způsobil HTTP 5xx: {register_statuses}" )` (Očekáváno: ...)
   `assert all(status < 500 for status in register_statuses), ( f"Rychlý dvojklik při registraci způsobil HTTP 5xx: {register_statuses}" )`
18. **🚪 Odhlášení:** Odhlášení uživatele z portálu — *(Ověření, že novým účtem se lze po odhlášení korektně přihlásit)*
   `logout_user(page)`
19. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
20. **🔑 Autentizace:** Provedení přihlášení uživatele (new_user['email'], new_user['password'])
   `login_page.login(new_user["email"], new_user["password"])`
21. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL, timeout=10000)`
22. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`

<a id="tc-76-auth-hrani-n-d-lky-mezery-a-neplatn-form-ty-vstup-p-i-p-ihl-en"></a>
#### `TC-76-AUTH`: Hraniční délky, mezery a neplatné formáty vstupů při přihlášení.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc76_auth_login_boundary_lengths_whitespace_and_invalid_formats()` |
| **Testovací třída** | `TestLogin` |
| **Zdrojový soubor** | [`tests/auth/test_login.py:322`](tests/auth/test_login.py#L322) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `login_page = LoginPage(page)`
2. **▶️ Krok:** Příkaz: `dialogs: list[str] = []`
   `dialogs: list[str] = []`
3. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (dialogs.append(d.message), d.dismiss()))`
4. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
5. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST") as ws_resp: login_page.login("   ", "   ")` — *(===================================================================== | 2. ACT & ASSERT – Krok 1: Pouze mezery v obou polích | =====================================================================)*
   `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST") as ws_resp: login_page.login("   ", "   ")`
6. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert ws_resp.value.status == 422, f"Očekáván HTTP 422 pro mezery, získán {ws_resp.value.status}"` (Očekáváno: ...)
   `assert ws_resp.value.status == 422, f"Očekáván HTTP 422 pro mezery, získán {ws_resp.value.status}"`
7. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL)
   `expect(page).to_have_url(login_page.URL)`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
   `expect(login_page.email_error).to_be_visible()`
9. **🔍 Kontrola:** Ověření přesného textu prvku `login_page.email_error` (očekáváno: 'The email field is required.')
   `expect(login_page.email_error).to_have_text("The email field is required.")`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.password_error` na stránce
   `expect(login_page.password_error).to_be_visible()`
11. **🔍 Kontrola:** Ověření přesného textu prvku `login_page.password_error` (očekáváno: 'The password field is required.')
   `expect(login_page.password_error).to_have_text("The password field is required.")`
12. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(test_user["email"], "")` — *(===================================================================== | 2. ACT & ASSERT – Krok 2: Částečně prázdný formulář | =====================================================================)*
   `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(test_user["email"], "")`
13. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL)
   `expect(page).to_have_url(login_page.URL)`
14. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.password_error` na stránce
   `expect(login_page.password_error).to_be_visible()`
15. **🔍 Kontrola:** Ověření přesného textu prvku `login_page.password_error` (očekáváno: 'The password field is required.')
   `expect(login_page.password_error).to_have_text("The password field is required.")`
16. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login("", test_user["password"])`
   `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login("", test_user["password"])`
17. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL)
   `expect(page).to_have_url(login_page.URL)`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
   `expect(login_page.email_error).to_be_visible()`
19. **🔍 Kontrola:** Ověření přesného textu prvku `login_page.email_error` (očekáváno: 'The email field is required.')
   `expect(login_page.email_error).to_have_text("The email field is required.")`
20. **🔁 Cyklus:** Iterace kroků (`pro invalid_email v ['neplatny-email', 'user @example.com', '<script>@example.com']`) — *(===================================================================== | 2. ACT & ASSERT – Krok 3: Neplatné formáty e-mailu a extrémně dlouhé vstupy | =====================================================================)*
   `for invalid_email in ['neplatny-email', 'user @example.com', '<script>@example.com']:`
  1. **🔑 Autentizace:** Provedení přihlášení uživatele (invalid_email, 'PlatneHeslo123')
     `login_page.login(invalid_email, "PlatneHeslo123")`
  2. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL)
     `expect(page).to_have_url(login_page.URL)`
  3. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.login_button` na stránce
     `expect(login_page.login_button).to_be_visible()`
  4. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert login_page.is_email_valid_html5() is False, ( f"HTML5 validace měla odmítnout neplatný e-mail '{invalid_email}'" )` (Očekáváno: ...)
     `assert login_page.is_email_valid_html5() is False, ( f"HTML5 validace měla odmítnout neplatný e-mail '{invalid_email}'" )`
21. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert dialogs == [], f"Neplatný e-mail s XSS spustil dialog: {dialogs}"` (Očekáváno: ...)
   `assert dialogs == [], f"Neplatný e-mail s XSS spustil dialog: {dialogs}"`
22. **⚙️ Příprava:** Nastavení lokální proměnné `long_email` = `...`
   `long_email = f"{'a' * 300}@example.com"`
23. **⚙️ Příprava:** Nastavení lokální proměnné `long_password` = `...`
   `long_password = "x" * 300`
24. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST") as long_resp: login_page.login(long_email, long_password)`
   `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST") as long_resp: login_page.login(long_email, long_password)`
25. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert long_resp.value.status < 500, f"Extrémně dlouhý vstup způsobil HTTP {long_resp.value.status}"` (Očekáváno: ...)
   `assert long_resp.value.status < 500, f"Extrémně dlouhý vstup způsobil HTTP {long_resp.value.status}"`
26. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL)
   `expect(page).to_have_url(login_page.URL)`
27. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
   `expect(login_page.email_error).to_be_visible()`
28. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST") as padded_resp: login_page.login(test_user["email"], f" {test_user['password']} ")` — *(===================================================================== | 2. ACT & 3. ASSERT – Krok 4: Heslo obalené mezerami se neořezává | =====================================================================)*
   `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST") as padded_resp: login_page.login(test_user["email"], f" {test_user['password']} ")`
29. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert padded_resp.value.status == 422, ( f"Očekáván HTTP 422 pro heslo s mezerami, získán {padded_resp.value.status}" )` (Očekáváno: ...)
   `assert padded_resp.value.status == 422, ( f"Očekáván HTTP 422 pro heslo s mezerami, získán {padded_resp.value.status}" )`
30. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL)
   `expect(page).to_have_url(login_page.URL)`
31. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
   `expect(login_page.email_error).to_be_visible()`
32. **🔍 Kontrola:** Ověření, že text prvku `login_page.email_error` obsahuje re.compile('credentials|match', re.IGNORECASE)
   `expect(login_page.email_error).to_contain_text(re.compile(r"credentials|match", re.IGNORECASE))`

<a id="tc-77-auth-idempotence-p-ihl-en-p-i-rychl-m-dvojkliku-na-odes-lac-tla-tko"></a>
#### `TC-77-AUTH`: Idempotence přihlášení při rychlém dvojkliku na odesílací tlačítko.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc77_auth_login_double_click_idempotence()` |
| **Testovací třída** | `TestLogin` |
| **Zdrojový soubor** | [`tests/auth/test_login.py:394`](tests/auth/test_login.py#L394) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `login_page = LoginPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **▶️ Krok:** Příkaz: `login_statuses: list[int] = []`
   `login_statuses: list[int] = []`
4. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda r: login_statuses.append(r.status) if "/login" in r.url and r.request.method == "POST" else None, )`
5. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
6. **✍️ Vstup:** Vyplnění pole `email` hodnotou test_user['email'] — *(===================================================================== | 2. ACT – Vyplnění platných údajů a rychlý dvojklik na Přihlásit | =====================================================================)*
   `login_page.fill_email(test_user["email"])`
7. **✍️ Vstup:** Vyplnění pole `password` hodnotou test_user['password']
   `login_page.fill_password(test_user["password"])`
8. **▶️ Krok:** Vyvolání akce `login_page.double_click_login()`
   `login_page.double_click_login()`
9. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL) — *(===================================================================== | 3. ASSERT – Routing + Session + Privátní navigace bez CSRF/500 chyby | =====================================================================)*
   `expect(page).to_have_url(courses_page.URL, timeout=10000)`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.my_courses_link` na stránce
   `expect(courses_page.navbar.my_courses_link).to_be_visible()`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.profile_link` na stránce
   `expect(courses_page.navbar.profile_link).to_be_visible()`
13. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert all(status < 500 and status != 419 for status in login_statuses), ( f"Rychlý dvojklik při přihlášení vrátil chybový status: {login_statuses}" )` (Očekáváno: ...)
   `assert all(status < 500 and status != 419 for status in login_statuses), ( f"Rychlý dvojklik při přihlášení vrátil chybový status: {login_statuses}" )`

<a id="tc-78-auth-duplicitn-odhl-en-rychl-dvojklik-a-opakovan-odhl-en-ve-dvou-z-lo-k-ch"></a>
#### `TC-78-AUTH`: Duplicitní odhlášení (rychlý dvojklik a opakované odhlášení ve dvou záložkách).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc78_auth_duplicate_logout_double_click_and_two_tabs()` |
| **Testovací třída** | `TestLogoutAndSession` |
| **Zdrojový soubor** | [`tests/auth/test_logout.py:76`](tests/auth/test_logout.py#L76) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(===================================================================== | 1. ARRANGE (Přihlášený izolovaný uživatel v Záložce A na /home a Záložce B na /courses) | =====================================================================)*
   `register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page_a`
   `home_page_a = HomePage(page)`
3. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page_a.URL)
   `expect(page).to_have_url(home_page_a.URL, timeout=10000)`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page_a.navbar.logout_button` na stránce
   `expect(home_page_a.navbar.logout_button).to_be_visible()`
5. **▶️ Krok:** Příkaz: `statuses_a: list[int] = []`
   `statuses_a: list[int] = []`
6. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda r: statuses_a.append(r.status) if "/logout" in r.url and r.request.method == "POST" else None, )`
7. **⚙️ Příprava:** Nastavení lokální proměnné `tab_b` = `page.context.new_page()`
   `tab_b = page.context.new_page()`
8. **▶️ Krok:** Příkaz: `try: courses_page_b = CoursesPage(tab_b) courses_page_b.open() expect(courses_page_b.navbar.logout_button).to_be_visible()  statuses_b: list[int] = [] tab_b.on( "response", lambda r: statuses_b.append(r.status) if "/logout" in r.url and r.request.method == "POST" else None, )  # ================================================================= # 2. ACT – Krok 1: Rychlý dvojklik na Odhlásit se v Záložce A # ================================================================= home_page_a.navbar.logout_button.dblclick()  expect(home_page_a.navbar.login_link).to_be_visible() expect(home_page_a.navbar.logout_button).not_to_be_visible() assert all(status < 500 for status in statuses_a), ( f"Dvojklik na odhlášení v Záložce A způsobil HTTP 5xx: {statuses_a}" )  # ================================================================= # 2. ACT & 3. ASSERT – Krok 2: Odhlášení v Záložce B s již ukončenou relací # ================================================================= with tab_b.expect_response(lambda r: "/logout" in r.url and r.request.method == "POST"): courses_page_b.logout()  assert all(status < 500 and status != 419 for status in statuses_b), ( f"Opakované odhlášení v Záložce B vrátilo chybu 500/419: {statuses_b}" ) expect(courses_page_b.navbar.login_link).to_be_visible() expect(courses_page_b.navbar.logout_button).not_to_be_visible() finally: tab_b.close()`
   `try: courses_page_b = CoursesPage(tab_b) courses_page_b.open() expect(courses_page_b.navbar.logout_button).to_be_visible()  statuses_b: list[int] = [] tab_b.on( "response", lambda r: statuses_b.append(r.status) if "/logout" in r.url and r.request.method == "POST" else None, )  # ================================================================= # 2. ACT – Krok 1: Rychlý dvojklik na Odhlásit se v Záložce A # ================================================================= home_page_a.navbar.logout_button.dblclick()  expect(home_page_a.navbar.login_link).to_be_visible() expect(home_page_a.navbar.logout_button).not_to_be_visible() assert all(status < 500 for status in statuses_a), ( f"Dvojklik na odhlášení v Záložce A způsobil HTTP 5xx: {statuses_a}" )  # ================================================================= # 2. ACT & 3. ASSERT – Krok 2: Odhlášení v Záložce B s již ukončenou relací # ================================================================= with tab_b.expect_response(lambda r: "/logout" in r.url and r.request.method == "POST"): courses_page_b.logout()  assert all(status < 500 and status != 419 for status in statuses_b), ( f"Opakované odhlášení v Záložce B vrátilo chybu 500/419: {statuses_b}" ) expect(courses_page_b.navbar.login_link).to_be_visible() expect(courses_page_b.navbar.logout_button).not_to_be_visible() finally: tab_b.close()`

<a id="tc-79-auth-hrani-n-d-lky-neplatn-form-ty-a-normalizace-e-mailu-p-i-dosti-o-reset-hesla"></a>
#### `TC-79-AUTH`: Hraniční délky, neplatné formáty a normalizace e-mailu při žádosti o reset hesla.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc79_auth_forgot_password_boundary_invalid_formats_and_normalization()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:154`](tests/auth/test_password_reset.py#L154) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `register_and_login_user(page)` -> `user` — *(===================================================================== | 1. ARRANGE (Izolovaný registrovaný účet, aby test nebyl ovlivněn cooldownem) | =====================================================================)*
   `user = register_and_login_user(page)`
2. **🚪 Odhlášení:** Odhlášení uživatele z portálu
   `logout_user(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `ForgotPasswordPage(page)` do proměnné `forgot_page`
   `forgot_page = ForgotPasswordPage(page)`
4. **▶️ Krok:** Příkaz: `dialogs: list[str] = []`
   `dialogs: list[str] = []`
5. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (dialogs.append(d.message), d.dismiss()))`
6. **🌐 Navigace:** Otevření stránky `forgot_page`
   `forgot_page.open()`
7. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST") as ws_resp: forgot_page.request_password_reset("   ")` — *(===================================================================== | 2. ACT & ASSERT – Krok 1a: Pouze mezery | =====================================================================)*
   `with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST") as ws_resp: forgot_page.request_password_reset("   ")`
8. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert ws_resp.value.status == 422, f"Očekáván HTTP 422 pro mezery, získán {ws_resp.value.status}"` (Očekáváno: ...)
   `assert ws_resp.value.status == 422, f"Očekáván HTTP 422 pro mezery, získán {ws_resp.value.status}"`
9. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: forgot_page.URL)
   `expect(page).to_have_url(forgot_page.URL)`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `forgot_page.email_error` na stránce
   `expect(forgot_page.email_error).to_be_visible()`
11. **🔍 Kontrola:** Ověření přesného textu prvku `forgot_page.email_error` (očekáváno: 'The email field is required.')
   `expect(forgot_page.email_error).to_have_text("The email field is required.")`
12. **🔁 Cyklus:** Iterace kroků (`pro invalid_email v ['student@', 'student kitner@example.com', '<script>@example.com']`) — *(===================================================================== | 2. ACT & ASSERT – Krok 1b: Neplatné formáty e-mailu bez XSS | =====================================================================)*
   `for invalid_email in ['student@', 'student kitner@example.com', '<script>@example.com']:`
  1. **▶️ Krok:** Vyvolání akce `forgot_page.request_password_reset(invalid_email)`
     `forgot_page.request_password_reset(invalid_email)`
  2. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: forgot_page.URL)
     `expect(page).to_have_url(forgot_page.URL)`
  3. **🔍 Kontrola:** Ověření viditelnosti prvku `forgot_page.submit_button` na stránce
     `expect(forgot_page.submit_button).to_be_visible()`
  4. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert forgot_page.is_email_valid_html5() is False, ( f"HTML5 validace měla odmítnout neplatný e-mail '{invalid_email}'" )` (Očekáváno: ...)
     `assert forgot_page.is_email_valid_html5() is False, ( f"HTML5 validace měla odmítnout neplatný e-mail '{invalid_email}'" )`
13. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert dialogs == [], f"Neplatný e-mail s XSS spustil dialog: {dialogs}"` (Očekáváno: ...)
   `assert dialogs == [], f"Neplatný e-mail s XSS spustil dialog: {dialogs}"`
14. **⚙️ Příprava:** Nastavení lokální proměnné `long_email` = `...` — *(===================================================================== | 2. ACT & ASSERT – Krok 1c: Extrémně dlouhý e-mail (max + 1, > 255 znaků) | =====================================================================)*
   `long_email = f"{'a' * 250}@example.com"`
15. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST") as long_resp: forgot_page.request_password_reset(long_email)`
   `with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST") as long_resp: forgot_page.request_password_reset(long_email)`
16. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert long_resp.value.status < 500, f"Dlouhý e-mail způsobil HTTP {long_resp.value.status}"` (Očekáváno: ...)
   `assert long_resp.value.status < 500, f"Dlouhý e-mail způsobil HTTP {long_resp.value.status}"`
17. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: forgot_page.URL)
   `expect(page).to_have_url(forgot_page.URL)`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `forgot_page.email_error` na stránce
   `expect(forgot_page.email_error).to_be_visible()`
19. **⚙️ Příprava:** Nastavení lokální proměnné `normalized_input` = `...` — *(===================================================================== | 2. ACT & 3. ASSERT – Krok 2: Normalizace platného e-mailu (trim + case-insensitive) | =====================================================================)*
   `normalized_input = f"  {user['email'].upper()}  "`
20. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST") as ok_resp: forgot_page.request_password_reset(normalized_input)`
   `with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST") as ok_resp: forgot_page.request_password_reset(normalized_input)`
21. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert ok_resp.value.status < 500, ( f"Normalizovaný platný e-mail způsobil chybu serveru HTTP {ok_resp.value.status}" )` (Očekáváno: ...)
   `assert ok_resp.value.status < 500, ( f"Normalizovaný platný e-mail způsobil chybu serveru HTTP {ok_resp.value.status}" )`
22. **🔍 Kontrola:** Ověření viditelnosti prvku `forgot_page.success_feedback` na stránce
   `expect(forgot_page.success_feedback).to_be_visible()`

<a id="tc-80-auth-dost-o-obnovu-hesla-pro-form-ln-platn-neexistuj-c-e-mail"></a>
#### `TC-80-AUTH`: Žádost o obnovu hesla pro formálně platný neexistující e-mail.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc80_auth_forgot_password_nonexistent_email_neutral_response()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:213`](tests/auth/test_password_reset.py#L213) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ForgotPasswordPage(page)` do proměnné `forgot_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `forgot_page = ForgotPasswordPage(page)`
2. **🌐 Navigace:** Otevření stránky `forgot_page`
   `forgot_page.open()`
3. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST") as resp_info: forgot_page.request_password_reset("neexistujici.ucet@example.com")` — *(===================================================================== | 2. ACT | =====================================================================)*
   `with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST") as resp_info: forgot_page.request_password_reset("neexistujici.ucet@example.com")`
4. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert resp_info.value.status < 500, f"Očekávána odpověď bez HTTP 500, získán {resp_info.value.status}"` (Očekáváno: ...) — *(===================================================================== | 3. ASSERT (Bez HTTP 500 a bez odhalení neexistence účtu – OWASP) | =====================================================================)*
   `assert resp_info.value.status < 500, f"Očekávána odpověď bez HTTP 500, získán {resp_info.value.status}"`
5. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: forgot_page.URL)
   `expect(page).to_have_url(forgot_page.URL)`
6. **🔍 Kontrola:** Ověření, že text prvku `forgot_page.section` neobsahuje re.compile("can't find a user", re.IGNORECASE)
   `expect(forgot_page.section).not_to_contain_text(re.compile(r"can't find a user", re.IGNORECASE))`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `forgot_page.success_feedback` na stránce
   `expect(forgot_page.success_feedback).to_be_visible()`

<a id="tc-81-auth-duplicitn-dost-o-obnovu-hesla-rychl-dvojklik-a-opakovan-odesl-n"></a>
#### `TC-81-AUTH`: Duplicitní žádost o obnovu hesla (rychlý dvojklik a opakované odeslání).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc81_auth_forgot_password_duplicate_request_double_click_and_cooldown()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:236`](tests/auth/test_password_reset.py#L236) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `register_and_login_user(page)` -> `user` — *(===================================================================== | 1. ARRANGE (Izolovaný registrovaný účet s čistým 60s cooldownem) | =====================================================================)*
   `user = register_and_login_user(page)`
2. **🚪 Odhlášení:** Odhlášení uživatele z portálu
   `logout_user(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `ForgotPasswordPage(page)` do proměnné `forgot_page`
   `forgot_page = ForgotPasswordPage(page)`
4. **▶️ Krok:** Příkaz: `statuses: list[int] = []`
   `statuses: list[int] = []`
5. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda r: statuses.append(r.status) if "/forgot-password" in r.url and r.request.method == "POST" else None, )`
6. **🌐 Navigace:** Otevření stránky `forgot_page`
   `forgot_page.open()`
7. **✍️ Vstup:** Vyplnění pole `email` hodnotou user['email'] — *(===================================================================== | 2. ACT – Krok 1: Rychlý dvojklik na odeslání | =====================================================================)*
   `forgot_page.fill_email(user["email"])`
8. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST"): forgot_page.double_click_submit()`
   `with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST"): forgot_page.double_click_submit()`
9. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST"): forgot_page.request_password_reset(user["email"])` — *(Krok 2: Okamžité druhé odeslání v rámci 60s cooldownu)*
   `with page.expect_response(lambda r: "/forgot-password" in r.url and r.request.method == "POST"): forgot_page.request_password_reset(user["email"])`
10. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert all(status < 500 for status in statuses), ( f"Duplicitní žádost o reset hesla způsobila HTTP 5xx: {statuses}" )` (Očekáváno: ...) — *(===================================================================== | 3. ASSERT – Žádné HTTP 500 a aktivní ochrana proti zahlcení (cooldown) | =====================================================================)*
   `assert all(status < 500 for status in statuses), ( f"Duplicitní žádost o reset hesla způsobila HTTP 5xx: {statuses}" )`
11. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: forgot_page.URL)
   `expect(page).to_have_url(forgot_page.URL)`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `forgot_page.email_error` na stránce
   `expect(forgot_page.email_error).to_be_visible()`
13. **🔍 Kontrola:** Ověření, že text prvku `forgot_page.email_error` obsahuje re.compile('wait|sekund|počk|throttl', re.IGNORECASE)
   `expect(forgot_page.email_error).to_contain_text(re.compile(r"wait|sekund|počk|throttl", re.IGNORECASE))`

<a id="tc-82-auth-hrani-n-d-lky-pr-zdn-mezern-kov-vstupy-a-speci-ln-znaky-p-i-zm-n-hesla"></a>
#### `TC-82-AUTH`: Hraniční délky, prázdné/mezerníkové vstupy a speciální znaky při změně hesla.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc82_auth_password_reset_boundary_lengths_whitespace_and_special_chars()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:278`](tests/auth/test_password_reset.py#L278) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ResetPasswordPage(page)` do proměnné `reset_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `reset_page = ResetPasswordPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
3. **▶️ Krok:** Vyvolání akce `reset_page.open_with_path_token()`
   `reset_page.open_with_path_token(token="valid_sample_token_xyz123", email=test_user["email"])`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `reset_page.form` na stránce
   `expect(reset_page.form).to_be_visible()`
5. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/reset-password" in r.url and r.request.method == "POST") as empty_resp: reset_page.reset_password(password="", password_again="")` — *(===================================================================== | 2. ACT & ASSERT – Krok 1: Prázdná pole | =====================================================================)*
   `with page.expect_response(lambda r: "/reset-password" in r.url and r.request.method == "POST") as empty_resp: reset_page.reset_password(password="", password_again="")`
6. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert empty_resp.value.status == 422, f"Očekáván HTTP 422 pro prázdná pole, získán {empty_resp.value.status}"` (Očekáváno: ...)
   `assert empty_resp.value.status == 422, f"Očekáván HTTP 422 pro prázdná pole, získán {empty_resp.value.status}"`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `reset_page.password_error` na stránce
   `expect(reset_page.password_error).to_be_visible()`
8. **🔍 Kontrola:** Ověření přesného textu prvku `reset_page.password_error` (očekáváno: 'The password field is required.')
   `expect(reset_page.password_error).to_have_text("The password field is required.")`
9. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/reset-password" in r.url and r.request.method == "POST") as ws_resp: reset_page.reset_password(password="        ", password_again="        ")` — *(===================================================================== | 2. ACT & ASSERT – Krok 2: Pouze 8 mezer | =====================================================================)*
   `with page.expect_response(lambda r: "/reset-password" in r.url and r.request.method == "POST") as ws_resp: reset_page.reset_password(password="        ", password_again="        ")`
10. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert ws_resp.value.status == 422, f"Očekáván HTTP 422 pro mezerníkové heslo, získán {ws_resp.value.status}"` (Očekáváno: ...)
   `assert ws_resp.value.status == 422, f"Očekáván HTTP 422 pro mezerníkové heslo, získán {ws_resp.value.status}"`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `reset_page.password_error` na stránce
   `expect(reset_page.password_error).to_be_visible()`
12. **🔍 Kontrola:** Ověření přesného textu prvku `reset_page.password_error` (očekáváno: 'The password field is required.')
   `expect(reset_page.password_error).to_have_text("The password field is required.")`
13. **⚙️ Příprava:** Nastavení lokální proměnné `long_password` = `...` — *(===================================================================== | 2. ACT & ASSERT – Krok 3: Překročení max + 1 (256 znaků) | =====================================================================)*
   `long_password = "A" * 256`
14. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/reset-password" in r.url and r.request.method == "POST") as max_resp: reset_page.reset_password(password=long_password, password_again=long_password)`
   `with page.expect_response(lambda r: "/reset-password" in r.url and r.request.method == "POST") as max_resp: reset_page.reset_password(password=long_password, password_again=long_password)`
15. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert max_resp.value.status < 500, f"Heslo 256 znaků způsobilo HTTP {max_resp.value.status}"` (Očekáváno: ...)
   `assert max_resp.value.status < 500, f"Heslo 256 znaků způsobilo HTTP {max_resp.value.status}"`
16. **▶️ Krok:** Vyvolání akce `reset_page.reset_password()` — *(===================================================================== | 2. ACT & 3. ASSERT – Krok 4: Přesné min (8 znaků se speciálními znaky a diakritikou) | =====================================================================)*
   `reset_page.reset_password(password="Hěslo!12", password_again="Hěslo!12")`
17. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL)
   `expect(page).to_have_url(login_page.URL, timeout=10000)`

<a id="tc-83-auth-opakovan-pou-it-spot-ebovan-ho-resetovac-ho-tokenu-a-dvojklik-p-i-ulo-en"></a>
#### `TC-83-AUTH`: Opakované použití spotřebovaného resetovacího tokenu a dvojklik při uložení.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc83_auth_password_reset_consumed_token_reuse_and_double_click()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:323`](tests/auth/test_password_reset.py#L323) |
| **Pytest Markery** | `@auth`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ResetPasswordPage(page)` do proměnné `reset_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `reset_page = ResetPasswordPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `token` = `'single_use_token_sample_83'`
   `token = "single_use_token_sample_83"`
4. **▶️ Krok:** Vyvolání akce `reset_page.open_with_path_token()`
   `reset_page.open_with_path_token(token=token, email=test_user["email"])`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `reset_page.form` na stránce
   `expect(reset_page.form).to_be_visible()`
6. **✍️ Vstup:** Vyplnění pole `pole` hodnotou 'NoveHeslo123!' — *(===================================================================== | 2. ACT – Krok 1: Rychlý dvojklik při uložení nového hesla | =====================================================================)*
   `reset_page.password_input.fill("NoveHeslo123!")`
7. **✍️ Vstup:** Vyplnění pole `pole` hodnotou 'NoveHeslo123!'
   `reset_page.password_again_input.fill("NoveHeslo123!")`
8. **▶️ Krok:** Vyvolání akce `reset_page.double_click_submit()`
   `reset_page.double_click_submit()`
9. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL) — *(===================================================================== | 3. ASSERT – Přesměrování na login a zamítnutí opakovaného použití tokenu | =====================================================================)*
   `expect(page).to_have_url(login_page.URL, timeout=10000)`
10. **▶️ Krok:** Vyvolání akce `reset_page.open_with_path_token()`
   `reset_page.open_with_path_token(token=token, email=test_user["email"])`
11. **▶️ Krok:** Vyvolání akce `reset_page.reset_password()`
   `reset_page.reset_password(password="DalsiHeslo456!", password_again="DalsiHeslo456!")`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `reset_page.error_message` na stránce
   `expect(reset_page.error_message).to_be_visible()`

<a id="tc-84-auth-zm-na-hesla-s-chyb-j-c-m-nebo-malformovan-m-tokenem-v-url"></a>
#### `TC-84-AUTH`: Změna hesla s chybějícím nebo malformovaným tokenem v URL.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc84_auth_password_reset_missing_or_malformed_token_in_url()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:353`](tests/auth/test_password_reset.py#L353) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ResetPasswordPage(page)` do proměnné `reset_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `reset_page = ResetPasswordPage(page)`
2. **▶️ Krok:** Příkaz: `dialogs: list[str] = []`
   `dialogs: list[str] = []`
3. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (dialogs.append(d.message), d.dismiss()))`
4. **🔁 Cyklus:** Iterace kroků (`pro malformed_token v ['', ..., '<script>alert(1)</script>']`) — *(===================================================================== | 2. ACT & ASSERT – XSS a chybějící token nesmí spustit XSS ani HTTP 500 | =====================================================================)*
   `for malformed_token in ['', ..., '<script>alert(1)</script>']:`
  1. **▶️ Krok:** Vyvolání akce `reset_page.open_with_path_token()`
     `reset_page.open_with_path_token(token=malformed_token)`
  2. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert dialogs == [], f"Malformovaný token '{malformed_token[:30]}' spustil XSS dialog: {dialogs}"` (Očekáváno: ...)
     `assert dialogs == [], f"Malformovaný token '{malformed_token[:30]}' spustil XSS dialog: {dialogs}"`
5. **🔍 Kontrola:** Ověření, že text prvku `reset_page.page_container` obsahuje re.compile('404|neplatn|expiro|chyb|nenalezen|invalid', re.IGNORECASE) — *(Očekává se bezpečné odmítnutí s viditelnou chybovou hláškou nebo 404 stránkou)*
   `expect(reset_page.page_container).to_contain_text( re.compile(r"404|neplatn|expiro|chyb|nenalezen|invalid", re.IGNORECASE) )`

<a id="tc-85-auth-opakovan-otev-en-pou-it-ho-ov-ovac-ho-odkazu-a-znovuzasl-n-pro-ov-en-et"></a>
#### `TC-85-AUTH`: Opakované otevření použitého ověřovacího odkazu a znovuzaslání pro ověřený účet.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc85_auth_email_verification_reopen_used_link_and_resend_for_verified_account()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:375`](tests/auth/test_password_reset.py#L375) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `EmailVerificationPage(page)` do proměnné `verify_page` — *(===================================================================== | 1. ARRANGE & 2. ACT | =====================================================================)*
   `verify_page = EmailVerificationPage(page)`
2. **▶️ Krok:** Vyvolání akce `verify_page.open_verification_link()`
   `verify_page.open_verification_link(token="pouzity_verifikacni_token_85")`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `verify_page.container` na stránce — *(===================================================================== | 3. ASSERT – Informace o již ověřeném účtu bez chyby 500 | =====================================================================)*
   `expect(verify_page.container).to_be_visible()`
4. **🔍 Kontrola:** Ověření, že text prvku `verify_page.container` obsahuje re.compile('již ověř|ověřeno|potvrzen|domovsk', re.IGNORECASE)
   `expect(verify_page.container).to_contain_text( re.compile(r"již ověř|ověřeno|potvrzen|domovsk", re.IGNORECASE) )`

<a id="tc-86-auth-malformovan-parametry-ov-ovac-ho-url-a-hrani-n-asov-limit-znovuzasl-n"></a>
#### `TC-86-AUTH`: Malformované parametry ověřovacího URL a hraniční časový limit znovuzaslání.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc86_auth_email_verification_malformed_url_params_and_resend_cooldown()` |
| **Testovací třída** | `TestPasswordReset` |
| **Zdrojový soubor** | [`tests/auth/test_password_reset.py:392`](tests/auth/test_password_reset.py#L392) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `EmailVerificationPage(page)` do proměnné `verify_page` — *(===================================================================== | 1. ARRANGE | =====================================================================)*
   `verify_page = EmailVerificationPage(page)`
2. **▶️ Krok:** Příkaz: `dialogs: list[str] = []`
   `dialogs: list[str] = []`
3. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (dialogs.append(d.message), d.dismiss()))`
4. **🔁 Cyklus:** Iterace kroků (`pro query v ['id=1&hash=corrupted_hash', 'token=<script>alert(1)</script>']`) — *(===================================================================== | 2. ACT – Otevření malformovaných ověřovacích URL (bez podpisu, s XSS) | =====================================================================)*
   `for query in ['id=1&hash=corrupted_hash', 'token=<script>alert(1)</script>']:`
  1. **▶️ Krok:** Vyvolání akce `verify_page.open_verification_with_query()`
     `verify_page.open_verification_with_query(query=query)`
  2. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert dialogs == [], f"Malformovaný ověřovací parametr '{query}' spustil XSS: {dialogs}"` (Očekáváno: ...)
     `assert dialogs == [], f"Malformovaný ověřovací parametr '{query}' spustil XSS: {dialogs}"`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `verify_page.container` na stránce — *(===================================================================== | 3. ASSERT – Chybová hláška pro malformovaný odkaz (bez HTTP 500 a bez XSS) | =====================================================================)*
   `expect(verify_page.container).to_be_visible()`
6. **🔍 Kontrola:** Ověření, že text prvku `verify_page.container` obsahuje re.compile('neplatn|expiro|chyb|invalid|podpis', re.IGNORECASE)
   `expect(verify_page.container).to_contain_text( re.compile(r"neplatn|expiro|chyb|invalid|podpis", re.IGNORECASE) )`

<a id="tc-87-auth-hrani-n-hodnoty-rate-limitingu-5-sp-n-pokus-a-blokace-spr-vn-ho-hesla"></a>
#### `TC-87-AUTH`: Hraniční hodnoty rate limitingu (5. úspěšný pokus a blokace správného hesla).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc87_auth_rate_limiting_boundary_fifth_attempt_and_lockout_blocks_valid_password()` |
| **Testovací třída** | `TestLogin` |
| **Zdrojový soubor** | [`tests/auth/test_login.py:429`](tests/auth/test_login.py#L429) |
| **Pytest Markery** | `@auth`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page` — *(===================================================================== | 1. ARRANGE (Izolovaný nově registrovaný účet s čistým počítadlem) | =====================================================================)*
   `login_page = LoginPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_user()` -> `user`
   `user = generate_random_user(name_prefix="RateBVA P1")`
4. **⚙️ Příprava:** Nastavení lokální proměnné `invalid_password` = `'Spatne123'`
   `invalid_password = "Spatne123"`
5. **▶️ Krok:** Vyvolání akce `register_and_login_user(page, user)`
   `register_and_login_user(page, user)`
6. **🚪 Odhlášení:** Odhlášení uživatele z portálu
   `logout_user(page)`
7. **🌐 Navigace:** Otevření stránky `login_page` — *(===================================================================== | 2. ACT & ASSERT – Krok 1: 4 neúspěchy + 5. pokus se správným heslem (hranice max) | =====================================================================)*
   `login_page.open()`
8. **🔁 Cyklus:** Iterace kroků (`pro _ v range(4)`)
   `for _ in range(4):`
  1. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user["email"], invalid_password)`
     `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user["email"], invalid_password)`
  2. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
     `expect(login_page.email_error).to_be_visible()`
9. **🔑 Autentizace:** Provedení přihlášení uživatele (user['email'], user['password'])
   `login_page.login(user["email"], user["password"])`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL, timeout=10000)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
12. **🚪 Odhlášení:** Odhlášení uživatele z portálu — *(===================================================================== | 2. ACT – Krok 2: Odhlášení a 5 neúspěšných pokusů pro aktivaci blokace | =====================================================================)*
   `logout_user(page)`
13. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
14. **🔁 Cyklus:** Iterace kroků (`pro _ v range(5)`)
   `for _ in range(5):`
  1. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user["email"], invalid_password)`
     `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user["email"], invalid_password)`
  2. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
     `expect(login_page.email_error).to_be_visible()`
15. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST") as blocked_resp: login_page.login(user["email"], user["password"])` — *(===================================================================== | 2. ACT & 3. ASSERT – Krok 3: Pokus se SPRÁVNÝM heslem během aktivní blokace | =====================================================================)*
   `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST") as blocked_resp: login_page.login(user["email"], user["password"])`
16. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert blocked_resp.value.status == 422, ( f"Očekáván HTTP 422 při aktivní blokaci, získán {blocked_resp.value.status}" )` (Očekáváno: ...)
   `assert blocked_resp.value.status == 422, ( f"Očekáván HTTP 422 při aktivní blokaci, získán {blocked_resp.value.status}" )`
17. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL)
   `expect(page).to_have_url(login_page.URL)`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
   `expect(login_page.email_error).to_be_visible()`
19. **🔍 Kontrola:** Ověření, že text prvku `login_page.email_error` obsahuje re.compile('Too many login attempts.*\\d+\\s*seconds', re.IGNORECASE)
   `expect(login_page.email_error).to_contain_text( re.compile(r"Too many login attempts.*\d+\s*seconds", re.IGNORECASE) )`
20. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.navbar.login_link` na stránce
   `expect(login_page.navbar.login_link).to_be_visible()`

<a id="tc-88-auth-odolnost-rate-limitingu-proti-obch-zen-normalizac-e-mailu-reloadem-a-izolace-t"></a>
#### `TC-88-AUTH`: Odolnost rate limitingu proti obcházení normalizací e-mailu, reloadem a izolace účtů.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc88_auth_rate_limiting_resilience_normalization_reload_and_account_isolation()` |
| **Testovací třída** | `TestLogin` |
| **Zdrojový soubor** | [`tests/auth/test_login.py:481`](tests/auth/test_login.py#L481) |
| **Pytest Markery** | `@auth`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page` — *(===================================================================== | 1. ARRANGE (Dva nezávislé izolované účty) | =====================================================================)*
   `login_page = LoginPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_user()` -> `user_a`
   `user_a = generate_random_user(name_prefix="RateIso A")`
4. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_user()` -> `user_b`
   `user_b = generate_random_user(name_prefix="RateIso B")`
5. **⚙️ Příprava:** Nastavení lokální proměnné `invalid_password` = `'Spatne123'`
   `invalid_password = "Spatne123"`
6. **▶️ Krok:** Vyvolání akce `register_and_login_user(page, user_a)`
   `register_and_login_user(page, user_a)`
7. **🚪 Odhlášení:** Odhlášení uživatele z portálu
   `logout_user(page)`
8. **▶️ Krok:** Vyvolání akce `register_and_login_user(page, user_b)`
   `register_and_login_user(page, user_b)`
9. **🚪 Odhlášení:** Odhlášení uživatele z portálu
   `logout_user(page)`
10. **🌐 Navigace:** Otevření stránky `login_page` — *(===================================================================== | 2. ACT – Krok 1: 3 pokusy (lowercase) + reload (F5) + 2 pokusy (UPPER) + 6. pokus (padded) | =====================================================================)*
   `login_page.open()`
11. **🔁 Cyklus:** Iterace kroků (`pro _ v range(3)`)
   `for _ in range(3):`
  1. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user_a["email"], invalid_password)`
     `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user_a["email"], invalid_password)`
  2. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
     `expect(login_page.email_error).to_be_visible()`
12. **🔄 Obnovení:** Obnovení aktuální stránky v prohlížeči (Reload / F5)
   `page.reload(wait_until="networkidle")`
13. **🔁 Cyklus:** Iterace kroků (`pro _ v range(2)`)
   `for _ in range(2):`
  1. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user_a["email"].upper(), invalid_password)`
     `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(user_a["email"].upper(), invalid_password)`
  2. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
     `expect(login_page.email_error).to_be_visible()`
14. **▶️ Krok:** Příkaz: `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(f"  {user_a['email'].capitalize()}  ", invalid_password)`
   `with page.expect_response(lambda r: "/login" in r.url and r.request.method == "POST"): login_page.login(f"  {user_a['email'].capitalize()}  ", invalid_password)`
15. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL) — *(===================================================================== | 3. ASSERT – Krok 1: Rate limit nelze obejít velikostí písmen, mezerami ani reloadem | =====================================================================)*
   `expect(page).to_have_url(login_page.URL)`
16. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
   `expect(login_page.email_error).to_be_visible()`
17. **🔍 Kontrola:** Ověření, že text prvku `login_page.email_error` obsahuje re.compile('Too many login attempts.*\\d+\\s*seconds', re.IGNORECASE)
   `expect(login_page.email_error).to_contain_text( re.compile(r"Too many login attempts.*\d+\s*seconds", re.IGNORECASE) )`
18. **🔑 Autentizace:** Provedení přihlášení uživatele (user_b['email'], user_b['password']) — *(===================================================================== | 2. ACT & 3. ASSERT – Krok 2: Izolace účtů (druhý účet není zablokován) | =====================================================================)*
   `login_page.login(user_b["email"], user_b["password"])`
19. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL, timeout=10000)`
20. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`

<a id="modul-crs"></a>
### 📚 Modul: Katalog kurzů a detail běhů (CRS)

*Počet testů v modulu: **8** | Celkem akcí: **71** | Celkem kontrol: **70***

<a id="tc-22-crs-zobrazen-katalogu-kurz-pro-nep-ihl-en-ho-n-v-t-vn-ka"></a>
#### `TC-22-CRS`: Zobrazení katalogu kurzů pro nepřihlášeného návštěvníka.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc22_crs_catalog_display_for_guest()` |
| **Testovací třída** | `TestCoursesCatalog` |
| **Zdrojový soubor** | [`tests/courses/test_courses.py:40`](tests/courses/test_courses.py#L40) |
| **Pytest Markery** | `@courses`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
2. **🌐 Navigace:** Otevření stránky `courses_page`
   `courses_page.open()`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce — *(Ověření zobrazení záhlaví a karet kurzů)*
   `expect(courses_page.courses_header).to_be_visible()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.primary_course_card` na stránce
   `expect(courses_page.primary_course_card).to_be_visible()`
5. **🔍 Kontrola:** Ověření, že počet prvků `courses_page.course_cards` není 0
   `expect(courses_page.course_cards).not_to_have_count(0)`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.login_link` na stránce — *(Ověření přítomnosti výzvy k registraci pod katalogem pro nepřihlášeného)*
   `expect(courses_page.navbar.login_link).to_be_visible()`

<a id="tc-23-crs-ov-en-zobrazen-atribut-kurzu-v-katalogu"></a>
#### `TC-23-CRS`: Ověření zobrazení atributů kurzu v katalogu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc23_crs_course_card_attributes()` |
| **Testovací třída** | `TestCoursesCatalog` |
| **Zdrojový soubor** | [`tests/courses/test_courses.py:54`](tests/courses/test_courses.py#L54) |
| **Pytest Markery** | `@courses`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
2. **🌐 Navigace:** Otevření stránky `courses_page`
   `courses_page.open()`
3. **⚙️ Příprava:** Nastavení lokální proměnné `card` = `courses_page.primary_course_card` — *(Karta kurzu přes Page Object (stabilní get_by_test_id bez křehkého indexu .first))*
   `card = courses_page.primary_course_card`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `card` na stránce
   `expect(card).to_be_visible()`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.get_card_name(card)` na stránce — *(Kontrola názvu, popisu, ceny, kapacity a náhledu přes Page Object)*
   `expect(courses_page.get_card_name(card)).to_be_visible()`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.get_card_description(card)` na stránce
   `expect(courses_page.get_card_description(card)).to_be_visible()`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.get_card_price(card)` na stránce
   `expect(courses_page.get_card_price(card)).to_be_visible()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.get_card_capacity(card)` na stránce
   `expect(courses_page.get_card_capacity(card)).to_be_visible()`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.get_card_image(card)` na stránce
   `expect(courses_page.get_card_image(card)).to_be_visible()`
10. **🔍 Kontrola:** Ověření, že text prvku `courses_page.get_card_price(card)` obsahuje re.compile('Kč|\\d+', re.IGNORECASE) — *(Cena obsahuje měnu a je zaokrouhlena (např. Kč) – web-first ověření)*
   `expect(courses_page.get_card_price(card)).to_contain_text(re.compile(r"Kč|\d+", re.IGNORECASE))`

<a id="tc-24-crs-zobrazen-detailu-kurzu-a-seznamu-vypsan-ch-term-n"></a>
#### `TC-24-CRS`: Zobrazení detailu kurzu a seznamu vypsaných termínů.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc24_crs_course_detail_and_iterations_display()` |
| **Testovací třída** | `TestCoursesCatalog` |
| **Zdrojový soubor** | [`tests/courses/test_courses.py:74`](tests/courses/test_courses.py#L74) |
| **Pytest Markery** | `@courses`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page` — *(1. ARRANGE & ACT: Přechod z katalogu na detail kurzu (US-08 AK-4))*
   `courses_page = CoursesPage(page)`
2. **🌐 Navigace:** Otevření stránky `courses_page`
   `courses_page.open()`
3. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `courses_page_course_detail`
   `courses_page.click_course_detail()`
4. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail` — *(2. ASSERT: 3úrovňové ověření detailu kurzu a jeho atributů (US-09 AK-1, AK-2, AK-3))*
   `course_detail = CourseDetailPage(page, course_id=1)`
5. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: course_detail.URL)
   `expect(page).to_have_url(course_detail.URL)`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.heading` na stránce — *(Název, popis, cena kurzu)*
   `expect(course_detail.heading).to_be_visible()`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.description` na stránce
   `expect(course_detail.description).to_be_visible()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.price` na stránce
   `expect(course_detail.price).to_be_visible()`
9. **🔍 Kontrola:** Ověření, že text prvku `course_detail.price` obsahuje 'Kč'
   `expect(course_detail.price).to_contain_text("Kč")`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.runs_heading` na stránce — *(Sekce běhů kurzu a organizační údaje (zahájení, ukončení, kapacita))*
   `expect(course_detail.runs_heading).to_be_visible()`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.primary_iteration` na stránce
   `expect(course_detail.primary_iteration).to_be_visible()`
12. **🔍 Kontrola:** Ověření, že text prvku `course_detail.primary_iteration` obsahuje 'Zahájení:'
   `expect(course_detail.primary_iteration).to_contain_text("Zahájení:")`
13. **🔍 Kontrola:** Ověření, že text prvku `course_detail.primary_iteration` obsahuje 'Ukončení:'
   `expect(course_detail.primary_iteration).to_contain_text("Ukončení:")`
14. **🔍 Kontrola:** Ověření, že text prvku `course_detail.primary_iteration` obsahuje 'Kapacita:'
   `expect(course_detail.primary_iteration).to_contain_text("Kapacita:")`

<a id="tc-25-crs-zobrazen-tla-tka-z-pisu-u-term-nu-s-volnou-kapacitou-pro-p-ihl-en-ho-z-kazn-ka"></a>
#### `TC-25-CRS`: Zobrazení tlačítka zápisu u termínu s volnou kapacitou pro přihlášeného zákazníka.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc25_crs_enrollment_button_for_available_capacity()` |
| **Testovací třída** | `TestCoursesCatalog` |
| **Zdrojový soubor** | [`tests/courses/test_courses.py:99`](tests/courses/test_courses.py#L99) |
| **Pytest Markery** | `@courses`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password']) — *(1. ARRANGE: Přihlášení zákazníka a přechod na detail kurzu)*
   `login_user(page, test_user["email"], test_user["password"])`
2. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail`
   `course_detail = CourseDetailPage(page, course_id=1)`
3. **🌐 Navigace:** Otevření stránky `course_detail`
   `course_detail.open()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.available_run_enroll_button` na stránce — *(2. ACT & ASSERT: Ověření tlačítka zápisu u vypsaného běhu s volnou kapacitou)*
   `expect(course_detail.available_run_enroll_button).to_be_visible()`
5. **🔍 Kontrola:** Ověření přesného textu prvku `course_detail.available_run_enroll_button` (očekáváno: 'Nezávazná registrace')
   `expect(course_detail.available_run_enroll_button).to_have_text("Nezávazná registrace")`
6. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `course_detail_first_enroll_button` — *(Kliknutí na tlačítko a ověření přesměrování do objednávkového formuláře)*
   `course_detail.click_first_enroll_button()`
7. **⚙️ Příprava:** Inicializace Page Objectu `EnrollmentPage(page)` do proměnné `enrollment_page`
   `enrollment_page = EnrollmentPage(page)`
8. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: re.compile('.*/courses/\\d+/register.*'))
   `expect(page).to_have_url(re.compile(r".*/courses/\d+/register.*"))`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`

<a id="tc-26-crs-zamezen-registrace-a-indikace-pln-obsazen-ho-b-hu-i-v-zva-pro-nep-ihl-en-ho"></a>
#### `TC-26-CRS`: Zamezení registrace a indikace plně obsazeného běhu i výzva pro nepřihlášeného.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc26_crs_indication_when_capacity_full_or_unauthenticated()` |
| **Testovací třída** | `TestCoursesCatalog` |
| **Zdrojový soubor** | [`tests/courses/test_courses.py:118`](tests/courses/test_courses.py#L118) |
| **Pytest Markery** | `@courses`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail`
   `course_detail = CourseDetailPage(page, course_id=1)`
2. **🌐 Navigace:** Otevření stránky `course_detail` — *(1. Krok: Nepřihlášený návštěvník nemá tlačítko přímého zápisu, ale výzvu k přihlášení/registraci)*
   `course_detail.open()`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.guest_registration_prompt` na stránce
   `expect(course_detail.guest_registration_prompt).to_be_visible()`
4. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password']) — *(2. Krok: Přihlášený zákazník na detailu kurzu – ověření plně obsazeného termínu)*
   `login_user(page, test_user["email"], test_user["password"])`
5. **🌐 Navigace:** Otevření stránky `course_detail`
   `course_detail.open()`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.full_iteration` na stránce — *(Vyhledání běhu s plně obsazenou kapacitou (např. 12/12))*
   `expect(course_detail.full_iteration).to_be_visible()`
7. **🔍 Kontrola:** Ověření, že text prvku `course_detail.full_iteration` obsahuje re.compile('Kapacita:\\s*12/12')
   `expect(course_detail.full_iteration).to_contain_text(re.compile(r"Kapacita:\s*12/12"))`
8. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `course_detail.full_iteration.get_by_test_id('registration_link')` — *(Zamezení registrace: plně obsazený běh nemá tlačítko pro registraci)*
   `expect(course_detail.full_iteration.get_by_test_id("registration_link")).not_to_be_visible()`

<a id="tc-89-crs-skryt-v-zvy-k-registraci-pro-p-ihl-en-ho-u-ivatele-a-hrani-n-zobrazen-ceny-v-katalogu"></a>
#### `TC-89-CRS`: Skrytí výzvy k registraci pro přihlášeného uživatele a hraniční zobrazení ceny v katalogu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc89_crs_hide_registration_prompt_and_boundary_prices_in_catalog()` |
| **Testovací třída** | `TestCoursesCatalog` |
| **Zdrojový soubor** | [`tests/courses/test_courses.py:138`](tests/courses/test_courses.py#L138) |
| **Pytest Markery** | `@courses`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_user(page, test_user['email'], ...)` -> `courses_page` — *(1. ARRANGE: Přihlášení zákazníka a vyhledání kurzů s desetinnou a nulovou cenou v katalogu)*
   `courses_page = login_user(page, test_user["email"], test_user["password"])`
2. **⚙️ Příprava:** Nastavení lokální proměnné `decimal_course` = `courses_page.find_course_with_decimal_price()`
   `decimal_course = courses_page.find_course_with_decimal_price()`
3. **⚙️ Příprava:** Nastavení lokální proměnné `zero_course` = `courses_page.find_course_with_zero_price()`
   `zero_course = courses_page.find_course_with_zero_price()`
4. **⚙️ Příprava:** Nastavení lokální proměnné `expected_rounded_price` = `int(Decimal(str(decimal_course['price'])).quantize(Decimal('1')))`
   `expected_rounded_price = int( Decimal(str(decimal_course["price"])).quantize(Decimal("1"), rounding=ROUND_HALF_UP) )`
5. **🌐 Navigace:** Otevření stránky `courses_page` — *(2. ACT: Otevření katalogu kurzů jako přihlášený zákazník)*
   `courses_page.open()`
6. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL) — *(3. ASSERT: 3úrovňové ověření (Routing, Session, Data State / UI Feedback))*
   `expect(page).to_have_url(courses_page.URL)`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce
   `expect(courses_page.courses_header).to_be_visible()`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.primary_course_card` na stránce
   `expect(courses_page.primary_course_card).to_be_visible()`
10. **🔍 Kontrola:** Ověření, že počet prvků `courses_page.course_card_items` není 0
   `expect(courses_page.course_card_items).not_to_have_count(0)`
11. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `courses_page.guest_registration_prompt` — *(Výzva k registraci pod katalogem se přihlášenému uživateli nezobrazuje (US-08 AK-5))*
   `expect(courses_page.guest_registration_prompt).not_to_be_visible()`
12. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `courses_page.guest_registration_link`
   `expect(courses_page.guest_registration_link).not_to_be_visible()`
13. **⚙️ Příprava:** Nastavení lokální proměnné `decimal_card` = `courses_page.get_course_card_by_name(decimal_course['name'])` — *(Hraniční zobrazení desetinné ceny (zaokrouhlena matematicky na celé koruny bez desetinných míst))*
   `decimal_card = courses_page.get_course_card_by_name(decimal_course["name"])`
14. **🔍 Kontrola:** Ověření viditelnosti prvku `decimal_card` na stránce
   `expect(decimal_card).to_be_visible()`
15. **⚙️ Příprava:** Nastavení lokální proměnné `decimal_price_locator` = `courses_page.get_card_price(decimal_card)`
   `decimal_price_locator = courses_page.get_card_price(decimal_card)`
16. **🔍 Kontrola:** Ověření přesného textu prvku `decimal_price_locator` (očekáváno: ...)
   `expect(decimal_price_locator).to_have_text(f"Cena: {expected_rounded_price} Kč")`
17. **🔍 Kontrola:** Ověření, že text prvku `decimal_price_locator` neobsahuje '.'
   `expect(decimal_price_locator).not_to_contain_text(".")`
18. **🔍 Kontrola:** Ověření, že text prvku `decimal_price_locator` neobsahuje ','
   `expect(decimal_price_locator).not_to_contain_text(",")`
19. **⚙️ Příprava:** Nastavení lokální proměnné `zero_card` = `courses_page.get_course_card_by_name(zero_course['name'])` — *(Hraniční zobrazení ceny 0 Kč bez chyby (US-08 AK-2))*
   `zero_card = courses_page.get_course_card_by_name(zero_course["name"])`
20. **🔍 Kontrola:** Ověření viditelnosti prvku `zero_card` na stránce
   `expect(zero_card).to_be_visible()`
21. **🔍 Kontrola:** Ověření přesného textu prvku `courses_page.get_card_price(zero_card)` (očekáváno: 'Cena: 0 Kč')
   `expect(courses_page.get_card_price(zero_card)).to_have_text("Cena: 0 Kč")`

<a id="tc-90-crs-hrani-n-a-negativn-stavy-detailu-kurzu-kurz-bez-term-n-skryt-cta-neexistuj-c-id"></a>
#### `TC-90-CRS`: Hraniční a negativní stavy detailu kurzu (kurz bez termínů, skrytí CTA, neexistující ID).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc90_crs_course_detail_boundary_and_negative_states()` |
| **Testovací třída** | `TestCoursesCatalog` |
| **Zdrojový soubor** | [`tests/courses/test_courses.py:178`](tests/courses/test_courses.py#L178) |
| **Pytest Markery** | `@courses`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password']) — *(1. ARRANGE: Přihlášení zákazníka a nalezení platného kurzu bez vypsaných termínů (0 běhů))*
   `login_user(page, test_user["email"], test_user["password"])`
2. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page).find_course_without_iterations()` do proměnné `empty_course_id`
   `empty_course_id = CourseDetailPage(page).find_course_without_iterations()`
3. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail`
   `course_detail = CourseDetailPage(page, course_id=empty_course_id)`
4. **⚙️ Příprava:** Inicializace Page Objectu `NotFoundPage(page)` do proměnné `not_found_page`
   `not_found_page = NotFoundPage(page)`
5. **🌐 Navigace:** Otevření stránky `course_detail` — *(2. ACT & ASSERT (Část 1): Detail kurzu bez vypsaných termínů a skrytí výzvy k registraci)*
   `course_detail.open()`
6. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: course_detail.URL)
   `expect(page).to_have_url(course_detail.URL)`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.navbar.logout_button` na stránce
   `expect(course_detail.navbar.logout_button).to_be_visible()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.container` na stránce
   `expect(course_detail.container).to_be_visible()`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.heading` na stránce
   `expect(course_detail.heading).to_be_visible()`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.description` na stránce
   `expect(course_detail.description).to_be_visible()`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.price` na stránce
   `expect(course_detail.price).to_be_visible()`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.runs_heading` na stránce
   `expect(course_detail.runs_heading).to_be_visible()`
13. **🔍 Kontrola:** Ověření přesného počtu prvků `course_detail.iterations`: 0
   `expect(course_detail.iterations).to_have_count(0)`
14. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `course_detail.guest_registration_prompt`
   `expect(course_detail.guest_registration_prompt).not_to_be_visible()`
15. **🌐 Navigace:** Otevření stránky `course_detail` — *(3. ACT & ASSERT (Část 2): Neexistující ID kurzu /courses/999999 -> srozumitelná 404 s návratem)*
   `course_detail.open(course_id=999999)`
16. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.not_found_message` na stránce
   `expect(not_found_page.not_found_message).to_be_visible()`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.return_link` na stránce
   `expect(not_found_page.return_link).to_be_visible()`

<a id="tc-91-crs-hrani-n-kapacita-posledn-voln-m-sto-a-zamezen-p-m-ho-z-pisu-na-pln-b-h-p-es-url"></a>
#### `TC-91-CRS`: Hraniční kapacita (poslední volné místo) a zamezení přímého zápisu na plný běh přes URL.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc91_crs_boundary_last_slot_and_direct_full_enrollment_block()` |
| **Testovací třída** | `TestCoursesCatalog` |
| **Zdrojový soubor** | [`tests/courses/test_courses.py:206`](tests/courses/test_courses.py#L206) |
| **Pytest Markery** | `@courses`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_lecturer(page)` -> `courses_page` — *(1. ARRANGE: Izolovaný kurz s kapacitou 1 a 2 běhy (Běh A: 0/1 = poslední volné místo, Běh B: 1/1 = plný))*
   `courses_page = login_lecturer(page)`
2. **⚙️ Příprava:** Nastavení lokální proměnné `unique_suffix` = `uuid.uuid4().hex[...]`
   `unique_suffix = uuid.uuid4().hex[:8]`
3. **⚙️ Příprava:** Nastavení lokální proměnné `course_name` = `...`
   `course_name = f"AUTOTEST TC91 Cap1 {unique_suffix}"`
4. **⚙️ Příprava:** Inicializace Page Objectu `CreateCoursePage(page)` do proměnné `create_course_page`
   `create_course_page = CreateCoursePage(page)`
5. **🌐 Navigace:** Otevření stránky `create_course_page`
   `create_course_page.open()`
6. **✍️ Vstup:** Vyplnění pole `course_form` hodnotou 
   `create_course_page.fill_course_form( name=course_name, description="Izolovaný kurz pro test hraniční kapacity TC-91-CRS", capacity="1", price="1500", file_path=IMAGE_16_9, )`
7. **▶️ Krok:** Vyvolání akce `create_course_page.submit()`
   `create_course_page.submit()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce
   `expect(courses_page.courses_header).to_be_visible()`
9. **⚙️ Příprava:** Nastavení lokální proměnné `course_id` = `courses_page.find_course_id_by_name(course_name)`
   `course_id = courses_page.find_course_id_by_name(course_name)`
10. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail`
   `course_detail = CourseDetailPage(page, course_id=course_id)`
11. **⚙️ Příprava:** Inicializace Page Objectu `CreateIterationPage(page)` do proměnné `create_iter_page`
   `create_iter_page = CreateIterationPage(page)`
12. **🌐 Navigace:** Otevření stránky `create_iter_page` — *(Vypsání Běhu A (zůstane s posledním volným místem 0/1))*
   `create_iter_page.open(course_id=course_id)`
13. **✍️ Vstup:** Vyplnění pole `iteration_form` hodnotou 
   `create_iter_page.fill_iteration_form( start_date="2026-12-01", end_date="2026-12-05", day="Pondělí", time="18:00", location="Online A", )`
14. **▶️ Krok:** Příkaz: `with page.expect_response( lambda r: "/api/courses" in r.url and r.request.method == "POST" ): create_iter_page.submit()`
   `with page.expect_response( lambda r: "/api/courses" in r.url and r.request.method == "POST" ): create_iter_page.submit()`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.container` na stránce
   `expect(course_detail.container).to_be_visible()`
16. **🌐 Navigace:** Otevření stránky `create_iter_page` — *(Vypsání Běhu B (bude zaplněn prvním zákazníkem na 1/1))*
   `create_iter_page.open(course_id=course_id)`
17. **✍️ Vstup:** Vyplnění pole `iteration_form` hodnotou 
   `create_iter_page.fill_iteration_form( start_date="2026-12-10", end_date="2026-12-15", day="Úterý", time="18:00", location="Online B", )`
18. **▶️ Krok:** Příkaz: `with page.expect_response( lambda r: "/api/courses" in r.url and r.request.method == "POST" ): create_iter_page.submit()`
   `with page.expect_response( lambda r: "/api/courses" in r.url and r.request.method == "POST" ): create_iter_page.submit()`
19. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.container` na stránce
   `expect(course_detail.container).to_be_visible()`
20. **⚙️ Příprava:** Nastavení lokální proměnné `iterations` = `course_detail.get_iterations()`
   `iterations = course_detail.get_iterations()`
21. **⚙️ Příprava:** Nastavení lokální proměnné `iter_a_id` = `iterations[0]['id']`
   `iter_a_id = iterations[0]["id"]`
22. **⚙️ Příprava:** Nastavení lokální proměnné `iter_b_id` = `iterations[1]['id']`
   `iter_b_id = iterations[1]["id"]`
23. **🚪 Odhlášení:** Odhlášení uživatele z portálu
   `logout_user(page)`
24. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(Zaplnění Běhu B prvním zákazníkem na 1/1 (plná kapacita))*
   `register_and_login_user(page)`
25. **⚙️ Příprava:** Inicializace Page Objectu `EnrollmentPage(page)` do proměnné `enrollment_page`
   `enrollment_page = EnrollmentPage(page)`
26. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page`
   `my_courses_page = MyCoursesPage(page)`
27. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda dialog: dialog.accept())`
28. **🌐 Navigace:** Otevření stránky `enrollment_page`
   `enrollment_page.open(iter_b_id)`
29. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
   `enrollment_page.fill_enrollment_form(phone="+420777111222", ico=generate_valid_ico())`
30. **▶️ Krok:** Příkaz: `with page.expect_response( lambda r: f"/api/courses/enroll/{iter_b_id}" in r.url and r.request.method == "POST" ): enrollment_page.submit()`
   `with page.expect_response( lambda r: f"/api/courses/enroll/{iter_b_id}" in r.url and r.request.method == "POST" ): enrollment_page.submit()`
31. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
32. **🚪 Odhlášení:** Odhlášení uživatele z portálu
   `logout_user(page)`
33. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(Registrace druhého zákazníka pro samotné ověření BVA scénáře)*
   `register_and_login_user(page)`
34. **🌐 Navigace:** Otevření stránky `course_detail` — *(2. ACT & ASSERT (Krok 1): Běh A s posledním volným místem (0/1) má tlačítko registrace a přesměruje)*
   `course_detail.open()`
35. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: course_detail.URL)
   `expect(page).to_have_url(course_detail.URL)`
36. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.navbar.logout_button` na stránce
   `expect(course_detail.navbar.logout_button).to_be_visible()`
37. **⚙️ Příprava:** Nastavení lokální proměnné `iteration_a` = `course_detail.get_iteration(1)`
   `iteration_a = course_detail.get_iteration(1)`
38. **⚙️ Příprava:** Nastavení lokální proměnné `iteration_b` = `course_detail.get_iteration(2)`
   `iteration_b = course_detail.get_iteration(2)`
39. **🔍 Kontrola:** Ověření viditelnosti prvku `iteration_a` na stránce
   `expect(iteration_a).to_be_visible()`
40. **🔍 Kontrola:** Ověření, že text prvku `iteration_a` obsahuje re.compile('Kapacita:\\s*0/1')
   `expect(iteration_a).to_contain_text(re.compile(r"Kapacita:\s*0/1"))`
41. **⚙️ Příprava:** Nastavení lokální proměnné `enroll_btn_a` = `course_detail.get_iteration_enroll_button(iteration_a)`
   `enroll_btn_a = course_detail.get_iteration_enroll_button(iteration_a)`
42. **🔍 Kontrola:** Ověření viditelnosti prvku `enroll_btn_a` na stránce
   `expect(enroll_btn_a).to_be_visible()`
43. **🔍 Kontrola:** Ověření přesného textu prvku `enroll_btn_a` (očekáváno: 'Nezávazná registrace')
   `expect(enroll_btn_a).to_have_text("Nezávazná registrace")`
44. **🔍 Kontrola:** Ověření viditelnosti prvku `iteration_b` na stránce — *(Běh B je plný (1/1) a v UI tlačítko registrace nezobrazuje)*
   `expect(iteration_b).to_be_visible()`
45. **🔍 Kontrola:** Ověření, že text prvku `iteration_b` obsahuje re.compile('Kapacita:\\s*1/1')
   `expect(iteration_b).to_contain_text(re.compile(r"Kapacita:\s*1/1"))`
46. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `course_detail.get_iteration_enroll_button(iteration_b)`
   `expect(course_detail.get_iteration_enroll_button(iteration_b)).not_to_be_visible()`
47. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `enroll_btn_a` — *(Kliknutí na registraci u Běhu A přesměruje do objednávkového formuláře)*
   `enroll_btn_a.click()`
48. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: enrollment_page.get_url(iter_a_id))
   `expect(page).to_have_url(enrollment_page.get_url(iter_a_id))`
49. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
50. **🌐 Navigace:** Otevření stránky `enrollment_page` — *(3. ACT & ASSERT (Krok 2): Přímý pokus o zápis na plně obsazený Běh B (1/1) přes URL)*
   `enrollment_page.open(iter_b_id)`
51. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
   `enrollment_page.fill_enrollment_form(phone="+420777333444", ico=generate_valid_ico())`
52. **▶️ Krok:** Příkaz: `with page.expect_response( lambda r: f"/api/courses/enroll/{iter_b_id}" in r.url and r.request.method == "POST" ) as enroll_resp_info: enrollment_page.submit()`
   `with page.expect_response( lambda r: f"/api/courses/enroll/{iter_b_id}" in r.url and r.request.method == "POST" ) as enroll_resp_info: enrollment_page.submit()`
53. **⚙️ Příprava:** Nastavení lokální proměnné `enroll_response` = `enroll_resp_info.value`
   `enroll_response = enroll_resp_info.value`
54. **⚙️ Příprava:** Nastavení lokální proměnné `users_count_after` = `course_detail.get_iteration_users_count(iter_b_id)`
   `users_count_after = course_detail.get_iteration_users_count(iter_b_id)`
55. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert enroll_response.status >= 400, ( f"Backend měl zamítnout zápis na plný běh {iter_b_id} (1/1), " f"ale vrátil HTTP {enroll_response.status}." )` (Očekáváno: ...)
   `assert enroll_response.status >= 400, ( f"Backend měl zamítnout zápis na plný běh {iter_b_id} (1/1), " f"ale vrátil HTTP {enroll_response.status}." )`
56. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert users_count_after == 1, ( f"Kapacita plného běhu {iter_b_id} byla překročena na {users_count_after}/1." )` (Očekáváno: ...)
   `assert users_count_after == 1, ( f"Kapacita plného běhu {iter_b_id} byla překročena na {users_count_after}/1." )`

<a id="modul-enr"></a>
### 📝 Modul: Zápis na kurz a Moje kurzy (ENR)

*Počet testů v modulu: **15** | Celkem akcí: **160** | Celkem kontrol: **138***

<a id="tc-27-enr-sp-n-z-pis-na-kurz-s-platn-m-telefonem-a-platn-m-i-o"></a>
#### `TC-27-ENR`: Úspěšný zápis na kurz s platným telefonem a platným IČO.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc27_enr_successful_enrollment_with_ico_and_phone()` |
| **Testovací třída** | `TestCourseEnrollment` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:45`](tests/enrollment/test_enrollment.py#L45) |
| **Pytest Markery** | `@enrollment`, `@smoke` |
| **Automatické předpoklady (Fixtures)** | `setup_logged_in_user` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail` — *(1. ARRANGE: Otevření detailu kurzu a přechod do formuláře zápisu)*
   `course_detail = CourseDetailPage(page, course_id=1)`
2. **🌐 Navigace:** Otevření stránky `course_detail`
   `course_detail.open()`
3. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `course_detail_first_enroll_button`
   `course_detail.click_first_enroll_button()`
4. **⚙️ Příprava:** Inicializace Page Objectu `EnrollmentPage(page)` do proměnné `enrollment_page`
   `enrollment_page = EnrollmentPage(page)`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
6. **🎲 Test Data:** Dynamické generování testovacích dat `generate_valid_ico()` -> `valid_ico`
   `valid_ico = generate_valid_ico()`
7. **⚙️ Příprava:** Nastavení lokální proměnné `valid_phone` = `'+420 777 123 456'`
   `valid_phone = "+420 777 123 456"`
8. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou  — *(2. ACT: Vyplnění platných údajů a odeslání nezávazné registrace)*
   `enrollment_page.fill_enrollment_form(phone=valid_phone, ico=valid_ico)`
9. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `enrollment_page.phone_input` (očekáváno: valid_phone)
   `expect(enrollment_page.phone_input).to_have_value(valid_phone)`
10. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `enrollment_page.ico_input` (očekáváno: valid_ico)
   `expect(enrollment_page.ico_input).to_have_value(valid_ico)`
11. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
12. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page` — *(3. ASSERT: 3úrovňové ověření (Routing, Session, Data State a propsání do profilu))*
   `my_courses_page = MyCoursesPage(page)`
13. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
14. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.logout_button` na stránce
   `expect(my_courses_page.navbar.logout_button).to_be_visible()`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.section` na stránce
   `expect(my_courses_page.section).to_be_visible()`
16. **🔍 Kontrola:** Ověření, že text prvku `my_courses_page.section` obsahuje 'Mé zapsané kurzy'
   `expect(my_courses_page.section).to_contain_text("Mé zapsané kurzy")`
17. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page` — *(Ověření propsání zadaných údajů do profilu zákazníka (US-11 AK-7))*
   `profile_page = ProfilePage(page)`
18. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
19. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.phone_input` (očekáváno: valid_phone)
   `expect(profile_page.phone_input).to_have_value(valid_phone)`
20. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.ico_input` (očekáváno: valid_ico)
   `expect(profile_page.ico_input).to_have_value(valid_ico)`

<a id="tc-28-enr-sp-n-z-pis-na-kurz-bez-vypln-n-ho-i-o-i-o-je-nepovinn"></a>
#### `TC-28-ENR`: Úspěšný zápis na kurz bez vyplněného IČO (IČO je nepovinné).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc28_enr_successful_enrollment_without_ico()` |
| **Testovací třída** | `TestCourseEnrollment` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:78`](tests/enrollment/test_enrollment.py#L78) |
| **Pytest Markery** | `@enrollment`, `@regression` |
| **Automatické předpoklady (Fixtures)** | `setup_logged_in_user` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail` — *(1. ARRANGE: Otevření detailu kurzu a přechod do formuláře zápisu)*
   `course_detail = CourseDetailPage(page, course_id=1)`
2. **🌐 Navigace:** Otevření stránky `course_detail`
   `course_detail.open()`
3. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `course_detail_first_enroll_button`
   `course_detail.click_first_enroll_button()`
4. **⚙️ Příprava:** Inicializace Page Objectu `EnrollmentPage(page)` do proměnné `enrollment_page`
   `enrollment_page = EnrollmentPage(page)`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
6. **⚙️ Příprava:** Nastavení lokální proměnné `valid_phone` = `'777123456'`
   `valid_phone = "777123456"`
7. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou  — *(2. ACT: Vyplnění pouze telefonu (IČO nepovinné) a odeslání)*
   `enrollment_page.fill_enrollment_form(phone=valid_phone, ico="")`
8. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `enrollment_page.phone_input` (očekáváno: valid_phone)
   `expect(enrollment_page.phone_input).to_have_value(valid_phone)`
9. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `enrollment_page.ico_input` (očekáváno: '')
   `expect(enrollment_page.ico_input).to_have_value("")`
10. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
11. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page` — *(3. ASSERT: Přesměrování do Moje kurzy a zobrazení zapsaných kurzů)*
   `my_courses_page = MyCoursesPage(page)`
12. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.logout_button` na stránce
   `expect(my_courses_page.navbar.logout_button).to_be_visible()`
14. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.section` na stránce
   `expect(my_courses_page.section).to_be_visible()`

<a id="tc-29-enr-z-pis-s-neplatn-m-i-o-chyba-kontroln-ho-sou-tu-modulo-11"></a>
#### `TC-29-ENR`: Zápis s neplatným IČO (chyba kontrolního součtu modulo 11).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc29_enr_invalid_ico_validation()` |
| **Testovací třída** | `TestCourseEnrollment` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:103`](tests/enrollment/test_enrollment.py#L103) |
| **Pytest Markery** | `@enrollment`, `@regression` |
| **Automatické předpoklady (Fixtures)** | `setup_logged_in_user` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail`
   `course_detail = CourseDetailPage(page, course_id=1)`
2. **🌐 Navigace:** Otevření stránky `course_detail`
   `course_detail.open()`
3. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `course_detail_first_enroll_button`
   `course_detail.click_first_enroll_button()`
4. **⚙️ Příprava:** Inicializace Page Objectu `EnrollmentPage(page)` do proměnné `enrollment_page`
   `enrollment_page = EnrollmentPage(page)`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
6. **🎲 Test Data:** Dynamické generování testovacích dat `generate_invalid_ico()` -> `invalid_ico`
   `invalid_ico = generate_invalid_ico()`
7. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
   `enrollment_page.fill_enrollment_form(phone="777123456", ico=invalid_ico)`
8. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce — *(Uživatel zůstává na formuláři, objednávka není dokončena)*
   `expect(enrollment_page.form).to_be_visible()`

<a id="tc-30-enr-z-pis-s-neplatn-m-telefonem-m-n-ne-9-slic"></a>
#### `TC-30-ENR`: Zápis s neplatným telefonem (méně než 9 číslic).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc30_enr_short_phone_validation()` |
| **Testovací třída** | `TestCourseEnrollment` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:120`](tests/enrollment/test_enrollment.py#L120) |
| **Pytest Markery** | `@enrollment`, `@regression` |
| **Automatické předpoklady (Fixtures)** | `setup_logged_in_user` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail`
   `course_detail = CourseDetailPage(page, course_id=1)`
2. **🌐 Navigace:** Otevření stránky `course_detail`
   `course_detail.open()`
3. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `course_detail_first_enroll_button`
   `course_detail.click_first_enroll_button()`
4. **⚙️ Příprava:** Inicializace Page Objectu `EnrollmentPage(page)` do proměnné `enrollment_page`
   `enrollment_page = EnrollmentPage(page)`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
6. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
   `enrollment_page.fill_enrollment_form(phone="12345", ico=generate_valid_ico())`
7. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce — *(Formulář se neodešle a zůstává zobrazen)*
   `expect(enrollment_page.form).to_be_visible()`

<a id="tc-31-enr-zobrazen-p-ehledu-m-ch-zapsan-ch-kurz-a-detailu-lekc"></a>
#### `TC-31-ENR`: Zobrazení přehledu mých zapsaných kurzů a detailu lekcí.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc31_enr_my_courses_overview_display()` |
| **Testovací třída** | `TestCourseEnrollment` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:136`](tests/enrollment/test_enrollment.py#L136) |
| **Pytest Markery** | `@enrollment`, `@smoke` |
| **Automatické předpoklady (Fixtures)** | `setup_logged_in_user` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page` — *(1. ARRANGE: Otevření sekce Moje kurzy pro přihlášeného studenta)*
   `my_courses_page = MyCoursesPage(page)`
2. **🌐 Navigace:** Otevření stránky `my_courses_page`
   `my_courses_page.open()`
3. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL) — *(2. ASSERT: 3úrovňové ověření (Routing, Session, Data State) | Routing & Session (AK-1))*
   `expect(page).to_have_url(my_courses_page.URL)`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.logout_button` na stránce
   `expect(my_courses_page.navbar.logout_button).to_be_visible()`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.header` na stránce
   `expect(my_courses_page.header).to_be_visible()`
6. **🔍 Kontrola:** Ověření přesného textu prvku `my_courses_page.title` (očekáváno: 'Mé zapsané kurzy')
   `expect(my_courses_page.title).to_have_text("Mé zapsané kurzy")`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.primary_course_card` na stránce — *(Karta zapsaného kurzu a její atributy: název, popis, cena, obrázek (AK-2, AK-3))*
   `expect(my_courses_page.primary_course_card).to_be_visible()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.course_name` na stránce
   `expect(my_courses_page.course_name).to_be_visible()`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.course_description` na stránce
   `expect(my_courses_page.course_description).to_be_visible()`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.course_price` na stránce
   `expect(my_courses_page.course_price).to_be_visible()`
11. **🔍 Kontrola:** Ověření, že text prvku `my_courses_page.course_price` obsahuje 'Kč'
   `expect(my_courses_page.course_price).to_contain_text("Kč")`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.course_image` na stránce
   `expect(my_courses_page.course_image).to_be_visible()`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.date_time_from` na stránce — *(Organizační údaje lekcí běhu kurzu: data, den, čas, místo (AK-4, AK-5, AK-6))*
   `expect(my_courses_page.date_time_from).to_be_visible()`
14. **🔍 Kontrola:** Ověření, že text prvku `my_courses_page.date_time_from` obsahuje 'První lekce:'
   `expect(my_courses_page.date_time_from).to_contain_text("První lekce:")`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.date_time_to` na stránce
   `expect(my_courses_page.date_time_to).to_be_visible()`
16. **🔍 Kontrola:** Ověření, že text prvku `my_courses_page.date_time_to` obsahuje 'Poslední lekce:'
   `expect(my_courses_page.date_time_to).to_contain_text("Poslední lekce:")`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.day_information` na stránce
   `expect(my_courses_page.day_information).to_be_visible()`
18. **🔍 Kontrola:** Ověření, že text prvku `my_courses_page.day_information` obsahuje 'Kdy:'
   `expect(my_courses_page.day_information).to_contain_text("Kdy:")`
19. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.place_information` na stránce
   `expect(my_courses_page.place_information).to_be_visible()`
20. **🔍 Kontrola:** Ověření, že text prvku `my_courses_page.place_information` obsahuje 'Kde:'
   `expect(my_courses_page.place_information).to_contain_text("Kde:")`
21. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `my_courses_page_course_detail` — *(Přechod na detail daného kurzu (AK-7))*
   `my_courses_page.click_course_detail()`
22. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail`
   `course_detail = CourseDetailPage(page, course_id=1)`
23. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: course_detail.URL)
   `expect(page).to_have_url(course_detail.URL)`
24. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail.container` na stránce
   `expect(course_detail.container).to_be_visible()`

<a id="tc-48-enr-zobrazen-sekce-moje-kurzy-bez-aktivn-ch-z-pis-empty-state"></a>
#### `TC-48-ENR`: Zobrazení sekce Moje kurzy bez aktivních zápisů (Empty State).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc48_enr_empty_state_my_courses_without_enrollments()` |
| **Testovací třída** | `TestMyCoursesOverview` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:182`](tests/enrollment/test_enrollment.py#L182) |
| **Pytest Markery** | `@enrollment`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(===================================================================== | 1. ARRANGE: Registrace a přihlášení nového uživatele bez zapsaných kurzů | =====================================================================)*
   `register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page`
   `my_courses_page = MyCoursesPage(page)`
3. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `my_courses_page.navbar_my_courses` — *(===================================================================== | 2. ACT: Přechod do sekce Moje kurzy přes horní navigaci | =====================================================================)*
   `my_courses_page.navbar.click_my_courses()`
4. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL) — *(===================================================================== | 3. ASSERT: 3úrovňová validace (Routing, Session, Data State - Empty) | ===================================================================== | Úroveň 1: Routing)*
   `expect(page).to_have_url(my_courses_page.URL)`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.logout_button` na stránce — *(Úroveň 2: Session)*
   `expect(my_courses_page.navbar.logout_button).to_be_visible()`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.section` na stránce — *(Úroveň 3: Data State / UI Feedback (zobrazení sekce a absence kurzových karet))*
   `expect(my_courses_page.section).to_be_visible()`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.header` na stránce
   `expect(my_courses_page.header).to_be_visible()`
8. **🔍 Kontrola:** Ověření přesného textu prvku `my_courses_page.title` (očekáváno: 'Mé zapsané kurzy')
   `expect(my_courses_page.title).to_have_text("Mé zapsané kurzy")`
9. **🔍 Kontrola:** Ověření přesného počtu prvků `my_courses_page.course_cards`: 0
   `expect(my_courses_page.course_cards).to_have_count(0)`

<a id="tc-52-enr-odm-tnut-duplicitn-ho-z-pisu-na-tent-b-h-kurzu"></a>
#### `TC-52-ENR`: Odmítnutí duplicitního zápisu na tentýž běh kurzu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc52_enr_reject_duplicate_enrollment_for_same_iteration()` |
| **Testovací třída** | `TestMyCoursesOverview` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:211`](tests/enrollment/test_enrollment.py#L211) |
| **Pytest Markery** | `@enrollment`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(1. ARRANGE: Registrace izolovaného zákazníka a první platný zápis na volný běh kurzu)*
   `register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail`
   `course_detail = CourseDetailPage(page, course_id=1)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `available_iterations` = `course_detail.get_available_iterations()`
   `available_iterations = course_detail.get_available_iterations(min_free_slots=2)`
4. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert available_iterations, "Kurz 1 nemá žádný volný běh s alespoň 2 místy pro TC-52-ENR."` (Očekáváno: 'Kurz 1 nemá žádný volný běh s alespoň 2 místy pro TC-52-ENR.')
   `assert available_iterations, "Kurz 1 nemá žádný volný běh s alespoň 2 místy pro TC-52-ENR."`
5. **⚙️ Příprava:** Nastavení lokální proměnné `iteration_id` = `available_iterations[0]['id']`
   `iteration_id = available_iterations[0]["id"]`
6. **🎲 Test Data:** Dynamické generování testovacích dat `generate_valid_ico()` -> `valid_ico`
   `valid_ico = generate_valid_ico()`
7. **⚙️ Příprava:** Nastavení lokální proměnné `valid_phone` = `'+420 777 123 456'`
   `valid_phone = "+420 777 123 456"`
8. **⚙️ Příprava:** Inicializace Page Objectu `EnrollmentPage(page)` do proměnné `enrollment_page`
   `enrollment_page = EnrollmentPage(page)`
9. **🌐 Navigace:** Otevření stránky `enrollment_page`
   `enrollment_page.open(iteration_id)`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
11. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
   `enrollment_page.fill_enrollment_form(phone=valid_phone, ico=valid_ico)`
12. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
13. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page`
   `my_courses_page = MyCoursesPage(page)`
14. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.logout_button` na stránce
   `expect(my_courses_page.navbar.logout_button).to_be_visible()`
16. **⚙️ Příprava:** Nastavení lokální proměnné `count_after_first_enrollment` = `course_detail.get_iteration_users_count(iteration_id)`
   `count_after_first_enrollment = course_detail.get_iteration_users_count(iteration_id)`
17. **🌐 Navigace:** Otevření stránky `enrollment_page` — *(2. ACT: Opakované otevření formuláře a odeslání duplicitního zápisu na tentýž běh)*
   `enrollment_page.open(iteration_id)`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
19. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
   `enrollment_page.fill_enrollment_form(phone=valid_phone, ico=valid_ico)`
20. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
21. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: enrollment_page.get_url(iteration_id)) — *(3. ASSERT: 3úrovňové ověření odmítnutí duplicitního zápisu (US-11 AK-6))*
   `expect(page).to_have_url(enrollment_page.get_url(iteration_id))`
22. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.navbar.logout_button` na stránce
   `expect(enrollment_page.navbar.logout_button).to_be_visible()`
23. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
24. **🔍 Kontrola:** Ověření, že text prvku `enrollment_page.form` obsahuje re.compile('již|přihlášen|zapsán|duplicit', re.IGNORECASE)
   `expect(enrollment_page.form).to_contain_text( re.compile(r"již|přihlášen|zapsán|duplicit", re.IGNORECASE) )`
25. **⚙️ Příprava:** Nastavení lokální proměnné `count_after_duplicate_attempt` = `course_detail.get_iteration_users_count(iteration_id)`
   `count_after_duplicate_attempt = course_detail.get_iteration_users_count(iteration_id)`
26. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert count_after_duplicate_attempt == count_after_first_enrollment, ( f"Obsazenost běhu {iteration_id} se po duplicitním zápisu zvýšila " f"z {count_after_first_enrollment} na {count_after_duplicate_attempt}." )` (Očekáváno: ...)
   `assert count_after_duplicate_attempt == count_after_first_enrollment, ( f"Obsazenost běhu {iteration_id} se po duplicitním zápisu zvýšila " f"z {count_after_first_enrollment} na {count_after_duplicate_attempt}." )`

<a id="tc-53-enr-zamezen-p-stupu-lektora-k-sekci-moje-kurzy"></a>
#### `TC-53-ENR`: Zamezení přístupu lektora k sekci Moje kurzy.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc53_enr_lecturer_cannot_access_my_courses()` |
| **Testovací třída** | `TestMyCoursesOverview` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:256`](tests/enrollment/test_enrollment.py#L256) |
| **Pytest Markery** | `@enrollment`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_lecturer(page)` -> `courses_page` — *(1. ARRANGE: Přihlášení lektora a ověření ustáleného stavu rozhraní)*
   `courses_page = login_lecturer(page)`
2. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL)`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.add_course_button` na stránce
   `expect(courses_page.add_course_button).to_be_visible()`
5. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `courses_page.navbar.my_courses_link` — *(2. ACT & ASSERT (Navigace): Položka „Moje kurzy“ se lektorovi v navigaci nezobrazuje)*
   `expect(courses_page.navbar.my_courses_link).not_to_be_visible()`
6. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page` — *(3. ACT & ASSERT (Přímá URL): Přímý přístup lektora na /my-courses musí být odmítnut)*
   `my_courses_page = MyCoursesPage(page)`
7. **🌐 Navigace:** Otevření stránky `my_courses_page`
   `my_courses_page.open()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.logout_button` na stránce
   `expect(my_courses_page.navbar.logout_button).to_be_visible()`
9. **🔍 Kontrola:** Kontrola `not_to_have_url` pro prvek `page` (my_courses_page.URL)
   `expect(page).not_to_have_url(my_courses_page.URL)`
10. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `my_courses_page.section`
   `expect(my_courses_page.section).not_to_be_visible()`

<a id="tc-54-enr-zobrazen-v-ech-zapsan-ch-b-h-t-ho-kurzu-v-moje-kurzy"></a>
#### `TC-54-ENR`: Zobrazení všech zapsaných běhů téhož kurzu v Moje kurzy.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc54_enr_my_courses_displays_all_enrolled_runs_of_same_course()` |
| **Testovací třída** | `TestMyCoursesOverview` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:275`](tests/enrollment/test_enrollment.py#L275) |
| **Pytest Markery** | `@enrollment`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(1. ARRANGE: Registrace izolovaného zákazníka a zápis na dva různé běhy téhož kurzu)*
   `register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail`
   `course_detail = CourseDetailPage(page, course_id=1)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `distinct_iterations` = `course_detail.get_distinct_available_iterations()`
   `distinct_iterations = course_detail.get_distinct_available_iterations( count=2, min_free_slots=1 )`
4. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert len(distinct_iterations) == 2, ( "Kurz 1 nemá alespoň 2 volné běhy s odlišnými termíny pro TC-54-ENR." )` (Očekáváno: 'Kurz 1 nemá alespoň 2 volné běhy s odlišnými termíny pro TC-54-ENR.')
   `assert len(distinct_iterations) == 2, ( "Kurz 1 nemá alespoň 2 volné běhy s odlišnými termíny pro TC-54-ENR." )`
5. **⚙️ Příprava:** Nastavení lokální proměnné `...` = `...`
   `first_iteration, second_iteration = distinct_iterations[0], distinct_iterations[1]`
6. **🎲 Test Data:** Dynamické generování testovacích dat `generate_valid_ico()` -> `valid_ico`
   `valid_ico = generate_valid_ico()`
7. **⚙️ Příprava:** Nastavení lokální proměnné `valid_phone` = `'+420 777 123 456'`
   `valid_phone = "+420 777 123 456"`
8. **⚙️ Příprava:** Inicializace Page Objectu `EnrollmentPage(page)` do proměnné `enrollment_page`
   `enrollment_page = EnrollmentPage(page)`
9. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page`
   `my_courses_page = MyCoursesPage(page)`
10. **🌐 Navigace:** Otevření stránky `enrollment_page` — *(Zápis na první běh (Běh A))*
   `enrollment_page.open(first_iteration["id"])`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
12. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
   `enrollment_page.fill_enrollment_form(phone=valid_phone, ico=valid_ico)`
13. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
14. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
15. **🌐 Navigace:** Otevření stránky `enrollment_page` — *(Zápis na druhý odlišný běh téhož kurzu (Běh B))*
   `enrollment_page.open(second_iteration["id"])`
16. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
17. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
   `enrollment_page.fill_enrollment_form(phone=valid_phone, ico=valid_ico)`
18. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
19. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
20. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `my_courses_page.navbar_my_courses` — *(2. ACT: Otevření přehledu Moje kurzy přes horní navigaci)*
   `my_courses_page.navbar.click_my_courses()`
21. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL) — *(3. ASSERT: 3úrovňové ověření (Routing, Session, Data State — zobrazení obou běhů))*
   `expect(page).to_have_url(my_courses_page.URL)`
22. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.logout_button` na stránce
   `expect(my_courses_page.navbar.logout_button).to_be_visible()`
23. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.section` na stránce
   `expect(my_courses_page.section).to_be_visible()`
24. **🔍 Kontrola:** Ověření přesného textu prvku `my_courses_page.title` (očekáváno: 'Mé zapsané kurzy')
   `expect(my_courses_page.title).to_have_text("Mé zapsané kurzy")`
25. **🔍 Kontrola:** Ověření přesného počtu prvků `my_courses_page.date_time_div`: 2
   `expect(my_courses_page.date_time_div).to_have_count(2)`
26. **🔍 Kontrola:** Ověření přesného počtu prvků `my_courses_page.date_time_from`: 2
   `expect(my_courses_page.date_time_from).to_have_count(2)`
27. **🔍 Kontrola:** Ověření přesného počtu prvků `my_courses_page.date_time_to`: 2
   `expect(my_courses_page.date_time_to).to_have_count(2)`
28. **🔍 Kontrola:** Ověření přesného počtu prvků `my_courses_page.day_information`: 2
   `expect(my_courses_page.day_information).to_have_count(2)`
29. **🔍 Kontrola:** Ověření přesného počtu prvků `my_courses_page.place_information`: 2
   `expect(my_courses_page.place_information).to_have_count(2)`

<a id="tc-92-enr-hrani-n-d-lky-telefonn-ho-sla-pr-zdn-vstup-mezery-min-1-min-nadm-rn-d-lka"></a>
#### `TC-92-ENR`: Hraniční délky telefonního čísla (prázdný vstup, mezery, min-1, min, nadměrná délka).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc92_enr_phone_boundary_lengths()` |
| **Testovací třída** | `TestCourseEnrollmentBoundaries` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:328`](tests/enrollment/test_enrollment.py#L328) |
| **Pytest Markery** | `@enrollment`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(1. ARRANGE: Registrace izolovaného zákazníka a otevření formuláře volného běhu kurzu)*
   `register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail`
   `course_detail = CourseDetailPage(page, course_id=1)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `available_iterations` = `course_detail.get_available_iterations()`
   `available_iterations = course_detail.get_available_iterations(min_free_slots=1)`
4. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert available_iterations, "Kurz 1 nemá žádný volný běh pro TC-92-ENR."` (Očekáváno: 'Kurz 1 nemá žádný volný běh pro TC-92-ENR.')
   `assert available_iterations, "Kurz 1 nemá žádný volný běh pro TC-92-ENR."`
5. **⚙️ Příprava:** Nastavení lokální proměnné `iteration_id` = `available_iterations[0]['id']`
   `iteration_id = available_iterations[0]["id"]`
6. **▶️ Krok:** Příkaz: `enroll_server_errors: list[int] = []`
   `enroll_server_errors: list[int] = []`
7. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda r: enroll_server_errors.append(r.status) if "/api/courses/enroll" in r.url and r.status >= 500 else None, )`
8. **⚙️ Příprava:** Inicializace Page Objectu `EnrollmentPage(page)` do proměnné `enrollment_page`
   `enrollment_page = EnrollmentPage(page)`
9. **🌐 Navigace:** Otevření stránky `enrollment_page`
   `enrollment_page.open(iteration_id)`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
11. **⚙️ Příprava:** Nastavení lokální proměnné `valid_ico` = `'25596641'`
   `valid_ico = "25596641"`
12. **⚙️ Příprava:** Nastavení lokální proměnné `invalid_phones` = `['', '         ', '12345678', ...]`
   `invalid_phones = [ "", "         ", "12345678", "7" * 256, ]`
13. **🔁 Cyklus:** Iterace kroků (`pro phone_value v invalid_phones`) — *(2. ACT & ASSERT (Negativní hraniční hodnoty): Neplatné délky musí být odmítnuty bez HTTP 500)*
   `for phone_value in invalid_phones:`
  1. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
     `enrollment_page.fill_enrollment_form(phone=phone_value, ico=valid_ico)`
  2. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
     `enrollment_page.submit()`
  3. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: enrollment_page.get_url(iteration_id))
     `expect(page).to_have_url(enrollment_page.get_url(iteration_id))`
  4. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.navbar.logout_button` na stránce
     `expect(enrollment_page.navbar.logout_button).to_be_visible()`
  5. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
     `expect(enrollment_page.form).to_be_visible()`
  6. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.phone_error` na stránce
     `expect(enrollment_page.phone_error).to_be_visible()`
  7. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not enroll_server_errors, ( f"Backend vrátil chybu serveru HTTP {enroll_server_errors} pro telefon délky {len(phone_value)}." )` (Očekáváno: ...)
     `assert not enroll_server_errors, ( f"Backend vrátil chybu serveru HTTP {enroll_server_errors} pro telefon délky {len(phone_value)}." )`
14. **⚙️ Příprava:** Nastavení lokální proměnné `valid_min_phone` = `'777123456'` — *(3. ACT & ASSERT (Hraniční min = 9 číslic): Platný 9místný telefon projde a dokončí zápis)*
   `valid_min_phone = "777123456"`
15. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
   `enrollment_page.fill_enrollment_form(phone=valid_min_phone, ico=valid_ico)`
16. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `enrollment_page.phone_input` (očekáváno: valid_min_phone)
   `expect(enrollment_page.phone_input).to_have_value(valid_min_phone)`
17. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
18. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page`
   `my_courses_page = MyCoursesPage(page)`
19. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
20. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.logout_button` na stránce
   `expect(my_courses_page.navbar.logout_button).to_be_visible()`
21. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.section` na stránce
   `expect(my_courses_page.section).to_be_visible()`
22. **🔍 Kontrola:** Ověření přesného textu prvku `my_courses_page.title` (očekáváno: 'Mé zapsané kurzy')
   `expect(my_courses_page.title).to_have_text("Mé zapsané kurzy")`
23. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.get_course_card(1)` na stránce
   `expect(my_courses_page.get_course_card(1)).to_be_visible()`

<a id="tc-93-enr-hrani-n-d-lky-a-okrajov-p-pady-validace-i-o-7-9-slic-mezery-vodn-nuly-modulo-11"></a>
#### `TC-93-ENR`: Hraniční délky a okrajové případy validace IČO (7/9 číslic, mezery, úvodní nuly, modulo 11).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc93_enr_ico_boundary_lengths_and_edge_cases()` |
| **Testovací třída** | `TestCourseEnrollmentBoundaries` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:385`](tests/enrollment/test_enrollment.py#L385) |
| **Pytest Markery** | `@enrollment`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(1. ARRANGE: Registrace izolovaného zákazníka a výběr volných běhů kurzu)*
   `register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail`
   `course_detail = CourseDetailPage(page, course_id=1)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `available_iterations` = `course_detail.get_available_iterations()`
   `available_iterations = course_detail.get_available_iterations(min_free_slots=1)`
4. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert len(available_iterations) >= 3, "Kurz 1 nemá alespoň 3 volné běhy pro TC-93-ENR."` (Očekáváno: 'Kurz 1 nemá alespoň 3 volné běhy pro TC-93-ENR.')
   `assert len(available_iterations) >= 3, "Kurz 1 nemá alespoň 3 volné běhy pro TC-93-ENR."`
5. **▶️ Krok:** Příkaz: `enroll_server_errors: list[int] = []`
   `enroll_server_errors: list[int] = []`
6. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda r: enroll_server_errors.append(r.status) if "/api/courses/enroll" in r.url and r.status >= 500 else None, )`
7. **⚙️ Příprava:** Inicializace Page Objectu `EnrollmentPage(page)` do proměnné `enrollment_page`
   `enrollment_page = EnrollmentPage(page)`
8. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page`
   `my_courses_page = MyCoursesPage(page)`
9. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
10. **⚙️ Příprava:** Nastavení lokální proměnné `valid_phone` = `'777123456'`
   `valid_phone = "777123456"`
11. **⚙️ Příprava:** Nastavení lokální proměnné `first_iter_id` = `available_iterations[0]['id']`
   `first_iter_id = available_iterations[0]["id"]`
12. **🌐 Navigace:** Otevření stránky `enrollment_page`
   `enrollment_page.open(first_iter_id)`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
14. **🔁 Cyklus:** Iterace kroků (`pro invalid_ico v ...`) — *(2. ACT & ASSERT (7 číslic, 9 číslic, 256 číslic): Odmítnutí validační chybou u IČO)*
   `for invalid_ico in ...:`
  1. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
     `enrollment_page.fill_enrollment_form(phone=valid_phone, ico=invalid_ico)`
  2. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
     `enrollment_page.submit()`
  3. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: enrollment_page.get_url(first_iter_id))
     `expect(page).to_have_url(enrollment_page.get_url(first_iter_id))`
  4. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.navbar.logout_button` na stránce
     `expect(enrollment_page.navbar.logout_button).to_be_visible()`
  5. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
     `expect(enrollment_page.form).to_be_visible()`
  6. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.ico_error` na stránce
     `expect(enrollment_page.ico_error).to_be_visible()`
  7. **🔍 Kontrola:** Ověření přesného textu prvku `enrollment_page.ico_error` (očekáváno: 'Neplatné IČO')
     `expect(enrollment_page.ico_error).to_have_text("Neplatné IČO")`
  8. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not enroll_server_errors, f"Backend vrátil HTTP {enroll_server_errors} pro IČO délky {len(invalid_ico)}."` (Očekáváno: ...)
     `assert not enroll_server_errors, f"Backend vrátil HTTP {enroll_server_errors} pro IČO délky {len(invalid_ico)}."`
15. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou  — *(3. ACT & ASSERT (Pouze mezery): Po oříznutí se chová jako nepovinné prázdné pole)*
   `enrollment_page.fill_enrollment_form(phone=valid_phone, ico="        ")`
16. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
17. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.logout_button` na stránce
   `expect(my_courses_page.navbar.logout_button).to_be_visible()`
19. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.section` na stránce
   `expect(my_courses_page.section).to_be_visible()`
20. **⚙️ Příprava:** Nastavení lokální proměnné `second_iter_id` = `available_iterations[1]['id']` — *(4. ACT & ASSERT (Platné IČO s úvodními nulami 00216208): Projde a uloží se včetně nul)*
   `second_iter_id = available_iterations[1]["id"]`
21. **🌐 Navigace:** Otevření stránky `enrollment_page`
   `enrollment_page.open(second_iter_id)`
22. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
23. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
   `enrollment_page.fill_enrollment_form(phone=valid_phone, ico="00216208")`
24. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
25. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
26. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.logout_button` na stránce
   `expect(my_courses_page.navbar.logout_button).to_be_visible()`
27. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
28. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.ico_input` (očekáváno: '00216208')
   `expect(profile_page.ico_input).to_have_value("00216208")`
29. **⚙️ Příprava:** Nastavení lokální proměnné `third_iter_id` = `available_iterations[2]['id']` — *(5. ACT & ASSERT (Platné IČO s modulo 11 = 1 -> kontrolní číslice 0: 27082440))*
   `third_iter_id = available_iterations[2]["id"]`
30. **🌐 Navigace:** Otevření stránky `enrollment_page`
   `enrollment_page.open(third_iter_id)`
31. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
32. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
   `enrollment_page.fill_enrollment_form(phone=valid_phone, ico="27082440")`
33. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
34. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
35. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.logout_button` na stránce
   `expect(my_courses_page.navbar.logout_button).to_be_visible()`
36. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
37. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.ico_input` (očekáváno: '27082440')
   `expect(profile_page.ico_input).to_have_value("27082440")`

<a id="tc-94-enr-neplatn-form-ty-trimming-a-xss-speci-ln-znaky-v-pol-ch-telefon-a-i-o"></a>
#### `TC-94-ENR`: Neplatné formáty, trimming a XSS/speciální znaky v polích telefon a IČO.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc94_enr_invalid_formats_trimming_and_xss_inputs()` |
| **Testovací třída** | `TestCourseEnrollmentBoundaries` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:455`](tests/enrollment/test_enrollment.py#L455) |
| **Pytest Markery** | `@enrollment`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(1. ARRANGE: Registrace izolovaného zákazníka, sledování JS dialogů a otevření formuláře)*
   `register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail`
   `course_detail = CourseDetailPage(page, course_id=1)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `available_iterations` = `course_detail.get_available_iterations()`
   `available_iterations = course_detail.get_available_iterations(min_free_slots=1)`
4. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert available_iterations, "Kurz 1 nemá žádný volný běh pro TC-94-ENR."` (Očekáváno: 'Kurz 1 nemá žádný volný běh pro TC-94-ENR.')
   `assert available_iterations, "Kurz 1 nemá žádný volný běh pro TC-94-ENR."`
5. **⚙️ Příprava:** Nastavení lokální proměnné `iteration_id` = `available_iterations[0]['id']`
   `iteration_id = available_iterations[0]["id"]`
6. **▶️ Krok:** Příkaz: `triggered_dialogs: list[str] = []`
   `triggered_dialogs: list[str] = []`
7. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (triggered_dialogs.append(d.message), d.dismiss()))`
8. **⚙️ Příprava:** Inicializace Page Objectu `EnrollmentPage(page)` do proměnné `enrollment_page`
   `enrollment_page = EnrollmentPage(page)`
9. **🌐 Navigace:** Otevření stránky `enrollment_page`
   `enrollment_page.open(iteration_id)`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
11. **🔁 Cyklus:** Iterace kroků (`pro bad_phone v ...`) — *(2. ACT & ASSERT (Neplatné formáty a XSS v poli Telefon))*
   `for bad_phone in ...:`
  1. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
     `enrollment_page.fill_enrollment_form(phone=bad_phone, ico="25596641")`
  2. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
     `enrollment_page.submit()`
  3. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: enrollment_page.get_url(iteration_id))
     `expect(page).to_have_url(enrollment_page.get_url(iteration_id))`
  4. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.navbar.logout_button` na stránce
     `expect(enrollment_page.navbar.logout_button).to_be_visible()`
  5. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
     `expect(enrollment_page.form).to_be_visible()`
  6. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.phone_error` na stránce
     `expect(enrollment_page.phone_error).to_be_visible()`
  7. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not triggered_dialogs, f"Spustil se neočekávaný XSS dialog: {triggered_dialogs}"` (Očekáváno: ...)
     `assert not triggered_dialogs, f"Spustil se neočekávaný XSS dialog: {triggered_dialogs}"`
12. **🔁 Cyklus:** Iterace kroků (`pro bad_ico v ...`) — *(3. ACT & ASSERT (Neplatné formáty a XSS v poli IČO))*
   `for bad_ico in ...:`
  1. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
     `enrollment_page.fill_enrollment_form(phone="777123456", ico=bad_ico)`
  2. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
     `enrollment_page.submit()`
  3. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: enrollment_page.get_url(iteration_id))
     `expect(page).to_have_url(enrollment_page.get_url(iteration_id))`
  4. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.navbar.logout_button` na stránce
     `expect(enrollment_page.navbar.logout_button).to_be_visible()`
  5. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
     `expect(enrollment_page.form).to_be_visible()`
  6. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.ico_error` na stránce
     `expect(enrollment_page.ico_error).to_be_visible()`
  7. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not triggered_dialogs, f"Spustil se neočekávaný XSS dialog: {triggered_dialogs}"` (Očekáváno: ...)
     `assert not triggered_dialogs, f"Spustil se neočekávaný XSS dialog: {triggered_dialogs}"`
13. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou  — *(4. ACT & ASSERT (Trimming úvodních/koncových mezer u platných hodnot))*
   `enrollment_page.fill_enrollment_form(phone="  +420777123456  ", ico="  25596641  ")`
14. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
15. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page`
   `my_courses_page = MyCoursesPage(page)`
16. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.logout_button` na stránce
   `expect(my_courses_page.navbar.logout_button).to_be_visible()`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.section` na stránce
   `expect(my_courses_page.section).to_be_visible()`
19. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
20. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
21. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.phone_input` (očekáváno: '+420777123456')
   `expect(profile_page.phone_input).to_have_value("+420777123456")`
22. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.ico_input` (očekáváno: '25596641')
   `expect(profile_page.ico_input).to_have_value("25596641")`

<a id="tc-95-enr-idempotence-odesl-n-registrace-p-i-rychl-m-dvojkliku-a-n-vratu-tla-tkem-zp-t"></a>
#### `TC-95-ENR`: Idempotence odeslání registrace při rychlém dvojkliku a návratu tlačítkem Zpět.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc95_enr_submit_idempotency_on_double_click_and_back()` |
| **Testovací třída** | `TestCourseEnrollmentBoundaries` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:509`](tests/enrollment/test_enrollment.py#L509) |
| **Pytest Markery** | `@enrollment`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(1. ARRANGE: Registrace izolovaného zákazníka a příprava volného běhu kurzu)*
   `register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail`
   `course_detail = CourseDetailPage(page, course_id=1)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `available_iterations` = `course_detail.get_available_iterations()`
   `available_iterations = course_detail.get_available_iterations(min_free_slots=3)`
4. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert available_iterations, "Kurz 1 nemá žádný volný běh s alespoň 3 místy pro TC-95-ENR."` (Očekáváno: 'Kurz 1 nemá žádný volný běh s alespoň 3 místy pro TC-95-ENR.')
   `assert available_iterations, "Kurz 1 nemá žádný volný běh s alespoň 3 místy pro TC-95-ENR."`
5. **⚙️ Příprava:** Nastavení lokální proměnné `iteration_id` = `available_iterations[0]['id']`
   `iteration_id = available_iterations[0]["id"]`
6. **⚙️ Příprava:** Nastavení lokální proměnné `count_before` = `course_detail.get_iteration_users_count(iteration_id)`
   `count_before = course_detail.get_iteration_users_count(iteration_id)`
7. **▶️ Krok:** Příkaz: `enroll_statuses: list[int] = []`
   `enroll_statuses: list[int] = []`
8. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda r: enroll_statuses.append(r.status) if "/api/courses/enroll" in r.url else None, )`
9. **⚙️ Příprava:** Inicializace Page Objectu `EnrollmentPage(page)` do proměnné `enrollment_page`
   `enrollment_page = EnrollmentPage(page)`
10. **🌐 Navigace:** Otevření stránky `enrollment_page`
   `enrollment_page.open(iteration_id)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
12. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou  — *(2. ACT: Vyplnění platných údajů a rychlý dvojklik na tlačítko odeslání)*
   `enrollment_page.fill_enrollment_form(phone="777123456", ico="25596641")`
13. **▶️ Krok:** Vyvolání akce `enrollment_page.double_submit()`
   `enrollment_page.double_submit()`
14. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page` — *(3. ASSERT: Právě jeden zápis, žádné HTTP 500 a obsazenost +1)*
   `my_courses_page = MyCoursesPage(page)`
15. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
16. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.logout_button` na stránce
   `expect(my_courses_page.navbar.logout_button).to_be_visible()`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.section` na stránce
   `expect(my_courses_page.section).to_be_visible()`
18. **🔍 Kontrola:** Ověření přesného počtu prvků `my_courses_page.course_cards`: 1
   `expect(my_courses_page.course_cards).to_have_count(1)`
19. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
20. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert all(status < 500 for status in enroll_statuses), ( f"Odeslání registrace skončilo chybou serveru: {enroll_statuses}" )` (Očekáváno: ...)
   `assert all(status < 500 for status in enroll_statuses), ( f"Odeslání registrace skončilo chybou serveru: {enroll_statuses}" )`
21. **⚙️ Příprava:** Nastavení lokální proměnné `count_after_dblclick` = `course_detail.get_iteration_users_count(iteration_id)`
   `count_after_dblclick = course_detail.get_iteration_users_count(iteration_id)`
22. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert count_after_dblclick == count_before + 1, ( f"Po dvojkliku vzrostla obsazenost běhu {iteration_id} z {count_before} na " f"{count_after_dblclick} (očekáváno přesně {count_before + 1})." )` (Očekáváno: ...)
   `assert count_after_dblclick == count_before + 1, ( f"Po dvojkliku vzrostla obsazenost běhu {iteration_id} z {count_before} na " f"{count_after_dblclick} (očekáváno přesně {count_before + 1})." )`
23. **▶️ Krok:** Vyvolání akce `page.go_back()` — *(4. ACT & ASSERT (Návrat zpět a pokus o opakované odeslání): Duplicitní zápis musí být odmítnut)*
   `page.go_back()`
24. **🌐 Navigace:** Otevření stránky `enrollment_page`
   `enrollment_page.open(iteration_id)`
25. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
26. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
   `enrollment_page.fill_enrollment_form(phone="777123456", ico="25596641")`
27. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
28. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: enrollment_page.get_url(iteration_id))
   `expect(page).to_have_url(enrollment_page.get_url(iteration_id))`
29. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
30. **🔍 Kontrola:** Ověření, že text prvku `enrollment_page.form` obsahuje re.compile('již|přihlášen|zapsán|duplicit', re.IGNORECASE)
   `expect(enrollment_page.form).to_contain_text( re.compile(r"již|přihlášen|zapsán|duplicit", re.IGNORECASE) )`
31. **⚙️ Příprava:** Nastavení lokální proměnné `count_after_resubmit` = `course_detail.get_iteration_users_count(iteration_id)`
   `count_after_resubmit = course_detail.get_iteration_users_count(iteration_id)`
32. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert count_after_resubmit == count_before + 1, ( f"Opakované odeslání po návratu zvýšilo obsazenost na {count_after_resubmit}." )` (Očekáváno: ...)
   `assert count_after_resubmit == count_before + 1, ( f"Opakované odeslání po návratu zvýšilo obsazenost na {count_after_resubmit}." )`

<a id="tc-96-enr-soub-n-z-pis-dvou-z-kazn-k-na-posledn-voln-m-sto-b-hu-race-condition"></a>
#### `TC-96-ENR`: Souběžný zápis dvou zákazníků na poslední volné místo běhu (Race Condition).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc96_enr_concurrent_enrollment_last_slot_race_condition()` |
| **Testovací třída** | `TestCourseEnrollmentBoundaries` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:569`](tests/enrollment/test_enrollment.py#L569) |
| **Pytest Markery** | `@enrollment`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Nastavení lokální proměnné `context_a` = `browser.new_context()`
   `context_a = browser.new_context()`
2. **⚙️ Příprava:** Nastavení lokální proměnné `context_b` = `browser.new_context()`
   `context_b = browser.new_context()`
3. **▶️ Krok:** Příkaz: `try: page_a = context_a.new_page() page_b = context_b.new_page()  statuses_a: list[int] = [] statuses_b: list[int] = [] page_a.on( "response", lambda r: statuses_a.append(r.status) if "/api/courses/enroll" in r.url else None, ) page_b.on( "response", lambda r: statuses_b.append(r.status) if "/api/courses/enroll" in r.url else None, )  # 1. ARRANGE: Dva nezávislí zákazníci na stejném běhu s přesně 1 posledním volným místem register_and_login_user(page_a) register_and_login_user(page_b)  enrollment_a = EnrollmentPage(page_a) enrollment_b = EnrollmentPage(page_b) course_id, iteration_id, capacity = enrollment_a.find_single_slot_iteration(preferred_course_id=1)  enrollment_a.open(iteration_id) expect(enrollment_a.form).to_be_visible() enrollment_a.fill_enrollment_form(phone="777111222", ico="25596641")  enrollment_b.open(iteration_id) expect(enrollment_b.form).to_be_visible() enrollment_b.fill_enrollment_form(phone="777333444", ico="27082440")  # 2. ACT: Souběžné odeslání obou registračních formulářů na poslední volné místo with page_a.expect_response(lambda r: "/api/courses/enroll" in r.url), page_b.expect_response( lambda r: "/api/courses/enroll" in r.url ): enrollment_a.submit() enrollment_b.submit()  page_a.wait_for_load_state("networkidle") page_b.wait_for_load_state("networkidle")  # 3. ASSERT: Kapacita nesmí být překročena — právě jeden zápis uspěje a druhý je odmítnut course_detail = CourseDetailPage(page_a, course_id=course_id) final_count = course_detail.get_iteration_users_count(iteration_id) assert final_count == capacity, ( f"Kapacita běhu {iteration_id} byla překročena: obsazenost je {final_count}/{capacity} " f"(API statusy A={statuses_a}, B={statuses_b})." )  success_count = sum(1 for s in (statuses_a + statuses_b) if s == 200) assert success_count == 1, ( f"Očekáván právě 1 úspěšný zápis (HTTP 200), ale uspělo {success_count} " f"(A={statuses_a}, B={statuses_b})." ) finally: context_a.close() context_b.close()`
   `try: page_a = context_a.new_page() page_b = context_b.new_page()  statuses_a: list[int] = [] statuses_b: list[int] = [] page_a.on( "response", lambda r: statuses_a.append(r.status) if "/api/courses/enroll" in r.url else None, ) page_b.on( "response", lambda r: statuses_b.append(r.status) if "/api/courses/enroll" in r.url else None, )  # 1. ARRANGE: Dva nezávislí zákazníci na stejném běhu s přesně 1 posledním volným místem register_and_login_user(page_a) register_and_login_user(page_b)  enrollment_a = EnrollmentPage(page_a) enrollment_b = EnrollmentPage(page_b) course_id, iteration_id, capacity = enrollment_a.find_single_slot_iteration(preferred_course_id=1)  enrollment_a.open(iteration_id) expect(enrollment_a.form).to_be_visible() enrollment_a.fill_enrollment_form(phone="777111222", ico="25596641")  enrollment_b.open(iteration_id) expect(enrollment_b.form).to_be_visible() enrollment_b.fill_enrollment_form(phone="777333444", ico="27082440")  # 2. ACT: Souběžné odeslání obou registračních formulářů na poslední volné místo with page_a.expect_response(lambda r: "/api/courses/enroll" in r.url), page_b.expect_response( lambda r: "/api/courses/enroll" in r.url ): enrollment_a.submit() enrollment_b.submit()  page_a.wait_for_load_state("networkidle") page_b.wait_for_load_state("networkidle")  # 3. ASSERT: Kapacita nesmí být překročena — právě jeden zápis uspěje a druhý je odmítnut course_detail = CourseDetailPage(page_a, course_id=course_id) final_count = course_detail.get_iteration_users_count(iteration_id) assert final_count == capacity, ( f"Kapacita běhu {iteration_id} byla překročena: obsazenost je {final_count}/{capacity} " f"(API statusy A={statuses_a}, B={statuses_b})." )  success_count = sum(1 for s in (statuses_a + statuses_b) if s == 200) assert success_count == 1, ( f"Očekáván právě 1 úspěšný zápis (HTTP 200), ale uspělo {success_count} " f"(A={statuses_a}, B={statuses_b})." ) finally: context_a.close() context_b.close()`

<a id="tc-97-enr-izolace-dat-zapsan-ch-kurz-mezi-r-zn-mi-z-kazn-ky"></a>
#### `TC-97-ENR`: Izolace dat zapsaných kurzů mezi různými zákazníky.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc97_enr_my_courses_data_isolation_between_customers()` |
| **Testovací třída** | `TestCourseEnrollmentBoundaries` |
| **Zdrojový soubor** | [`tests/enrollment/test_enrollment.py:632`](tests/enrollment/test_enrollment.py#L632) |
| **Pytest Markery** | `@enrollment`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Nastavení lokální proměnné `context_a` = `browser.new_context()`
   `context_a = browser.new_context()`
2. **⚙️ Příprava:** Nastavení lokální proměnné `context_b` = `browser.new_context()`
   `context_b = browser.new_context()`
3. **▶️ Krok:** Příkaz: `try: page_a = context_a.new_page() page_b = context_b.new_page()  # 1. ARRANGE: Zákazník A se zapíše pouze na Kurz 1, Zákazník B pouze na Kurz 2 register_and_login_user(page_a) course_1_detail = CourseDetailPage(page_a, course_id=1) course_1_iterations = course_1_detail.get_available_iterations(min_free_slots=1) assert course_1_iterations, "Kurz 1 nemá žádný volný běh pro TC-97-ENR."  enrollment_a = EnrollmentPage(page_a) enrollment_a.open(course_1_iterations[0]["id"]) expect(enrollment_a.form).to_be_visible() enrollment_a.fill_enrollment_form(phone="777111222", ico="25596641") enrollment_a.submit()  my_courses_a = MyCoursesPage(page_a) expect(page_a).to_have_url(my_courses_a.URL)  register_and_login_user(page_b) course_2_detail = CourseDetailPage(page_b, course_id=2) course_2_iterations = course_2_detail.get_available_iterations(min_free_slots=1) assert course_2_iterations, "Kurz 2 nemá žádný volný běh pro TC-97-ENR."  enrollment_b = EnrollmentPage(page_b) enrollment_b.open(course_2_iterations[0]["id"]) expect(enrollment_b.form).to_be_visible() enrollment_b.fill_enrollment_form(phone="777333444", ico="27082440") enrollment_b.submit()  my_courses_b = MyCoursesPage(page_b) expect(page_b).to_have_url(my_courses_b.URL)  # 2. ACT: Oba zákazníci otevřou sekci Moje kurzy přes horní navigaci my_courses_a.navbar.click_my_courses() my_courses_b.navbar.click_my_courses()  # 3. ASSERT: 3úrovňové ověření přísné izolace zapsaných kurzů pro oba zákazníky # Zákazník A vidí výhradně Kurz 1 (nikoli Kurz 2) expect(page_a).to_have_url(my_courses_a.URL) expect(my_courses_a.navbar.logout_button).to_be_visible() expect(my_courses_a.section).to_be_visible() expect(my_courses_a.title).to_have_text("Mé zapsané kurzy") expect(my_courses_a.course_cards).to_have_count(1) expect(my_courses_a.get_course_card(1)).to_be_visible() expect(my_courses_a.get_course_card(2)).not_to_be_visible()  # Zákazník B vidí výhradně Kurz 2 (nikoli Kurz 1) expect(page_b).to_have_url(my_courses_b.URL) expect(my_courses_b.navbar.logout_button).to_be_visible() expect(my_courses_b.section).to_be_visible() expect(my_courses_b.title).to_have_text("Mé zapsané kurzy") expect(my_courses_b.course_cards).to_have_count(1) expect(my_courses_b.get_course_card(2)).to_be_visible() expect(my_courses_b.get_course_card(1)).not_to_be_visible() finally: context_a.close() context_b.close()`
   `try: page_a = context_a.new_page() page_b = context_b.new_page()  # 1. ARRANGE: Zákazník A se zapíše pouze na Kurz 1, Zákazník B pouze na Kurz 2 register_and_login_user(page_a) course_1_detail = CourseDetailPage(page_a, course_id=1) course_1_iterations = course_1_detail.get_available_iterations(min_free_slots=1) assert course_1_iterations, "Kurz 1 nemá žádný volný běh pro TC-97-ENR."  enrollment_a = EnrollmentPage(page_a) enrollment_a.open(course_1_iterations[0]["id"]) expect(enrollment_a.form).to_be_visible() enrollment_a.fill_enrollment_form(phone="777111222", ico="25596641") enrollment_a.submit()  my_courses_a = MyCoursesPage(page_a) expect(page_a).to_have_url(my_courses_a.URL)  register_and_login_user(page_b) course_2_detail = CourseDetailPage(page_b, course_id=2) course_2_iterations = course_2_detail.get_available_iterations(min_free_slots=1) assert course_2_iterations, "Kurz 2 nemá žádný volný běh pro TC-97-ENR."  enrollment_b = EnrollmentPage(page_b) enrollment_b.open(course_2_iterations[0]["id"]) expect(enrollment_b.form).to_be_visible() enrollment_b.fill_enrollment_form(phone="777333444", ico="27082440") enrollment_b.submit()  my_courses_b = MyCoursesPage(page_b) expect(page_b).to_have_url(my_courses_b.URL)  # 2. ACT: Oba zákazníci otevřou sekci Moje kurzy přes horní navigaci my_courses_a.navbar.click_my_courses() my_courses_b.navbar.click_my_courses()  # 3. ASSERT: 3úrovňové ověření přísné izolace zapsaných kurzů pro oba zákazníky # Zákazník A vidí výhradně Kurz 1 (nikoli Kurz 2) expect(page_a).to_have_url(my_courses_a.URL) expect(my_courses_a.navbar.logout_button).to_be_visible() expect(my_courses_a.section).to_be_visible() expect(my_courses_a.title).to_have_text("Mé zapsané kurzy") expect(my_courses_a.course_cards).to_have_count(1) expect(my_courses_a.get_course_card(1)).to_be_visible() expect(my_courses_a.get_course_card(2)).not_to_be_visible()  # Zákazník B vidí výhradně Kurz 2 (nikoli Kurz 1) expect(page_b).to_have_url(my_courses_b.URL) expect(my_courses_b.navbar.logout_button).to_be_visible() expect(my_courses_b.section).to_be_visible() expect(my_courses_b.title).to_have_text("Mé zapsané kurzy") expect(my_courses_b.course_cards).to_have_count(1) expect(my_courses_b.get_course_card(2)).to_be_visible() expect(my_courses_b.get_course_card(1)).not_to_be_visible() finally: context_a.close() context_b.close()`

<a id="modul-lec"></a>
### 🎓 Modul: Lektorská správa kurzů (LEC)

*Počet testů v modulu: **17** | Celkem akcí: **168** | Celkem kontrol: **141***

<a id="tc-32-lec-vytvo-en-nov-ho-kurzu-s-n-hledem-s-pom-rem-stran-16-9"></a>
#### `TC-32-LEC`: Vytvoření nového kurzu s náhledem s poměrem stran 16:9.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc32_lec_create_course_with_16_9_aspect_ratio_image()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:61`](tests/lecturer/test_lecturer.py#L61) |
| **Pytest Markery** | `@lecturer`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page)
   `login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateCoursePage(page)` do proměnné `create_page`
   `create_page = CreateCoursePage(page)`
3. **🌐 Navigace:** Otevření stránky `create_page`
   `create_page.open()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.title` na stránce
   `expect(create_page.title).to_be_visible()`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.form` na stránce
   `expect(create_page.form).to_be_visible()`
6. **✍️ Vstup:** Vyplnění pole `course_form` hodnotou 
   `create_page.fill_course_form( name="Playwright Testování Pokročilý", description="Detailní kurz automatizace", capacity="15", price="14900", file_path=IMAGE_16_9 )`
7. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `create_page.name_input` (očekáváno: 'Playwright Testování Pokročilý')
   `expect(create_page.name_input).to_have_value("Playwright Testování Pokročilý")`
8. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `create_page.capacity_input` (očekáváno: '15')
   `expect(create_page.capacity_input).to_have_value("15")`
9. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `create_page.price_input` (očekáváno: '14900')
   `expect(create_page.price_input).to_have_value("14900")`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.submit_button` na stránce
   `expect(create_page.submit_button).to_be_visible()`

<a id="tc-33-lec-odm-tnut-n-hledov-ho-obr-zku-s-nevyhovuj-c-m-pom-rem-stran"></a>
#### `TC-33-LEC`: Odmítnutí náhledového obrázku s nevyhovujícím poměrem stran.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc33_lec_reject_invalid_aspect_ratio_image()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:85`](tests/lecturer/test_lecturer.py#L85) |
| **Pytest Markery** | `@lecturer`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page)
   `login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateCoursePage(page)` do proměnné `create_page`
   `create_page = CreateCoursePage(page)`
3. **🌐 Navigace:** Otevření stránky `create_page`
   `create_page.open()`
4. **✍️ Vstup:** Vyplnění pole `course_form` hodnotou 
   `create_page.fill_course_form( name="Kurz s chybným poměrem", description="Testovací popis", capacity="10", price="9900", file_path=IMAGE_1_1 )`
5. **▶️ Krok:** Vyvolání akce `create_page.submit()`
   `create_page.submit()`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.form` na stránce — *(Podle US-13 má systém zůstat na formuláři s chybou)*
   `expect(create_page.form).to_be_visible()`

<a id="tc-34-lec-validace-povinn-ch-pol-a-seln-kapacity-ceny-kurzu"></a>
#### `TC-34-LEC`: Validace povinných polí a číselné kapacity/ceny kurzu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc34_lec_validation_required_fields_and_numeric_values()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:105`](tests/lecturer/test_lecturer.py#L105) |
| **Pytest Markery** | `@lecturer`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page)
   `login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateCoursePage(page)` do proměnné `create_page`
   `create_page = CreateCoursePage(page)`
3. **🌐 Navigace:** Otevření stránky `create_page`
   `create_page.open()`
4. **▶️ Krok:** Vyvolání akce `create_page.submit()` — *(Odeslání s prázdnými poli)*
   `create_page.submit()`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.form` na stránce
   `expect(create_page.form).to_be_visible()`
6. **✍️ Vstup:** Vyplnění pole `pole` hodnotou '-5' — *(Pokus o nečíselné / záporné hodnoty)*
   `create_page.capacity_input.fill("-5")`
7. **✍️ Vstup:** Vyplnění pole `pole` hodnotou 'zdarma'
   `create_page.price_input.fill("zdarma")`
8. **▶️ Krok:** Vyvolání akce `create_page.submit()`
   `create_page.submit()`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.form` na stránce
   `expect(create_page.form).to_be_visible()`

<a id="tc-35-lec-sp-n-vyps-n-nov-ho-term-nu-kurzu-lektorem"></a>
#### `TC-35-LEC`: Úspěšné vypsání nového termínu kurzu lektorem.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc35_lec_create_course_iteration_by_lecturer()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:123`](tests/lecturer/test_lecturer.py#L123) |
| **Pytest Markery** | `@lecturer`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_lecturer(page)` -> `courses_page` — *(1. ARRANGE: Přihlášení lektora a otevření formuláře pro nový termín kurzu)*
   `courses_page = login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateIterationPage(page)` do proměnné `create_iter_page`
   `create_iter_page = CreateIterationPage(page)`
3. **🌐 Navigace:** Otevření stránky `create_iter_page`
   `create_iter_page.open(course_id=1)`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `create_iter_page.form` na stránce
   `expect(create_iter_page.form).to_be_visible()`
5. **✍️ Vstup:** Vyplnění pole `iteration_form` hodnotou  — *(2. ACT: Vyplnění formuláře rozvrhu a uložení nového termínu)*
   `create_iter_page.fill_iteration_form( start_date="2026-12-01", end_date="2026-12-20", day="Úterý", time="18:00", location="Online (Google Meet)" )`
6. **▶️ Krok:** Vyvolání akce `create_iter_page.submit()`
   `create_iter_page.submit()`
7. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail_page` — *(3. ASSERT: 3úrovňové ověření (Routing, Session, Data State))*
   `course_detail_page = CourseDetailPage(page, course_id=1)`
8. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: course_detail_page.URL)
   `expect(page).to_have_url(course_detail_page.URL)`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail_page.container` na stránce
   `expect(course_detail_page.container).to_be_visible()`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail_page.heading` na stránce
   `expect(course_detail_page.heading).to_be_visible()`

<a id="tc-36-lec-validace-povinn-ch-pol-p-i-vyps-n-term-nu"></a>
#### `TC-36-LEC`: Validace povinných polí při vypsání termínu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc36_lec_validation_iteration_required_fields()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:150`](tests/lecturer/test_lecturer.py#L150) |
| **Pytest Markery** | `@lecturer`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page)
   `login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateIterationPage(page)` do proměnné `create_iter_page`
   `create_iter_page = CreateIterationPage(page)`
3. **🌐 Navigace:** Otevření stránky `create_iter_page`
   `create_iter_page.open(course_id=1)`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `create_iter_page.form` na stránce
   `expect(create_iter_page.form).to_be_visible()`
5. **▶️ Krok:** Vyvolání akce `create_iter_page.submit()` — *(Pokus o odeslání prázdného formuláře)*
   `create_iter_page.submit()`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `create_iter_page.form` na stránce — *(Dle US-14 AK-3 má systém zůstat na formuláři s validační chybou)*
   `expect(create_iter_page.form).to_be_visible()`

<a id="tc-37-lec-sp-n-p-ihl-en-lektora-a-ov-en-lektorsk-ch-pr-v-p-idat-kurz"></a>
#### `TC-37-LEC`: Úspěšné přihlášení lektora a ověření lektorských práv (přidat kurz).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc37_lec_lecturer_successful_login_and_rights()` |
| **Testovací třída** | `TestLogin` |
| **Zdrojový soubor** | [`tests/auth/test_login.py:68`](tests/auth/test_login.py#L68) |
| **Pytest Markery** | `@auth`, `@smoke`, `@lecturer` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
4. **🔑 Autentizace:** Provedení přihlášení uživatele (lecturer_user['email'], lecturer_user['password'])
   `login_page.login(lecturer_user["email"], lecturer_user["password"])`
5. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL, timeout=10000)`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.logout_button` na stránce
   `expect(courses_page.logout_button).to_be_visible()`
7. **🔍 Kontrola:** Ověření, že text prvku `courses_page.courses_header` obsahuje 'Přidat kurz'
   `expect(courses_page.courses_header).to_contain_text("Přidat kurz")`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.add_course_button` na stránce
   `expect(courses_page.add_course_button).to_be_visible()`
9. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `courses_page.add_course_button`
   `courses_page.add_course_button.click()`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.CREATE_URL)
   `expect(page).to_have_url(courses_page.CREATE_URL)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.course_form` na stránce
   `expect(courses_page.course_form).to_be_visible()`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.course_name_input` na stránce
   `expect(courses_page.course_name_input).to_be_visible()`

<a id="tc-37-lec-zobrazen-detailu-kurzu-a-ov-en-tabulky-astn-k-se-sloupci-jm-no-email-telefon-a-i-o"></a>
#### `TC-37-LEC`: Zobrazení detailu kurzu a ověření tabulky účastníků se sloupci Jméno, Email, Telefon a IČO.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc37_lec_lecturer_interface_and_navigation()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:166`](tests/lecturer/test_lecturer.py#L166) |
| **Pytest Markery** | `@lecturer`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_lecturer(page)` -> `courses_page` — *(1. ARRANGE: Přihlášení lektora a příprava Page Objectů)*
   `courses_page = login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail_page`
   `course_detail_page = CourseDetailPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `ParticipantsPage(page)` do proměnné `participants_page`
   `participants_page = ParticipantsPage(page)`
4. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `courses_page_course_detail` — *(2. ACT: Rozkliknutí detailu kurzu a přechod do seznamu účastníků běhu)*
   `courses_page.click_course_detail()`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail_page.container` na stránce
   `expect(course_detail_page.container).to_be_visible()`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail_page.runs_heading` na stránce
   `expect(course_detail_page.runs_heading).to_be_visible()`
7. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `course_detail_page_iteration_participants`
   `course_detail_page.click_iteration_participants()`
8. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: participants_page.URL_PATTERN) — *(3. ASSERT: 3úrovňové ověření (Routing, Session, Data State / UI Feedback) | Routing & Session)*
   `expect(page).to_have_url(participants_page.URL_PATTERN)`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.header_title` na stránce — *(Záhlaví a tabulka účastníků)*
   `expect(participants_page.header_title).to_be_visible()`
11. **🔍 Kontrola:** Ověření přesného textu prvku `participants_page.header_title` (očekáváno: 'Seznam přihlášených')
   `expect(participants_page.header_title).to_have_text("Seznam přihlášených")`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.table` na stránce
   `expect(participants_page.table).to_be_visible()`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.name_header` na stránce — *(Sloupce tabulky: Jméno, Email, Telefon, IČO)*
   `expect(participants_page.name_header).to_be_visible()`
14. **🔍 Kontrola:** Ověření, že text prvku `participants_page.name_header` obsahuje 'Jméno'
   `expect(participants_page.name_header).to_contain_text("Jméno", ignore_case=True)`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.email_header` na stránce
   `expect(participants_page.email_header).to_be_visible()`
16. **🔍 Kontrola:** Ověření, že text prvku `participants_page.email_header` obsahuje 'Email'
   `expect(participants_page.email_header).to_contain_text("Email", ignore_case=True)`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.phone_header` na stránce
   `expect(participants_page.phone_header).to_be_visible()`
18. **🔍 Kontrola:** Ověření, že text prvku `participants_page.phone_header` obsahuje 'Telefon'
   `expect(participants_page.phone_header).to_contain_text("Telefon", ignore_case=True)`
19. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.ico_header` na stránce
   `expect(participants_page.ico_header).to_be_visible()`
20. **🔍 Kontrola:** Ověření, že text prvku `participants_page.ico_header` obsahuje 'IČO'
   `expect(participants_page.ico_header).to_contain_text("IČO", ignore_case=True)`
21. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.primary_row` na stránce — *(Skutečné zobrazení záznamů účastníků v tabulce (konkrétní buňky přes get_by_test_id bez indexu .first))*
   `expect(participants_page.primary_row).to_be_visible()`
22. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.primary_name` na stránce
   `expect(participants_page.primary_name).to_be_visible()`
23. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.primary_email` na stránce
   `expect(participants_page.primary_email).to_be_visible()`
24. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.primary_phone` na stránce
   `expect(participants_page.primary_phone).to_be_visible()`
25. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.primary_ico` na stránce
   `expect(participants_page.primary_ico).to_be_visible()`

<a id="tc-38-lec-zamezen-p-stupu-k-lektorsk-m-operac-m-pro-b-n-ho-z-kazn-ka"></a>
#### `TC-38-LEC`: Zamezení přístupu k lektorským operacím pro běžného zákazníka.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc38_lec_customer_cannot_access_lecturer_create_course()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:211`](tests/lecturer/test_lecturer.py#L211) |
| **Pytest Markery** | `@lecturer`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password'])
   `login_user(page, test_user["email"], test_user["password"])`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateCoursePage(page)` do proměnné `create_page`
   `create_page = CreateCoursePage(page)`
3. **🌐 Navigace:** Otevření stránky `create_page`
   `create_page.open()`
4. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
5. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `create_page.form` — *(Zákazník nesmí mít přístup k lektorskému formuláři)*
   `expect(create_page.form).not_to_be_visible()`

<a id="tc-55-lec-pr-zdn-stav-seznamu-astn-k-bez-zapsan-ch-student-empty-state"></a>
#### `TC-55-LEC`: Prázdný stav seznamu účastníků bez zapsaných studentů (Empty State).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc55_lec_empty_participants_list_state()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:223`](tests/lecturer/test_lecturer.py#L223) |
| **Pytest Markery** | `@lecturer`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_lecturer(page)` -> `courses_page` — *(1. ARRANGE: Přihlášení lektora a vypsání čerstvého běhu kurzu s 0 zapsanými studenty)*
   `courses_page = login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateIterationPage(page)` do proměnné `create_iter_page`
   `create_iter_page = CreateIterationPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail_page`
   `course_detail_page = CourseDetailPage(page, course_id=1)`
4. **⚙️ Příprava:** Inicializace Page Objectu `ParticipantsPage(page)` do proměnné `participants_page`
   `participants_page = ParticipantsPage(page)`
5. **⚙️ Příprava:** Nastavení lokální proměnné `year` = `random.randint(2035, 2095)`
   `year = random.randint(2035, 2095)`
6. **⚙️ Příprava:** Nastavení lokální proměnné `month` = `random.randint(1, 12)`
   `month = random.randint(1, 12)`
7. **⚙️ Příprava:** Nastavení lokální proměnné `day` = `random.randint(1, 28)`
   `day = random.randint(1, 28)`
8. **⚙️ Příprava:** Nastavení lokální proměnné `iso_date` = `...`
   `iso_date = f"{year}-{month:02d}-{day:02d}"`
9. **⚙️ Příprava:** Nastavení lokální proměnné `display_date` = `...`
   `display_date = f"{month}/{day}/{year}"`
10. **🌐 Navigace:** Otevření stránky `create_iter_page`
   `create_iter_page.open(course_id=1)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `create_iter_page.form` na stránce
   `expect(create_iter_page.form).to_be_visible()`
12. **✍️ Vstup:** Vyplnění pole `iteration_form` hodnotou 
   `create_iter_page.fill_iteration_form( start_date=iso_date, end_date=iso_date, day="Úterý", time="18:00", location="Online (Empty State Test)", )`
13. **▶️ Krok:** Vyvolání akce `create_iter_page.submit()`
   `create_iter_page.submit()`
14. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: course_detail_page.URL)
   `expect(page).to_have_url(course_detail_page.URL)`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail_page.container` na stránce
   `expect(course_detail_page.container).to_be_visible()`
16. **⚙️ Příprava:** Nastavení lokální proměnné `empty_iteration` = `course_detail_page.iterations.filter()` — *(2. ACT: Vyhledání nově vypsaného prázdného běhu (0/12) a přechod na seznam účastníků)*
   `empty_iteration = course_detail_page.iterations.filter(has_text=display_date)`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `empty_iteration` na stránce
   `expect(empty_iteration).to_be_visible()`
18. **🔍 Kontrola:** Ověření, že text prvku `empty_iteration` obsahuje 'Kapacita: 0/'
   `expect(empty_iteration).to_contain_text("Kapacita: 0/")`
19. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `course_detail_page_iteration_participants`
   `course_detail_page.click_iteration_participants(empty_iteration)`
20. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: participants_page.URL_PATTERN) — *(3. ASSERT: 3úrovňové ověření (Routing, Session, Data State / UI Feedback))*
   `expect(page).to_have_url(participants_page.URL_PATTERN)`
21. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
22. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.section` na stránce
   `expect(participants_page.section).to_be_visible()`
23. **🔍 Kontrola:** Ověření přesného textu prvku `participants_page.header_title` (očekáváno: 'Seznam přihlášených')
   `expect(participants_page.header_title).to_have_text("Seznam přihlášených")`
24. **🔍 Kontrola:** Ověření přesného počtu prvků `participants_page.rows`: 0
   `expect(participants_page.rows).to_have_count(0)`
25. **🔍 Kontrola:** Ověření přesného počtu prvků `participants_page.table_body_rows`: 0
   `expect(participants_page.table_body_rows).to_have_count(0)`
26. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.empty_state_message` na stránce
   `expect(participants_page.empty_state_message).to_be_visible()`

<a id="tc-98-lec-hrani-n-d-lky-pr-zdn-vstupy-a-limity-kapacity-ceny-kurzu"></a>
#### `TC-98-LEC`: Hraniční délky, prázdné vstupy a limity kapacity/ceny kurzu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc98_lec_course_boundary_lengths_and_numeric_limits()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:267`](tests/lecturer/test_lecturer.py#L267) |
| **Pytest Markery** | `@lecturer`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_lecturer(page)` -> `courses_page` — *(1. ARRANGE: Přihlášení lektora a otevření formuláře pro vytvoření kurzu)*
   `courses_page = login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateCoursePage(page)` do proměnné `create_page`
   `create_page = CreateCoursePage(page)`
3. **▶️ Krok:** Příkaz: `server_errors: list[tuple[int, str]] = []`
   `server_errors: list[tuple[int, str]] = []`
4. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda r: server_errors.append((r.status, r.url)) if r.status >= 500 else None, )`
5. **🌐 Navigace:** Otevření stránky `create_page` — *(2. ACT & ASSERT – Scénář A: Prázdné vstupy a vstupy složené pouze z mezer)*
   `create_page.open()`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.form` na stránce
   `expect(create_page.form).to_be_visible()`
7. **✍️ Vstup:** Vyplnění pole `course_form` hodnotou 
   `create_page.fill_course_form(name="   ", description="   ", capacity="", price="")`
8. **▶️ Krok:** Vyvolání akce `create_page.submit()`
   `create_page.submit()`
9. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: create_page.URL)
   `expect(page).to_have_url(create_page.URL)`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.form` na stránce
   `expect(create_page.form).to_be_visible()`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.validation_message` na stránce
   `expect(create_page.validation_message).to_be_visible()`
13. **✍️ Vstup:** Vyplnění pole `course_form` hodnotou  — *(Scénář B & C: BVA kapacity (0, 10.5) a záporné ceny (-1))*
   `create_page.fill_course_form( name="BVA Test Kurz", description="Validní popis kurzu", capacity="0", price="-1", )`
14. **▶️ Krok:** Vyvolání akce `create_page.submit()`
   `create_page.submit()`
15. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: create_page.URL)
   `expect(page).to_have_url(create_page.URL)`
16. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.validation_message` na stránce
   `expect(create_page.validation_message).to_be_visible()`
17. **✍️ Vstup:** Vyplnění pole `course_form` hodnotou 
   `create_page.fill_course_form( name="BVA Test Kurz", description="Validní popis kurzu", capacity="10.5", price="0", )`
18. **▶️ Krok:** Vyvolání akce `create_page.submit()`
   `create_page.submit()`
19. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: create_page.URL)
   `expect(page).to_have_url(create_page.URL)`
20. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.validation_message` na stránce
   `expect(create_page.validation_message).to_be_visible()`
21. **✍️ Vstup:** Vyplnění pole `course_form` hodnotou  — *(Scénář D: Extrémní délky (název 260 znaků, popis 10 000 znaků) s platnou kapacitou 1 a cenou 0)*
   `create_page.fill_course_form( name="A" * 260, description="B" * 10000, capacity="1", price="0", )`
22. **▶️ Krok:** Vyvolání akce `create_page.submit()`
   `create_page.submit()`
23. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: create_page.URL)
   `expect(page).to_have_url(create_page.URL)`
24. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.validation_message` na stránce
   `expect(create_page.validation_message).to_be_visible()`
25. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not server_errors, f"Server vrátil chybu 500 při extrémní délce textu: {server_errors}"` (Očekáváno: ...)
   `assert not server_errors, f"Server vrátil chybu 500 při extrémní délce textu: {server_errors}"`

<a id="tc-99-lec-hrani-n-tolerance-pom-ru-stran-16-9-a-neplatn-form-t-velikost-obr-zku"></a>
#### `TC-99-LEC`: Hraniční tolerance poměru stran 16:9 a neplatný formát/velikost obrázku.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc99_lec_image_aspect_ratio_tolerance_and_invalid_format()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:323`](tests/lecturer/test_lecturer.py#L323) |
| **Pytest Markery** | `@lecturer`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_lecturer(page)` -> `courses_page` — *(1. ARRANGE: Přihlášení lektora a příprava testovacích souborů v dočasném adresáři)*
   `courses_page = login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateCoursePage(page)` do proměnné `create_page`
   `create_page = CreateCoursePage(page)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `uid` = `uuid.uuid4().hex[...]`
   `uid = uuid.uuid4().hex[:6]`
4. **⚙️ Příprava:** Nastavení lokální proměnné `invalid_txt` = `...`
   `invalid_txt = tmp_path / "dokument.txt"`
5. **▶️ Krok:** Vyvolání akce `invalid_txt.write_text('Neobrazový obsah pro negativní test')`
   `invalid_txt.write_text("Neobrazový obsah pro negativní test", encoding="utf-8")`
6. **⚙️ Příprava:** Nastavení lokální proměnné `out_of_tolerance_img` = `_create_bmp_image(..., 1920, ...)`
   `out_of_tolerance_img = _create_bmp_image(tmp_path / "ratio_out_1920x1150.bmp", 1920, 1150)`
7. **⚙️ Příprava:** Nastavení lokální proměnné `within_tolerance_img` = `_create_bmp_image(..., 1920, ...)`
   `within_tolerance_img = _create_bmp_image(tmp_path / "ratio_in_1920x1120.bmp", 1920, 1120)`
8. **▶️ Krok:** Příkaz: `server_errors: list[tuple[int, str]] = []`
   `server_errors: list[tuple[int, str]] = []`
9. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda r: server_errors.append((r.status, r.url)) if r.status >= 500 else None, )`
10. **🌐 Navigace:** Otevření stránky `create_page` — *(2. ACT & ASSERT – Neobrazový soubor musí být odmítnut s validační hláškou)*
   `create_page.open()`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.form` na stránce
   `expect(create_page.form).to_be_visible()`
12. **✍️ Vstup:** Vyplnění pole `course_form` hodnotou 
   `create_page.fill_course_form( name=f"TC99 Neplatný Soubor {uid}", description="Test validace typu souboru", capacity="10", price="5000", file_path=str(invalid_txt), )`
13. **▶️ Krok:** Vyvolání akce `create_page.submit()`
   `create_page.submit()`
14. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: create_page.URL)
   `expect(page).to_have_url(create_page.URL)`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
16. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.form` na stránce
   `expect(create_page.form).to_be_visible()`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.validation_message` na stránce
   `expect(create_page.validation_message).to_be_visible()`
18. **▶️ Krok:** Vyvolání akce `create_page.upload_file(str(out_of_tolerance_img))` — *(Obrázek těsně mimo 5% toleranci 16:9 (1920x1150) musí být odmítnut)*
   `create_page.upload_file(str(out_of_tolerance_img))`
19. **▶️ Krok:** Vyvolání akce `create_page.submit()`
   `create_page.submit()`
20. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: create_page.URL)
   `expect(page).to_have_url(create_page.URL)`
21. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.validation_message` na stránce
   `expect(create_page.validation_message).to_be_visible()`
22. **▶️ Krok:** Vyvolání akce `create_page.upload_file(str(within_tolerance_img))` — *(Obrázek těsně uvnitř 5% tolerance 16:9 (1920x1120) musí být přijat a kurz uložen)*
   `create_page.upload_file(str(within_tolerance_img))`
23. **▶️ Krok:** Vyvolání akce `create_page.submit()`
   `create_page.submit()`
24. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: re.compile('.*/courses/?$'))
   `expect(page).to_have_url(re.compile(r".*/courses/?$"))`
25. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
26. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not server_errors, f"Server vrátil chybu 500: {server_errors}"` (Očekáváno: ...)
   `assert not server_errors, f"Server vrátil chybu 500: {server_errors}"`

<a id="test-tc100-lec-duplicate-course-submit-double-click-and-back-tc-100-lec-duplicitn-odesl-n-formul-e-kurzu-p-i-rychl-m-dvojkliku-a-n-vratu-zp-t"></a>
#### `test_tc100_lec_duplicate_course_submit_double_click_and_back`: TC-100-LEC: Duplicitní odeslání formuláře kurzu při rychlém dvojkliku a návratu Zpět.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc100_lec_duplicate_course_submit_double_click_and_back()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:372`](tests/lecturer/test_lecturer.py#L372) |
| **Pytest Markery** | `@lecturer`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_lecturer(page)` -> `courses_page` — *(1. ARRANGE: Přihlášení lektora a příprava unikátního názvu kurzu)*
   `courses_page = login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateCoursePage(page)` do proměnné `create_page`
   `create_page = CreateCoursePage(page)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `unique_name` = `...`
   `unique_name = f"Playwright Idempotence Test {uuid.uuid4().hex[:8]}"`
4. **▶️ Krok:** Příkaz: `post_statuses: list[int] = []`
   `post_statuses: list[int] = []`
5. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda r: post_statuses.append(r.status) if r.request.method == "POST" and r.url.rstrip("/").endswith("/api/courses") else None, )`
6. **🌐 Navigace:** Otevření stránky `create_page` — *(2. ACT: Vyplnění formuláře a rychlý dvojklik na tlačítko 'Vytvořit kurz')*
   `create_page.open()`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.form` na stránce
   `expect(create_page.form).to_be_visible()`
8. **✍️ Vstup:** Vyplnění pole `course_form` hodnotou 
   `create_page.fill_course_form( name=unique_name, description="Popis kurzu pro ověření idempotence dvojkliku", capacity="10", price="5000", file_path=IMAGE_16_9, )`
9. **▶️ Krok:** Příkaz: `with page.expect_response( lambda r: r.request.method == "POST" and r.url.rstrip("/").endswith("/api/courses") ) as response_info: create_page.double_click_submit()`
   `with page.expect_response( lambda r: r.request.method == "POST" and r.url.rstrip("/").endswith("/api/courses") ) as response_info: create_page.double_click_submit()`
10. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert response_info.value.status == 201, f"Očekáván HTTP 201, vráceno: {response_info.value.status}"` (Očekáváno: ...) — *(3. ASSERT: 3úrovňové ověření (Routing, Session, Data State – právě 1 kurz bez chyby 500))*
   `assert response_info.value.status == 201, f"Očekáván HTTP 201, vráceno: {response_info.value.status}"`
11. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: re.compile('.*/courses/?$'))
   `expect(page).to_have_url(re.compile(r".*/courses/?$"))`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
13. **🌐 Navigace:** Otevření stránky `courses_page`
   `courses_page.open()`
14. **🔍 Kontrola:** Ověření přesného počtu prvků `courses_page.course_names.filter()`: 1
   `expect(courses_page.course_names.filter(has_text=unique_name)).to_have_count(1)`
15. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert all(status < 500 for status in post_statuses), f"Server vrátil 500: {post_statuses}"` (Očekáváno: ...)
   `assert all(status < 500 for status in post_statuses), f"Server vrátil 500: {post_statuses}"`
16. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert len(post_statuses) == 1, f"Dvojklik vyvolal více než jeden POST /api/courses: {post_statuses}"` (Očekáváno: ...)
   `assert len(post_statuses) == 1, f"Dvojklik vyvolal více než jeden POST /api/courses: {post_statuses}"`
17. **🌐 Navigace:** Otevření stránky `create_page` — *(Návrat tlačítkem Zpět v prohlížeči nesmí vyvolat nechtěné znovuposlání)*
   `create_page.open()`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.form` na stránce
   `expect(create_page.form).to_be_visible()`
19. **▶️ Krok:** Vyvolání akce `page.go_back()`
   `page.go_back()`
20. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
21. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert len(post_statuses) == 1, f"Návrat Zpět vyvolal duplicitní POST /api/courses: {post_statuses}"` (Očekáváno: ...)
   `assert len(post_statuses) == 1, f"Návrat Zpět vyvolal duplicitní POST /api/courses: {post_statuses}"`
22. **🌐 Navigace:** Otevření stránky `courses_page` — *(Zpětná kontrola v katalogu: stále právě jeden záznam kurzu)*
   `courses_page.open()`
23. **🔍 Kontrola:** Ověření přesného počtu prvků `courses_page.course_names.filter()`: 1
   `expect(courses_page.course_names.filter(has_text=unique_name)).to_have_count(1)`

<a id="test-tc101-lec-course-special-chars-trimming-and-xss-sanitization-tc-101-lec-sanitizace-speci-ln-ch-znak-trimming-mezer-a-xss-v-n-zvu-a-popisu-kurzu"></a>
#### `test_tc101_lec_course_special_chars_trimming_and_xss_sanitization`: TC-101-LEC: Sanitizace speciálních znaků, trimming mezer a XSS v názvu a popisu kurzu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc101_lec_course_special_chars_trimming_and_xss_sanitization()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:423`](tests/lecturer/test_lecturer.py#L423) |
| **Pytest Markery** | `@lecturer`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_lecturer(page)` -> `courses_page` — *(1. ARRANGE: Přihlášení lektora a příprava XSS/diakritických dat s okrajovými mezerami)*
   `courses_page = login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateCoursePage(page)` do proměnné `create_page`
   `create_page = CreateCoursePage(page)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `uid` = `uuid.uuid4().hex[...]`
   `uid = uuid.uuid4().hex[:6]`
4. **⚙️ Příprava:** Nastavení lokální proměnné `raw_name` = `...`
   `raw_name = f'  Kurz {uid} "QA & AI" <script>alert(1)</script>  '`
5. **⚙️ Příprava:** Nastavení lokální proměnné `expected_name` = `raw_name.strip()`
   `expected_name = raw_name.strip()`
6. **⚙️ Příprava:** Nastavení lokální proměnné `raw_desc` = `...`
   `raw_desc = f"  Popis {uid} s diakritikou ěščřžýáíé a <b>tagem</b>  "`
7. **⚙️ Příprava:** Nastavení lokální proměnné `expected_desc` = `raw_desc.strip()`
   `expected_desc = raw_desc.strip()`
8. **▶️ Krok:** Příkaz: `triggered_dialogs: list[str] = []`
   `triggered_dialogs: list[str] = []`
9. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (triggered_dialogs.append(d.message), d.dismiss()))`
10. **🌐 Navigace:** Otevření stránky `create_page` — *(2. ACT: Odeslání formuláře se speciálními znaky a přechod na katalog i detail kurzu)*
   `create_page.open()`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `create_page.form` na stránce
   `expect(create_page.form).to_be_visible()`
12. **✍️ Vstup:** Vyplnění pole `course_form` hodnotou 
   `create_page.fill_course_form( name=raw_name, description=raw_desc, capacity="12", price="9900", file_path=IMAGE_16_9, )`
13. **▶️ Krok:** Příkaz: `with page.expect_response( lambda r: r.request.method == "POST" and r.url.rstrip("/").endswith("/api/courses") ) as response_info: create_page.submit()`
   `with page.expect_response( lambda r: r.request.method == "POST" and r.url.rstrip("/").endswith("/api/courses") ) as response_info: create_page.submit()`
14. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert response_info.value.status == 201, f"Očekáván HTTP 201, vráceno: {response_info.value.status}"` (Očekáváno: ...) — *(3. ASSERT: 3úrovňové ověření v katalogu (Routing, Session, trimming + bezpečné escapování))*
   `assert response_info.value.status == 201, f"Očekáván HTTP 201, vráceno: {response_info.value.status}"`
15. **⚙️ Příprava:** Nastavení lokální proměnné `created_id` = `response_info.value.json().get('id')`
   `created_id = response_info.value.json().get("id")`
16. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert created_id is not None, "Odpověď POST /api/courses neobsahovala ID vytvořeného kurzu."` (Očekáváno: 'Odpověď POST /api/courses neobsahovala ID vytvořeného kurzu.')
   `assert created_id is not None, "Odpověď POST /api/courses neobsahovala ID vytvořeného kurzu."`
17. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: re.compile('.*/courses/?$'))
   `expect(page).to_have_url(re.compile(r".*/courses/?$"))`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
19. **🌐 Navigace:** Otevření stránky `courses_page`
   `courses_page.open()`
20. **🔍 Kontrola:** Ověření přesného počtu prvků `courses_page.course_names.filter()`: 1
   `expect(courses_page.course_names.filter(has_text=uid)).to_have_count(1)`
21. **🔍 Kontrola:** Ověření přesného textu prvku `courses_page.course_names.filter()` (očekáváno: expected_name)
   `expect(courses_page.course_names.filter(has_text=uid)).to_have_text(expected_name)`
22. **🔍 Kontrola:** Ověření přesného textu prvku `courses_page.course_descriptions.filter()` (očekáváno: expected_desc)
   `expect(courses_page.course_descriptions.filter(has_text=uid)).to_have_text(expected_desc)`
23. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail_page` — *(Ověření na detailu nově vytvořeného kurzu)*
   `course_detail_page = CourseDetailPage(page, course_id=created_id)`
24. **🌐 Navigace:** Otevření stránky `course_detail_page`
   `course_detail_page.open()`
25. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: course_detail_page.URL)
   `expect(page).to_have_url(course_detail_page.URL)`
26. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail_page.container` na stránce
   `expect(course_detail_page.container).to_be_visible()`
27. **🔍 Kontrola:** Ověření přesného textu prvku `course_detail_page.heading` (očekáváno: expected_name)
   `expect(course_detail_page.heading).to_have_text(expected_name)`
28. **🔍 Kontrola:** Ověření přesného textu prvku `course_detail_page.description` (očekáváno: expected_desc)
   `expect(course_detail_page.description).to_have_text(expected_desc)`
29. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not triggered_dialogs, f"Byl spuštěn XSS JavaScript dialog: {triggered_dialogs}"` (Očekáváno: ...)
   `assert not triggered_dialogs, f"Byl spuštěn XSS JavaScript dialog: {triggered_dialogs}"`

<a id="test-tc102-lec-iteration-invalid-dates-and-single-day-boundary-tc-102-lec-neplatn-form-ty-a-logika-dat-a-asu-p-i-vyps-n-b-hu-kurzu"></a>
#### `test_tc102_lec_iteration_invalid_dates_and_single_day_boundary`: TC-102-LEC: Neplatné formáty a logika dat a času při vypsání běhu kurzu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc102_lec_iteration_invalid_dates_and_single_day_boundary()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:476`](tests/lecturer/test_lecturer.py#L476) |
| **Pytest Markery** | `@lecturer`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_lecturer(page)` -> `courses_page` — *(1. ARRANGE: Přihlášení lektora a otevření formuláře vypsání termínu)*
   `courses_page = login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateIterationPage(page)` do proměnné `create_iter_page`
   `create_iter_page = CreateIterationPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail_page`
   `course_detail_page = CourseDetailPage(page, course_id=1)`
4. **🌐 Navigace:** Otevření stránky `create_iter_page` — *(2. ACT & ASSERT – Scénář A: Konec před začátkem (2026-12-20 -> 2026-12-01) musí být odmítnut)*
   `create_iter_page.open(course_id=1)`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `create_iter_page.form` na stránce
   `expect(create_iter_page.form).to_be_visible()`
6. **✍️ Vstup:** Vyplnění pole `iteration_form` hodnotou 
   `create_iter_page.fill_iteration_form( start_date="2026-12-20", end_date="2026-12-01", day="Úterý", time="18:00", location="Online", )`
7. **▶️ Krok:** Vyvolání akce `create_iter_page.submit()`
   `create_iter_page.submit()`
8. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: create_iter_page.URL_PATTERN)
   `expect(page).to_have_url(create_iter_page.URL_PATTERN)`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `create_iter_page.form` na stránce
   `expect(create_iter_page.form).to_be_visible()`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `create_iter_page.validation_message` na stránce
   `expect(create_iter_page.validation_message).to_be_visible()`
12. **✍️ Vstup:** Vyplnění pole `iteration_form` hodnotou  — *(Scénář C: Hraniční jednodenní běh (datum_konec == datum_zacatek) musí být uložen)*
   `create_iter_page.fill_iteration_form( start_date="2026-12-15", end_date="2026-12-15", day="Úterý", time="09:00", location="Praha", )`
13. **▶️ Krok:** Vyvolání akce `create_iter_page.submit()`
   `create_iter_page.submit()`
14. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: course_detail_page.URL)
   `expect(page).to_have_url(course_detail_page.URL)`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail_page.container` na stránce
   `expect(course_detail_page.container).to_be_visible()`

<a id="test-tc103-lec-iteration-location-boundary-spaces-and-xss-tc-103-lec-hrani-n-d-lky-mezery-a-xss-sanitizace-pole-m-sto-forma-v-uky"></a>
#### `test_tc103_lec_iteration_location_boundary_spaces_and_xss`: TC-103-LEC: Hraniční délky, mezery a XSS sanitizace pole místo/forma výuky.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc103_lec_iteration_location_boundary_spaces_and_xss()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:513`](tests/lecturer/test_lecturer.py#L513) |
| **Pytest Markery** | `@lecturer`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_lecturer(page)` -> `courses_page` — *(1. ARRANGE: Přihlášení lektora a otevření formuláře vypsání termínu)*
   `courses_page = login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateIterationPage(page)` do proměnné `create_iter_page`
   `create_iter_page = CreateIterationPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail_page`
   `course_detail_page = CourseDetailPage(page, course_id=1)`
4. **▶️ Krok:** Příkaz: `server_errors: list[tuple[int, str]] = []`
   `server_errors: list[tuple[int, str]] = []`
5. **▶️ Krok:** Příkaz: `triggered_dialogs: list[str] = []`
   `triggered_dialogs: list[str] = []`
6. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda r: server_errors.append((r.status, r.url)) if r.status >= 500 else None, )`
7. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (triggered_dialogs.append(d.message), d.dismiss()))`
8. **🌐 Navigace:** Otevření stránky `create_iter_page` — *(2. ACT & ASSERT – Scénář A: Pole Místo složené pouze z mezer musí být odmítnuto)*
   `create_iter_page.open(course_id=1)`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `create_iter_page.form` na stránce
   `expect(create_iter_page.form).to_be_visible()`
10. **✍️ Vstup:** Vyplnění pole `iteration_form` hodnotou 
   `create_iter_page.fill_iteration_form( start_date="2026-12-15", end_date="2026-12-20", day="Úterý", time="18:00", location="   ", )`
11. **▶️ Krok:** Vyvolání akce `create_iter_page.submit()`
   `create_iter_page.submit()`
12. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: create_iter_page.URL_PATTERN)
   `expect(page).to_have_url(create_iter_page.URL_PATTERN)`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
14. **🔍 Kontrola:** Ověření viditelnosti prvku `create_iter_page.form` na stránce
   `expect(create_iter_page.form).to_be_visible()`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `create_iter_page.validation_message` na stránce
   `expect(create_iter_page.validation_message).to_be_visible()`
16. **✍️ Vstup:** Vyplnění pole `iteration_form` hodnotou  — *(Scénář B: Extrémní délka pole Místo (260 znaků) bez chyby 500)*
   `create_iter_page.fill_iteration_form(location="M" * 260)`
17. **▶️ Krok:** Vyvolání akce `create_iter_page.submit()`
   `create_iter_page.submit()`
18. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: create_iter_page.URL_PATTERN)
   `expect(page).to_have_url(create_iter_page.URL_PATTERN)`
19. **🔍 Kontrola:** Ověření viditelnosti prvku `create_iter_page.validation_message` na stránce
   `expect(create_iter_page.validation_message).to_be_visible()`
20. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not server_errors, f"Server vrátil chybu 500 při dlouhém poli Místo: {server_errors}"` (Očekáváno: ...)
   `assert not server_errors, f"Server vrátil chybu 500 při dlouhém poli Místo: {server_errors}"`
21. **✍️ Vstup:** Vyplnění pole `iteration_form` hodnotou  — *(Scénář C: Speciální znaky a XSS tag s okrajovými mezerami)*
   `create_iter_page.fill_iteration_form(location='  Učebna "A" <script>alert(1)</script>  ')`
22. **▶️ Krok:** Vyvolání akce `create_iter_page.submit()`
   `create_iter_page.submit()`
23. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: course_detail_page.URL)
   `expect(page).to_have_url(course_detail_page.URL)`
24. **🔍 Kontrola:** Ověření viditelnosti prvku `course_detail_page.container` na stránce
   `expect(course_detail_page.container).to_be_visible()`
25. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not triggered_dialogs, f"Byl spuštěn XSS JavaScript dialog: {triggered_dialogs}"` (Očekáváno: ...)
   `assert not triggered_dialogs, f"Byl spuštěn XSS JavaScript dialog: {triggered_dialogs}"`

<a id="test-tc104-lec-duplicate-iteration-double-click-and-resubmit-tc-104-lec-duplicitn-vyps-n-b-hu-kurzu-dvojklik-reload-shodn-term-n"></a>
#### `test_tc104_lec_duplicate_iteration_double_click_and_resubmit`: TC-104-LEC: Duplicitní vypsání běhu kurzu (dvojklik, reload, shodný termín).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc104_lec_duplicate_iteration_double_click_and_resubmit()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:560`](tests/lecturer/test_lecturer.py#L560) |
| **Pytest Markery** | `@lecturer`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_lecturer(page)` -> `courses_page` — *(1. ARRANGE: Přihlášení lektora a vygenerování unikátního budoucího termínu)*
   `courses_page = login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateIterationPage(page)` do proměnné `create_iter_page`
   `create_iter_page = CreateIterationPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail_page`
   `course_detail_page = CourseDetailPage(page, course_id=1)`
4. **⚙️ Příprava:** Nastavení lokální proměnné `year` = `random.randint(2035, 2095)`
   `year = random.randint(2035, 2095)`
5. **⚙️ Příprava:** Nastavení lokální proměnné `month` = `random.randint(1, 12)`
   `month = random.randint(1, 12)`
6. **⚙️ Příprava:** Nastavení lokální proměnné `day` = `random.randint(1, 20)`
   `day = random.randint(1, 20)`
7. **⚙️ Příprava:** Nastavení lokální proměnné `start_iso` = `...`
   `start_iso = f"{year}-{month:02d}-{day:02d}"`
8. **⚙️ Příprava:** Nastavení lokální proměnné `end_iso` = `...`
   `end_iso = f"{year}-{month:02d}-{day + 5:02d}"`
9. **⚙️ Příprava:** Nastavení lokální proměnné `display_start` = `...`
   `display_start = f"Zahájení: {month}/{day}/{year}"`
10. **⚙️ Příprava:** Nastavení lokální proměnné `display_end` = `...`
   `display_end = f"Ukončení: {month}/{day + 5}/{year}"`
11. **⚙️ Příprava:** Nastavení lokální proměnné `unique_location` = `...`
   `unique_location = f"Online Meet {uuid.uuid4().hex[:8]}"`
12. **▶️ Krok:** Příkaz: `post_statuses: list[int] = []`
   `post_statuses: list[int] = []`
13. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda r: post_statuses.append(r.status) if r.request.method == "POST" and "/iterations" in r.url else None, )`
14. **🌐 Navigace:** Otevření stránky `create_iter_page` — *(2. ACT – Krok 1 & 2: Rychlý dvojklik při vypsání nového termínu)*
   `create_iter_page.open(course_id=1)`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `create_iter_page.form` na stránce
   `expect(create_iter_page.form).to_be_visible()`
16. **✍️ Vstup:** Vyplnění pole `iteration_form` hodnotou 
   `create_iter_page.fill_iteration_form( start_date=start_iso, end_date=end_iso, day="Pondělí", time="17:00", location=unique_location, )`
17. **▶️ Krok:** Příkaz: `with page.expect_response( lambda r: r.request.method == "POST" and "/iterations" in r.url ) as iter_response_info: create_iter_page.double_click_submit()`
   `with page.expect_response( lambda r: r.request.method == "POST" and "/iterations" in r.url ) as iter_response_info: create_iter_page.double_click_submit()`
18. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert iter_response_info.value.status == 201, ( f"Očekáván HTTP 201, vráceno: {iter_response_info.value.status}" )` (Očekáváno: ...) — *(3. ASSERT – Dvojklik vytvoří právě jeden běh bez chyby 500)*
   `assert iter_response_info.value.status == 201, ( f"Očekáván HTTP 201, vráceno: {iter_response_info.value.status}" )`
19. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: course_detail_page.URL)
   `expect(page).to_have_url(course_detail_page.URL)`
20. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
21. **🌐 Navigace:** Otevření stránky `course_detail_page`
   `course_detail_page.open(course_id=1)`
22. **⚙️ Příprava:** Nastavení lokální proměnné `matching_iterations` = `course_detail_page.iterations.filter().filter()`
   `matching_iterations = course_detail_page.iterations.filter(has_text=display_start).filter( has_text=display_end )`
23. **🔍 Kontrola:** Ověření přesného počtu prvků `matching_iterations`: 1
   `expect(matching_iterations).to_have_count(1)`
24. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert all(status < 500 for status in post_statuses), f"Server vrátil 500: {post_statuses}"` (Očekáváno: ...)
   `assert all(status < 500 for status in post_statuses), f"Server vrátil 500: {post_statuses}"`
25. **🌐 Navigace:** Otevření stránky `create_iter_page` — *(Krok 3: Opakované odeslání zcela totožného termínu musí zabránit vzniku duplicity)*
   `create_iter_page.open(course_id=1)`
26. **🔍 Kontrola:** Ověření viditelnosti prvku `create_iter_page.form` na stránce
   `expect(create_iter_page.form).to_be_visible()`
27. **✍️ Vstup:** Vyplnění pole `iteration_form` hodnotou 
   `create_iter_page.fill_iteration_form( start_date=start_iso, end_date=end_iso, day="Pondělí", time="17:00", location=unique_location, )`
28. **▶️ Krok:** Vyvolání akce `create_iter_page.submit()`
   `create_iter_page.submit()`
29. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: create_iter_page.URL_PATTERN)
   `expect(page).to_have_url(create_iter_page.URL_PATTERN)`
30. **🔍 Kontrola:** Ověření viditelnosti prvku `create_iter_page.validation_message` na stránce
   `expect(create_iter_page.validation_message).to_be_visible()`
31. **🌐 Navigace:** Otevření stránky `course_detail_page`
   `course_detail_page.open(course_id=1)`
32. **🔍 Kontrola:** Ověření přesného počtu prvků `matching_iterations`: 1
   `expect(matching_iterations).to_have_count(1)`

<a id="test-tc105-lec-invalid-iteration-id-and-special-chars-in-participants-tc-105-lec-neplatn-neexistuj-c-id-b-hu-a-bezpe-n-zobrazen-speci-ln-ch-znak-v-tabulce"></a>
#### `test_tc105_lec_invalid_iteration_id_and_special_chars_in_participants`: TC-105-LEC: Neplatné/neexistující ID běhu a bezpečné zobrazení speciálních znaků v tabulce.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc105_lec_invalid_iteration_id_and_special_chars_in_participants()` |
| **Testovací třída** | `TestLecturerCourseManagement` |
| **Zdrojový soubor** | [`tests/lecturer/test_lecturer.py:630`](tests/lecturer/test_lecturer.py#L630) |
| **Pytest Markery** | `@lecturer`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `login_lecturer(page)` -> `courses_page` — *(1. ARRANGE: Přihlášení lektora a zachytávání JS chyb, XSS dialogů a HTTP 500)*
   `courses_page = login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `ParticipantsPage(page)` do proměnné `participants_page`
   `participants_page = ParticipantsPage(page)`
3. **▶️ Krok:** Příkaz: `page_errors: list[str] = []`
   `page_errors: list[str] = []`
4. **▶️ Krok:** Příkaz: `server_errors: list[tuple[int, str]] = []`
   `server_errors: list[tuple[int, str]] = []`
5. **▶️ Krok:** Příkaz: `triggered_dialogs: list[str] = []`
   `triggered_dialogs: list[str] = []`
6. **▶️ Krok:** Vyvolání akce `page.on('pageerror', ...)`
   `page.on("pageerror", lambda err: page_errors.append(str(err)))`
7. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda r: server_errors.append((r.status, r.url)) if r.status >= 500 else None, )`
8. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (triggered_dialogs.append(d.message), d.dismiss()))`
9. **▶️ Krok:** Vyvolání akce `participants_page.open_by_id('999999')` — *(2. ACT & ASSERT – Neexistující ID běhu (999999) musí zobrazit srozumitelnou 404 / chybu)*
   `participants_page.open_by_id("999999")`
10. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.error_or_not_found_message` na stránce
   `expect(participants_page.error_or_not_found_message).to_be_visible()`
13. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not page_errors, f"Aplikace spadla s JS chybou pro ID 999999: {page_errors}"` (Očekáváno: ...)
   `assert not page_errors, f"Aplikace spadla s JS chybou pro ID 999999: {page_errors}"`
14. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not server_errors, f"Server vrátil chybu 500 pro ID 999999: {server_errors}"` (Očekáváno: ...)
   `assert not server_errors, f"Server vrátil chybu 500 pro ID 999999: {server_errors}"`
15. **▶️ Krok:** Vyvolání akce `participants_page.open_by_id('abc')` — *(Nečíselné ID běhu (abc) musí zobrazit srozumitelnou 404 / chybu bez pádu aplikace)*
   `participants_page.open_by_id("abc")`
16. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.error_or_not_found_message` na stránce
   `expect(participants_page.error_or_not_found_message).to_be_visible()`
19. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not page_errors, f"Aplikace spadla s JS chybou pro ID abc: {page_errors}"` (Očekáváno: ...)
   `assert not page_errors, f"Aplikace spadla s JS chybou pro ID abc: {page_errors}"`
20. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not server_errors, f"Server vrátil chybu 500 pro ID abc: {server_errors}"` (Očekáváno: ...)
   `assert not server_errors, f"Server vrátil chybu 500 pro ID abc: {server_errors}"`
21. **🌐 Navigace:** Otevření stránky `participants_page` — *(Platný běh: bezpečné vykreslení tabulky účastníků bez XSS)*
   `participants_page.open(course_id=1)`
22. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: participants_page.URL_PATTERN)
   `expect(page).to_have_url(participants_page.URL_PATTERN)`
23. **🔍 Kontrola:** Ověření viditelnosti prvku `participants_page.table` na stránce
   `expect(participants_page.table).to_be_visible()`
24. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not triggered_dialogs, f"Byl spuštěn XSS dialog v tabulce účastníků: {triggered_dialogs}"` (Očekáváno: ...)
   `assert not triggered_dialogs, f"Byl spuštěn XSS dialog v tabulce účastníků: {triggered_dialogs}"`

<a id="modul-nav"></a>
### 🧭 Modul: Navigace a integrace stránek (NAV)

*Počet testů v modulu: **30** | Celkem akcí: **298** | Celkem kontrol: **220***

<a id="tc-01-nav-integra-n-test-p-echod-z-p-ehledu-kurz-na-p-ihl-en-a-n-vrat-zp-t"></a>
#### `TC-01-NAV`: Integrační test – přechod z přehledu kurzů na přihlášení a návrat zpět.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc01_nav_login_from_courses_navigation()` |
| **Testovací třída** | `TestNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_navigation.py:31`](tests/navigation/test_navigation.py#L31) |
| **Pytest Markery** | `@navigation`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page` — *(Arrange)*
   `courses_page = CoursesPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
3. **🌐 Navigace:** Otevření stránky `courses_page` — *(Act)*
   `courses_page.open()`
4. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `courses_page.login_link`
   `courses_page.login_link.click()`
5. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL) — *(Assert)*
   `expect(page).to_have_url(login_page.URL)`
6. **🔑 Autentizace:** Provedení přihlášení uživatele (test_user['email'], test_user['password']) — *(Act)*
   `login_page.login(test_user["email"], test_user["password"])`
7. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL) — *(Assert)*
   `expect(page).to_have_url(courses_page.URL)`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.logout_button` na stránce
   `expect(courses_page.logout_button).to_be_visible()`

<a id="tc-03-nav-n-vratov-odkaz-p-ihl-sit-se-z-registra-n-str-nky-zp-t-na-p-ihl-en-register-login"></a>
#### `TC-03-NAV`: Návratový odkaz 'Přihlásit se' z registrační stránky zpět na přihlášení (/register -> /login).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc03_nav_register_page_login_link_returns_to_login()` |
| **Testovací třída** | `TestNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_navigation.py:52`](tests/navigation/test_navigation.py#L52) |
| **Pytest Markery** | `@navigation`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page` — *(Arrange)*
   `register_page = RegisterPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
3. **🌐 Navigace:** Otevření stránky `register_page` — *(Act)*
   `register_page.open()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.login_link` na stránce
   `expect(register_page.login_link).to_be_visible()`
5. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `register_page.login_link`
   `register_page.login_link.click()`
6. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL) — *(Assert)*
   `expect(page).to_have_url(login_page.URL)`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.login_button` na stránce
   `expect(login_page.login_button).to_be_visible()`

<a id="tc-59-nav-zobrazen-a-p-esm-rov-n-extern-ho-odkazu-kitner-v-horn-navigaci-us-20"></a>
#### `TC-59-NAV`: Zobrazení a přesměrování externího odkazu 'Kitner' v horní navigaci (US-20).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc59_nav_kitner_external_link_display_and_redirect()` |
| **Testovací třída** | `TestNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_navigation.py:68`](tests/navigation/test_navigation.py#L68) |
| **Pytest Markery** | `@navigation`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page` — *(Arrange)*
   `courses_page = CoursesPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
4. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
5. **⚙️ Příprava:** Nastavení lokální proměnné `expected_kitner_url` = `courses_page.navbar.KITNER_URL`
   `expected_kitner_url = courses_page.navbar.KITNER_URL`
6. **🌐 Navigace:** Otevření stránky `courses_page` — *(Act & Assert – nepřihlášený návštěvník (/courses, /login))*
   `courses_page.open()`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.kitner_link` na stránce
   `expect(courses_page.navbar.kitner_link).to_be_visible()`
8. **🔍 Kontrola:** Ověření přesného textu prvku `courses_page.navbar.kitner_link` (očekáváno: 'Kitner')
   `expect(courses_page.navbar.kitner_link).to_have_text("Kitner")`
9. **🔍 Kontrola:** Ověření HTML atributu prvku `courses_page.navbar.kitner_link` ('href', expected_kitner_url)
   `expect(courses_page.navbar.kitner_link).to_have_attribute("href", expected_kitner_url)`
10. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.navbar.kitner_link` na stránce
   `expect(login_page.navbar.kitner_link).to_be_visible()`
12. **🔍 Kontrola:** Ověření přesného textu prvku `login_page.navbar.kitner_link` (očekáváno: 'Kitner')
   `expect(login_page.navbar.kitner_link).to_have_text("Kitner")`
13. **🔍 Kontrola:** Ověření HTML atributu prvku `login_page.navbar.kitner_link` ('href', expected_kitner_url)
   `expect(login_page.navbar.kitner_link).to_have_attribute("href", expected_kitner_url)`
14. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password']) — *(Act & Assert – přihlášený zákazník (/home, /courses, /profile))*
   `login_user(page, test_user["email"], test_user["password"])`
15. **🔁 Cyklus:** Iterace kroků (`pro customer_page v ...`)
   `for customer_page in ...:`
  1. **🌐 Navigace:** Otevření stránky `customer_page`
     `customer_page.open()`
  2. **🔍 Kontrola:** Ověření viditelnosti prvku `customer_page.navbar.logout_button` na stránce
     `expect(customer_page.navbar.logout_button).to_be_visible()`
  3. **🔍 Kontrola:** Ověření viditelnosti prvku `customer_page.navbar.kitner_link` na stránce
     `expect(customer_page.navbar.kitner_link).to_be_visible()`
  4. **🔍 Kontrola:** Ověření přesného textu prvku `customer_page.navbar.kitner_link` (očekáváno: 'Kitner')
     `expect(customer_page.navbar.kitner_link).to_have_text("Kitner")`
  5. **🔍 Kontrola:** Ověření HTML atributu prvku `customer_page.navbar.kitner_link` ('href', expected_kitner_url)
     `expect(customer_page.navbar.kitner_link).to_have_attribute("href", expected_kitner_url)`
16. **🚪 Odhlášení:** Odhlášení uživatele z portálu — *(Act & Assert – odhlášení a přihlášení lektora + přesměrování na externí web)*
   `logout_user(page)`
17. **🔑 Autentizace:** Provedení přihlášení uživatele (page)
   `login_lecturer(page)`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`
19. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.kitner_link` na stránce
   `expect(courses_page.navbar.kitner_link).to_be_visible()`
20. **🔍 Kontrola:** Ověření přesného textu prvku `courses_page.navbar.kitner_link` (očekáváno: 'Kitner')
   `expect(courses_page.navbar.kitner_link).to_have_text("Kitner")`
21. **🔍 Kontrola:** Ověření HTML atributu prvku `courses_page.navbar.kitner_link` ('href', expected_kitner_url)
   `expect(courses_page.navbar.kitner_link).to_have_attribute("href", expected_kitner_url)`
22. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `courses_page.navbar_kitner`
   `courses_page.navbar.click_kitner()`
23. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: expected_kitner_url)
   `expect(page).to_have_url(expected_kitner_url, timeout=15000)`

<a id="tc-60-nav-stabilita-odkazu-kitner-v-chybov-ch-a-p-echodov-ch-stavech-sezen-us-20"></a>
#### `TC-60-NAV`: Stabilita odkazu 'Kitner' v chybových a přechodových stavech sezení (US-20).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc60_nav_kitner_link_stability_in_error_and_session_transitions()` |
| **Testovací třída** | `TestNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_navigation.py:109`](tests/navigation/test_navigation.py#L109) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page` — *(Arrange)*
   `login_page = LoginPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `NotFoundPage(page)` do proměnné `not_found_page`
   `not_found_page = NotFoundPage(page)`
4. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_user()` -> `invalid_user`
   `invalid_user = generate_random_user()`
5. **⚙️ Příprava:** Nastavení lokální proměnné `expected_kitner_url` = `login_page.navbar.KITNER_URL`
   `expected_kitner_url = login_page.navbar.KITNER_URL`
6. **🌐 Navigace:** Otevření stránky `login_page` — *(Act & Assert 1 – chybový stav přihlášení)*
   `login_page.open()`
7. **🔑 Autentizace:** Provedení přihlášení uživatele (invalid_user['email'], 'spatneheslo')
   `login_page.login(invalid_user["email"], "spatneheslo")`
8. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL)
   `expect(page).to_have_url(login_page.URL)`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
   `expect(login_page.email_error).to_be_visible()`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.navbar.kitner_link` na stránce
   `expect(login_page.navbar.kitner_link).to_be_visible()`
11. **🔍 Kontrola:** Ověření HTML atributu prvku `login_page.navbar.kitner_link` ('href', expected_kitner_url)
   `expect(login_page.navbar.kitner_link).to_have_attribute("href", expected_kitner_url)`
12. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password']) — *(Act & Assert 2 – přihlášení a okamžité odhlášení)*
   `login_user(page, test_user["email"], test_user["password"])`
13. **🚪 Odhlášení:** Odhlášení uživatele z portálu
   `logout_user(page)`
14. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.login_link` na stránce
   `expect(courses_page.navbar.login_link).to_be_visible()`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.kitner_link` na stránce
   `expect(courses_page.navbar.kitner_link).to_be_visible()`
16. **🔍 Kontrola:** Ověření HTML atributu prvku `courses_page.navbar.kitner_link` ('href', expected_kitner_url)
   `expect(courses_page.navbar.kitner_link).to_have_attribute("href", expected_kitner_url)`
17. **🌐 Navigace:** Otevření stránky `not_found_page` — *(Act & Assert 3 – chybový stav 404 a kliknutí na odkaz Kitner)*
   `not_found_page.open("/neexistujici-stranka-kitner")`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.navbar.kitner_link` na stránce
   `expect(not_found_page.navbar.kitner_link).to_be_visible()`
19. **🔍 Kontrola:** Ověření HTML atributu prvku `not_found_page.navbar.kitner_link` ('href', expected_kitner_url)
   `expect(not_found_page.navbar.kitner_link).to_have_attribute("href", expected_kitner_url)`
20. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `not_found_page.navbar_kitner`
   `not_found_page.navbar.click_kitner()`
21. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: expected_kitner_url)
   `expect(page).to_have_url(expected_kitner_url, timeout=15000)`

<a id="tc-61-nav-p-m-odkazy-na-obnovu-hesla-a-registraci-z-p-ihla-ovac-str-nky-us-21"></a>
#### `TC-61-NAV`: Přímé odkazy na obnovu hesla a registraci z přihlašovací stránky (US-21).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc61_nav_login_form_footer_links()` |
| **Testovací třída** | `TestNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_navigation.py:151`](tests/navigation/test_navigation.py#L151) |
| **Pytest Markery** | `@navigation`, `@smoke`, `@parametrize` |
| **Data-driven varianty** | Parametry: `'link_attr, expected_page_class, target_element_attr'`, Scénáře: `['to-forgot-password', 'to-register']` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page` — *(Arrange)*
   `login_page = LoginPage(page)`
2. **⚙️ Příprava:** Nastavení lokální proměnné `target_page` = `expected_page_class(page)`
   `target_page = expected_page_class(page)`
3. **🌐 Navigace:** Otevření stránky `login_page` — *(Act)*
   `login_page.open()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.forgot_password_link` na stránce
   `expect(login_page.forgot_password_link).to_be_visible()`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.register_link` na stránce
   `expect(login_page.register_link).to_be_visible()`
6. **⚙️ Příprava:** Nastavení lokální proměnné `link` = `getattr(login_page, link_attr)`
   `link = getattr(login_page, link_attr)`
7. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `link`
   `link.click()`
8. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: target_page.URL) — *(Assert – routing i vykreslení cílového formuláře)*
   `expect(page).to_have_url(target_page.URL)`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `getattr(target_page, target_element_attr)` na stránce
   `expect(getattr(target_page, target_element_attr)).to_be_visible()`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `target_page.email_input` na stránce
   `expect(target_page.email_input).to_be_visible()`

<a id="tc-62-nav-funk-nost-odkaz-na-registraci-a-obnovu-hesla-po-valida-n-chyb-p-ihl-en-us-21"></a>
#### `TC-62-NAV`: Funkčnost odkazů na registraci a obnovu hesla po validační chybě přihlášení (US-21).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc62_nav_login_links_functional_after_validation_error()` |
| **Testovací třída** | `TestNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_navigation.py:173`](tests/navigation/test_navigation.py#L173) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page` — *(Arrange)*
   `login_page = LoginPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `ForgotPasswordPage(page)` do proměnné `forgot_password_page`
   `forgot_password_page = ForgotPasswordPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page`
   `register_page = RegisterPage(page)`
4. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_user()` -> `invalid_user`
   `invalid_user = generate_random_user()`
5. **🌐 Navigace:** Otevření stránky `login_page` — *(Act 1 – vyvolání autentizační chyby a přechod na obnovu hesla)*
   `login_page.open()`
6. **🔑 Autentizace:** Provedení přihlášení uživatele (invalid_user['email'], 'neplatneheslo')
   `login_page.login(invalid_user["email"], "neplatneheslo")`
7. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL) — *(Assert 1 – chyba zobrazena, oba odkazy zůstávají aktivní a přechod funguje)*
   `expect(page).to_have_url(login_page.URL)`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
   `expect(login_page.email_error).to_be_visible()`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.forgot_password_link` na stránce
   `expect(login_page.forgot_password_link).to_be_visible()`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.register_link` na stránce
   `expect(login_page.register_link).to_be_visible()`
11. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `login_page.forgot_password_link`
   `login_page.forgot_password_link.click()`
12. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: forgot_password_page.URL)
   `expect(page).to_have_url(forgot_password_page.URL)`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `forgot_password_page.email_input` na stránce
   `expect(forgot_password_page.email_input).to_be_visible()`
14. **🔍 Kontrola:** Ověření viditelnosti prvku `forgot_password_page.submit_button` na stránce
   `expect(forgot_password_page.submit_button).to_be_visible()`
15. **🌐 Navigace:** Otevření stránky `login_page` — *(Act 2 – návrat na /login, vyvolání validační chyby a přechod na registraci)*
   `login_page.open()`
16. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `login_page_login`
   `login_page.click_login()`
17. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL) — *(Assert 2 – chyba zobrazena a odkaz na registraci otevře registrační formulář)*
   `expect(page).to_have_url(login_page.URL)`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
   `expect(login_page.email_error).to_be_visible()`
19. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.register_link` na stránce
   `expect(login_page.register_link).to_be_visible()`
20. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `login_page_register_link`
   `login_page.click_register_link()`
21. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: register_page.URL)
   `expect(page).to_have_url(register_page.URL)`
22. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.register_form` na stránce
   `expect(register_page.register_form).to_be_visible()`
23. **🔍 Kontrola:** Ověření viditelnosti prvku `register_page.register_button` na stránce
   `expect(register_page.register_button).to_be_visible()`

<a id="tc-63-nav-zobrazen-indik-toru-loading-a-jeho-nahrazen-obsahem-v-katalogu-kurz-courses"></a>
#### `TC-63-NAV`: Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem v katalogu kurzů (/courses).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc63_nav_loading_indicator_on_courses_catalog()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:68`](tests/navigation/test_loading_and_errors.py#L68) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page` — *(Arrange)*
   `courses_page = CoursesPage(page)`
2. **▶️ Krok:** Příkaz: `with _DeferredRouteGate(page, "**/api/courses") as gate: # Act – otevření stránky a vyčkání na odeslání GET /api/courses with page.expect_request("**/api/courses"): courses_page.navigate_dom_loaded(courses_page.URL)  # Assert – během načítání je viditelný indikátor Loading... expect(page).to_have_url(courses_page.URL) expect(courses_page.loading_indicator).to_be_visible()  # Act – uvolnění API odpovědi gate.release()  # Assert – indikátor zmizí a nahradí jej obsah katalogu expect(courses_page.courses_header).to_be_visible() expect(courses_page.primary_course_card).to_be_visible() expect(courses_page.loading_indicator).not_to_be_visible()`
   `with _DeferredRouteGate(page, "**/api/courses") as gate: # Act – otevření stránky a vyčkání na odeslání GET /api/courses with page.expect_request("**/api/courses"): courses_page.navigate_dom_loaded(courses_page.URL)  # Assert – během načítání je viditelný indikátor Loading... expect(page).to_have_url(courses_page.URL) expect(courses_page.loading_indicator).to_be_visible()  # Act – uvolnění API odpovědi gate.release()  # Assert – indikátor zmizí a nahradí jej obsah katalogu expect(courses_page.courses_header).to_be_visible() expect(courses_page.primary_course_card).to_be_visible() expect(courses_page.loading_indicator).not_to_be_visible()`

<a id="tc-63-nav-zobrazen-indik-toru-loading-a-jeho-nahrazen-obsahem-na-detailu-kurzu-courses-id"></a>
#### `TC-63-NAV`: Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem na detailu kurzu (/courses/:id).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc63_nav_loading_indicator_on_course_detail()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:91`](tests/navigation/test_loading_and_errors.py#L91) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail_page` — *(Arrange)*
   `course_detail_page = CourseDetailPage(page, course_id=1)`
2. **▶️ Krok:** Příkaz: `with _DeferredRouteGate(page, "**/api/courses/1/iterations") as gate: # Act – otevření detailu kurzu a vyčkání na odeslání GET /api/courses/1/iterations with page.expect_request("**/api/courses/1/iterations"): course_detail_page.navigate_dom_loaded(course_detail_page.URL)  # Assert – indikátor Loading... je viditelný před dokončením odpovědi expect(page).to_have_url(course_detail_page.URL) expect(course_detail_page.loading_indicator).to_be_visible()  # Act – uvolnění API odpovědi gate.release()  # Assert – indikátor zmizí a je nahrazen obsahem detailu kurzu expect(course_detail_page.container).to_be_visible() expect(course_detail_page.heading).to_be_visible() expect(course_detail_page.runs_heading).to_be_visible() expect(course_detail_page.loading_indicator).not_to_be_visible()`
   `with _DeferredRouteGate(page, "**/api/courses/1/iterations") as gate: # Act – otevření detailu kurzu a vyčkání na odeslání GET /api/courses/1/iterations with page.expect_request("**/api/courses/1/iterations"): course_detail_page.navigate_dom_loaded(course_detail_page.URL)  # Assert – indikátor Loading... je viditelný před dokončením odpovědi expect(page).to_have_url(course_detail_page.URL) expect(course_detail_page.loading_indicator).to_be_visible()  # Act – uvolnění API odpovědi gate.release()  # Assert – indikátor zmizí a je nahrazen obsahem detailu kurzu expect(course_detail_page.container).to_be_visible() expect(course_detail_page.heading).to_be_visible() expect(course_detail_page.runs_heading).to_be_visible() expect(course_detail_page.loading_indicator).not_to_be_visible()`

<a id="tc-63-nav-zobrazen-indik-toru-loading-a-jeho-nahrazen-obsahem-v-moje-kurzy-a-na-profilu"></a>
#### `TC-63-NAV`: Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem v Moje kurzy a na profilu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc63_nav_loading_indicator_on_my_courses_and_profile()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:115`](tests/navigation/test_loading_and_errors.py#L115) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password']) — *(Arrange – přihlášení zákazníka)*
   `login_user(page, test_user["email"], test_user["password"])`
2. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page`
   `my_courses_page = MyCoursesPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
4. **▶️ Krok:** Příkaz: `with _DeferredRouteGate(page, "**/api/courses/my") as gate: # Act – otevření /my-courses a vyčkání na odeslání GET /api/courses/my with page.expect_request("**/api/courses/my"): my_courses_page.navigate_dom_loaded(my_courses_page.URL)  # Assert – zobrazení indikátoru Loading... expect(page).to_have_url(my_courses_page.URL) expect(my_courses_page.loading_indicator).to_be_visible()  # Act – uvolnění API odpovědi gate.release()  # Assert – nahrazení indikátoru obsahem sekce Moje kurzy expect(my_courses_page.navbar.logout_button).to_be_visible() expect(my_courses_page.section).to_be_visible() expect(my_courses_page.title).to_have_text("Mé zapsané kurzy") expect(my_courses_page.loading_indicator).not_to_be_visible()`
   `with _DeferredRouteGate(page, "**/api/courses/my") as gate: # Act – otevření /my-courses a vyčkání na odeslání GET /api/courses/my with page.expect_request("**/api/courses/my"): my_courses_page.navigate_dom_loaded(my_courses_page.URL)  # Assert – zobrazení indikátoru Loading... expect(page).to_have_url(my_courses_page.URL) expect(my_courses_page.loading_indicator).to_be_visible()  # Act – uvolnění API odpovědi gate.release()  # Assert – nahrazení indikátoru obsahem sekce Moje kurzy expect(my_courses_page.navbar.logout_button).to_be_visible() expect(my_courses_page.section).to_be_visible() expect(my_courses_page.title).to_have_text("Mé zapsané kurzy") expect(my_courses_page.loading_indicator).not_to_be_visible()`
5. **▶️ Krok:** Příkaz: `with _DeferredRouteGate(page, "**/api/user") as gate: # Act – otevření /profile a vyčkání na odeslání GET /api/user with page.expect_request("**/api/user"): profile_page.navigate_dom_loaded(profile_page.URL)  # Assert – zobrazení indikátoru Loading... expect(page).to_have_url(profile_page.URL) expect(profile_page.loading_indicator).to_be_visible()  # Act – uvolnění API odpovědi gate.release()  # Assert – nahrazení indikátoru formulářem profilu expect(profile_page.navbar.logout_button).to_be_visible() expect(profile_page.heading).to_be_visible() expect(profile_page.form).to_be_visible() expect(profile_page.email_input).to_have_value(test_user["email"]) expect(profile_page.loading_indicator).not_to_be_visible()`
   `with _DeferredRouteGate(page, "**/api/user") as gate: # Act – otevření /profile a vyčkání na odeslání GET /api/user with page.expect_request("**/api/user"): profile_page.navigate_dom_loaded(profile_page.URL)  # Assert – zobrazení indikátoru Loading... expect(page).to_have_url(profile_page.URL) expect(profile_page.loading_indicator).to_be_visible()  # Act – uvolnění API odpovědi gate.release()  # Assert – nahrazení indikátoru formulářem profilu expect(profile_page.navbar.logout_button).to_be_visible() expect(profile_page.heading).to_be_visible() expect(profile_page.form).to_be_visible() expect(profile_page.email_input).to_have_value(test_user["email"]) expect(profile_page.loading_indicator).not_to_be_visible()`

<a id="tc-63-nav-zobrazen-indik-toru-loading-a-jeho-nahrazen-obsahem-v-seznamu-astn-k-lektor"></a>
#### `TC-63-NAV`: Zobrazení indikátoru 'Loading...' a jeho nahrazení obsahem v seznamu účastníků (lektor).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc63_nav_loading_indicator_on_lecturer_participants()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:160`](tests/navigation/test_loading_and_errors.py#L160) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page) — *(Arrange – přihlášení lektora)*
   `login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `ParticipantsPage(page)` do proměnné `participants_page`
   `participants_page = ParticipantsPage(page)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `participants_url` = `...`
   `participants_url = f"{settings.BASE_URL}/courses/1/participants"`
4. **▶️ Krok:** Příkaz: `with _DeferredRouteGate(page, "**/api/courses/iterations/1/enrolled") as gate: # Act – otevření seznamu účastníků a vyčkání na odeslání GET požadavku with page.expect_request("**/api/courses/iterations/1/enrolled"): participants_page.navigate_dom_loaded(participants_url)  # Assert – zobrazení indikátoru Loading... expect(page).to_have_url(participants_page.URL_PATTERN) expect(participants_page.loading_indicator).to_be_visible()  # Act – uvolnění API odpovědi gate.release()  # Assert – indikátor zmizí a je nahrazen tabulkou účastníků expect(participants_page.navbar.logout_button).to_be_visible() expect(participants_page.header_title).to_have_text("Seznam přihlášených") expect(participants_page.table).to_be_visible() expect(participants_page.loading_indicator).not_to_be_visible()`
   `with _DeferredRouteGate(page, "**/api/courses/iterations/1/enrolled") as gate: # Act – otevření seznamu účastníků a vyčkání na odeslání GET požadavku with page.expect_request("**/api/courses/iterations/1/enrolled"): participants_page.navigate_dom_loaded(participants_url)  # Assert – zobrazení indikátoru Loading... expect(page).to_have_url(participants_page.URL_PATTERN) expect(participants_page.loading_indicator).to_be_visible()  # Act – uvolnění API odpovědi gate.release()  # Assert – indikátor zmizí a je nahrazen tabulkou účastníků expect(participants_page.navbar.logout_button).to_be_visible() expect(participants_page.header_title).to_have_text("Seznam přihlášených") expect(participants_page.table).to_be_visible() expect(participants_page.loading_indicator).not_to_be_visible()`

<a id="tc-64-nav-indik-tor-loading-zmiz-a-nez-stane-viset-p-i-pr-zdn-m-seznamu-v-moje-kurzy"></a>
#### `TC-64-NAV`: Indikátor 'Loading...' zmizí a nezůstane viset při prázdném seznamu v Moje kurzy.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc64_nav_loading_indicator_disappears_on_empty_my_courses()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:186`](tests/navigation/test_loading_and_errors.py#L186) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(Arrange – nový zákazník s 0 zapsanými kurzy)*
   `register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page`
   `my_courses_page = MyCoursesPage(page)`
3. **▶️ Krok:** Příkaz: `with _DeferredRouteGate(page, "**/api/courses/my") as gate: # Act – otevření /my-courses a vyčkání na odeslání GET /api/courses/my with page.expect_request("**/api/courses/my"): my_courses_page.navigate_dom_loaded(my_courses_page.URL)  # Assert – zobrazení Loading... během načítání expect(page).to_have_url(my_courses_page.URL) expect(my_courses_page.loading_indicator).to_be_visible()  # Act – uvolnění API odpovědi s prázdným polem kurzů gate.release()  # Assert – Loading... zmizí a nahradí jej obsah prázdného stavu (0 karet) expect(my_courses_page.navbar.logout_button).to_be_visible() expect(my_courses_page.section).to_be_visible() expect(my_courses_page.title).to_have_text("Mé zapsané kurzy") expect(my_courses_page.course_cards).to_have_count(0) expect(my_courses_page.loading_indicator).not_to_be_visible()`
   `with _DeferredRouteGate(page, "**/api/courses/my") as gate: # Act – otevření /my-courses a vyčkání na odeslání GET /api/courses/my with page.expect_request("**/api/courses/my"): my_courses_page.navigate_dom_loaded(my_courses_page.URL)  # Assert – zobrazení Loading... během načítání expect(page).to_have_url(my_courses_page.URL) expect(my_courses_page.loading_indicator).to_be_visible()  # Act – uvolnění API odpovědi s prázdným polem kurzů gate.release()  # Assert – Loading... zmizí a nahradí jej obsah prázdného stavu (0 karet) expect(my_courses_page.navbar.logout_button).to_be_visible() expect(my_courses_page.section).to_be_visible() expect(my_courses_page.title).to_have_text("Mé zapsané kurzy") expect(my_courses_page.course_cards).to_have_count(0) expect(my_courses_page.loading_indicator).not_to_be_visible()`

<a id="tc-64-nav-p-i-chyb-na-ten-http-500-indik-tor-loading-zmiz-a-je-nahrazen-chybov-m-stavem"></a>
#### `TC-64-NAV`: Při chybě načtení (HTTP 500) indikátor 'Loading...' zmizí a je nahrazen chybovým stavem.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc64_nav_loading_indicator_replaced_by_error_state_on_server_error()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:212`](tests/navigation/test_loading_and_errors.py#L212) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page` — *(Arrange – simulace HTTP 500 při načítání katalogu kurzů)*
   `courses_page = CoursesPage(page)`
2. **▶️ Krok:** Příkaz: `def fail_courses_api(route: Route): route.fulfill( status=500, content_type="application/json", body='{"message": "Internal Server Error"}', )`
   `def fail_courses_api(route: Route): route.fulfill( status=500, content_type="application/json", body='{"message": "Internal Server Error"}', )`
3. **▶️ Krok:** Vyvolání akce `page.route('**/api/courses', fail_courses_api)`
   `page.route("**/api/courses", fail_courses_api)`
4. **▶️ Krok:** Příkaz: `try: # Act – otevření /courses při výpadku API courses_page.open()  # Assert – indikátor Loading... nezůstane viset a je nahrazen chybovým stavem v UI expect(page).to_have_url(courses_page.URL) expect(courses_page.loading_indicator).not_to_be_visible() expect(courses_page.error_feedback).to_be_visible() finally: page.unroute("**/api/courses", fail_courses_api)`
   `try: # Act – otevření /courses při výpadku API courses_page.open()  # Assert – indikátor Loading... nezůstane viset a je nahrazen chybovým stavem v UI expect(page).to_have_url(courses_page.URL) expect(courses_page.loading_indicator).not_to_be_visible() expect(courses_page.error_feedback).to_be_visible() finally: page.unroute("**/api/courses", fail_courses_api)`

<a id="tc-65-nav-o-et-en-neexistuj-c-adresy-404-a-n-vrat-zp-t-do-aplikace-us-23"></a>
#### `TC-65-NAV`: Ošetření neexistující adresy (404) a návrat zpět do aplikace (US-23).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc65_nav_not_found_404_and_return_to_app()` |
| **Testovací třída** | `TestNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_navigation.py:211`](tests/navigation/test_navigation.py#L211) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `NotFoundPage(page)` do proměnné `not_found_page` — *(Arrange)*
   `not_found_page = NotFoundPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **🌐 Navigace:** Otevření stránky `not_found_page` — *(Act & Assert 1 – nepřihlášený návštěvník)*
   `not_found_page.open("/neexistujici-stranka-404")`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.not_found_message` na stránce
   `expect(not_found_page.not_found_message).to_be_visible()`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.return_link` na stránce
   `expect(not_found_page.return_link).to_be_visible()`
6. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `not_found_page_return_link`
   `not_found_page.click_return_link()`
7. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: re.compile('.*/(courses|home)/?$'))
   `expect(page).to_have_url(re.compile(r".*/(courses|home)/?$"))`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.container` na stránce
   `expect(courses_page.navbar.container).to_be_visible()`
9. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password']) — *(Act & Assert 2 – přihlášený uživatel)*
   `login_user(page, test_user["email"], test_user["password"])`
10. **🌐 Navigace:** Otevření stránky `not_found_page`
   `not_found_page.open("/courses/999999/neexistuje")`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.not_found_message` na stránce
   `expect(not_found_page.not_found_message).to_be_visible()`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.return_link` na stránce
   `expect(not_found_page.return_link).to_be_visible()`
13. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `not_found_page_return_link`
   `not_found_page.click_return_link()`
14. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: re.compile('.*/(courses|home)/?$'))
   `expect(page).to_have_url(re.compile(r".*/(courses|home)/?$"))`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.logout_button` na stránce
   `expect(courses_page.navbar.logout_button).to_be_visible()`

<a id="tc-66-nav-dostupnost-navigace-a-p-echod-mezi-sekcemi-na-mobiln-ch-za-zen-ch-375-667-px"></a>
#### `TC-66-NAV`: Dostupnost navigace a přechod mezi sekcemi na mobilních zařízeních (375×667 px).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc66_nav_mobile_navigation_and_section_transitions()` |
| **Testovací třída** | `TestMobileNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_mobile_navigation.py:71`](tests/navigation/test_mobile_navigation.py#L71) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Nastavení lokální proměnné `mobile_navbar` = `MobileNavbarComponent(page)` — *(===================================================================== | 1. ARRANGE (Příprava mobilního viewportu 375×667 px a Page Objectů) | =====================================================================)*
   `mobile_navbar = MobileNavbarComponent(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
4. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page`
   `my_courses_page = MyCoursesPage(page)`
5. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
6. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
7. **▶️ Krok:** Vyvolání akce `mobile_navbar.set_viewport(MobileNavbarComponent.MOBILE_VIEWPORT['width'], MobileNavbarComponent.MOBILE_VIEWPORT['height'])`
   `mobile_navbar.set_viewport( MobileNavbarComponent.MOBILE_VIEWPORT["width"], MobileNavbarComponent.MOBILE_VIEWPORT["height"], )`
8. **🌐 Navigace:** Otevření stránky `courses_page` — *(===================================================================== | 2. ACT & ASSERT – Krok 1: Host na mobilním rozlišení (375×667 px) | =====================================================================)*
   `courses_page.open()`
9. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL)`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce
   `expect(courses_page.courses_header).to_be_visible()`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.kitner_link` na stránce
   `expect(mobile_navbar.kitner_link).to_be_visible()`
12. **🔍 Kontrola:** Ověření přesného textu prvku `mobile_navbar.kitner_link` (očekáváno: 'Kitner')
   `expect(mobile_navbar.kitner_link).to_have_text("Kitner")`
13. **🔍 Kontrola:** Ověření HTML atributu prvku `mobile_navbar.kitner_link` ('href', 'https://kitner.cz/')
   `expect(mobile_navbar.kitner_link).to_have_attribute("href", "https://kitner.cz/")`
14. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.hamburger_menu` na stránce
   `expect(mobile_navbar.hamburger_menu).to_be_visible()`
15. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.links_container`
   `expect(mobile_navbar.links_container).not_to_be_visible()`
16. **▶️ Krok:** Vyvolání akce `mobile_navbar.toggle_menu()`
   `mobile_navbar.toggle_menu()`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.links_container` na stránce
   `expect(mobile_navbar.links_container).to_be_visible()`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.guest_courses_link` na stránce
   `expect(mobile_navbar.guest_courses_link).to_be_visible()`
19. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.login_link` na stránce
   `expect(mobile_navbar.login_link).to_be_visible()`
20. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `mobile_navbar_login` — *(===================================================================== | 3. ACT & ASSERT – Krok 2: Přechod na přihlášení a přihlášení zákazníka | =====================================================================)*
   `mobile_navbar.click_login()`
21. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL)
   `expect(page).to_have_url(login_page.URL)`
22. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.login_button` na stránce
   `expect(login_page.login_button).to_be_visible()`
23. **🔑 Autentizace:** Provedení přihlášení uživatele (test_user['email'], test_user['password'])
   `login_page.login(test_user["email"], test_user["password"])`
24. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL, timeout=10000)`
25. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce
   `expect(courses_page.courses_header).to_be_visible()`
26. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.hamburger_menu` na stránce
   `expect(mobile_navbar.hamburger_menu).to_be_visible()`
27. **▶️ Krok:** Vyvolání akce `mobile_navbar.open_menu()` — *(===================================================================== | 4. ACT & ASSERT – Krok 3: Zákazník – přechod do všech sekcí z mobilního menu | =====================================================================)*
   `mobile_navbar.open_menu()`
28. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.links_container` na stránce
   `expect(mobile_navbar.links_container).to_be_visible()`
29. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.courses_link` na stránce
   `expect(mobile_navbar.courses_link).to_be_visible()`
30. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.my_courses_link` na stránce
   `expect(mobile_navbar.my_courses_link).to_be_visible()`
31. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.home_link` na stránce
   `expect(mobile_navbar.home_link).to_be_visible()`
32. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.profile_link` na stránce
   `expect(mobile_navbar.profile_link).to_be_visible()`
33. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.logout_button` na stránce
   `expect(mobile_navbar.logout_button).to_be_visible()`
34. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `mobile_navbar_my_courses` — *(Přechod do Moje kurzy)*
   `mobile_navbar.click_my_courses()`
35. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
36. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.title` na stránce
   `expect(my_courses_page.title).to_be_visible()`
37. **🔍 Kontrola:** Ověření přesného textu prvku `my_courses_page.title` (očekáváno: 'Mé zapsané kurzy')
   `expect(my_courses_page.title).to_have_text("Mé zapsané kurzy")`
38. **▶️ Krok:** Vyvolání akce `mobile_navbar.open_menu()` — *(Přechod na Domů)*
   `mobile_navbar.open_menu()`
39. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `mobile_navbar_home`
   `mobile_navbar.click_home()`
40. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL)
   `expect(page).to_have_url(home_page.URL)`
41. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.welcome_section` na stránce
   `expect(home_page.welcome_section).to_be_visible()`
42. **🔍 Kontrola:** Ověření, že text prvku `home_page.welcome_section` obsahuje test_user['name']
   `expect(home_page.welcome_section).to_contain_text(test_user["name"])`
43. **▶️ Krok:** Vyvolání akce `mobile_navbar.open_menu()` — *(Přechod do Profilu)*
   `mobile_navbar.open_menu()`
44. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `mobile_navbar_profile`
   `mobile_navbar.click_profile()`
45. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: profile_page.URL)
   `expect(page).to_have_url(profile_page.URL)`
46. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.heading` na stránce
   `expect(profile_page.heading).to_be_visible()`
47. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.email_input` (očekáváno: test_user['email'])
   `expect(profile_page.email_input).to_have_value(test_user["email"])`
48. **▶️ Krok:** Vyvolání akce `mobile_navbar.open_menu()` — *(Návrat na Přehled kurzů a odhlášení z mobilního menu)*
   `mobile_navbar.open_menu()`
49. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `mobile_navbar_courses`
   `mobile_navbar.click_courses()`
50. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL)`
51. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce
   `expect(courses_page.courses_header).to_be_visible()`
52. **▶️ Krok:** Vyvolání akce `mobile_navbar.open_menu()`
   `mobile_navbar.open_menu()`
53. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `mobile_navbar_logout`
   `mobile_navbar.click_logout()`
54. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.logout_button`
   `expect(mobile_navbar.logout_button).not_to_be_visible(timeout=10000)`
55. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce
   `expect(courses_page.courses_header).to_be_visible()`
56. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.links_container`
   `expect(mobile_navbar.links_container).not_to_be_visible()`
57. **▶️ Krok:** Vyvolání akce `mobile_navbar.open_menu()`
   `mobile_navbar.open_menu()`
58. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.login_link` na stránce
   `expect(mobile_navbar.login_link).to_be_visible()`
59. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.logout_button`
   `expect(mobile_navbar.logout_button).not_to_be_visible()`
60. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `mobile_navbar_login` — *(===================================================================== | 5. ACT & ASSERT – Krok 4: Lektor – dostupnost sekcí v mobilním menu | =====================================================================)*
   `mobile_navbar.click_login()`
61. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL)
   `expect(page).to_have_url(login_page.URL)`
62. **🔑 Autentizace:** Provedení přihlášení uživatele (lecturer_user['email'], lecturer_user['password'])
   `login_page.login(lecturer_user["email"], lecturer_user["password"])`
63. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL, timeout=10000)`
64. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce
   `expect(courses_page.courses_header).to_be_visible()`
65. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.add_course_button` na stránce
   `expect(courses_page.add_course_button).to_be_visible()`
66. **🔍 Kontrola:** Ověření přesného textu prvku `courses_page.add_course_button` (očekáváno: 'Přidat kurz')
   `expect(courses_page.add_course_button).to_have_text("Přidat kurz")`
67. **▶️ Krok:** Vyvolání akce `mobile_navbar.open_menu()`
   `mobile_navbar.open_menu()`
68. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.links_container` na stránce
   `expect(mobile_navbar.links_container).to_be_visible()`
69. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.courses_link` na stránce
   `expect(mobile_navbar.courses_link).to_be_visible()`
70. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.home_link` na stránce
   `expect(mobile_navbar.home_link).to_be_visible()`
71. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.profile_link` na stránce
   `expect(mobile_navbar.profile_link).to_be_visible()`
72. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.logout_button` na stránce
   `expect(mobile_navbar.logout_button).to_be_visible()`
73. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `mobile_navbar_home` — *(Přechod lektora do Domů a Profilu přes mobilní menu)*
   `mobile_navbar.click_home()`
74. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL)
   `expect(page).to_have_url(home_page.URL)`
75. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.welcome_section` na stránce
   `expect(home_page.welcome_section).to_be_visible()`
76. **🔍 Kontrola:** Ověření, že text prvku `home_page.welcome_section` obsahuje 'Vítej uživateli'
   `expect(home_page.welcome_section).to_contain_text("Vítej uživateli")`
77. **▶️ Krok:** Vyvolání akce `mobile_navbar.open_menu()`
   `mobile_navbar.open_menu()`
78. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `mobile_navbar_profile`
   `mobile_navbar.click_profile()`
79. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: profile_page.URL)
   `expect(page).to_have_url(profile_page.URL)`
80. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.heading` na stránce
   `expect(profile_page.heading).to_be_visible()`
81. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.email_input` (očekáváno: lecturer_user['email'])
   `expect(profile_page.email_input).to_have_value(lecturer_user["email"])`
82. **▶️ Krok:** Vyvolání akce `mobile_navbar.open_menu()` — *(Návrat do katalogu a odhlášení lektora)*
   `mobile_navbar.open_menu()`
83. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `mobile_navbar_courses`
   `mobile_navbar.click_courses()`
84. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL)`
85. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.add_course_button` na stránce
   `expect(courses_page.add_course_button).to_be_visible()`
86. **▶️ Krok:** Vyvolání akce `mobile_navbar.open_menu()`
   `mobile_navbar.open_menu()`
87. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `mobile_navbar_logout`
   `mobile_navbar.click_logout()`
88. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.logout_button`
   `expect(mobile_navbar.logout_button).not_to_be_visible(timeout=10000)`
89. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce
   `expect(courses_page.courses_header).to_be_visible()`
90. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.links_container`
   `expect(mobile_navbar.links_container).not_to_be_visible()`
91. **▶️ Krok:** Vyvolání akce `mobile_navbar.open_menu()`
   `mobile_navbar.open_menu()`
92. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.login_link` na stránce
   `expect(mobile_navbar.login_link).to_be_visible()`
93. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.logout_button`
   `expect(mobile_navbar.logout_button).not_to_be_visible()`

<a id="tc-67-nav-hrani-n-ky-viewportu-320-568-768-1024-layout-klikatelnost-a-rbac-pro-hosta"></a>
#### `TC-67-NAV`: Hraniční šířky viewportu (320×568, 768×1024) – layout, klikatelnost a RBAC pro hosta.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc67_nav_guest_boundary_viewports_layout_and_rbac()` |
| **Testovací třída** | `TestMobileNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_mobile_navigation.py:215`](tests/navigation/test_mobile_navigation.py#L215) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Nastavení lokální proměnné `mobile_navbar` = `MobileNavbarComponent(page)` — *(===================================================================== | 1. ARRANGE (Nastavení hraničně úzké šířky 320×568 px) | =====================================================================)*
   `mobile_navbar = MobileNavbarComponent(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
4. **⚙️ Příprava:** Nastavení lokální proměnné `narrow_width` = `MobileNavbarComponent.NARROW_MOBILE_VIEWPORT['width']`
   `narrow_width = MobileNavbarComponent.NARROW_MOBILE_VIEWPORT["width"]`
5. **⚙️ Příprava:** Nastavení lokální proměnné `narrow_height` = `MobileNavbarComponent.NARROW_MOBILE_VIEWPORT['height']`
   `narrow_height = MobileNavbarComponent.NARROW_MOBILE_VIEWPORT["height"]`
6. **⚙️ Příprava:** Nastavení lokální proměnné `tablet_width` = `MobileNavbarComponent.TABLET_BREAKPOINT_VIEWPORT['width']`
   `tablet_width = MobileNavbarComponent.TABLET_BREAKPOINT_VIEWPORT["width"]`
7. **⚙️ Příprava:** Nastavení lokální proměnné `tablet_height` = `MobileNavbarComponent.TABLET_BREAKPOINT_VIEWPORT['height']`
   `tablet_height = MobileNavbarComponent.TABLET_BREAKPOINT_VIEWPORT["height"]`
8. **▶️ Krok:** Vyvolání akce `mobile_navbar.set_viewport(narrow_width, narrow_height)`
   `mobile_navbar.set_viewport(narrow_width, narrow_height)`
9. **🌐 Navigace:** Otevření stránky `courses_page` — *(===================================================================== | 2. ACT (Otevření aplikace jako host a rozbalení mobilního menu na 320×568) | =====================================================================)*
   `courses_page.open()`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce
   `expect(courses_page.courses_header).to_be_visible()`
12. **▶️ Krok:** Vyvolání akce `mobile_navbar.toggle_menu()`
   `mobile_navbar.toggle_menu()`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.links_container` na stránce — *(===================================================================== | 3. ASSERT (Geometrie bez překryvu/oříznutí + RBAC hosta na 320×568) | =====================================================================)*
   `expect(mobile_navbar.links_container).to_be_visible()`
14. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.kitner_link` na stránce
   `expect(mobile_navbar.kitner_link).to_be_visible()`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.hamburger_menu` na stránce
   `expect(mobile_navbar.hamburger_menu).to_be_visible()`
16. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.guest_courses_link` na stránce
   `expect(mobile_navbar.guest_courses_link).to_be_visible()`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.login_link` na stránce
   `expect(mobile_navbar.login_link).to_be_visible()`
18. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.my_courses_link` — *(RBAC: Nepřihlášený návštěvník nevidí privátní položky navigace)*
   `expect(mobile_navbar.my_courses_link).not_to_be_visible()`
19. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.home_link`
   `expect(mobile_navbar.home_link).not_to_be_visible()`
20. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.profile_link`
   `expect(mobile_navbar.profile_link).not_to_be_visible()`
21. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.logout_button`
   `expect(mobile_navbar.logout_button).not_to_be_visible()`
22. **⚙️ Příprava:** Nastavení lokální proměnné `kitner_box` = `mobile_navbar.get_bounding_box(mobile_navbar.kitner_link)` — *(Geometrická kontrola na 320×568 px)*
   `kitner_box = mobile_navbar.get_bounding_box(mobile_navbar.kitner_link)`
23. **⚙️ Příprava:** Nastavení lokální proměnné `hamburger_box` = `mobile_navbar.get_bounding_box(mobile_navbar.hamburger_menu)`
   `hamburger_box = mobile_navbar.get_bounding_box(mobile_navbar.hamburger_menu)`
24. **⚙️ Příprava:** Nastavení lokální proměnné `links_box` = `mobile_navbar.get_bounding_box(mobile_navbar.links_container)`
   `links_box = mobile_navbar.get_bounding_box(mobile_navbar.links_container)`
25. **⚙️ Příprava:** Nastavení lokální proměnné `item_boxes` = `mobile_navbar.get_menu_item_boxes()`
   `item_boxes = mobile_navbar.get_menu_item_boxes()`
26. **▶️ Krok:** Vyvolání akce `_assert_box_within_viewport(kitner_box, narrow_width, 'Kitner (320px)')`
   `_assert_box_within_viewport(kitner_box, narrow_width, "Kitner (320px)")`
27. **▶️ Krok:** Vyvolání akce `_assert_box_within_viewport(hamburger_box, narrow_width, 'Hamburger (320px)')`
   `_assert_box_within_viewport(hamburger_box, narrow_width, "Hamburger (320px)")`
28. **▶️ Krok:** Vyvolání akce `_assert_box_within_viewport(links_box, narrow_width, 'Mobilní menu (320px)')`
   `_assert_box_within_viewport(links_box, narrow_width, "Mobilní menu (320px)")`
29. **▶️ Krok:** Vyvolání akce `_assert_no_horizontal_overlap(kitner_box, hamburger_box, 'Horní lišta 320px')`
   `_assert_no_horizontal_overlap(kitner_box, hamburger_box, "Horní lišta 320px")`
30. **▶️ Krok:** Vyvolání akce `_assert_no_vertical_overlap(item_boxes, 'Mobilní menu hosta 320px')`
   `_assert_no_vertical_overlap(item_boxes, "Mobilní menu hosta 320px")`
31. **▶️ Krok:** Vyvolání akce `mobile_navbar.set_viewport(tablet_width, tablet_height)` — *(===================================================================== | 4. ACT & ASSERT (Přechod na tabletový zlom 768×1024 a ověření klikatelnosti) | =====================================================================)*
   `mobile_navbar.set_viewport(tablet_width, tablet_height)`
32. **▶️ Krok:** Vyvolání akce `mobile_navbar.open_menu()`
   `mobile_navbar.open_menu()`
33. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.links_container` na stránce
   `expect(mobile_navbar.links_container).to_be_visible()`
34. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.guest_courses_link` na stránce
   `expect(mobile_navbar.guest_courses_link).to_be_visible()`
35. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.login_link` na stránce
   `expect(mobile_navbar.login_link).to_be_visible()`
36. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.my_courses_link`
   `expect(mobile_navbar.my_courses_link).not_to_be_visible()`
37. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.profile_link`
   `expect(mobile_navbar.profile_link).not_to_be_visible()`
38. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.logout_button`
   `expect(mobile_navbar.logout_button).not_to_be_visible()`
39. **⚙️ Příprava:** Nastavení lokální proměnné `tablet_kitner_box` = `mobile_navbar.get_bounding_box(mobile_navbar.kitner_link)`
   `tablet_kitner_box = mobile_navbar.get_bounding_box(mobile_navbar.kitner_link)`
40. **⚙️ Příprava:** Nastavení lokální proměnné `tablet_hamburger_box` = `mobile_navbar.get_bounding_box(mobile_navbar.hamburger_menu)`
   `tablet_hamburger_box = mobile_navbar.get_bounding_box(mobile_navbar.hamburger_menu)`
41. **⚙️ Příprava:** Nastavení lokální proměnné `tablet_item_boxes` = `mobile_navbar.get_menu_item_boxes()`
   `tablet_item_boxes = mobile_navbar.get_menu_item_boxes()`
42. **▶️ Krok:** Vyvolání akce `_assert_box_within_viewport(tablet_kitner_box, tablet_width, 'Kitner (768px)')`
   `_assert_box_within_viewport(tablet_kitner_box, tablet_width, "Kitner (768px)")`
43. **▶️ Krok:** Vyvolání akce `_assert_box_within_viewport(tablet_hamburger_box, tablet_width, 'Hamburger (768px)')`
   `_assert_box_within_viewport(tablet_hamburger_box, tablet_width, "Hamburger (768px)")`
44. **▶️ Krok:** Vyvolání akce `_assert_no_horizontal_overlap(tablet_kitner_box, tablet_hamburger_box, 'Horní lišta 768px')`
   `_assert_no_horizontal_overlap(tablet_kitner_box, tablet_hamburger_box, "Horní lišta 768px")`
45. **▶️ Krok:** Vyvolání akce `_assert_no_vertical_overlap(tablet_item_boxes, 'Mobilní menu hosta 768px')`
   `_assert_no_vertical_overlap(tablet_item_boxes, "Mobilní menu hosta 768px")`
46. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `mobile_navbar_login` — *(Ověření reálné klikatelnosti odkazu v mobilním menu)*
   `mobile_navbar.click_login()`
47. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: login_page.URL)
   `expect(page).to_have_url(login_page.URL)`
48. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.login_button` na stránce
   `expect(login_page.login_button).to_be_visible()`

<a id="tc-67-nav-hrani-n-ky-viewportu-320-568-768-1024-zachov-n-rbac-omezen-pro-lektora"></a>
#### `TC-67-NAV`: Hraniční šířky viewportu (320×568 -> 768×1024) – zachování RBAC omezení pro lektora.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc67_nav_lecturer_boundary_viewports_rbac_hides_my_courses()` |
| **Testovací třída** | `TestMobileNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_mobile_navigation.py:295`](tests/navigation/test_mobile_navigation.py#L295) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Nastavení lokální proměnné `mobile_navbar` = `MobileNavbarComponent(page)` — *(===================================================================== | 1. ARRANGE (Nastavení hraniční šířky 320×568 px a přihlášení lektora) | =====================================================================)*
   `mobile_navbar = MobileNavbarComponent(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
4. **⚙️ Příprava:** Nastavení lokální proměnné `narrow_width` = `MobileNavbarComponent.NARROW_MOBILE_VIEWPORT['width']`
   `narrow_width = MobileNavbarComponent.NARROW_MOBILE_VIEWPORT["width"]`
5. **⚙️ Příprava:** Nastavení lokální proměnné `narrow_height` = `MobileNavbarComponent.NARROW_MOBILE_VIEWPORT['height']`
   `narrow_height = MobileNavbarComponent.NARROW_MOBILE_VIEWPORT["height"]`
6. **⚙️ Příprava:** Nastavení lokální proměnné `tablet_width` = `MobileNavbarComponent.TABLET_BREAKPOINT_VIEWPORT['width']`
   `tablet_width = MobileNavbarComponent.TABLET_BREAKPOINT_VIEWPORT["width"]`
7. **⚙️ Příprava:** Nastavení lokální proměnné `tablet_height` = `MobileNavbarComponent.TABLET_BREAKPOINT_VIEWPORT['height']`
   `tablet_height = MobileNavbarComponent.TABLET_BREAKPOINT_VIEWPORT["height"]`
8. **▶️ Krok:** Vyvolání akce `mobile_navbar.set_viewport(narrow_width, narrow_height)`
   `mobile_navbar.set_viewport(narrow_width, narrow_height)`
9. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
10. **🔑 Autentizace:** Provedení přihlášení uživatele (lecturer_user['email'], lecturer_user['password'])
   `login_page.login(lecturer_user["email"], lecturer_user["password"])`
11. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL, timeout=10000)`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce
   `expect(courses_page.courses_header).to_be_visible()`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.add_course_button` na stránce
   `expect(courses_page.add_course_button).to_be_visible()`
14. **▶️ Krok:** Vyvolání akce `mobile_navbar.open_menu()` — *(===================================================================== | 2. ACT & ASSERT (Kontrola mobilní navigace lektora na 320×568 px) | =====================================================================)*
   `mobile_navbar.open_menu()`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.links_container` na stránce
   `expect(mobile_navbar.links_container).to_be_visible()`
16. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.courses_link` na stránce
   `expect(mobile_navbar.courses_link).to_be_visible()`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.home_link` na stránce
   `expect(mobile_navbar.home_link).to_be_visible()`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.profile_link` na stránce
   `expect(mobile_navbar.profile_link).to_be_visible()`
19. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.logout_button` na stránce
   `expect(mobile_navbar.logout_button).to_be_visible()`
20. **▶️ Krok:** Vyvolání akce `_assert_box_within_viewport(mobile_navbar.get_bounding_box(mobile_navbar.links_container), narrow_width, 'Mobilní menu lektora (320px)')` — *(Geometrie na 320×568 px bez oříznutí a překryvu)*
   `_assert_box_within_viewport( mobile_navbar.get_bounding_box(mobile_navbar.links_container), narrow_width, "Mobilní menu lektora (320px)", )`
21. **▶️ Krok:** Vyvolání akce `_assert_no_vertical_overlap(mobile_navbar.get_menu_item_boxes(), 'Mobilní menu lektora 320px')`
   `_assert_no_vertical_overlap( mobile_navbar.get_menu_item_boxes(), "Mobilní menu lektora 320px", )`
22. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.my_courses_link` — *(RBAC: Lektor nesmí v mobilní navigaci vidět zákaznickou sekci 'Moje kurzy')*
   `expect(mobile_navbar.my_courses_link).not_to_be_visible()`
23. **▶️ Krok:** Vyvolání akce `mobile_navbar.set_viewport(tablet_width, tablet_height)` — *(===================================================================== | 3. ACT & ASSERT (Změna šířky na 768×1024 px – stabilita položek a RBAC) | =====================================================================)*
   `mobile_navbar.set_viewport(tablet_width, tablet_height)`
24. **▶️ Krok:** Vyvolání akce `mobile_navbar.open_menu()`
   `mobile_navbar.open_menu()`
25. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.links_container` na stránce
   `expect(mobile_navbar.links_container).to_be_visible()`
26. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.courses_link` na stránce
   `expect(mobile_navbar.courses_link).to_be_visible()`
27. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.home_link` na stránce
   `expect(mobile_navbar.home_link).to_be_visible()`
28. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.profile_link` na stránce
   `expect(mobile_navbar.profile_link).to_be_visible()`
29. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.logout_button` na stránce
   `expect(mobile_navbar.logout_button).to_be_visible()`
30. **▶️ Krok:** Vyvolání akce `_assert_box_within_viewport(mobile_navbar.get_bounding_box(mobile_navbar.links_container), tablet_width, 'Mobilní menu lektora (768px)')`
   `_assert_box_within_viewport( mobile_navbar.get_bounding_box(mobile_navbar.links_container), tablet_width, "Mobilní menu lektora (768px)", )`
31. **▶️ Krok:** Vyvolání akce `_assert_no_vertical_overlap(mobile_navbar.get_menu_item_boxes(), 'Mobilní menu lektora 768px')`
   `_assert_no_vertical_overlap( mobile_navbar.get_menu_item_boxes(), "Mobilní menu lektora 768px", )`
32. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.my_courses_link`
   `expect(mobile_navbar.my_courses_link).not_to_be_visible()`

<a id="tc-68-nav-zobrazen-srozumiteln-chybov-zpr-vy-p-i-selh-n-na-ten-katalogu-kurz-get-http-500"></a>
#### `TC-68-NAV`: Zobrazení srozumitelné chybové zprávy při selhání načtení katalogu kurzů (GET HTTP 500).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc68_nav_error_message_on_courses_get_500()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:242`](tests/navigation/test_loading_and_errors.py#L242) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page` — *(Arrange)*
   `courses_page = CoursesPage(page)`
2. **▶️ Krok:** Příkaz: `def fail_courses_api(route: Route): route.fulfill( status=500, content_type="application/json", body='{"message": "Internal Server Error"}', )`
   `def fail_courses_api(route: Route): route.fulfill( status=500, content_type="application/json", body='{"message": "Internal Server Error"}', )`
3. **▶️ Krok:** Vyvolání akce `page.route('**/api/courses', fail_courses_api)`
   `page.route("**/api/courses", fail_courses_api)`
4. **▶️ Krok:** Příkaz: `try: # Act courses_page.open()  # Assert expect(page).to_have_url(courses_page.URL) expect(courses_page.error_feedback).to_be_visible() finally: page.unroute("**/api/courses", fail_courses_api)`
   `try: # Act courses_page.open()  # Assert expect(page).to_have_url(courses_page.URL) expect(courses_page.error_feedback).to_be_visible() finally: page.unroute("**/api/courses", fail_courses_api)`

<a id="tc-68-nav-zobrazen-srozumiteln-chybov-zpr-vy-p-i-v-padku-s-t-abort-na-detailu-kurzu"></a>
#### `TC-68-NAV`: Zobrazení srozumitelné chybové zprávy při výpadku sítě (abort) na detailu kurzu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc68_nav_error_message_on_course_detail_network_abort()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:267`](tests/navigation/test_loading_and_errors.py#L267) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail_page` — *(Arrange)*
   `course_detail_page = CourseDetailPage(page, course_id=1)`
2. **▶️ Krok:** Příkaz: `def abort_detail_api(route: Route): route.abort()`
   `def abort_detail_api(route: Route): route.abort()`
3. **▶️ Krok:** Vyvolání akce `page.route('**/api/courses/1/iterations', abort_detail_api)`
   `page.route("**/api/courses/1/iterations", abort_detail_api)`
4. **▶️ Krok:** Příkaz: `try: # Act course_detail_page.open()  # Assert expect(page).to_have_url(course_detail_page.URL) expect(course_detail_page.error_feedback).to_be_visible() finally: page.unroute("**/api/courses/1/iterations", abort_detail_api)`
   `try: # Act course_detail_page.open()  # Assert expect(page).to_have_url(course_detail_page.URL) expect(course_detail_page.error_feedback).to_be_visible() finally: page.unroute("**/api/courses/1/iterations", abort_detail_api)`

<a id="tc-68-nav-zobrazen-srozumiteln-chybov-zpr-vy-p-i-selh-n-na-ten-u-ivatelsk-ho-profilu-get-http-500"></a>
#### `TC-68-NAV`: Zobrazení srozumitelné chybové zprávy při selhání načtení uživatelského profilu (GET HTTP 500).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc68_nav_error_message_on_profile_get_500()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:288`](tests/navigation/test_loading_and_errors.py#L288) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password']) — *(Arrange)*
   `login_user(page, test_user["email"], test_user["password"])`
2. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
3. **▶️ Krok:** Příkaz: `def fail_user_api(route: Route): if route.request.method == "GET": route.fulfill( status=500, content_type="application/json", body='{"message": "Internal Server Error"}', ) else: route.continue_()`
   `def fail_user_api(route: Route): if route.request.method == "GET": route.fulfill( status=500, content_type="application/json", body='{"message": "Internal Server Error"}', ) else: route.continue_()`
4. **▶️ Krok:** Vyvolání akce `page.route('**/api/user', fail_user_api)`
   `page.route("**/api/user", fail_user_api)`
5. **▶️ Krok:** Příkaz: `try: # Act profile_page.open()  # Assert expect(page).to_have_url(profile_page.URL) expect(profile_page.error_feedback).to_be_visible() finally: page.unroute("**/api/user", fail_user_api)`
   `try: # Act profile_page.open()  # Assert expect(page).to_have_url(profile_page.URL) expect(profile_page.error_feedback).to_be_visible() finally: page.unroute("**/api/user", fail_user_api)`

<a id="tc-69-nav-o-et-en-chyby-http-500-p-i-ulo-en-profilu-post-bez-tich-ho-p-esm-rov-n-a-fale-n-ho-sp-chu"></a>
#### `TC-69-NAV`: Ošetření chyby HTTP 500 při uložení profilu (POST) bez tichého přesměrování a falešného úspěchu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc69_nav_profile_post_error_stays_on_form_with_error_message()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:317`](tests/navigation/test_loading_and_errors.py#L317) |
| **Pytest Markery** | `@navigation`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(Arrange – čerstvý zákazník na /profile + simulace HTTP 500 pro POST /api/users/edit)*
   `register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
3. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
5. **▶️ Krok:** Příkaz: `dialogs: list[tuple[str, str]] = []`
   `dialogs: list[tuple[str, str]] = []`
6. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (dialogs.append((d.type, d.message)), d.accept()))`
7. **▶️ Krok:** Příkaz: `def fail_profile_edit(route: Route): if route.request.method in ("POST", "PUT", "PATCH"): route.fulfill( status=500, content_type="application/json", body='{"message": "Internal Server Error"}', ) else: route.continue_()`
   `def fail_profile_edit(route: Route): if route.request.method in ("POST", "PUT", "PATCH"): route.fulfill( status=500, content_type="application/json", body='{"message": "Internal Server Error"}', ) else: route.continue_()`
8. **▶️ Krok:** Vyvolání akce `page.route('**/api/users/edit', fail_profile_edit)`
   `page.route("**/api/users/edit", fail_profile_edit)`
9. **▶️ Krok:** Příkaz: `try: # Act – odeslání platně vyplněného profilu profile_page.update_profile(phone="777123456", ico=generate_valid_ico())  # Assert – uživatel zůstává na /profile, vidí chybu a neobjeví se falešný úspěch expect(page).to_have_url(profile_page.URL) expect(profile_page.form).to_be_visible() expect(profile_page.error_feedback).to_be_visible() expect(profile_page.success_feedback).not_to_be_visible() assert not dialogs, f"Neočekávaný nativní dialog při chybě POST: {dialogs}" finally: page.unroute("**/api/users/edit", fail_profile_edit)`
   `try: # Act – odeslání platně vyplněného profilu profile_page.update_profile(phone="777123456", ico=generate_valid_ico())  # Assert – uživatel zůstává na /profile, vidí chybu a neobjeví se falešný úspěch expect(page).to_have_url(profile_page.URL) expect(profile_page.form).to_be_visible() expect(profile_page.error_feedback).to_be_visible() expect(profile_page.success_feedback).not_to_be_visible() assert not dialogs, f"Neočekávaný nativní dialog při chybě POST: {dialogs}" finally: page.unroute("**/api/users/edit", fail_profile_edit)`

<a id="tc-69-nav-o-et-en-chyby-odesl-n-z-pisu-na-kurz-http-429-abort-bez-fale-n-ho-potvrzen-sp-chu"></a>
#### `TC-69-NAV`: Ošetření chyby odeslání zápisu na kurz (HTTP 429 / abort) bez falešného potvrzení úspěchu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc69_nav_enrollment_post_error_no_false_success()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:359`](tests/navigation/test_loading_and_errors.py#L359) |
| **Pytest Markery** | `@navigation`, `@smoke`, `@parametrize` |
| **Data-driven varianty** | Parametry: `'failure_mode'`, Scénáře: `['enrollment-post-429', 'enrollment-post-abort']` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(Arrange – čerstvý zákazník na formuláři zápisu na volný běh kurzu)*
   `register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail_page`
   `course_detail_page = CourseDetailPage(page, course_id=1)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `available_iterations` = `course_detail_page.get_available_iterations()`
   `available_iterations = course_detail_page.get_available_iterations(min_free_slots=1)`
4. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert available_iterations, "Pro test TC-69-NAV nebyl nalezen žádný volný běh kurzu č. 1."` (Očekáváno: 'Pro test TC-69-NAV nebyl nalezen žádný volný běh kurzu č. 1.')
   `assert available_iterations, "Pro test TC-69-NAV nebyl nalezen žádný volný běh kurzu č. 1."`
5. **⚙️ Příprava:** Nastavení lokální proměnné `iteration_id` = `available_iterations[0]['id']`
   `iteration_id = available_iterations[0]["id"]`
6. **⚙️ Příprava:** Inicializace Page Objectu `EnrollmentPage(page)` do proměnné `enrollment_page`
   `enrollment_page = EnrollmentPage(page)`
7. **🌐 Navigace:** Otevření stránky `enrollment_page`
   `enrollment_page.open(iteration_id)`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `enrollment_page.form` na stránce
   `expect(enrollment_page.form).to_be_visible()`
9. **▶️ Krok:** Příkaz: `dialogs: list[tuple[str, str]] = []`
   `dialogs: list[tuple[str, str]] = []`
10. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (dialogs.append((d.type, d.message)), d.accept()))`
11. **⚙️ Příprava:** Nastavení lokální proměnné `pattern` = `...`
   `pattern = f"**/api/courses/enroll/{iteration_id}"`
12. **▶️ Krok:** Příkaz: `def fail_enrollment(route: Route): if route.request.method == "POST": if failure_mode == "http-429": route.fulfill( status=429, content_type="application/json", body='{"message": "Too Many Requests"}', ) else: route.abort() else: route.continue_()`
   `def fail_enrollment(route: Route): if route.request.method == "POST": if failure_mode == "http-429": route.fulfill( status=429, content_type="application/json", body='{"message": "Too Many Requests"}', ) else: route.abort() else: route.continue_()`
13. **▶️ Krok:** Vyvolání akce `page.route(pattern, fail_enrollment)`
   `page.route(pattern, fail_enrollment)`
14. **▶️ Krok:** Příkaz: `try: # Act – odeslání platně vyplněného formuláře zápisu enrollment_page.fill_enrollment_form(phone="777123456", ico=generate_valid_ico()) enrollment_page.submit()  # Assert – uživatel zůstává na formuláři, vidí chybu v UI a nikdy nedostane falešný úspěch expect(page).to_have_url(enrollment_page.get_url(iteration_id)) expect(enrollment_page.form).to_be_visible() expect(enrollment_page.error_feedback).to_be_visible() expect(enrollment_page.success_feedback).not_to_be_visible() assert not dialogs, f"Aplikace zobrazila falešný nativní dialog při selhání POST ({failure_mode}): {dialogs}" finally: page.unroute(pattern, fail_enrollment)`
   `try: # Act – odeslání platně vyplněného formuláře zápisu enrollment_page.fill_enrollment_form(phone="777123456", ico=generate_valid_ico()) enrollment_page.submit()  # Assert – uživatel zůstává na formuláři, vidí chybu v UI a nikdy nedostane falešný úspěch expect(page).to_have_url(enrollment_page.get_url(iteration_id)) expect(enrollment_page.form).to_be_visible() expect(enrollment_page.error_feedback).to_be_visible() expect(enrollment_page.success_feedback).not_to_be_visible() assert not dialogs, f"Aplikace zobrazila falešný nativní dialog při selhání POST ({failure_mode}): {dialogs}" finally: page.unroute(pattern, fail_enrollment)`

<a id="tc-70-nav-jednotn-u-ivatelsk-zp-tn-vazba-v-rozhran-dom-po-sp-n-m-odesl-n-formul-bez-window-alert"></a>
#### `TC-70-NAV`: Jednotná uživatelská zpětná vazba v rozhraní (DOM) po úspěšném odeslání formulářů bez window.alert().

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc70_nav_unified_in_ui_feedback_after_successful_form_submissions()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:407`](tests/navigation/test_loading_and_errors.py#L407) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `register_and_login_user(page)` -> `new_user` — *(Arrange – nový zákazník pro test profilu a zápisu na kurz + sledování nativních dialogů)*
   `new_user = register_and_login_user(page)`
2. **▶️ Krok:** Příkaz: `dialogs: list[tuple[str, str]] = []`
   `dialogs: list[tuple[str, str]] = []`
3. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (dialogs.append((d.type, d.message)), d.accept()))`
4. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
5. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
6. **⚙️ Příprava:** Inicializace Page Objectu `ForgotPasswordPage(page)` do proměnné `forgot_password_page`
   `forgot_password_page = ForgotPasswordPage(page)`
7. **🌐 Navigace:** Otevření stránky `profile_page` — *(Act 1 – úspěšná aktualizace profilu)*
   `profile_page.open()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
9. **▶️ Krok:** Vyvolání akce `profile_page.update_profile()`
   `profile_page.update_profile(phone="777123456", ico=generate_valid_ico())`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL) — *(Assert 1 – po přesměrování na /home musí být v DOM jednotná potvrzovací zpětná vazba bez window.alert())*
   `expect(page).to_have_url(home_page.URL)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.logout_button` na stránce
   `expect(home_page.navbar.logout_button).to_be_visible()`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.welcome_section` na stránce
   `expect(home_page.welcome_section).to_be_visible()`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.success_feedback` na stránce
   `expect(home_page.success_feedback).to_be_visible()`
14. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not dialogs, f"Neočekávaný nativní dialog po uložení profilu: {dialogs}"` (Očekáváno: ...)
   `assert not dialogs, f"Neočekávaný nativní dialog po uložení profilu: {dialogs}"`
15. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail_page` — *(Act 2 – úspěšný zápis na volný běh kurzu)*
   `course_detail_page = CourseDetailPage(page, course_id=1)`
16. **⚙️ Příprava:** Nastavení lokální proměnné `available_iterations` = `course_detail_page.get_available_iterations()`
   `available_iterations = course_detail_page.get_available_iterations(min_free_slots=1)`
17. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert available_iterations, "Pro test TC-70-NAV nebyl nalezen žádný volný běh kurzu č. 1."` (Očekáváno: 'Pro test TC-70-NAV nebyl nalezen žádný volný běh kurzu č. 1.')
   `assert available_iterations, "Pro test TC-70-NAV nebyl nalezen žádný volný běh kurzu č. 1."`
18. **⚙️ Příprava:** Nastavení lokální proměnné `iteration_id` = `available_iterations[0]['id']`
   `iteration_id = available_iterations[0]["id"]`
19. **⚙️ Příprava:** Inicializace Page Objectu `EnrollmentPage(page)` do proměnné `enrollment_page`
   `enrollment_page = EnrollmentPage(page)`
20. **🌐 Navigace:** Otevření stránky `enrollment_page`
   `enrollment_page.open(iteration_id)`
21. **✍️ Vstup:** Vyplnění pole `enrollment_form` hodnotou 
   `enrollment_page.fill_enrollment_form(phone="777123456", ico=generate_valid_ico())`
22. **▶️ Krok:** Vyvolání akce `enrollment_page.submit()`
   `enrollment_page.submit()`
23. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page` — *(Assert 2 – potvrzení v DOM bez blokujícího window.alert())*
   `my_courses_page = MyCoursesPage(page)`
24. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
25. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.success_feedback` na stránce
   `expect(my_courses_page.success_feedback).to_be_visible()`
26. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not dialogs, f"Zápis na kurz použil nativní blokující dialog místo DOM zpětné vazby: {dialogs}"` (Očekáváno: ...)
   `assert not dialogs, f"Zápis na kurz použil nativní blokující dialog místo DOM zpětné vazby: {dialogs}"`
27. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `my_courses_page.navbar_logout` — *(Act 3 – odeslání žádosti o obnovu hesla pro nepřihlášeného uživatele)*
   `my_courses_page.navbar.click_logout()`
28. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.login_link` na stránce
   `expect(my_courses_page.navbar.login_link).to_be_visible()`
29. **🌐 Navigace:** Otevření stránky `forgot_password_page`
   `forgot_password_page.open()`
30. **▶️ Krok:** Vyvolání akce `forgot_password_page.request_password_reset(new_user['email'])`
   `forgot_password_page.request_password_reset(new_user["email"])`
31. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: forgot_password_page.URL) — *(Assert 3 – jednotná potvrzovací zpětná vazba v DOM bez window.alert())*
   `expect(page).to_have_url(forgot_password_page.URL)`
32. **🔍 Kontrola:** Ověření viditelnosti prvku `forgot_password_page.success_feedback` na stránce
   `expect(forgot_password_page.success_feedback).to_be_visible()`
33. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not dialogs, f"Obnova hesla použila nativní blokující dialog: {dialogs}"` (Očekáváno: ...)
   `assert not dialogs, f"Obnova hesla použila nativní blokující dialog: {dialogs}"`

<a id="tc-71-nav-jednotn-a-konzistentn-titulek-z-lo-ky-testov-n-nap-str-nkami-us-26"></a>
#### `TC-71-NAV`: Jednotný a konzistentní titulek záložky 'Testování' napříč stránkami (US-26).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc71_nav_consistent_browser_tab_title_across_pages()` |
| **Testovací třída** | `TestNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_navigation.py:237`](tests/navigation/test_navigation.py#L237) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Nastavení lokální proměnné `expected_title` = `'Testování'` — *(Arrange)*
   `expected_title = "Testování"`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `CourseDetailPage(page)` do proměnné `course_detail_page`
   `course_detail_page = CourseDetailPage(page)`
4. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
5. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page`
   `register_page = RegisterPage(page)`
6. **⚙️ Příprava:** Inicializace Page Objectu `ForgotPasswordPage(page)` do proměnné `forgot_password_page`
   `forgot_password_page = ForgotPasswordPage(page)`
7. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
8. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page`
   `my_courses_page = MyCoursesPage(page)`
9. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
10. **🔁 Cyklus:** Iterace kroků (`pro guest_page v ...`) — *(Act & Assert 1 – nepřihlášený návštěvník)*
   `for guest_page in ...:`
  1. **🌐 Navigace:** Otevření stránky `guest_page`
     `guest_page.open()`
  2. **🔍 Kontrola:** Ověření viditelnosti prvku `guest_page.navbar.container` na stránce
     `expect(guest_page.navbar.container).to_be_visible()`
  3. **🔍 Kontrola:** Ověření titulku webové stránky `<title>` (očekáváno: expected_title)
     `expect(page).to_have_title(expected_title)`
11. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password']) — *(Act & Assert 2 – přihlášený zákazník)*
   `login_user(page, test_user["email"], test_user["password"])`
12. **🔁 Cyklus:** Iterace kroků (`pro customer_page v ...`)
   `for customer_page in ...:`
  1. **🌐 Navigace:** Otevření stránky `customer_page`
     `customer_page.open()`
  2. **🔍 Kontrola:** Ověření viditelnosti prvku `customer_page.navbar.logout_button` na stránce
     `expect(customer_page.navbar.logout_button).to_be_visible()`
  3. **🔍 Kontrola:** Ověření titulku webové stránky `<title>` (očekáváno: expected_title)
     `expect(page).to_have_title(expected_title)`
13. **🚪 Odhlášení:** Odhlášení uživatele z portálu — *(Act & Assert 3 – přihlášený lektor)*
   `logout_user(page)`
14. **🔑 Autentizace:** Provedení přihlášení uživatele (page)
   `login_lecturer(page)`
15. **🔁 Cyklus:** Iterace kroků (`pro lecturer_page v ...`)
   `for lecturer_page in ...:`
  1. **🌐 Navigace:** Otevření stránky `lecturer_page`
     `lecturer_page.open()`
  2. **🔍 Kontrola:** Ověření viditelnosti prvku `lecturer_page.navbar.logout_button` na stránce
     `expect(lecturer_page.navbar.logout_button).to_be_visible()`
  3. **🔍 Kontrola:** Ověření titulku webové stránky `<title>` (očekáváno: expected_title)
     `expect(page).to_have_title(expected_title)`

<a id="tc-72-nav-konzistence-titulku-z-lo-ky-testov-n-po-obnoven-str-nky-a-v-chybov-ch-stavech-us-26"></a>
#### `TC-72-NAV`: Konzistence titulku záložky 'Testování' po obnovení stránky a v chybových stavech (US-26).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc72_nav_consistent_tab_title_after_reload_and_error_states()` |
| **Testovací třída** | `TestNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_navigation.py:278`](tests/navigation/test_navigation.py#L278) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Nastavení lokální proměnné `expected_title` = `'Testování'` — *(Arrange)*
   `expected_title = "Testování"`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
4. **⚙️ Příprava:** Inicializace Page Objectu `NotFoundPage(page)` do proměnné `not_found_page`
   `not_found_page = NotFoundPage(page)`
5. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_user()` -> `invalid_user`
   `invalid_user = generate_random_user()`
6. **🌐 Navigace:** Otevření stránky `courses_page` — *(Act & Assert 1 – tvrdé obnovení stránky (F5 / reload))*
   `courses_page.open()`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce
   `expect(courses_page.courses_header).to_be_visible()`
8. **🔄 Obnovení:** Obnovení aktuální stránky v prohlížeči (Reload / F5)
   `page.reload(wait_until="networkidle")`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce
   `expect(courses_page.courses_header).to_be_visible()`
10. **🔍 Kontrola:** Ověření titulku webové stránky `<title>` (očekáváno: expected_title)
   `expect(page).to_have_title(expected_title)`
11. **🌐 Navigace:** Otevření stránky `login_page` — *(Act & Assert 2 – validační / autentizační chyba na /login)*
   `login_page.open()`
12. **🔑 Autentizace:** Provedení přihlášení uživatele (invalid_user['email'], 'neplatneheslo')
   `login_page.login(invalid_user["email"], "neplatneheslo")`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `login_page.email_error` na stránce
   `expect(login_page.email_error).to_be_visible()`
14. **🔍 Kontrola:** Ověření titulku webové stránky `<title>` (očekáváno: expected_title)
   `expect(page).to_have_title(expected_title)`
15. **🌐 Navigace:** Otevření stránky `not_found_page` — *(Act & Assert 3 – chybový stav 404)*
   `not_found_page.open("/neexistujici-titulek-404")`
16. **🔍 Kontrola:** Ověření titulku webové stránky `<title>` (očekáváno: expected_title)
   `expect(page).to_have_title(expected_title)`

<a id="test-tc115-nav-concurrent-navigation-during-loading-no-stale-overwrite-tc-115-nav-soub-n-navigace-mezi-datov-mi-str-nkami-b-hem-na-t-n-race-condition-u-loading"></a>
#### `test_tc115_nav_concurrent_navigation_during_loading_no_stale_overwrite`: TC-115-NAV: Souběžná navigace mezi datovými stránkami během načítání (race condition u 'Loading...').

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc115_nav_concurrent_navigation_during_loading_no_stale_overwrite()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:460`](tests/navigation/test_loading_and_errors.py#L460) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password']) — *(Arrange – přihlášený zákazník startuje na /home, aby klik na Kurzy spustil nový GET /api/courses)*
   `login_user(page, test_user["email"], test_user["password"])`
2. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
4. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page`
   `my_courses_page = MyCoursesPage(page)`
5. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
6. **🌐 Navigace:** Otevření stránky `home_page`
   `home_page.open()`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.welcome_section` na stránce
   `expect(home_page.welcome_section).to_be_visible()`
8. **▶️ Krok:** Příkaz: `with _DeferredRouteGate(page, "**/api/courses") as courses_gate, _DeferredRouteGate( page, "**/api/courses/my" ) as my_courses_gate: # Act 1 – klik na Přehled kurzů a ověření stavu Loading... před dokončením odpovědi with page.expect_request("**/api/courses"): home_page.navbar.click_courses()  expect(page).to_have_url(courses_page.URL) expect(courses_page.loading_indicator).to_be_visible()  # Act 2 – rychlé přepnutí na Moje kurzy a vzápětí na Profil ještě během načítání katalogu courses_page.navbar.click_my_courses() my_courses_page.navbar.click_profile()  # Vyčkání na načtení cílové stránky Profil před opožděným doručením odpovědi z /courses expect(page).to_have_url(profile_page.URL) expect(profile_page.heading).to_be_visible() expect(profile_page.form).to_be_visible()  # Act 3 – opožděné uvolnění zadržených požadavků z /courses a /my-courses courses_gate.release() my_courses_gate.release() page.wait_for_load_state("networkidle")  # Assert – Routing, Session i Data State patří výhradně profilu a Loading... nezůstane zaseknutý expect(page).to_have_url(profile_page.URL) expect(profile_page.navbar.logout_button).to_be_visible() expect(profile_page.heading).to_be_visible() expect(profile_page.form).to_be_visible() expect(profile_page.email_input).to_have_value(test_user["email"]) expect(profile_page.loading_indicator).not_to_be_visible() expect(courses_page.courses_header).not_to_be_visible()`
   `with _DeferredRouteGate(page, "**/api/courses") as courses_gate, _DeferredRouteGate( page, "**/api/courses/my" ) as my_courses_gate: # Act 1 – klik na Přehled kurzů a ověření stavu Loading... před dokončením odpovědi with page.expect_request("**/api/courses"): home_page.navbar.click_courses()  expect(page).to_have_url(courses_page.URL) expect(courses_page.loading_indicator).to_be_visible()  # Act 2 – rychlé přepnutí na Moje kurzy a vzápětí na Profil ještě během načítání katalogu courses_page.navbar.click_my_courses() my_courses_page.navbar.click_profile()  # Vyčkání na načtení cílové stránky Profil před opožděným doručením odpovědi z /courses expect(page).to_have_url(profile_page.URL) expect(profile_page.heading).to_be_visible() expect(profile_page.form).to_be_visible()  # Act 3 – opožděné uvolnění zadržených požadavků z /courses a /my-courses courses_gate.release() my_courses_gate.release() page.wait_for_load_state("networkidle")  # Assert – Routing, Session i Data State patří výhradně profilu a Loading... nezůstane zaseknutý expect(page).to_have_url(profile_page.URL) expect(profile_page.navbar.logout_button).to_be_visible() expect(profile_page.heading).to_be_visible() expect(profile_page.form).to_be_visible() expect(profile_page.email_input).to_have_value(test_user["email"]) expect(profile_page.loading_indicator).not_to_be_visible() expect(courses_page.courses_header).not_to_be_visible()`

<a id="test-tc116-nav-not-found-404-on-whitespace-and-extreme-long-url-tc-116-nav-o-et-en-extr-mn-dlouh-a-mezerov-neexistuj-c-url-cesty-404-bva"></a>
#### `test_tc116_nav_not_found_404_on_whitespace_and_extreme_long_url`: TC-116-NAV: Ošetření extrémně dlouhé a mezerové neexistující URL cesty (404 – BVA).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc116_nav_not_found_404_on_whitespace_and_extreme_long_url()` |
| **Testovací třída** | `TestNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_navigation.py:305`](tests/navigation/test_navigation.py#L305) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `NotFoundPage(page)` do proměnné `not_found_page` — *(Arrange)*
   `not_found_page = NotFoundPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `whitespace_path` = `'/%20%20%20'`
   `whitespace_path = "/%20%20%20"`
4. **⚙️ Příprava:** Nastavení lokální proměnné `long_path` = `...`
   `long_path = "/" + ("a" * 1000)`
5. **⚙️ Příprava:** Nastavení lokální proměnné `status_whitespace` = `not_found_page.open_with_status(whitespace_path)` — *(Act & Assert 1 – cesta z enkódovaných mezer /%20%20%20)*
   `status_whitespace = not_found_page.open_with_status(whitespace_path)`
6. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert status_whitespace is not None and status_whitespace < 500, ( f"Aplikace vrátila neočekávaný HTTP status {status_whitespace} pro cestu '{whitespace_path}'." )` (Očekáváno: ...)
   `assert status_whitespace is not None and status_whitespace < 500, ( f"Aplikace vrátila neočekávaný HTTP status {status_whitespace} pro cestu '{whitespace_path}'." )`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.not_found_message` na stránce
   `expect(not_found_page.not_found_message).to_be_visible()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.return_link` na stránce
   `expect(not_found_page.return_link).to_be_visible()`
9. **⚙️ Příprava:** Nastavení lokální proměnné `status_long` = `not_found_page.open_with_status(long_path)` — *(Act & Assert 2 – extrémně dlouhá cesta (1000 znaků), layout bez přetečení a návrat do katalogu)*
   `status_long = not_found_page.open_with_status(long_path)`
10. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert status_long is not None and status_long < 500, ( f"Aplikace vrátila neočekávaný HTTP status {status_long} pro extrémně dlouhou URL cestu." )` (Očekáváno: ...)
   `assert status_long is not None and status_long < 500, ( f"Aplikace vrátila neočekávaný HTTP status {status_long} pro extrémně dlouhou URL cestu." )`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.not_found_message` na stránce
   `expect(not_found_page.not_found_message).to_be_visible()`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.return_link` na stránce
   `expect(not_found_page.return_link).to_be_visible()`
13. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not not_found_page.has_horizontal_overflow(), ( "Layout stránky 404 způsobuje horizontální přetečení při extrémně dlouhé URL cestě." )` (Očekáváno: 'Layout stránky 404 způsobuje horizontální přetečení při extrémně dlouhé URL cestě.')
   `assert not not_found_page.has_horizontal_overflow(), ( "Layout stránky 404 způsobuje horizontální přetečení při extrémně dlouhé URL cestě." )`
14. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `not_found_page_return_link`
   `not_found_page.click_return_link()`
15. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: re.compile('.*/(courses|home)/?$'))
   `expect(page).to_have_url(re.compile(r".*/(courses|home)/?$"))`
16. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.container` na stránce
   `expect(courses_page.navbar.container).to_be_visible()`

<a id="test-tc117-nav-invalid-course-id-and-xss-payload-in-url-404-tc-117-nav-neplatn-form-t-id-v-url-a-speci-ln-znaky-xss-payload-v-neexistuj-c-adrese"></a>
#### `test_tc117_nav_invalid_course_id_and_xss_payload_in_url_404`: TC-117-NAV: Neplatný formát ID v URL a speciální znaky / XSS payload v neexistující adrese.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc117_nav_invalid_course_id_and_xss_payload_in_url_404()` |
| **Testovací třída** | `TestNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_navigation.py:337`](tests/navigation/test_navigation.py#L337) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `NotFoundPage(page)` do proměnné `not_found_page` — *(Arrange)*
   `not_found_page = NotFoundPage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **▶️ Krok:** Příkaz: `dialogs: list[tuple[str, str]] = []`
   `dialogs: list[tuple[str, str]] = []`
4. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (dialogs.append((d.type, d.message)), d.accept()))`
5. **⚙️ Příprava:** Nastavení lokální proměnné `invalid_id_paths` = `...`
   `invalid_id_paths = ("/courses/abc", "/courses/-1", "/courses/0")`
6. **⚙️ Příprava:** Nastavení lokální proměnné `xss_paths` = `...`
   `xss_paths = ( "/%3Cscript%3Ealert(1)%3C/script%3E", "/kurzy/%22%3E%3Cimg%20src=x%20onerror=alert(1)%3E", )`
7. **🔁 Cyklus:** Iterace kroků (`pro path v invalid_id_paths`) — *(Act & Assert 1 – neplatné formáty ID kurzu (/courses/abc, /courses/-1, /courses/0))*
   `for path in invalid_id_paths:`
  1. **⚙️ Příprava:** Nastavení lokální proměnné `status` = `not_found_page.open_with_status(path)`
     `status = not_found_page.open_with_status(path)`
  2. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert status is not None and status < 500, ( f"Aplikace vrátila chybu serveru HTTP {status} pro neplatné ID v URL '{path}'." )` (Očekáváno: ...)
     `assert status is not None and status < 500, ( f"Aplikace vrátila chybu serveru HTTP {status} pro neplatné ID v URL '{path}'." )`
  3. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.not_found_message` na stránce
     `expect(not_found_page.not_found_message).to_be_visible()`
  4. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.return_link` na stránce
     `expect(not_found_page.return_link).to_be_visible()`
8. **🔁 Cyklus:** Iterace kroků (`pro xss_path v xss_paths`) — *(Act & Assert 2 – enkódované XSS payloady v URL bez spuštění JS a s korektní 404)*
   `for xss_path in xss_paths:`
  1. **⚙️ Příprava:** Nastavení lokální proměnné `status` = `not_found_page.open_with_status(xss_path)`
     `status = not_found_page.open_with_status(xss_path)`
  2. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert status is not None and status < 500, ( f"Aplikace vrátila chybu serveru HTTP {status} pro XSS URL '{xss_path}'." )` (Očekáváno: ...)
     `assert status is not None and status < 500, ( f"Aplikace vrátila chybu serveru HTTP {status} pro XSS URL '{xss_path}'." )`
  3. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not dialogs, f"Reflected XSS! Spustil se nativní dialog pro '{xss_path}': {dialogs}"` (Očekáváno: ...)
     `assert not dialogs, f"Reflected XSS! Spustil se nativní dialog pro '{xss_path}': {dialogs}"`
  4. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not not_found_page.has_injected_xss_elements(), ( f"V DOM byl nalezen aktivní XSS prvek po otevření '{xss_path}'." )` (Očekáváno: ...)
     `assert not not_found_page.has_injected_xss_elements(), ( f"V DOM byl nalezen aktivní XSS prvek po otevření '{xss_path}'." )`
  5. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.not_found_message` na stránce
     `expect(not_found_page.not_found_message).to_be_visible()`
  6. **🔍 Kontrola:** Ověření viditelnosti prvku `not_found_page.return_link` na stránce
     `expect(not_found_page.return_link).to_be_visible()`
9. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `not_found_page_return_link` — *(Act & Assert 3 – návrat zpět do aplikace z 404)*
   `not_found_page.click_return_link()`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: re.compile('.*/(courses|home)/?$'))
   `expect(page).to_have_url(re.compile(r".*/(courses|home)/?$"))`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.navbar.container` na stránce
   `expect(courses_page.navbar.container).to_be_visible()`

<a id="test-tc118-nav-mobile-menu-double-click-and-auto-close-after-navigation-tc-118-nav-opakovan-p-ep-n-n-dvojklik-mobiln-ho-menu-a-automatick-zav-en-po-navigaci"></a>
#### `test_tc118_nav_mobile_menu_double_click_and_auto_close_after_navigation`: TC-118-NAV: Opakované přepínání (dvojklik) mobilního menu a automatické zavření po navigaci.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc118_nav_mobile_menu_double_click_and_auto_close_after_navigation()` |
| **Testovací třída** | `TestMobileNavigation` |
| **Zdrojový soubor** | [`tests/navigation/test_mobile_navigation.py:369`](tests/navigation/test_mobile_navigation.py#L369) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Nastavení lokální proměnné `mobile_navbar` = `MobileNavbarComponent(page)` — *(Arrange – přihlášený zákazník v mobilním rozlišení 375×667 px)*
   `mobile_navbar = MobileNavbarComponent(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
4. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page`
   `my_courses_page = MyCoursesPage(page)`
5. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
6. **▶️ Krok:** Vyvolání akce `mobile_navbar.set_viewport(MobileNavbarComponent.MOBILE_VIEWPORT['width'], MobileNavbarComponent.MOBILE_VIEWPORT['height'])`
   `mobile_navbar.set_viewport( MobileNavbarComponent.MOBILE_VIEWPORT["width"], MobileNavbarComponent.MOBILE_VIEWPORT["height"], )`
7. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
8. **🔑 Autentizace:** Provedení přihlášení uživatele (test_user['email'], test_user['password'])
   `login_page.login(test_user["email"], test_user["password"])`
9. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: courses_page.URL)
   `expect(page).to_have_url(courses_page.URL, timeout=10000)`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce
   `expect(courses_page.courses_header).to_be_visible()`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.hamburger_menu` na stránce
   `expect(mobile_navbar.hamburger_menu).to_be_visible()`
12. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.links_container`
   `expect(mobile_navbar.links_container).not_to_be_visible()`
13. **▶️ Krok:** Vyvolání akce `mobile_navbar.double_toggle_menu()` — *(Act & Assert 1 – rychlý dvojklik na hamburger menu nezablokuje přepínání)*
   `mobile_navbar.double_toggle_menu()`
14. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.links_container`
   `expect(mobile_navbar.links_container).not_to_be_visible()`
15. **▶️ Krok:** Vyvolání akce `mobile_navbar.toggle_menu()`
   `mobile_navbar.toggle_menu()`
16. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.links_container` na stránce
   `expect(mobile_navbar.links_container).to_be_visible()`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.my_courses_link` na stránce
   `expect(mobile_navbar.my_courses_link).to_be_visible()`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.profile_link` na stránce
   `expect(mobile_navbar.profile_link).to_be_visible()`
19. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.logout_button` na stránce
   `expect(mobile_navbar.logout_button).to_be_visible()`
20. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `mobile_navbar_my_courses` — *(Act & Assert 2 – kliknutí na 'Moje kurzy' přejde na /my-courses a automaticky zavře menu)*
   `mobile_navbar.click_my_courses()`
21. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: my_courses_page.URL)
   `expect(page).to_have_url(my_courses_page.URL)`
22. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.title` na stránce
   `expect(my_courses_page.title).to_be_visible()`
23. **🔍 Kontrola:** Ověření přesného textu prvku `my_courses_page.title` (očekáváno: 'Mé zapsané kurzy')
   `expect(my_courses_page.title).to_have_text("Mé zapsané kurzy")`
24. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.links_container`
   `expect(mobile_navbar.links_container).not_to_be_visible()`
25. **▶️ Krok:** Vyvolání akce `mobile_navbar.toggle_menu()` — *(Act & Assert 3 – otevření menu, přechod na 'Profil' (/profile) a automatické zavření menu)*
   `mobile_navbar.toggle_menu()`
26. **🔍 Kontrola:** Ověření viditelnosti prvku `mobile_navbar.links_container` na stránce
   `expect(mobile_navbar.links_container).to_be_visible()`
27. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `mobile_navbar_profile`
   `mobile_navbar.click_profile()`
28. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: profile_page.URL)
   `expect(page).to_have_url(profile_page.URL)`
29. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.heading` na stránce
   `expect(profile_page.heading).to_be_visible()`
30. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.email_input` (očekáváno: test_user['email'])
   `expect(profile_page.email_input).to_have_value(test_user["email"])`
31. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `mobile_navbar.links_container`
   `expect(mobile_navbar.links_container).not_to_be_visible()`

<a id="test-tc119-nav-profile-form-retry-after-server-500-preserves-data-tc-119-nav-zotaven-a-opakovan-odesl-n-formul-e-po-chyb-serveru-retry-se-zachov-n-m-dat"></a>
#### `test_tc119_nav_profile_form_retry_after_server_500_preserves_data`: TC-119-NAV: Zotavení a opakované odeslání formuláře po chybě serveru (retry se zachováním dat).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc119_nav_profile_form_retry_after_server_500_preserves_data()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:508`](tests/navigation/test_loading_and_errors.py#L508) |
| **Pytest Markery** | `@navigation`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(Arrange – nový zákazník na /profile + simulace HTTP 500 pro 1. odeslání formuláře)*
   `register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
3. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
5. **⚙️ Příprava:** Nastavení lokální proměnné `updated_name` = `'Jan Novák Upravený'`
   `updated_name = "Jan Novák Upravený"`
6. **⚙️ Příprava:** Nastavení lokální proměnné `updated_phone` = `'+420 777 111 222'`
   `updated_phone = "+420 777 111 222"`
7. **🎲 Test Data:** Dynamické generování testovacích dat `generate_valid_ico()` -> `valid_ico`
   `valid_ico = generate_valid_ico()`
8. **▶️ Krok:** Příkaz: `dialogs: list[tuple[str, str]] = []`
   `dialogs: list[tuple[str, str]] = []`
9. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (dialogs.append((d.type, d.message)), d.accept()))`
10. **▶️ Krok:** Příkaz: `def fail_profile_edit(route: Route): if route.request.method in ("POST", "PUT", "PATCH"): route.fulfill( status=500, content_type="application/json", body='{"message": "Internal Server Error"}', ) else: route.continue_()`
   `def fail_profile_edit(route: Route): if route.request.method in ("POST", "PUT", "PATCH"): route.fulfill( status=500, content_type="application/json", body='{"message": "Internal Server Error"}', ) else: route.continue_()`
11. **▶️ Krok:** Vyvolání akce `page.route('**/api/users/edit', fail_profile_edit)`
   `page.route("**/api/users/edit", fail_profile_edit)`
12. **⚙️ Příprava:** Nastavení lokální proměnné `route_active` = `True`
   `route_active = True`
13. **▶️ Krok:** Příkaz: `try: # Act 1 – 1. pokus o uložení profilu při chybě HTTP 500 (včetně platného IČO pro klientskou validaci) profile_page.update_profile(name=updated_name, phone=updated_phone, ico=valid_ico)  # Assert 1 – setrvání na /profile, chyba zobrazena, data zachována a tlačítko zůstává aktivní expect(page).to_have_url(profile_page.URL) expect(profile_page.form).to_be_visible() expect(profile_page.error_feedback).to_be_visible() expect(profile_page.name_input).to_have_value(updated_name) expect(profile_page.phone_input).to_have_value(updated_phone) expect(profile_page.ico_input).to_have_value(valid_ico) expect(profile_page.save_button).to_be_enabled() assert not dialogs, f"Neočekávaný nativní dialog při chybě HTTP 500: {dialogs}"  # Act 2 – zrušení simulace chyby a opakované odeslání (retry) page.unroute("**/api/users/edit", fail_profile_edit) route_active = False profile_page.save_button.click()  # Assert 2 – původní chyba zmizí, zobrazí se potvrzení v DOM bez window.alert() a data jsou uložena expect(profile_page.error_feedback).not_to_be_visible() expect(profile_page.success_feedback).to_be_visible() assert not dialogs, f"Neočekávaný nativní dialog po úspěšném retry profilu: {dialogs}"  profile_page.open() expect(profile_page.form).to_be_visible() expect(profile_page.name_input).to_have_value(updated_name) expect(profile_page.phone_input).to_have_value(updated_phone) finally: if route_active: page.unroute("**/api/users/edit", fail_profile_edit)`
   `try: # Act 1 – 1. pokus o uložení profilu při chybě HTTP 500 (včetně platného IČO pro klientskou validaci) profile_page.update_profile(name=updated_name, phone=updated_phone, ico=valid_ico)  # Assert 1 – setrvání na /profile, chyba zobrazena, data zachována a tlačítko zůstává aktivní expect(page).to_have_url(profile_page.URL) expect(profile_page.form).to_be_visible() expect(profile_page.error_feedback).to_be_visible() expect(profile_page.name_input).to_have_value(updated_name) expect(profile_page.phone_input).to_have_value(updated_phone) expect(profile_page.ico_input).to_have_value(valid_ico) expect(profile_page.save_button).to_be_enabled() assert not dialogs, f"Neočekávaný nativní dialog při chybě HTTP 500: {dialogs}"  # Act 2 – zrušení simulace chyby a opakované odeslání (retry) page.unroute("**/api/users/edit", fail_profile_edit) route_active = False profile_page.save_button.click()  # Assert 2 – původní chyba zmizí, zobrazí se potvrzení v DOM bez window.alert() a data jsou uložena expect(profile_page.error_feedback).not_to_be_visible() expect(profile_page.success_feedback).to_be_visible() assert not dialogs, f"Neočekávaný nativní dialog po úspěšném retry profilu: {dialogs}"  profile_page.open() expect(profile_page.form).to_be_visible() expect(profile_page.name_input).to_have_value(updated_name) expect(profile_page.phone_input).to_have_value(updated_phone) finally: if route_active: page.unroute("**/api/users/edit", fail_profile_edit)`

<a id="test-tc120-nav-non-json-and-empty-server-error-responses-handled-gracefully-tc-120-nav-o-et-en-nevalidn-non-json-html-502-a-pr-zdn-500-chybov-odpov-di-serveru"></a>
#### `test_tc120_nav_non_json_and_empty_server_error_responses_handled_gracefully`: TC-120-NAV: Ošetření nevalidní (non-JSON HTML 502 a prázdné 500) chybové odpovědi serveru.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc120_nav_non_json_and_empty_server_error_responses_handled_gracefully()` |
| **Testovací třída** | `TestLoadingAndErrors` |
| **Zdrojový soubor** | [`tests/navigation/test_loading_and_errors.py:569`](tests/navigation/test_loading_and_errors.py#L569) |
| **Pytest Markery** | `@navigation`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **▶️ Krok:** Vyvolání akce `register_and_login_user(page)` — *(Arrange – přihlášený uživatel + zachytávání neošetřených JS výjimek a nativních dialogů)*
   `register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
4. **▶️ Krok:** Příkaz: `page_errors: list[str] = []`
   `page_errors: list[str] = []`
5. **▶️ Krok:** Vyvolání akce `page.on('pageerror', ...)`
   `page.on("pageerror", lambda exc: page_errors.append(str(exc)))`
6. **▶️ Krok:** Příkaz: `dialogs: list[tuple[str, str]] = []`
   `dialogs: list[tuple[str, str]] = []`
7. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda d: (dialogs.append((d.type, d.message)), d.accept()))`
8. **▶️ Krok:** Příkaz: `def fail_courses_html_502(route: Route): if route.request.method == "GET": route.fulfill( status=502, content_type="text/html", body="<html><body><h1>502 Bad Gateway</h1></body></html>", ) else: route.continue_()`
   `def fail_courses_html_502(route: Route): if route.request.method == "GET": route.fulfill( status=502, content_type="text/html", body="<html><body><h1>502 Bad Gateway</h1></body></html>", ) else: route.continue_()`
9. **▶️ Krok:** Příkaz: `def fail_profile_empty_500(route: Route): if route.request.method in ("POST", "PUT", "PATCH"): route.fulfill( status=500, content_type="text/plain", body="", ) else: route.continue_()`
   `def fail_profile_empty_500(route: Route): if route.request.method in ("POST", "PUT", "PATCH"): route.fulfill( status=500, content_type="text/plain", body="", ) else: route.continue_()`
10. **▶️ Krok:** Vyvolání akce `page.route('**/api/courses', fail_courses_html_502)` — *(Act & Assert 1 – GET /api/courses vrací HTTP 502 s HTML tělem)*
   `page.route("**/api/courses", fail_courses_html_502)`
11. **▶️ Krok:** Příkaz: `try: courses_page.open() expect(page).to_have_url(courses_page.URL) expect(courses_page.loading_indicator).not_to_be_visible() expect(courses_page.error_feedback).to_be_visible() assert not page_errors, f"Neošetřená JS výjimka při 502 HTML odpovědi: {page_errors}" finally: page.unroute("**/api/courses", fail_courses_html_502)`
   `try: courses_page.open() expect(page).to_have_url(courses_page.URL) expect(courses_page.loading_indicator).not_to_be_visible() expect(courses_page.error_feedback).to_be_visible() assert not page_errors, f"Neošetřená JS výjimka při 502 HTML odpovědi: {page_errors}" finally: page.unroute("**/api/courses", fail_courses_html_502)`
12. **🌐 Navigace:** Otevření stránky `profile_page` — *(Act & Assert 2 – POST /api/users/edit vrací HTTP 500 s prázdným tělem)*
   `profile_page.open()`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
14. **▶️ Krok:** Vyvolání akce `page.route('**/api/users/edit', fail_profile_empty_500)`
   `page.route("**/api/users/edit", fail_profile_empty_500)`
15. **▶️ Krok:** Příkaz: `try: profile_page.update_profile(phone="777222333", ico=generate_valid_ico()) expect(page).to_have_url(profile_page.URL) expect(profile_page.form).to_be_visible() expect(profile_page.error_feedback).to_be_visible() expect(profile_page.success_feedback).not_to_be_visible() assert not dialogs, f"Neočekávaný nativní dialog při prázdné 500 odpovědi: {dialogs}" assert not page_errors, f"Neošetřená JS výjimka při prázdné 500 odpovědi: {page_errors}" finally: page.unroute("**/api/users/edit", fail_profile_empty_500)`
   `try: profile_page.update_profile(phone="777222333", ico=generate_valid_ico()) expect(page).to_have_url(profile_page.URL) expect(profile_page.form).to_be_visible() expect(profile_page.error_feedback).to_be_visible() expect(profile_page.success_feedback).not_to_be_visible() assert not dialogs, f"Neočekávaný nativní dialog při prázdné 500 odpovědi: {dialogs}" assert not page_errors, f"Neošetřená JS výjimka při prázdné 500 odpovědi: {page_errors}" finally: page.unroute("**/api/users/edit", fail_profile_empty_500)`

<a id="modul-prf"></a>
### 👤 Modul: Uživatelský profil a nástěnka (PRF)

*Počet testů v modulu: **14** | Celkem akcí: **100** | Celkem kontrol: **85***

<a id="tc-39-prf-zobrazen-personalizovan-ho-uv-t-n-na-domovsk-n-st-nce"></a>
#### `TC-39-PRF`: Zobrazení personalizovaného uvítání na domovské nástěnce.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc39_prf_personalized_welcome_dashboard()` |
| **Testovací třída** | `TestUserProfileAndDashboard` |
| **Zdrojový soubor** | [`tests/profile/test_profile.py:41`](tests/profile/test_profile.py#L41) |
| **Pytest Markery** | `@profile`, `@smoke` |
| **Automatické předpoklady (Fixtures)** | `setup_logged_in_user` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
2. **🌐 Navigace:** Otevření stránky `home_page`
   `home_page.open()`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.welcome_section` na stránce
   `expect(home_page.welcome_section).to_be_visible()`
4. **🔍 Kontrola:** Ověření, že text prvku `home_page.welcome_section` obsahuje test_user['name']
   `expect(home_page.welcome_section).to_contain_text(test_user["name"])`

<a id="tc-40-prf-p-edvypln-n-daj-sp-n-aktualizace-profilu-a-p-esm-rov-n-na-home"></a>
#### `TC-40-PRF`: Předvyplnění údajů, úspěšná aktualizace profilu a přesměrování na /home.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc40_prf_display_and_update_profile()` |
| **Testovací třída** | `TestUserProfileAndDashboard` |
| **Zdrojový soubor** | [`tests/profile/test_profile.py:50`](tests/profile/test_profile.py#L50) |
| **Pytest Markery** | `@profile`, `@smoke` |
| **Automatické předpoklady (Fixtures)** | `setup_logged_in_user` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
3. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.heading` na stránce
   `expect(profile_page.heading).to_be_visible()`
5. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.name_input` (očekáváno: test_user['name'])
   `expect(profile_page.name_input).to_have_value(test_user["name"])`
6. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.email_input` (očekáváno: test_user['email'])
   `expect(profile_page.email_input).to_have_value(test_user["email"])`
7. **🎲 Test Data:** Dynamické generování testovacích dat `generate_valid_ico()` -> `valid_ico`
   `valid_ico = generate_valid_ico()`
8. **⚙️ Příprava:** Nastavení lokální proměnné `valid_phone` = `'+420 777 999 888'`
   `valid_phone = "+420 777 999 888"`
9. **▶️ Krok:** Vyvolání akce `profile_page.update_profile()`
   `profile_page.update_profile(ico=valid_ico, phone=valid_phone)`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL) — *(US-17: Po uložení je uživatel přesměrován na domovskou stránku)*
   `expect(page).to_have_url(home_page.URL, timeout=10000)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.welcome_section` na stránce
   `expect(home_page.welcome_section).to_be_visible()`
12. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
13. **🌐 Navigace:** Otevření stránky `profile_page` — *(Ověření perzistence uložených dat po návratu do profilu)*
   `profile_page.open()`
14. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
15. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.ico_input` (očekáváno: valid_ico)
   `expect(profile_page.ico_input).to_have_value(valid_ico)`
16. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.phone_input` (očekáváno: valid_phone)
   `expect(profile_page.phone_input).to_have_value(valid_phone)`

<a id="tc-41-prf-validace-form-tu-i-o-a-telefonu-v-profilu"></a>
#### `TC-41-PRF`: Validace formátu IČO a telefonu v profilu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc41_prf_ico_and_phone_validation_in_profile()` |
| **Testovací třída** | `TestUserProfileAndDashboard` |
| **Zdrojový soubor** | [`tests/profile/test_profile.py:77`](tests/profile/test_profile.py#L77) |
| **Pytest Markery** | `@profile`, `@regression` |
| **Automatické předpoklady (Fixtures)** | `setup_logged_in_user` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
2. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
3. **🎲 Test Data:** Dynamické generování testovacích dat `generate_invalid_ico()` -> `invalid_ico`
   `invalid_ico = generate_invalid_ico()`
4. **▶️ Krok:** Vyvolání akce `profile_page.update_profile()`
   `profile_page.update_profile(ico=invalid_ico, phone="123")`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce — *(Formulář zůstává zobrazen)*
   `expect(profile_page.form).to_be_visible()`

<a id="tc-42-prf-pokus-o-zm-nu-e-mailu-na-ji-obsazenou-adresu-je-odm-tnut"></a>
#### `TC-42-PRF`: Pokus o změnu e-mailu na již obsazenou adresu je odmítnut.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc42_prf_duplicate_email_change_rejected()` |
| **Testovací třída** | `TestUserProfileAndDashboard` |
| **Zdrojový soubor** | [`tests/profile/test_profile.py:89`](tests/profile/test_profile.py#L89) |
| **Pytest Markery** | `@profile`, `@regression` |
| **Automatické předpoklady (Fixtures)** | `setup_logged_in_user` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
2. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
3. **✍️ Vstup:** Vyplnění pole `pole` hodnotou lecturer_user['email'] — *(Pokus o nastavení e-mailu existujícího lektora)*
   `profile_page.email_input.fill(lecturer_user["email"])`
4. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `profile_page.save_button`
   `profile_page.save_button.click()`
5. **🌐 Navigace:** Otevření stránky `profile_page` — *(Znovunačtení profilu ověří, že e-mail nebyl přepsán na cizí adresu)*
   `profile_page.open()`
6. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.email_input` (očekáváno: test_user['email'])
   `expect(profile_page.email_input).to_have_value(test_user["email"])`

<a id="tc-56-prf-validace-povinnosti-jm-na-e-mailu-a-neplatn-ho-form-tu-e-mailu-v-profilu"></a>
#### `TC-56-PRF`: Validace povinnosti jména/e-mailu a neplatného formátu e-mailu v profilu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc56_prf_required_name_email_and_email_format_validation()` |
| **Testovací třída** | `TestUserProfileAndDashboard` |
| **Zdrojový soubor** | [`tests/profile/test_profile.py:129`](tests/profile/test_profile.py#L129) |
| **Pytest Markery** | `@profile`, `@regression`, `@parametrize` |
| **Data-driven varianty** | Parametry: `'name_override, email_override, error_attr, expected_error'` |
| **Automatické předpoklady (Fixtures)** | `setup_logged_in_user` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page` — *(1. ARRANGE: Otevření profilu a ověření výchozích předvyplněných hodnot)*
   `profile_page = ProfilePage(page)`
2. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
4. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.name_input` (očekáváno: test_user['name'])
   `expect(profile_page.name_input).to_have_value(test_user["name"])`
5. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.email_input` (očekáváno: test_user['email'])
   `expect(profile_page.email_input).to_have_value(test_user["email"])`
6. **⚙️ Příprava:** Nastavení lokální proměnné `target_name` = `...`
   `target_name = test_user["name"] if name_override is None else name_override`
7. **⚙️ Příprava:** Nastavení lokální proměnné `target_email` = `...`
   `target_email = test_user["email"] if email_override is None else email_override`
8. **▶️ Krok:** Vyvolání akce `profile_page.update_profile()` — *(2. ACT: Vyplnění testované neplatné kombinace (s platným IČO/telefonem pro izolaci validace) a odeslání)*
   `profile_page.update_profile( name=target_name, email=target_email, ico=generate_valid_ico(), phone="+420 777 999 888", )`
9. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: profile_page.URL) — *(3. ASSERT: 3úrovňové ověření (Routing, Session, UI Feedback + zachování původních dat))*
   `expect(page).to_have_url(profile_page.URL)`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.navbar.logout_button` na stránce
   `expect(profile_page.navbar.logout_button).to_be_visible()`
11. **⚙️ Příprava:** Nastavení lokální proměnné `error_locator` = `getattr(profile_page, error_attr)`
   `error_locator = getattr(profile_page, error_attr)`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `error_locator` na stránce
   `expect(error_locator).to_be_visible()`
13. **🔍 Kontrola:** Ověření přesného textu prvku `error_locator` (očekáváno: expected_error)
   `expect(error_locator).to_have_text(expected_error)`
14. **🌐 Navigace:** Otevření stránky `profile_page` — *(Ověření perzistence původních údajů uživatele na serveru)*
   `profile_page.open()`
15. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.name_input` (očekáváno: test_user['name'])
   `expect(profile_page.name_input).to_have_value(test_user["name"])`
16. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.email_input` (očekáváno: test_user['email'])
   `expect(profile_page.email_input).to_have_value(test_user["email"])`

<a id="test-tc106-prf-long-name-and-html-escaping-on-home-tc-106-prf-hrani-n-dlouh-jm-no-a-escapov-n-speci-ln-ch-html-znak-v-uv-t-n-na-home"></a>
#### `test_tc106_prf_long_name_and_html_escaping_on_home`: TC-106-PRF: Hraniční dlouhé jméno a escapování speciálních/HTML znaků v uvítání na /home.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc106_prf_long_name_and_html_escaping_on_home()` |
| **Testovací třída** | `TestUserProfileExtended` |
| **Zdrojový soubor** | [`tests/profile/test_profile.py:181`](tests/profile/test_profile.py#L181) |
| **Pytest Markery** | `@profile`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Nastavení lokální proměnné `long_special_name` = `'Řehoř "Tester" <b>VelmiDlouhéPříjmeníProOvěřeníLayoutuNástěnky</b>'` — *(1. ARRANGE: Vytvoření účtu s dlouhým jménem obsahujícím diakritiku, uvozovky a HTML tagy)*
   `long_special_name = 'Řehoř "Tester" <b>VelmiDlouhéPříjmeníProOvěřeníLayoutuNástěnky</b>'`
2. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_user()` -> `user_data`
   `user_data = generate_random_user()`
3. **⚙️ Příprava:** Nastavení lokální proměnné `user_data['name']` = `long_special_name`
   `user_data["name"] = long_special_name`
4. **▶️ Krok:** Vyvolání akce `register_and_login_user(page, user_data)`
   `register_and_login_user(page, user_data)`
5. **🚪 Odhlášení:** Odhlášení uživatele z portálu
   `logout_user(page)`
6. **🔑 Autentizace:** Provedení přihlášení uživatele (page, user_data['email'], user_data['password']) — *(2. ACT: Přihlášení vytvořeným účtem a přechod na domovskou nástěnku /home přes navigaci „Domů“)*
   `login_user(page, user_data["email"], user_data["password"])`
7. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
8. **🖱️ Kliknutí:** Kliknutí na prvek / tlačítko `home_page.navbar_home`
   `home_page.navbar.click_home()`
9. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL) — *(3. ASSERT: Routing, Session, bezpečné escapování HTML a absence horizontálního přetečení)*
   `expect(page).to_have_url(home_page.URL)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.logout_button` na stránce
   `expect(home_page.navbar.logout_button).to_be_visible()`
12. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.home_link` na stránce
   `expect(home_page.navbar.home_link).to_be_visible()`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.welcome_section` na stránce
   `expect(home_page.welcome_section).to_be_visible()`
14. **🔍 Kontrola:** Ověření, že text prvku `home_page.welcome_section` obsahuje long_special_name
   `expect(home_page.welcome_section).to_contain_text(long_special_name)`
15. **🔍 Kontrola:** Ověření přesného počtu prvků `home_page.welcome_html_tags`: 0
   `expect(home_page.welcome_html_tags).to_have_count(0)`
16. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not home_page.has_horizontal_overflow(), ( "Dlouhé jméno na /home způsobilo horizontální přetečení layoutu!" )` (Očekáváno: 'Dlouhé jméno na /home způsobilo horizontální přetečení layoutu!')
   `assert not home_page.has_horizontal_overflow(), ( "Dlouhé jméno na /home způsobilo horizontální přetečení layoutu!" )`

<a id="test-tc107-prf-clear-optional-ico-and-phone-keep-own-email-tc-107-prf-vymaz-n-nepovinn-ch-pol-i-o-telefon-a-ulo-en-beze-zm-ny-vlastn-ho-e-mailu"></a>
#### `test_tc107_prf_clear_optional_ico_and_phone_keep_own_email`: TC-107-PRF: Vymazání nepovinných polí (IČO, telefon) a uložení beze změny vlastního e-mailu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc107_prf_clear_optional_ico_and_phone_keep_own_email()` |
| **Testovací třída** | `TestUserProfileExtended` |
| **Zdrojový soubor** | [`tests/profile/test_profile.py:208`](tests/profile/test_profile.py#L208) |
| **Pytest Markery** | `@profile`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page` — *(1. ARRANGE: Nejprve uložíme platné IČO a telefon, aby bylo co vymazat)*
   `profile_page = ProfilePage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
3. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
4. **▶️ Krok:** Vyvolání akce `profile_page.update_profile()`
   `profile_page.update_profile( name=isolated_user["name"], email=isolated_user["email"], ico=generate_valid_ico(), phone="+420 777 123 456", )`
5. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL)
   `expect(page).to_have_url(home_page.URL, timeout=10000)`
6. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
8. **▶️ Krok:** Vyvolání akce `profile_page.update_profile()` — *(2. ACT: Ponechání vlastního e-mailu beze změny a vymazání nepovinných polí IČO a Telefon)*
   `profile_page.update_profile( name="Jan Novák", email=isolated_user["email"], ico="", phone="", )`
9. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL) — *(3. ASSERT: Routing, Session a perzistence vymazaných nepovinných polí po návratu do profilu)*
   `expect(page).to_have_url(home_page.URL, timeout=10000)`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.logout_button` na stránce
   `expect(home_page.navbar.logout_button).to_be_visible()`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.welcome_section` na stránce
   `expect(home_page.welcome_section).to_be_visible()`
12. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
13. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.name_input` (očekáváno: 'Jan Novák')
   `expect(profile_page.name_input).to_have_value("Jan Novák")`
14. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.email_input` (očekáváno: isolated_user['email'])
   `expect(profile_page.email_input).to_have_value(isolated_user["email"])`
15. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.ico_input` (očekáváno: '')
   `expect(profile_page.ico_input).to_have_value("")`
16. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.phone_input` (očekáváno: '')
   `expect(profile_page.phone_input).to_have_value("")`

<a id="test-tc108-prf-invalid-boundary-lengths-and-whitespace-tc-108-prf-hrani-n-d-lky-a-pouze-mezery-v-pol-ch-u-ivatelsk-ho-profilu-odm-tnut-neplatn-ch-hodnot"></a>
#### `test_tc108_prf_invalid_boundary_lengths_and_whitespace`: TC-108-PRF: Hraniční délky a pouze mezery v polích uživatelského profilu (odmítnutí neplatných hodnot).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc108_prf_invalid_boundary_lengths_and_whitespace()` |
| **Testovací třída** | `TestUserProfileExtended` |
| **Zdrojový soubor** | [`tests/profile/test_profile.py:313`](tests/profile/test_profile.py#L313) |
| **Pytest Markery** | `@profile`, `@regression`, `@parametrize` |
| **Data-driven varianty** | Parametry: `'name_override, email_override, ico_override, phone_override, error_attr, expected_error'` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Nastavení lokální proměnné `api_statuses` = `[]` — *(1. ARRANGE: Otevření profilu a zachytávání HTTP statusů API)*
   `api_statuses = []`
2. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda resp: api_statuses.append(resp.status) if "/api/users/edit" in resp.url else None, )`
3. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
4. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
5. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
6. **⚙️ Příprava:** Nastavení lokální proměnné `target_name` = `...`
   `target_name = isolated_user["name"] if name_override is None else name_override`
7. **⚙️ Příprava:** Nastavení lokální proměnné `target_email` = `...`
   `target_email = isolated_user["email"] if email_override is None else email_override`
8. **⚙️ Příprava:** Nastavení lokální proměnné `target_ico` = `...`
   `target_ico = generate_valid_ico() if ico_override is None else ico_override`
9. **⚙️ Příprava:** Nastavení lokální proměnné `target_phone` = `...`
   `target_phone = "+420 777 123 456" if phone_override is None else phone_override`
10. **▶️ Krok:** Vyvolání akce `profile_page.update_profile()` — *(2. ACT: Vyplnění hraniční / neplatné hodnoty a odeslání formuláře)*
   `profile_page.update_profile( name=target_name, email=target_email, ico=target_ico, phone=target_phone, )`
11. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert all(status < 500 for status in api_statuses), ( f"Server vrátil neočekávanou chybu 5xx: {api_statuses}" )` (Očekáváno: ...) — *(3. ASSERT: Žádná chyba 500, setrvání na /profile, aktivní session a konkrétní validační chyba)*
   `assert all(status < 500 for status in api_statuses), ( f"Server vrátil neočekávanou chybu 5xx: {api_statuses}" )`
12. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: profile_page.URL)
   `expect(page).to_have_url(profile_page.URL)`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.navbar.logout_button` na stránce
   `expect(profile_page.navbar.logout_button).to_be_visible()`
14. **⚙️ Příprava:** Nastavení lokální proměnné `error_locator` = `getattr(profile_page, error_attr)`
   `error_locator = getattr(profile_page, error_attr)`
15. **🔍 Kontrola:** Ověření viditelnosti prvku `error_locator` na stránce
   `expect(error_locator).to_be_visible()`
16. **🔍 Kontrola:** Ověření přesného textu prvku `error_locator` (očekáváno: expected_error)
   `expect(error_locator).to_have_text(expected_error)`

<a id="test-tc108-prf-valid-boundary-ico-and-phone-tc-108-prf-platn-hrani-n-hodnoty-i-o-s-vodn-nulou-00216208-a-9m-stn-telefon-777123456"></a>
#### `test_tc108_prf_valid_boundary_ico_and_phone`: TC-108-PRF: Platné hraniční hodnoty IČO s úvodní nulou (00216208) a 9místný telefon (777123456).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc108_prf_valid_boundary_ico_and_phone()` |
| **Testovací třída** | `TestUserProfileExtended` |
| **Zdrojový soubor** | [`tests/profile/test_profile.py:361`](tests/profile/test_profile.py#L361) |
| **Pytest Markery** | `@profile`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page` — *(1. ARRANGE: Otevření profilu přihlášeného uživatele)*
   `profile_page = ProfilePage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
3. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
5. **▶️ Krok:** Vyvolání akce `profile_page.update_profile()` — *(2. ACT: Uložení platného 8místného IČO s úvodní nulou a platného 9místného telefonu)*
   `profile_page.update_profile( name=isolated_user["name"], email=isolated_user["email"], ico="00216208", phone="777123456", )`
6. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL) — *(3. ASSERT: Routing, Session a perzistence hraničních platných hodnot po návratu do profilu)*
   `expect(page).to_have_url(home_page.URL, timeout=10000)`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.logout_button` na stránce
   `expect(home_page.navbar.logout_button).to_be_visible()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.welcome_section` na stránce
   `expect(home_page.welcome_section).to_be_visible()`
9. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
10. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.ico_input` (očekáváno: '00216208')
   `expect(profile_page.ico_input).to_have_value("00216208")`
11. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.phone_input` (očekáváno: '777123456')
   `expect(profile_page.phone_input).to_have_value("777123456")`

<a id="test-tc109-prf-email-trimming-on-save-tc-109-prf-o-znut-okrajov-ch-mezer-trim-u-e-mailu-p-i-ulo-en-profilu"></a>
#### `test_tc109_prf_email_trimming_on_save`: TC-109-PRF: Oříznutí okrajových mezer (trim) u e-mailu při uložení profilu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc109_prf_email_trimming_on_save()` |
| **Testovací třída** | `TestUserProfileExtended` |
| **Zdrojový soubor** | [`tests/profile/test_profile.py:479`](tests/profile/test_profile.py#L479) |
| **Pytest Markery** | `@profile`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page` — *(1. ARRANGE: Otevření profilu a vygenerování unikátního nového e-mailu s okrajovými mezerami)*
   `profile_page = ProfilePage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
3. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
5. **🎲 Test Data:** Dynamické generování testovacích dat `generate_random_email('trim')` -> `new_email`
   `new_email = generate_random_email("trim")`
6. **▶️ Krok:** Vyvolání akce `profile_page.update_profile()` — *(2. ACT: Odeslání nového e-mailu s úvodními a koncovými mezerami)*
   `profile_page.update_profile( name=isolated_user["name"], email=f"  {new_email}  ", ico=generate_valid_ico(), phone="+420 777 123 456", )`
7. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL) — *(3. ASSERT: Přesměrování na /home a uložení oříznutého e-mailu)*
   `expect(page).to_have_url(home_page.URL, timeout=10000)`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.logout_button` na stránce
   `expect(home_page.navbar.logout_button).to_be_visible()`
9. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
10. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.email_input` (očekáváno: new_email)
   `expect(profile_page.email_input).to_have_value(new_email)`

<a id="test-tc109-prf-invalid-formats-rejected-tc-109-prf-neplatn-form-ty-e-mailu-ne-seln-ho-i-o-a-telefonu-s-p-smeny-jsou-odm-tnuty"></a>
#### `test_tc109_prf_invalid_formats_rejected`: TC-109-PRF: Neplatné formáty e-mailu, nečíselného IČO a telefonu s písmeny jsou odmítnuty.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc109_prf_invalid_formats_rejected()` |
| **Testovací třída** | `TestUserProfileExtended` |
| **Zdrojový soubor** | [`tests/profile/test_profile.py:406`](tests/profile/test_profile.py#L406) |
| **Pytest Markery** | `@profile`, `@regression`, `@parametrize` |
| **Data-driven varianty** | Parametry: `'email_override, ico_override, phone_override, error_attr, expected_error'` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page` — *(1. ARRANGE: Otevření profilu přihlášeného uživatele)*
   `profile_page = ProfilePage(page)`
2. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
4. **⚙️ Příprava:** Nastavení lokální proměnné `target_email` = `...`
   `target_email = isolated_user["email"] if email_override is None else email_override`
5. **⚙️ Příprava:** Nastavení lokální proměnné `target_ico` = `...`
   `target_ico = generate_valid_ico() if ico_override is None else ico_override`
6. **⚙️ Příprava:** Nastavení lokální proměnné `target_phone` = `...`
   `target_phone = "+420 777 123 456" if phone_override is None else phone_override`
7. **▶️ Krok:** Vyvolání akce `profile_page.update_profile()` — *(2. ACT: Vyplnění neplatného formátu a pokus o uložení)*
   `profile_page.update_profile( name=isolated_user["name"], email=target_email, ico=target_ico, phone=target_phone, )`
8. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: profile_page.URL) — *(3. ASSERT: Routing (setrvání na /profile), Session a konkrétní chybová hláška u pole)*
   `expect(page).to_have_url(profile_page.URL)`
9. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.navbar.logout_button` na stránce
   `expect(profile_page.navbar.logout_button).to_be_visible()`
10. **⚙️ Příprava:** Nastavení lokální proměnné `error_locator` = `getattr(profile_page, error_attr)`
   `error_locator = getattr(profile_page, error_attr)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `error_locator` na stránce
   `expect(error_locator).to_be_visible()`
12. **🔍 Kontrola:** Ověření přesného textu prvku `error_locator` (očekáváno: expected_error)
   `expect(error_locator).to_have_text(expected_error)`

<a id="test-tc109-prf-name-trimming-and-xss-escaping-tc-109-prf-o-znut-okrajov-ch-mezer-trim-a-bezpe-n-escapov-n-xss-ve-jm-nu-profilu"></a>
#### `test_tc109_prf_name_trimming_and_xss_escaping`: TC-109-PRF: Oříznutí okrajových mezer (trim) a bezpečné escapování XSS ve jménu profilu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc109_prf_name_trimming_and_xss_escaping()` |
| **Testovací třída** | `TestUserProfileExtended` |
| **Zdrojový soubor** | [`tests/profile/test_profile.py:443`](tests/profile/test_profile.py#L443) |
| **Pytest Markery** | `@profile`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Nastavení lokální proměnné `triggered_dialogs` = `[]` — *(1. ARRANGE: Registrace detektoru JS dialogů a otevření profilu)*
   `triggered_dialogs = []`
2. **▶️ Krok:** Vyvolání akce `page.on('dialog', ...)`
   `page.on("dialog", lambda dialog: (triggered_dialogs.append(dialog.message), dialog.dismiss()))`
3. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
4. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
5. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
7. **⚙️ Příprava:** Nastavení lokální proměnné `raw_name` = `'  Jan "Novák" <script>alert(1)</script>  '`
   `raw_name = '  Jan "Novák" <script>alert(1)</script>  '`
8. **⚙️ Příprava:** Nastavení lokální proměnné `expected_trimmed_name` = `'Jan "Novák" <script>alert(1)</script>'`
   `expected_trimmed_name = 'Jan "Novák" <script>alert(1)</script>'`
9. **▶️ Krok:** Vyvolání akce `profile_page.update_profile()` — *(2. ACT: Uložení jména s okrajovými mezerami a XSS payloadem)*
   `profile_page.update_profile( name=raw_name, email=isolated_user["email"], ico=generate_valid_ico(), phone="+420 777 123 456", )`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL) — *(3. ASSERT: Routing, Session, žádné spuštění XSS, oříznutí mezer a escapování na /home i /profile)*
   `expect(page).to_have_url(home_page.URL, timeout=10000)`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.logout_button` na stránce
   `expect(home_page.navbar.logout_button).to_be_visible()`
12. **🌐 Navigace:** Otevření stránky `home_page`
   `home_page.open()`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.welcome_section` na stránce
   `expect(home_page.welcome_section).to_be_visible()`
14. **🔍 Kontrola:** Ověření, že text prvku `home_page.welcome_section` obsahuje expected_trimmed_name
   `expect(home_page.welcome_section).to_contain_text(expected_trimmed_name)`
15. **🔍 Kontrola:** Ověření přesného počtu prvků `home_page.welcome_html_tags`: 0
   `expect(home_page.welcome_html_tags).to_have_count(0)`
16. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not triggered_dialogs, f"Došlo ke spuštění XSS dialogu: {triggered_dialogs}"` (Očekáváno: ...)
   `assert not triggered_dialogs, f"Došlo ke spuštění XSS dialogu: {triggered_dialogs}"`
17. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
18. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.name_input` (očekáváno: expected_trimmed_name)
   `expect(profile_page.name_input).to_have_value(expected_trimmed_name)`

<a id="test-tc110-prf-double-click-and-back-resubmit-idempotent-tc-110-prf-duplicitn-ulo-en-profilu-rychl-dvojklik-a-opakovan-odesl-n-po-zp-t-je-idempotentn"></a>
#### `test_tc110_prf_double_click_and_back_resubmit_idempotent`: TC-110-PRF: Duplicitní uložení profilu (rychlý dvojklik a opakované odeslání po Zpět) je idempotentní.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc110_prf_double_click_and_back_resubmit_idempotent()` |
| **Testovací třída** | `TestUserProfileExtended` |
| **Zdrojový soubor** | [`tests/profile/test_profile.py:534`](tests/profile/test_profile.py#L534) |
| **Pytest Markery** | `@profile`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Nastavení lokální proměnné `api_statuses` = `[]` — *(1. ARRANGE: Otevření profilu a sledování HTTP statusů API)*
   `api_statuses = []`
2. **▶️ Krok:** Vyvolání akce `page.on('response', ...)`
   `page.on( "response", lambda resp: api_statuses.append(resp.status) if "/api/users/edit" in resp.url else None, )`
3. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
4. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
5. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
7. **🎲 Test Data:** Dynamické generování testovacích dat `generate_valid_ico()` -> `valid_ico`
   `valid_ico = generate_valid_ico()`
8. **⚙️ Příprava:** Nastavení lokální proměnné `valid_phone` = `'+420 777 123 456'`
   `valid_phone = "+420 777 123 456"`
9. **⚙️ Příprava:** Nastavení lokální proměnné `updated_name` = `'Jan Novák Updated'`
   `updated_name = "Jan Novák Updated"`
10. **✍️ Vstup:** Vyplnění pole `profile` hodnotou  — *(2. ACT: Vyplnění platné změny jména, rychlý dvojklik na Uložit, pak Zpět a opětovné odeslání)*
   `profile_page.fill_profile( name=updated_name, email=isolated_user["email"], ico=valid_ico, phone=valid_phone, )`
11. **▶️ Krok:** Vyvolání akce `profile_page.double_click_save()`
   `profile_page.double_click_save()`
12. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL)
   `expect(page).to_have_url(home_page.URL, timeout=10000)`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.logout_button` na stránce
   `expect(home_page.navbar.logout_button).to_be_visible()`
14. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
15. **▶️ Krok:** Vyvolání akce `page.go_back()`
   `page.go_back(wait_until="networkidle")`
16. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: profile_page.URL)
   `expect(page).to_have_url(profile_page.URL)`
17. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
18. **▶️ Krok:** Vyvolání akce `profile_page.update_profile()`
   `profile_page.update_profile( name=updated_name, email=isolated_user["email"], ico=valid_ico, phone=valid_phone, )`
19. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL) — *(3. ASSERT: Routing, Session, žádná chyba serveru (500) a konzistentní data po návratu do profilu)*
   `expect(page).to_have_url(home_page.URL, timeout=10000)`
20. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.logout_button` na stránce
   `expect(home_page.navbar.logout_button).to_be_visible()`
21. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.welcome_section` na stránce
   `expect(home_page.welcome_section).to_be_visible()`
22. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
23. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert api_statuses, "Nebyl zaznamenán žádný požadavek POST /api/users/edit!"` (Očekáváno: 'Nebyl zaznamenán žádný požadavek POST /api/users/edit!')
   `assert api_statuses, "Nebyl zaznamenán žádný požadavek POST /api/users/edit!"`
24. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert all(status < 500 for status in api_statuses), ( f"Opakované odeslání profilu způsobilo chybu serveru 5xx: {api_statuses}" )` (Očekáváno: ...)
   `assert all(status < 500 for status in api_statuses), ( f"Opakované odeslání profilu způsobilo chybu serveru 5xx: {api_statuses}" )`
25. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
26. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.name_input` (očekáváno: updated_name)
   `expect(profile_page.name_input).to_have_value(updated_name)`
27. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.email_input` (očekáváno: isolated_user['email'])
   `expect(profile_page.email_input).to_have_value(isolated_user["email"])`
28. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.ico_input` (očekáváno: valid_ico)
   `expect(profile_page.ico_input).to_have_value(valid_ico)`
29. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.phone_input` (očekáváno: valid_phone)
   `expect(profile_page.phone_input).to_have_value(valid_phone)`

<a id="test-tc110-prf-duplicate-email-case-insensitive-rejected-tc-110-prf-obsazen-e-mail-v-jin-m-case-je-odm-tnut-s-chybovou-hl-kou-case-insensitive-unik-tnost"></a>
#### `test_tc110_prf_duplicate_email_case_insensitive_rejected`: TC-110-PRF: Obsazený e-mail v jiném case je odmítnut s chybovou hláškou (case-insensitive unikátnost).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc110_prf_duplicate_email_case_insensitive_rejected()` |
| **Testovací třída** | `TestUserProfileExtended` |
| **Zdrojový soubor** | [`tests/profile/test_profile.py:505`](tests/profile/test_profile.py#L505) |
| **Pytest Markery** | `@profile`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page` — *(1. ARRANGE: Otevření profilu přihlášeného uživatele)*
   `profile_page = ProfilePage(page)`
2. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
4. **▶️ Krok:** Vyvolání akce `profile_page.update_profile()` — *(2. ACT: Pokus o změnu e-mailu na obsazenou adresu lektora v UPPERCASE)*
   `profile_page.update_profile( name=isolated_user["name"], email=lecturer_user["email"].upper(), ico=generate_valid_ico(), phone="+420 777 123 456", )`
5. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: profile_page.URL) — *(3. ASSERT: Setrvání na /profile, zobrazení chyby o obsazeném e-mailu a zachování původního e-mailu)*
   `expect(page).to_have_url(profile_page.URL)`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.navbar.logout_button` na stránce
   `expect(profile_page.navbar.logout_button).to_be_visible()`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.email_error` na stránce
   `expect(profile_page.email_error).to_be_visible()`
8. **🔍 Kontrola:** Ověření, že text prvku `profile_page.email_error` obsahuje re.compile('obsazen|taken|použit|exist', re.IGNORECASE)
   `expect(profile_page.email_error).to_contain_text( re.compile(r"obsazen|taken|použit|exist", re.IGNORECASE) )`
9. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
10. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.email_input` (očekáváno: isolated_user['email'])
   `expect(profile_page.email_input).to_have_value(isolated_user["email"])`

<a id="modul-sec"></a>
### 🛡️ Modul: Bezpečnost, RBAC a architektura (SEC)

*Počet testů v modulu: **11** | Celkem akcí: **97** | Celkem kontrol: **51***

<a id="tc-43-sec-p-esm-rov-n-nep-ihl-en-ho-u-ivatele-z-priv-tn-ch-url-na-katalog"></a>
#### `TC-43-SEC`: Přesměrování nepřihlášeného uživatele z privátních URL na katalog.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc43_sec_unauthenticated_private_url_access_blocked()` |
| **Testovací třída** | `TestSecurityAndAuthorization` |
| **Zdrojový soubor** | [`tests/security/test_security.py:41`](tests/security/test_security.py#L41) |
| **Pytest Markery** | `@security`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `MyCoursesPage(page)` do proměnné `my_courses_page`
   `my_courses_page = MyCoursesPage(page)`
3. **🌐 Navigace:** Otevření stránky `profile_page` — *(1. Pokus o přístup na /profile bez přihlášení)*
   `profile_page.open()`
4. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.navbar.login_link` na stránce
   `expect(profile_page.navbar.login_link).to_be_visible()`
5. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `profile_page.form`
   `expect(profile_page.form).not_to_be_visible()`
6. **🌐 Navigace:** Otevření stránky `my_courses_page` — *(2. Pokus o přístup na /my-courses bez přihlášení)*
   `my_courses_page.open()`
7. **🔍 Kontrola:** Ověření viditelnosti prvku `my_courses_page.navbar.login_link` na stránce
   `expect(my_courses_page.navbar.login_link).to_be_visible()`

<a id="tc-44-sec-z-kaz-lektorsk-ch-operac-pro-u-ivatele-v-roli-z-kazn-ka"></a>
#### `TC-44-SEC`: Zákaz lektorských operací pro uživatele v roli zákazníka.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc44_sec_customer_cannot_access_lecturer_operations()` |
| **Testovací třída** | `TestSecurityAndAuthorization` |
| **Zdrojový soubor** | [`tests/security/test_security.py:56`](tests/security/test_security.py#L56) |
| **Pytest Markery** | `@security`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password'])
   `login_user(page, test_user["email"], test_user["password"])`
2. **⚙️ Příprava:** Inicializace Page Objectu `CreateCoursePage(page)` do proměnné `create_course_page`
   `create_course_page = CreateCoursePage(page)`
3. **🌐 Navigace:** Otevření stránky `create_course_page`
   `create_course_page.open()`
4. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
5. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `create_course_page.form` — *(Zákazník nemá přístup k formuláři pro tvorbu kurzu)*
   `expect(create_course_page.form).not_to_be_visible()`

<a id="tc-45-sec-z-kaz-z-pisu-na-kurz-pro-u-ivatele-v-roli-lektora"></a>
#### `TC-45-SEC`: Zákaz zápisu na kurz pro uživatele v roli lektora.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc45_sec_lecturer_cannot_enroll_as_customer()` |
| **Testovací třída** | `TestSecurityAndAuthorization` |
| **Zdrojový soubor** | [`tests/security/test_security.py:68`](tests/security/test_security.py#L68) |
| **Pytest Markery** | `@security`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page)
   `login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
3. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.courses_header` na stránce — *(Lektor otevře katalog)*
   `expect(courses_page.courses_header).to_be_visible()`
4. **🔍 Kontrola:** Ověření přesného textu prvku `courses_page.add_course_button` (očekáváno: 'Přidat kurz') — *(V horní liště má tlačítko pro přidání kurzu, nikoliv klientské registrace)*
   `expect(courses_page.add_course_button).to_have_text("Přidat kurz")`

<a id="tc-46-sec-ochrana-formul-csrf-tokenem-p-tomnost-xsrf-token"></a>
#### `TC-46-SEC`: Ochrana formulářů CSRF tokenem (přítomnost XSRF-TOKEN).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc46_sec_csrf_cookie_present_for_stateful_forms()` |
| **Testovací třída** | `TestSecurityAndAuthorization` |
| **Zdrojový soubor** | [`tests/security/test_security.py:80`](tests/security/test_security.py#L80) |
| **Pytest Markery** | `@security`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
2. **🌐 Navigace:** Otevření stránky `login_page`
   `login_page.open()`
3. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
4. **⚙️ Příprava:** Nastavení lokální proměnné `cookies` = `context.cookies()`
   `cookies = context.cookies()`
5. **⚙️ Příprava:** Nastavení lokální proměnné `cookie_names` = `...`
   `cookie_names = [c["name"] for c in cookies]`
6. **⚙️ Příprava:** Nastavení lokální proměnné `has_security_cookie` = `any(...)` — *(Aplikace nastavuje bezpečnostní CSRF / session tokeny)*
   `has_security_cookie = any("XSRF" in name or "session" in name.lower() for name in cookie_names)`
7. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert has_security_cookie, f"Očekáván bezpečnostní token v cookies, nalezeno: {cookie_names}"` (Očekáváno: ...)
   `assert has_security_cookie, f"Očekáván bezpečnostní token v cookies, nalezeno: {cookie_names}"`

<a id="tc-47-sec-regenerace-session-id-p-i-p-ihl-en-a-odhl-en-ochrana-proti-session-fixation"></a>
#### `TC-47-SEC`: Regenerace session ID při přihlášení a odhlášení (ochrana proti Session Fixation).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc47_sec_session_regeneration_on_login_and_logout()` |
| **Testovací třída** | `TestSecurityAndAuthorization` |
| **Zdrojový soubor** | [`tests/security/test_security.py:95`](tests/security/test_security.py#L95) |
| **Pytest Markery** | `@security`, `@regression` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🌐 Navigace:** Přímá navigace na URL ...
   `page.goto(f"{settings.BASE_URL}/login")`
2. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
3. **⚙️ Příprava:** Nastavení lokální proměnné `initial_cookies` = `...`
   `initial_cookies = {c["name"]: c["value"] for c in context.cookies()}`
4. **⚙️ Příprava:** Nastavení lokální proměnné `initial_session` = `initial_cookies.get('laravel_session')`
   `initial_session = initial_cookies.get("laravel_session")`
5. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password']) — *(Přihlášení)*
   `login_user(page, test_user["email"], test_user["password"])`
6. **⚙️ Příprava:** Nastavení lokální proměnné `logged_in_cookies` = `...`
   `logged_in_cookies = {c["name"]: c["value"] for c in context.cookies()}`
7. **⚙️ Příprava:** Nastavení lokální proměnné `logged_in_session` = `logged_in_cookies.get('laravel_session')`
   `logged_in_session = logged_in_cookies.get("laravel_session")`
8. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert initial_session is not None, "Před přihlášením musí existovat úvodní laravel_session cookie"` (Očekáváno: 'Před přihlášením musí existovat úvodní laravel_session cookie') — *(Session ID musí existovat před přihlášením a po úspěšném přihlášení se změnit)*
   `assert initial_session is not None, "Před přihlášením musí existovat úvodní laravel_session cookie"`
9. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert logged_in_session is not None`
   `assert logged_in_session is not None`
10. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert logged_in_session != initial_session, "Session ID musí být při přihlášení regenerováno"` (Očekáváno: 'Session ID musí být při přihlášení regenerováno')
   `assert logged_in_session != initial_session, "Session ID musí být při přihlášení regenerováno"`
11. **🚪 Odhlášení:** Odhlášení uživatele z portálu — *(Odhlášení)*
   `logout_user(page)`
12. **⚙️ Příprava:** Nastavení lokální proměnné `logged_out_cookies` = `...`
   `logged_out_cookies = {c["name"]: c["value"] for c in context.cookies()}`
13. **⚙️ Příprava:** Inicializace Page Objectu `CoursesPage(page)` do proměnné `courses_page`
   `courses_page = CoursesPage(page)`
14. **🔍 Kontrola:** Ověření viditelnosti prvku `courses_page.login_link` na stránce
   `expect(courses_page.login_link).to_be_visible()`
15. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `courses_page.logout_button`
   `expect(courses_page.logout_button).not_to_be_visible()`

<a id="tc-57-sec-p-esm-rov-n-ji-p-ihl-en-ho-u-ivatele-z-autentiza-n-ch-str-nek-na-home"></a>
#### `TC-57-SEC`: Přesměrování již přihlášeného uživatele z autentizačních stránek na /home.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc57_sec_authenticated_user_redirected_from_auth_pages()` |
| **Testovací třída** | `TestSecurityAndAuthorization` |
| **Zdrojový soubor** | [`tests/security/test_security.py:131`](tests/security/test_security.py#L131) |
| **Pytest Markery** | `@security`, `@regression`, `@parametrize` |
| **Data-driven varianty** | Parametry: `'auth_path'`, Scénáře: `['login', 'register', 'forgot-password', ...]` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password']) — *(Arrange: Přihlášení uživatele v roli zákazníka)*
   `login_user(page, test_user["email"], test_user["password"])`
2. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `LoginPage(page)` do proměnné `login_page`
   `login_page = LoginPage(page)`
4. **⚙️ Příprava:** Inicializace Page Objectu `RegisterPage(page)` do proměnné `register_page`
   `register_page = RegisterPage(page)`
5. **⚙️ Příprava:** Inicializace Page Objectu `ForgotPasswordPage(page)` do proměnné `forgot_password_page`
   `forgot_password_page = ForgotPasswordPage(page)`
6. **⚙️ Příprava:** Inicializace Page Objectu `ResetPasswordPage(page)` do proměnné `reset_password_page`
   `reset_password_page = ResetPasswordPage(page)`
7. **🌐 Navigace:** Přímá navigace na URL ... — *(Act: Pokus o přímé otevření autentizační URL adresy)*
   `page.goto(f"{settings.BASE_URL}{auth_path}")`
8. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
9. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL) — *(Assert: 1. Routing – automatické přesměrování na domovskou stránku /home)*
   `expect(page).to_have_url(home_page.URL, timeout=5000)`
10. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.logout_button` na stránce — *(Assert: 2. Session – uživatelské sezení zůstává aktivní)*
   `expect(home_page.navbar.logout_button).to_be_visible()`
11. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.welcome_section` na stránce — *(Assert: 3. Data State / UI Feedback – zobrazení domovské sekce a skrytí auth formulářů)*
   `expect(home_page.welcome_section).to_be_visible()`
12. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `login_page.login_button`
   `expect(login_page.login_button).not_to_be_visible()`
13. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `register_page.register_form`
   `expect(register_page.register_form).not_to_be_visible()`
14. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `forgot_password_page.submit_button`
   `expect(forgot_password_page.submit_button).not_to_be_visible()`
15. **🔍 Kontrola:** Ověření nepřítomnosti / skrytí prvku `reset_password_page.form`
   `expect(reset_password_page.form).not_to_be_visible()`

<a id="tc-58-sec-zabezpe-en-servisn-ch-a-dr-bov-ch-funkc-p-ed-neautorizovan-m-p-stupem"></a>
#### `TC-58-SEC`: Zabezpečení servisních a údržbových funkcí před neautorizovaným přístupem.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc58_sec_maintenance_endpoints_blocked_for_unauthorized_users()` |
| **Testovací třída** | `TestSecurityAndAuthorization` |
| **Zdrojový soubor** | [`tests/security/test_security.py:170`](tests/security/test_security.py#L170) |
| **Pytest Markery** | `@security`, `@smoke`, `@parametrize` |
| **Data-driven varianty** | Parametry: `'role'`, Scénáře: `['guest', 'customer']` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔀 Větvení:** Podmíněná větev: pokud platí `role ...` — *(Arrange: Příprava role (Guest bez přihlášení vs. přihlášený Customer))*
   `if role ...:`
  1. **🔑 Autentizace:** Provedení přihlášení uživatele (page, test_user['email'], test_user['password'])
     `login_user(page, test_user["email"], test_user["password"])`
2. **⚙️ Příprava:** Nastavení lokální proměnné `sensitive_indicators` = `...`
   `sensitive_indicators = ( "sfdump", "cache cleared", "migrating:", "migrated:", "sqlstate", "stack trace", )`
3. **⚙️ Příprava:** Nastavení lokální proměnné `response` = `context.request.get(...)` — *(Act: Odeslání GET požadavku na servisní/údržbový endpoint)*
   `response = context.request.get(f"{settings.BASE_URL}{endpoint}")`
4. **⚙️ Příprava:** Nastavení lokální proměnné `response_body` = `response.text()`
   `response_body = response.text()`
5. **⚙️ Příprava:** Nastavení lokální proměnné `body_lower` = `response_body.lower()`
   `body_lower = response_body.lower()`
6. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert response.status in (401, 403, 404), ( f"[{role}] Servisní endpoint {endpoint} vrátil HTTP {response.status} " f"místo 401/403/404. Ukázka těla: {response_body[:160]!r}" )` (Očekáváno: ...) — *(Assert: Neautorizovaný přístup musí být odmítnut (401/403/404) bez citlivého výstupu)*
   `assert response.status in (401, 403, 404), ( f"[{role}] Servisní endpoint {endpoint} vrátil HTTP {response.status} " f"místo 401/403/404. Ukázka těla: {response_body[:160]!r}" )`
7. **⚙️ Příprava:** Nastavení lokální proměnné `matched_indicators` = `...`
   `matched_indicators = [ind for ind in sensitive_indicators if ind in body_lower]`
8. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not matched_indicators, ( f"[{role}] Servisní endpoint {endpoint} vrátil citlivý/údržbový výstup " f"({matched_indicators})." )` (Očekáváno: ...)
   `assert not matched_indicators, ( f"[{role}] Servisní endpoint {endpoint} vrátil citlivý/údržbový výstup " f"({matched_indicators})." )`

<a id="test-tc111-sec-private-operation-rejected-after-logout-in-other-tab-tc-111-sec-odm-tnut-priv-tn-operace-po-ukon-en-sezen-v-jin-z-lo-ce-soub-h-sezen"></a>
#### `test_tc111_sec_private_operation_rejected_after_logout_in_other_tab`: TC-111-SEC: Odmítnutí privátní operace po ukončení sezení v jiné záložce (souběh sezení).

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc111_sec_private_operation_rejected_after_logout_in_other_tab()` |
| **Testovací třída** | `TestSecurityAndAuthorization` |
| **Zdrojový soubor** | [`tests/security/test_security.py:204`](tests/security/test_security.py#L204) |
| **Pytest Markery** | `@security`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `register_and_login_user(page)` -> `user` — *(Arrange: Registrace unikátního zákazníka a nastavení výchozího validního profilu)*
   `user = register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page_a`
   `profile_page_a = ProfilePage(page)`
3. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page_a`
   `home_page_a = HomePage(page)`
4. **⚙️ Příprava:** Nastavení lokální proměnné `initial_phone` = `'+420 600 111 222'`
   `initial_phone = "+420 600 111 222"`
5. **⚙️ Příprava:** Nastavení lokální proměnné `attempted_phone` = `'+420 777 555 444'`
   `attempted_phone = "+420 777 555 444"`
6. **🎲 Test Data:** Dynamické generování testovacích dat `generate_valid_ico()` -> `valid_ico`
   `valid_ico = generate_valid_ico()`
7. **🌐 Navigace:** Otevření stránky `profile_page_a`
   `profile_page_a.open()`
8. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page_a.form` na stránce
   `expect(profile_page_a.form).to_be_visible()`
9. **▶️ Krok:** Příkaz: `with page.expect_response( lambda r: "/api/users/edit" in r.url and r.request.method == "POST" ): profile_page_a.update_profile(ico=valid_ico, phone=initial_phone)`
   `with page.expect_response( lambda r: "/api/users/edit" in r.url and r.request.method == "POST" ): profile_page_a.update_profile(ico=valid_ico, phone=initial_phone)`
10. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page_a.URL)
   `expect(page).to_have_url(home_page_a.URL, timeout=10000)`
11. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
12. **🌐 Navigace:** Otevření stránky `profile_page_a` — *(Záložka A: otevření /profile a úprava telefonu bez odeslání)*
   `profile_page_a.open()`
13. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page_a.phone_input` (očekáváno: initial_phone)
   `expect(profile_page_a.phone_input).to_have_value(initial_phone)`
14. **✍️ Vstup:** Vyplnění pole `pole` hodnotou attempted_phone
   `profile_page_a.phone_input.fill(attempted_phone)`
15. **⚙️ Příprava:** Nastavení lokální proměnné `page_b` = `context.new_page()` — *(Záložka B: otevření /home ve stejném kontextu prohlížeče)*
   `page_b = context.new_page()`
16. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page_b)` do proměnné `home_page_b`
   `home_page_b = HomePage(page_b)`
17. **🌐 Navigace:** Otevření stránky `home_page_b`
   `home_page_b.open()`
18. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page_b.navbar.logout_button` na stránce
   `expect(home_page_b.navbar.logout_button).to_be_visible()`
19. **🚪 Odhlášení:** Odhlášení uživatele z portálu — *(Act: Odhlášení v Záložce B a následný pokus o uložení profilu v Záložce A)*
   `logout_user(page_b)`
20. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page_b.navbar.login_link` na stránce
   `expect(home_page_b.navbar.login_link).to_be_visible()`
21. **▶️ Krok:** Vyvolání akce `page_b.close()`
   `page_b.close()`
22. **▶️ Krok:** Vyvolání akce `page.bring_to_front()`
   `page.bring_to_front()`
23. **▶️ Krok:** Příkaz: `with page.expect_response( lambda r: "/api/users/edit" in r.url and r.request.method == "POST" ) as response_info: profile_page_a.save_button.click()`
   `with page.expect_response( lambda r: "/api/users/edit" in r.url and r.request.method == "POST" ) as response_info: profile_page_a.save_button.click()`
24. **⚙️ Příprava:** Nastavení lokální proměnné `save_response` = `response_info.value`
   `save_response = response_info.value`
25. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
26. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert save_response.status in (401, 403, 419), ( f"Očekáváno odmítnutí neautentizovaného požadavku (401/403/419), " f"server vrátil HTTP {save_response.status}." )` (Očekáváno: ...) — *(Assert: 1. Server požadavek odmítl (401/403/419))*
   `assert save_response.status in (401, 403, 419), ( f"Očekáváno odmítnutí neautentizovaného požadavku (401/403/419), " f"server vrátil HTTP {save_response.status}." )`
27. **🔍 Kontrola:** Kontrola `not_to_have_url` pro prvek `page` (home_page_a.URL) — *(Assert: 2. UI nesmí zobrazit falešné potvrzení uložení (/home) ani aktivní sezení)*
   `expect(page).not_to_have_url(home_page_a.URL)`
28. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page_a.navbar.login_link` na stránce
   `expect(profile_page_a.navbar.login_link).to_be_visible()`
29. **🔑 Autentizace:** Provedení přihlášení uživatele (page, user['email'], user['password']) — *(Assert: 3. Data State – po novém přihlášení zůstává původní telefon nezměněn)*
   `login_user(page, user["email"], user["password"])`
30. **🌐 Navigace:** Otevření stránky `profile_page_a`
   `profile_page_a.open()`
31. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page_a.form` na stránce
   `expect(profile_page_a.form).to_be_visible()`
32. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page_a.phone_input` (očekáváno: initial_phone)
   `expect(profile_page_a.phone_input).to_have_value(initial_phone)`

<a id="test-tc112-sec-rbac-url-resilience-and-lecturer-maintenance-blocked-tc-112-sec-odolnost-rbac-guard-v-i-neplatn-m-dlouh-m-url-parametr-m-a-z-kaz-servisn-ch-endpoint-pro-lektora"></a>
#### `test_tc112_sec_rbac_url_resilience_and_lecturer_maintenance_blocked`: TC-112-SEC: Odolnost RBAC guardů vůči neplatným/dlouhým URL parametrům a zákaz servisních endpointů pro lektora.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc112_sec_rbac_url_resilience_and_lecturer_maintenance_blocked()` |
| **Testovací třída** | `TestSecurityAndAuthorization` |
| **Zdrojový soubor** | [`tests/security/test_security.py:266`](tests/security/test_security.py#L266) |
| **Pytest Markery** | `@security`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Provedení přihlášení uživatele (page) — *(Arrange: Přihlášení uživatele v roli Lektor)*
   `login_lecturer(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `HomePage(page)` do proměnné `home_page`
   `home_page = HomePage(page)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `malicious_reset_paths` = `[..., '/password-reset/..%2F..%2Fadmin', '/password-reset/<script>alert(1)</script>']`
   `malicious_reset_paths = [ f"/password-reset/{'a' * 512}", "/password-reset/..%2F..%2Fadmin", "/password-reset/<script>alert(1)</script>", ]`
4. **⚙️ Příprava:** Nastavení lokální proměnné `maintenance_endpoints` = `['/migrate', '/clear-cache', '/optimize-clear']`
   `maintenance_endpoints = ["/migrate", "/clear-cache", "/optimize-clear"]`
5. **⚙️ Příprava:** Nastavení lokální proměnné `sensitive_indicators` = `...`
   `sensitive_indicators = ( "sfdump", "cache cleared", "migrating:", "migrated:", "sqlstate", "stack trace", "methodnotallowedhttpexception", )`
6. **🔁 Cyklus:** Iterace kroků (`pro reset_path v malicious_reset_paths`) — *(Act & Assert (Část 1 – AK-7): Bezpečné přesměrování přihlášeného lektora na /home bez HTTP 500)*
   `for reset_path in malicious_reset_paths:`
  1. **⚙️ Příprava:** Nastavení lokální proměnné `nav_response` = `page.goto(...)`
     `nav_response = page.goto(f"{settings.BASE_URL}{reset_path}")`
  2. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
     `page.wait_for_load_state("networkidle")`
  3. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert nav_response is not None and nav_response.status < 500, ( f"URL {reset_path[:60]} způsobila chybu serveru HTTP " f"{nav_response.status if nav_response else 'None'}." )` (Očekáváno: ...)
     `assert nav_response is not None and nav_response.status < 500, ( f"URL {reset_path[:60]} způsobila chybu serveru HTTP " f"{nav_response.status if nav_response else 'None'}." )`
  4. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: home_page.URL)
     `expect(page).to_have_url(home_page.URL, timeout=5000)`
  5. **🔍 Kontrola:** Ověření viditelnosti prvku `home_page.navbar.logout_button` na stránce
     `expect(home_page.navbar.logout_button).to_be_visible()`
7. **🔁 Cyklus:** Iterace kroků (`pro endpoint v maintenance_endpoints`) — *(Act & Assert (Část 2 – AK-8): Odmítnutí GET i POST požadavků lektora na servisní endpointy)*
   `for endpoint in maintenance_endpoints:`
  1. **🔁 Cyklus:** Iterace kroků (`pro method v ...`)
     `for method in ...:`
    1. **⚙️ Příprava:** Nastavení lokální proměnné `response` = `context.request.fetch(...)`
       `response = context.request.fetch(f"{settings.BASE_URL}{endpoint}", method=method)`
    2. **⚙️ Příprava:** Nastavení lokální proměnné `response_body` = `response.text()`
       `response_body = response.text()`
    3. **⚙️ Příprava:** Nastavení lokální proměnné `body_lower` = `response_body.lower()`
       `body_lower = response_body.lower()`
    4. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert response.status in (401, 403, 404), ( f"[lecturer] {method} {endpoint} vrátil HTTP {response.status} " f"místo 401/403/404. Ukázka těla: {response_body[:160]!r}" )` (Očekáváno: ...)
       `assert response.status in (401, 403, 404), ( f"[lecturer] {method} {endpoint} vrátil HTTP {response.status} " f"místo 401/403/404. Ukázka těla: {response_body[:160]!r}" )`
    5. **⚙️ Příprava:** Nastavení lokální proměnné `matched` = `...`
       `matched = [ind for ind in sensitive_indicators if ind in body_lower]`
    6. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert not matched, ( f"[lecturer] {method} {endpoint} vrátil technickou diagnostiku " f"nebo údržbový výstup ({matched})." )` (Očekáváno: ...)
       `assert not matched, ( f"[lecturer] {method} {endpoint} vrátil technickou diagnostiku " f"nebo údržbový výstup ({matched})." )`

<a id="test-tc113-sec-stale-csrf-token-rejected-after-session-regeneration-tc-113-sec-odm-tnut-znovupou-it-ho-zastaral-ho-csrf-tokenu-po-regeneraci-sezen"></a>
#### `test_tc113_sec_stale_csrf_token_rejected_after_session_regeneration`: TC-113-SEC: Odmítnutí znovupoužitého (zastaralého) CSRF tokenu po regeneraci sezení.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc113_sec_stale_csrf_token_rejected_after_session_regeneration()` |
| **Testovací třída** | `TestSecurityAndAuthorization` |
| **Zdrojový soubor** | [`tests/security/test_security.py:320`](tests/security/test_security.py#L320) |
| **Pytest Markery** | `@security`, `@smoke` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `register_and_login_user(page)` -> `user` — *(Arrange: Registrace zákazníka, otevření /profile a zachycení původního CSRF tokenu)*
   `user = register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `tampered_phone` = `'+420 777 888 999'`
   `tampered_phone = "+420 777 888 999"`
4. **🎲 Test Data:** Dynamické generování testovacích dat `generate_valid_ico()` -> `valid_ico`
   `valid_ico = generate_valid_ico()`
5. **🌐 Navigace:** Otevření stránky `profile_page`
   `profile_page.open()`
6. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.form` na stránce
   `expect(profile_page.form).to_be_visible()`
7. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.phone_input` (očekáváno: '')
   `expect(profile_page.phone_input).to_have_value("")`
8. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
9. **⚙️ Příprava:** Nastavení lokální proměnné `cookies_before` = `...`
   `cookies_before = {c["name"]: c["value"] for c in context.cookies()}`
10. **⚙️ Příprava:** Nastavení lokální proměnné `token_old` = `unquote(cookies_before.get('XSRF-TOKEN', ''))`
   `token_old = unquote(cookies_before.get("XSRF-TOKEN", ""))`
11. **⚙️ Příprava:** Nastavení lokální proměnné `session_old` = `cookies_before.get('laravel_session')`
   `session_old = cookies_before.get("laravel_session")`
12. **🚪 Odhlášení:** Odhlášení uživatele z portálu — *(Regenerace sezení odhlášením a novým přihlášením)*
   `logout_user(page)`
13. **🔑 Autentizace:** Provedení přihlášení uživatele (page, user['email'], user['password'])
   `login_user(page, user["email"], user["password"])`
14. **⏳ Čekání:** Čekání na ustálení síťového a vykreslovacího stavu ('networkidle')
   `page.wait_for_load_state("networkidle")`
15. **⚙️ Příprava:** Nastavení lokální proměnné `cookies_after` = `...`
   `cookies_after = {c["name"]: c["value"] for c in context.cookies()}`
16. **⚙️ Příprava:** Nastavení lokální proměnné `token_new` = `unquote(cookies_after.get('XSRF-TOKEN', ''))`
   `token_new = unquote(cookies_after.get("XSRF-TOKEN", ""))`
17. **⚙️ Příprava:** Nastavení lokální proměnné `session_new` = `cookies_after.get('laravel_session')`
   `session_new = cookies_after.get("laravel_session")`
18. **⚙️ Příprava:** Nastavení lokální proměnné `response` = `context.request.post(...)` — *(Act: Odeslání stavového požadavku aktualizace profilu se zastaralým TOKEN_OLD)*
   `response = context.request.post( f"{settings.BASE_URL}/api/users/edit", headers={ "Accept": "application/json", "X-Requested-With": "XMLHttpRequest", "Origin": settings.BASE_URL, "Referer": profile_page.URL, "X-XSRF-TOKEN": token_old, }, multipart={ "name": user["name"], "email": user["email"], "phone": tampered_phone, "ico": valid_ico, }, )`
19. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert token_old and token_new, "Chybí XSRF-TOKEN cookie před nebo po regeneraci sezení."` (Očekáváno: 'Chybí XSRF-TOKEN cookie před nebo po regeneraci sezení.') — *(Assert: 1. Regenerace sezení a CSRF tokenu)*
   `assert token_old and token_new, "Chybí XSRF-TOKEN cookie před nebo po regeneraci sezení."`
20. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert token_new != token_old, "CSRF token musí být po odhlášení a přihlášení regenerován."` (Očekáváno: 'CSRF token musí být po odhlášení a přihlášení regenerován.')
   `assert token_new != token_old, "CSRF token musí být po odhlášení a přihlášení regenerován."`
21. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert session_old and session_new and session_new != session_old, ( "Session ID (laravel_session) musí být při novém přihlášení regenerováno." )` (Očekáváno: 'Session ID (laravel_session) musí být při novém přihlášení regenerováno.')
   `assert session_old and session_new and session_new != session_old, ( "Session ID (laravel_session) musí být při novém přihlášení regenerováno." )`
22. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert response.status in (419, 403), ( f"Očekáváno odmítnutí zastaralého CSRF tokenu (HTTP 419/403), " f"server vrátil HTTP {response.status}." )` (Očekáváno: ...) — *(Assert: 2. Odmítnutí zastaralého tokenu (419/403, nikoli 500))*
   `assert response.status in (419, 403), ( f"Očekáváno odmítnutí zastaralého CSRF tokenu (HTTP 419/403), " f"server vrátil HTTP {response.status}." )`
23. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert response.status != 500, "Server nesmí při neplatném CSRF tokenu spadnout do HTTP 500."` (Očekáváno: 'Server nesmí při neplatném CSRF tokenu spadnout do HTTP 500.')
   `assert response.status != 500, "Server nesmí při neplatném CSRF tokenu spadnout do HTTP 500."`
24. **🌐 Navigace:** Otevření stránky `profile_page` — *(Assert: 3. Routing, Session & Data State – změna profilu se neuložila)*
   `profile_page.open()`
25. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: profile_page.URL)
   `expect(page).to_have_url(profile_page.URL)`
26. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.navbar.logout_button` na stránce
   `expect(profile_page.navbar.logout_button).to_be_visible()`
27. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.phone_input` (očekáváno: '')
   `expect(profile_page.phone_input).to_have_value("")`

<a id="test-tc114-sec-invalid-and-boundary-csrf-tokens-rejected-tc-114-sec-odm-tnut-pr-zdn-ho-extr-mn-dlouh-ho-a-malformovan-ho-csrf-tokenu"></a>
#### `test_tc114_sec_invalid_and_boundary_csrf_tokens_rejected`: TC-114-SEC: Odmítnutí prázdného, extrémně dlouhého a malformovaného CSRF tokenu.

| Vlastnost | Hodnota |
| :--- | :--- |
| **Kód funkce** | `test_tc114_sec_invalid_and_boundary_csrf_tokens_rejected()` |
| **Testovací třída** | `TestSecurityAndAuthorization` |
| **Zdrojový soubor** | [`tests/security/test_security.py:398`](tests/security/test_security.py#L398) |
| **Pytest Markery** | `@security`, `@regression`, `@parametrize` |
| **Data-driven varianty** | Parametry: `'invalid_token'`, Scénáře: `['empty', 'whitespace-only', 'long-4096', ...]` |

##### 👣 Postup testu (Kroky & Kontroly):

1. **🔑 Autentizace:** Přihlášení uživatele přes pomocný helper: `register_and_login_user(page)` -> `user` — *(Arrange: Registrace a přihlášení unikátního zákazníka)*
   `user = register_and_login_user(page)`
2. **⚙️ Příprava:** Inicializace Page Objectu `ProfilePage(page)` do proměnné `profile_page`
   `profile_page = ProfilePage(page)`
3. **⚙️ Příprava:** Nastavení lokální proměnné `tampered_phone` = `'+420 777 999 000'`
   `tampered_phone = "+420 777 999 000"`
4. **🎲 Test Data:** Dynamické generování testovacích dat `generate_valid_ico()` -> `valid_ico`
   `valid_ico = generate_valid_ico()`
5. **⚙️ Příprava:** Nastavení lokální proměnné `response` = `context.request.post(...)` — *(Act: Odeslání stavového požadavku aktualizace profilu s neplatným CSRF tokenem)*
   `response = context.request.post( f"{settings.BASE_URL}/api/users/edit", headers={ "Accept": "application/json", "X-Requested-With": "XMLHttpRequest", "Origin": settings.BASE_URL, "Referer": profile_page.URL, "X-XSRF-TOKEN": invalid_token, }, multipart={ "name": user["name"], "email": user["email"], "phone": tampered_phone, "ico": valid_ico, }, )`
6. **⚙️ Příprava:** Nastavení lokální proměnné `response_body` = `response.text()`
   `response_body = response.text()`
7. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert response.status in (419, 403), ( f"Očekáváno odmítnutí neplatného CSRF tokenu (HTTP 419/403), " f"server vrátil HTTP {response.status}." )` (Očekáváno: ...) — *(Assert: 1. Neprodlené odmítnutí (419 nebo 403, nikoli 500))*
   `assert response.status in (419, 403), ( f"Očekáváno odmítnutí neplatného CSRF tokenu (HTTP 419/403), " f"server vrátil HTTP {response.status}." )`
8. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert response.status != 500, "Server nesmí spadnout do chyby HTTP 500."` (Očekáváno: 'Server nesmí spadnout do chyby HTTP 500.')
   `assert response.status != 500, "Server nesmí spadnout do chyby HTTP 500."`
9. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert "<script>alert(1)</script>" not in response_body, ( "Server nesmí zrcadlit malformovaný CSRF token v těle odpovědi." )` (Očekáváno: 'Server nesmí zrcadlit malformovaný CSRF token v těle odpovědi.') — *(Assert: 2. Nezrcadlení podvrženého tokenu v odpovědi serveru)*
   `assert "<script>alert(1)</script>" not in response_body, ( "Server nesmí zrcadlit malformovaný CSRF token v těle odpovědi." )`
10. **🔍 Kontrola:** Ověření podmínky datového stavu: `assert "A" * 64 not in response_body, ( "Server nesmí zrcadlit extrémně dlouhý CSRF token v těle odpovědi." )` (Očekáváno: 'Server nesmí zrcadlit extrémně dlouhý CSRF token v těle odpovědi.')
   `assert "A" * 64 not in response_body, ( "Server nesmí zrcadlit extrémně dlouhý CSRF token v těle odpovědi." )`
11. **🌐 Navigace:** Otevření stránky `profile_page` — *(Assert: 3. Routing, Session & Data State – data profilu nebyla zapsána)*
   `profile_page.open()`
12. **🔍 Kontrola:** Ověření přesměrování a URL adresy (očekáváno: profile_page.URL)
   `expect(page).to_have_url(profile_page.URL)`
13. **🔍 Kontrola:** Ověření viditelnosti prvku `profile_page.navbar.logout_button` na stránce
   `expect(profile_page.navbar.logout_button).to_be_visible()`
14. **🔍 Kontrola:** Ověření hodnoty ve formulářovém poli `profile_page.phone_input` (očekáváno: '')
   `expect(profile_page.phone_input).to_have_value("")`

---

*(Konec vygenerovaného přehledu testů)*