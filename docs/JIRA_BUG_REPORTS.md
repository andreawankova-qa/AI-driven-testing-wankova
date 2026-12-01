# 🐞 Centrální registr chyb (JIRA Bug Reports)

Tento dokument slouží jako **centrální registr zjištěných chyb a incidentů** v projektu Demo-login.  
Každá zaznamenaná chyba má přiděleno unikátní identifikační číslo (`BR-XX`) a je připravena ve standardizovaném formátu pro přímé zkopírování do systému **Atlassian JIRA** (nebo jiného issue trackeru).

---

## 📊 Přehled nahlášených chyb (Defect Summary Table)

| ID chyby | Modul / Téma | Název incidentu | Závažnost | Priorita | Vázaná US | Stav |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| [**BR-01**](#br-01-rbac-chybějící-ochrana-url-coursescreate--formulář-pro-vytvoření-kurzu-je-přístupný-pro-roli-zákazník) | `SEC / RBAC` | Chybějící ochrana URL `/courses/create` pro roli Zákazník | **Critical** | **High** | US-18, US-13 | 🔴 Otevřeno |
| [**BR-02**](#br-02-lec-chybějící-klientská-validace-formuláře-kurzu-a-přesměrování-při-chybě-api-http-422) | `LEC` | Chybějící klientská validace formuláře kurzu a přesměrování při chybě API (HTTP 422) | **Medium** | **Medium** | US-13 | 🔴 Otevřeno |
| [**BR-03**](#br-03-auth-chybějící-klientské-rozhraní-pro-dokončení-obnovy-hesla-na-reset-password) | `AUTH` | Chybějící klientské rozhraní pro dokončení obnovy hesla na `/reset-password` | **High** | **High** | US-05 | 🔴 Otevřeno |
| [**BR-04**](#br-04-enr-chybná-validace-nepovinného-ičo--prázdné-pole-způsobuje-chybu-neplatné-ičo-a-blokuje-zápis) | `ENR` | Chybná validace nepovinného IČO – prázdné pole blokuje registraci s chybou „Neplatné IČO“ | **Medium** | **High** | US-11 | 🔴 Otevřeno |
| [**BR-05**](#br-05-auth-chybějící-klientské-rozhraní-pro-ověření-e-mailu-overeni-emailu-a-emailverify) | `AUTH` | Chybějící klientské rozhraní pro ověření e-mailu (/overeni-emailu a /email/verify) | **High** | **Medium** | US-06 | 🔴 Otevřeno |
| [**BR-06**](#br-06-enr-aplikace-povolí-duplicitní-zápis-stejného-zákazníka-na-tentýž-běh-kurzu-a-navyšuje-obsazenost-kapacity) | `ENR` | Aplikace povolí duplicitní zápis stejného zákazníka na tentýž běh kurzu a navyšuje obsazenost kapacity | **High** | **High** | US-11 | 🔴 Otevřeno |
| [**BR-07**](#br-07-enr-lektor-má-v-navigaci-položku-moje-kurzy-a-přímý-přístup-na-my-courses) | `ENR` | Lektor má v navigaci položku „Moje kurzy“ a přímý přístup na /my-courses | **High** | **Medium** | US-12, US-18 | 🔴 Otevřeno |
| [**BR-08**](#br-08-enr-přehled-moje-kurzy-i-api-apicoursesmy-skryjí-další-zapsané-běhy-téhož-kurzu) | `ENR` | Přehled „Moje kurzy“ i API /api/courses/my skryjí další zapsané běhy téhož kurzu | **High** | **High** | US-12 | 🔴 Otevřeno |
| [**BR-09**](#br-09-lec-chybějící-informační-zpráva-prázdného-stavu-empty-state-na-stránce-seznamu-účastníků) | `LEC` | Chybějící informační zpráva prázdného stavu (Empty State) na stránce seznamu účastníků | **Low** | **Low** | US-15 | 🔴 Otevřeno |
| [**BR-10**](#br-10-prf-formulář-profilu-při-prázdném-jménu-ignoruje-chybu-api-http-422-a-tiše-přesměruje-na-home) | `PRF` | Formulář profilu při prázdném jménu ignoruje chybu API (HTTP 422) a tiše přesměruje na /home | **Medium** | **Medium** | US-17, US-25 | 🔴 Otevřeno |
| [**BR-11**](#br-11-sec-přihlášený-uživatel-není-přesměrován-z-autentizačních-stránek-login-register-forgot-password-password-reset-na-home) | `SEC` | Přihlášený uživatel není přesměrován z autentizačních stránek (/login, /register, /forgot-password, /password-reset) na /home | **Medium** | **Medium** | US-18 | 🔴 Otevřeno |
| [**BR-12**](#br-12-sec-nechráněné-servisní-a-údržbové-endpointy-clear-cache-migrate-dostupné-veřejně-s-únikem-ladicích-dat) | `SEC` | Nechráněné servisní a údržbové endpointy (/clear-cache, /migrate) dostupné veřejně s únikem ladicích dat | **Critical** | **High** | US-18 | 🔴 Otevřeno |
| [**BR-13**](#br-13-nav-chybějící-stránka-404-a-zmizení-horní-navigace-včetně-odkazu-kitner-na-neexistující-url) | `NAV` | Chybějící stránka 404 a zmizení horní navigace (včetně odkazu „Kitner“) na neexistující URL | **Medium** | **Medium** | US-23, US-20 | 🔴 Otevřeno |
| [**BR-14**](#br-14-nav-nekonzistentní-titulek-záložky-prohlížeče-napříč-stránkami-místo-jednotného-testování) | `NAV` | Nekonzistentní titulek záložky prohlížeče napříč stránkami místo jednotného „Testování“ | **Low** | **Low** | US-26 | 🔴 Otevřeno |
| [**BR-15**](#br-15-nav-chybějící-chybová-zpráva-při-selhání-načítání-obsahu-z-api-get-http-500-síťová-chyba) | `NAV` | Chybějící chybová zpráva při selhání načítání obsahu z API (GET HTTP 500 / síťová chyba) | **High** | **Medium** | US-25, US-22 | 🔴 Otevřeno |
| [**BR-16**](#br-16-nav-falešný-úspěch-proběhla-úspěšná-registrace-při-chybě-post-apicoursesenroll-a-tiché-přesměrování-formulářů-při-http-500) | `NAV` | Falešný úspěch „proběhla úspěšná registrace“ při chybě POST /api/courses/enroll a tiché přesměrování formulářů při HTTP 500 | **High** | **High** | US-25, US-11 | 🔴 Otevřeno |
| [**BR-17**](#br-17-nav-chybějící-jednotná-potvrzovací-zpětná-vazba-v-dom-po-úspěšném-uložení-profilu-a-odeslání-formulářů) | `NAV` | Chybějící jednotná potvrzovací zpětná vazba v DOM po úspěšném uložení profilu a odeslání formulářů | **Medium** | **Low** | US-25, US-17 | 🔴 Otevřeno |

> [!NOTE]
> **Životní cyklus stavů incidentu:** `🔴 Otevřeno (Open)` ➔ `🟡 V řešení (In Progress)` ➔ `🟢 Vyřešeno (Closed / Verified)`  
> *Nové chyby (např. `BR-02`, `BR-03`...) se přidávají do této přehledové tabulky a jejich detailní formulář se připojuje na konec dokumentu.*

---

## 📌 Detailní specifikace JIRA ticketů

---

### 🐞 BR-01 [RBAC]: Chybějící ochrana URL /courses/create – formulář pro vytvoření kurzu je přístupný pro roli Zákazník

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[RBAC/Security] Chybějící ochrana URL /courses/create – formulář pro vytvoření kurzu je přístupný pro roli Zákazník`
* **Komponenta:** Frontend / Routing / Autorizace (RBAC)
* **Závažnost (Severity):** Critical (Bezpečnostní zranitelnost – Broken Access Control dle OWASP Top 10 A01)
* **Priorita (Priority):** High (Kritické bezpečnostní riziko neoprávněného obcházení přístupových práv)
* **Reprodukovatelnost:** Vždy (100 %)
* **Vázané User Stories:** 
  - [`US-18: Řízení přístupu na základě rolí (RBAC)`](požadavky_ust_podle_src.md#us-18-řízení-přístupu-na-základě-rolí-rbac)
  - [`US-13: Vytvoření nového kurzu lektorem`](požadavky_ust_podle_src.md#us-13-vytvoření-nového-kurzu-lektorem)
* **Související Test Casy:** 
  - `TC-38-LEC` (v [`tests/lecturer/test_lecturer.py`](../tests/lecturer/test_lecturer.py))
  - `TC-44-SEC` (v [`tests/security/test_security.py`](../tests/security/test_security.py))
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 19. 10. 2026
* **Ověření v prohlížeči:** Reprodukováno (24. 11. 2026)

---

#### 📝 Popis problému (Description)
Aplikace na klientské straně (Single Page Application router) neprovádí kontrolu uživatelské role při přímém přechodu na URL adresu pro vytváření nových kurzů (`/courses/create`). 

Běžný přihlášený uživatel s klientskou rolí **Zákazník (Customer)** tak po manuálním zadání URL adresy do prohlížeče získá plný přístup k formuláři pro tvorbu a editaci kurzů (`course_form`), ačkoliv má být tato funkcionalita striktně vyhrazena roli **Lektor (Lector)** nebo administrátorům.

---

#### ⚙️ Předpoklady (Preconditions)
1. V systému existuje aktivní uživatelský účet s rolí **Zákazník (Customer)**:
   - **E-mail:** `tester@kitner.cz`
   - **Heslo:** `TajneHeslo123`

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Otevři v prohlížeči přihlašovací formulář: `http://testovani.kitner.cz/login`.
2. Přihlas se pomocí zákaznického účtu (`tester@kitner.cz` / `TajneHeslo123`).
3. Po úspěšném přihlášení a přesměrování zadej do adresního řádku prohlížeče přímo chráněnou URL:  
   👉 `http://testovani.kitner.cz/courses/create`
4. Stiskni klávesu `Enter` a zkontroluj zobrazený obsah stránky.

---

#### ✅ Očekávané chování (Expected Result)
* Klientský router i backend ověří oprávnění přihlášeného uživatele a detekují roli **Zákazník**.
* Přístup k lektorskému formuláři je okamžitě zablokován:
  - Uživatel je **přesměrován** zpět na veřejný katalog kurzů `/courses` (či nástěnku `/home`) s varovnou zprávou o nedostatečných právech, **NEBO**
  - Je mu zobrazena standardní chybová stránka **`403 Forbidden`** (*„K této akci nemáte dostatečná oprávnění“*).
* Formulářový prvek `<form data-testid="course_form">` se zákazníkovi **v žádném případě nesmí vykreslit**.

---

#### ❌ Skutečné chování (Actual Result)
* Aplikace bez jakékoliv autorizační kontroly či přesměrování kompletně vykreslí editační formulář kurzu (`<form data-testid="course_form">`).
* Zákazníkovi jsou plně přístupná pole pro zadání názvu kurzu, popisu, kapacity účastníků, ceny a nahrání náhledového obrázku včetně odesílacího tlačítka.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Porušení RBAC a principu nejmenších privilegií (Principle of Least Privilege):** Uživatel získává neoprávněný přístup k modulům správy obsahu jiné role.
* **Klasifikace zranitelnosti:** **OWASP Top 10:2021 – A01 (Broken Access Control)** – fatální absence autorizačních filtrů na chráněných trasách.
* **Integrita dat:** Zákazníci mohou potenciálně zanést do veřejného katalogu neautorizované či podvodné kurzy.

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Výstup z běhu testů:** `tests/lecturer/test_lecturer.py::TestLecturerCourseManagement::test_tc38_lec_customer_cannot_access_lecturer_create_course` a `tests/security/test_security.py::TestSecurityAndAuthorization::test_tc44_sec_customer_cannot_access_lecturer_operations`
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-01_20261124_1318.png`
* **Chybový výpis z Playwrightu (AssertionError & Call Log):**

```text
> expect(create_course_page.form).not_to_be_visible()
E AssertionError: Locator expected not to be visible
E Actual value: visible
E Call log:
E   - Expect "to_be_visible" with timeout 5000ms
E   - waiting for get_by_test_id("course_form")
E     14 × locator resolved to <form data-test="course_form" data-testid="course_form">…</form>
E        - unexpected value "visible"
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (Vue / SPA router):**  
   Přidat navigační strážce (`Navigation Guard` / `beforeEnter`) pro routu `/courses/create`, který ověří `user.role === 'lector'`. Pokud role neodpovídá, provést přesměrování na `/courses` s chybovou notifikací.
2. **Backend API:**  
   Zajistit, aby koncový bod `POST /api/courses` (příp. `POST /courses`) striktně validoval token sezení a při pokusu o uložení uživatelem bez role lektora vrátil HTTP stavový kód `403 Forbidden`.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-02 [LEC]: Chybějící klientská validace formuláře kurzu a přesměrování při chybě API (HTTP 422)

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[LEC/Validace] Chybějící klientská validace formuláře pro vytvoření kurzu a neošetření HTTP 422`
* **Komponenta:** Frontend / Lektor / Validace
* **Závažnost (Severity):** Medium (Absence klientské validace povinných polí formuláře a ignorování chybové odpovědi API ze strany SPA routeru)
* **Priorita (Priority):** Medium (Běžná validační a funkční vada s existujícím workaroundem – správné vyplnění všech polí)
* **Reprodukovatelnost:** Vždy (100 %)
* **Vázané User Stories:** 
  - [`US-13: Vytvoření nového kurzu lektorem`](požadavky_ust_podle_src.md#us-13-vytvoření-nového-kurzu-lektorem)
* **Související Test Casy:** 
  - `TC-34-LEC` (v [`tests/lecturer/test_lecturer.py`](../tests/lecturer/test_lecturer.py))
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 28. 10. 2026
* **Ověření v prohlížeči:** Reprodukováno (24. 11. 2026)

---

#### 📝 Popis problému (Description)
Při vytváření nového kurzu na stránce `/courses/create` v roli lektora chybí klientská validace povinných polí (název kurzu, popis, kapacita, cena). 

Pokud lektor odešle prázdný formulář kliknutím na tlačítko *„Vytvořit kurz“*, formulář se bez varování odešle na backend (`POST /api/courses`). Backendová služba požadavek správně odmítne s chybovým stavem `HTTP 422 Unprocessable Entity`, avšak klientská aplikace (SPA router) tuto chybu nezachytí, nezobrazí uživateli žádné validační zprávy u prázdných polí a bezpodmínečně provede přesměrování do katalogu kurzů (`/courses/`).

Lektor tak ztrácí kontext, nezíská žádnou zpětnou vazbu o neúspěšném uložení kurzu a formulář je opuštěn.

---

#### ⚙️ Předpoklady (Preconditions)
1. V systému existuje aktivní účet s rolí **Lektor (Lecturer)**:
   - **E-mail:** `lector@lector.com`
   - **Heslo:** `lector@lector.com`
2. Uživatel je přihlášen a nachází se na formuláři pro vytvoření kurzu:
   - **URL:** `http://testovani.kitner.cz/courses/create`

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Otevři v prohlížeči přihlašovací formulář: `http://testovani.kitner.cz/login`.
2. Přihlas se pomocí lektorského účtu (`lector@lector.com` / `lector@lector.com`).
3. Přejdi na stránku pro vytvoření kurzu: `http://testovani.kitner.cz/courses/create`.
4. Ponechej všechna vstupní pole (`Název kurzu`, `Popis kurzu`, `Kapacita`, `Cena`) zcela prázdná.
5. Klikni na odesílací tlačítko *„Vytvořit kurz“* (`data-testid="registration_link"`).
6. Sleduj reakci rozhraní a síťové požadavky (DevTools).

---

#### ✅ Očekávané chování (Expected Result)
* Klientský formulář zachytí neúplné odeslání a zabrání odeslání požadavku na server, **NEBO** při obdržení chybového kódu `HTTP 422` ze serveru zůstane uživatel na formuláři (`/courses/create`).
* Formulářový prvek `<form data-testid="course_form">` zůstane viditelný.
* U jednotlivých povinných polí se vykreslí srozumitelná validační hlášení (např. *„Název kurzu je povinný“*, *„Kapacita musí být kladné celé číslo“*).
* K přesměrování do katalogu kurzů dojde výhradně po úspěšném uložení platného kurzu (dle US-13).

---

#### ❌ Skutečné chování (Actual Result)
* Klientská aplikace provede `POST` požadavek na `/api/courses` s prázdnými/nulovými hodnotami.
* Backend vrátí stav `HTTP 422 Unprocessable Entity`.
* Klientský router chybu ignoruje, nezobrazí žádné validační hlášky a okamžitě přesměruje uživatele na stránku `/courses/`.
* Formulář se zavře a lektor nemá zpětnou vazbu, proč kurz nebyl vytvořen.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad / UX:** Závažné zmatení uživatele (lektora), který se domnívá, že kurz byl vytvořen, přestože jej backend odmítl. Ztráta vyplněných dat v případě částečně chybného formuláře.
* **Zatížení backendu:** Zbytečné odesílání nevalidních požadavků na server kvůli absenci frontendové validace.
* **Dopad na testování:** Selhání validačního testu `TC-34-LEC` v testovací sadě [tests/lecturer/test_lecturer.py](../tests/lecturer/test_lecturer.py).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Výstup z běhu testu:** `tests/lecturer/test_lecturer.py::TestLecturerCourseManagement::test_tc34_lec_validation_required_fields_and_numeric_values`
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-02_20261124_1322.png`
* **Zachycená síťová komunikace:**
```text
Request: POST http://testovani.kitner.cz/api/courses
Payload: name="", description="", capacity=0, price=0
Response: HTTP 422 Unprocessable Entity
Action: SPA Router unconditionally navigates to /courses/
```
* **Chybový výpis z Playwrightu:**
```text
> expect(create_page.form).to_be_visible()
E AssertionError: Locator expected to be visible
E Actual value: hidden
E Call log:
E   - Expect "to_be_visible" with timeout 5000ms
E   - waiting for get_by_test_id("course_form")
E     Error: element(s) not found (Page redirected to /courses/)
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (Formulářová validace & SPA router):**  
   - Doplnit klientskou validaci před odesláním formuláře (HTML5 atributy `required`, `min="1"` u číselných polí nebo validační knihovnu).
   - V obsluze odeslání zachytit chybový stav API (`catch (error)`) a při kódu `422` zobrazit chybové zprávy u příslušných polí namísto navigace `router.push('/courses')`.
2. **Backend API:**  
   - Backend správně vrací `422`, doporučuje se zachovat strukturovanou JSON odpověď s konkrétními chybami pro jednotlivá pole (např. `{"errors": {"name": ["The name field is required."]}}`).

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-03 [AUTH]: Chybějící klientské rozhraní pro dokončení obnovy hesla na /reset-password

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[AUTH/Reset] Chybějící klientské rozhraní formuláře pro nastavení nového hesla na /reset-password`
* **Komponenta:** Frontend / Autentizace / Reset hesla
* **Závažnost (Severity):** High (Uživatel po obdržení resetovacího odkazu nemůže dokončit změnu zapomenutého hesla)
* **Priorita (Priority):** High (Závažná funkční překážka v klíčovém bezpečnostním procesu obnovy přístupu)
* **Reprodukovatelnost:** Vždy (100 %)
* **Vázané User Stories:** 
  - [`US-05: Dokončení změny hesla pomocí tokenu`](požadavky_ust_podle_src.md#us-05-dokončení-změny-hesla-pomocí-tokenu)
* **Související Test Casy:** 
  - `TC-14-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py))
  - `TC-16-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py))
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 1. 11. 2026
* **Ověření v prohlížeči:** Reprodukováno (24. 11. 2026)

---

#### 📝 Popis problému (Description)
Aplikace má funkční odeslání žádosti o reset zapomenutého hesla na `/forgot-password` (US-04). 
Pokud však uživatel otevře odkaz pro dokončení resetu hesla s tokenem (např. `/reset-password?token=XYZ&email=tester@kitner.cz`), klientská SPA aplikace vykreslí pouze prázdnou stránku (`<div data-testid="page_container">`) bez jakéhokoliv formuláře, vstupních polí pro nové heslo a potvrzení hesla, i bez tlačítka pro odeslání.

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Otevři v prohlížeči URL: `http://testovani.kitner.cz/reset-password?token=platny_token_123&email=tester@kitner.cz`.
2. Počkej na dokončení načtení sítě (`networkidle`).
3. Zkontroluj zobrazený obsah stránky.

---

#### ✅ Očekávané chování (Expected Result)
* Zobrazí se formulář pro nastavení nového hesla obsahující:
  - Vstupní pole pro nové heslo (`data-testid="password_input"`).
  - Vstupní pole pro kontrolní potvrzení hesla (`data-testid="password_again_input"`).
  - Odesílací tlačítko (`data-testid="submit_button"`).

---

#### ❌ Skutečné chování (Actual Result)
* Stránka je zcela prázdná, žádná vstupní pole ani formulář se nevykreslí.
* Test `TC-14-AUTH` selže na timeoutu při čekání na `get_by_test_id("password_input")`.

---

#### 💻 Technický důkaz (Failure Log)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-03_20261124_1322.png`
```text
> expect(reset_page.password_input).to_be_visible()
E AssertionError: Locator expected to be visible
E Call log:
E   - Expect "to_be_visible" with timeout 5000ms
E   - waiting for get_by_test_id("password_input")
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. Do Vue routeru implementovat komponentu formuláře nového hesla pro trasu `/reset-password`.
2. Propojit formulář s backendovým koncovým bodem pro uložení nového hesla.

---

### 🐞 BR-04 [ENR]: Chybná validace nepovinného IČO – prázdné pole způsobuje chybu „Neplatné IČO“ a blokuje zápis

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[Enrollment/Validation] Formulář nezávazné registrace kurzu nepovoluje odeslání bez IČO a hlásí „Neplatné IČO“`
* **Komponenta:** Frontend / Zápis na kurz / Validace formuláře
* **Závažnost (Severity):** Medium (Uživatel bez IČO – nepodnikající fyzická osoba – se nemůže přihlásit na kurz)
* **Priorita (Priority):** High (Blokuje zápis běžných studentů / soukromých zájemců bez živnostenského oprávnění)
* **Reprodukovatelnost:** Vždy (100 %)
* **Vázané User Stories:** 
  - [`US-11: Nezávazná registrace na běh kurzu`](požadavky_ust_podle_src.md#us-11-nezávazná-registrace-na-běh-kurzu-s-validací-ičo-a-telefonu) (AK-1, AK-3)
* **Související Test Casy:** 
  - `TC-28-ENR` (v [`tests/enrollment/test_enrollment.py`](../tests/enrollment/test_enrollment.py))
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 9. 11. 2026
* **Ověření v prohlížeči:** Reprodukováno (24. 11. 2026)

---

#### 📝 Popis problému (Description)
Dle akceptačního kritéria AK-3 v US-11 má být IČO nepovinným údajem: validace algoritmem kontrolního součtu modulo 11 má proběhnout **pouze tehdy, pokud uživatel IČO zadá**.
V aplikaci však validační logika na klientské straně vyhodnocuje i prázdný řetězec v poli IČO jako neplatné IČO, zobrazí hlášku `Neplatné IČO` a zablokuje odeslání nezávazné registrace. Zákazník bez IČO tak nemůže dokončit zápis.

---

#### ⚙️ Předpoklady (Preconditions)
1. Přihlášený uživatel v roli **Zákazník** (`tester@kitner.cz` / `TajneHeslo123`).
2. Uživatel se nachází na objednávkovém formuláři volného běhu kurzu (např. `/courses/76/register`).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přejdi na formulář zápisu na kurz: `http://testovani.kitner.cz/courses/76/register`.
2. Do pole **Telefon** zadej platné telefonní číslo: `+420 777 123 456`.
3. Pole **IČO** ponech zcela prázdné.
4. Klikni na tlačítko **„Nezávazná registrace“** (`data-testid="registration_link"`).

---

#### ✅ Očekávané chování (Expected Result)
* Protože IČO je nepovinné, formulář projde validací.
* Objednávka je úspěšně odeslána a vytvořen zápis studenta.
* Zákazník je přesměrován do sekce `http://testovani.kitner.cz/my-courses`.

---

#### ❌ Skutečné chování (Actual Result)
* Formulář se neodešle a zůstává na adrese `/courses/76/register`.
* U pole IČO se zobrazí červená chybová hláška **„Neplatné IČO“**.

---

#### 💻 Technický důkaz (Failure Log)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-04_20261124_1322.png`
```text
> expect(page).to_have_url(my_courses_page.URL)
E AssertionError: Page URL expected to be 'http://testovani.kitner.cz/my-courses'
E Actual value: http://testovani.kitner.cz/courses/76/register
E Call log:
E   - Expect "to_have_url" with timeout 5000ms
E     14 × unexpected value "http://testovani.kitner.cz/courses/76/register"
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
V klientské validační funkci upravit podmínku tak, aby se validace kontrolního součtu modulo 11 spouštěla pouze v případě neprázdné hodnoty:
```javascript
if (ico && ico.trim() !== "") {
    // spustit validaci modulo 11
}
```

---

### 🐞 BR-05 [AUTH]: Chybějící klientské rozhraní pro ověření e-mailu (/overeni-emailu a /email/verify)

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[AUTH/Verification] Chybějící klientské rozhraní pro ověření e-mailu a znovuzaslání odkazu (/overeni-emailu a /email/verify)`
* **Komponenta:** Frontend / Autentizace / Ověření e-mailu
* **Závažnost (Severity):** High (Uživatel nemůže dokončit ověření e-mailové adresy ani si vyžádat nový ověřovací odkaz)
* **Priorita (Priority):** Medium (Chybí celá klientská funkcionalita požadovaná v US-06; přihlášení základních účtů je funkční)
* **Reprodukovatelnost:** Vždy (100 %)
* **Vázané User Stories:**
  - [`US-06: Ověření e-mailové adresy (Email Verification)`](požadavky_ust_podle_src.md#us-06-ověření-e-mailové-adresy-email-verification)
* **Související Test Casy:**
  - `TC-17-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py))
  - `TC-18-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py))
  - `TC-19-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py))
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 23. 11. 2026
* **Ověření v prohlížeči:** Reprodukováno (24. 11. 2026)

---

#### 📝 Popis problému (Description)
Aplikace vrací na adresách `/overeni-emailu?token=...` a `/email/verify` stavový kód HTTP `200`, ale klientská SPA aplikace vykreslí pouze prázdnou stránku (`<div data-testid="page_container">` s prázdným obsahem a `<title>Document</title>`). Chybí zde jakékoli zobrazení potvrzení o úspěšném ověření e-mailu, chybové hlášení při neplatném/expirovaném tokenu i rozhraní pro opětovné zaslání ověřovacího odkazu.

---

#### ⚙️ Předpoklady (Preconditions)
* Testovací prostředí `http://testovani.kitner.cz` je dostupné.

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Otevři v prohlížeči URL `http://testovani.kitner.cz/overeni-emailu?token=platny_verifikacni_token_123` (příp. s neplatným tokenem `neplatny_token_xyz`).
2. Otevři v prohlížeči URL `http://testovani.kitner.cz/email/verify`.
3. Počkej na dokončení načtení sítě (`networkidle`) a zkontroluj obsah stránky.

---

#### ✅ Očekávané chování (Expected Result)
* Na `/overeni-emailu?token=...` se zobrazí informace o úspěšném ověření e-mailu, nebo chybová hláška o neplatném či expirovaném odkazu (dle platnosti tokenu).
* Na `/email/verify` se zobrazí výzva k ověření e-mailu a ovládací prvek pro znovuzaslání ověřovacího e-mailu (s rate-limit ochranou).

---

#### ❌ Skutečné chování (Actual Result)
* Na všech třech kontrolovaných URL zůstává stránka zcela prázdná (prázdný `page_container` bez textu, hlášek i formuláře/tlačítka).

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* Uživatelé nemohou ověřit vlastnictví své e-mailové schránky ani si vyžádat nový odkaz, čímž není splněna žádná z částí `US-06`.

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-05_20261124_1322.png`
```text
URL: http://testovani.kitner.cz/overeni-emailu?token=platny_verifikacni_token_123 -> status: 200, TITLE: Document, TEXT: ""
URL: http://testovani.kitner.cz/overeni-emailu?token=neplatny_token_xyz -> status: 200, TITLE: Document, TEXT: ""
URL: http://testovani.kitner.cz/email/verify -> status: 200, TITLE: Document, TEXT: ""
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. Implementovat v routeru a komponentách frontendu zobrazení stavových zpráv pro `/overeni-emailu` (úspěch vs. neplatný/expirovaný token).
2. Implementovat UI komponentu na `/email/verify` s tlačítkem pro znovuzaslání ověřovacího e-mailu a napojením na backendový rate-limit endpoint.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* *23. 11. 2026:* Chyba potvrzena v testovacím prostředí (`TC-17-AUTH`, `TC-18-AUTH`, `TC-19-AUTH` označeny jako `@pytest.mark.xfail(..., strict=True)`). Čeká na opravu.

---

### 🐞 BR-06 [ENR]: Aplikace povolí duplicitní zápis stejného zákazníka na tentýž běh kurzu a navyšuje obsazenost kapacity

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[ENR/Backend] Aplikace povolí duplicitní zápis na tentýž běh kurzu a opakovaně zvyšuje obsazenost`
* **Komponenta:** Backend API / Frontend / Zápis na kurz (Enrollment)
* **Závažnost (Severity):** High (Porušení integrity dat obsazenosti běhu a duplicitní přihlášky bez ochrany)
* **Priorita (Priority):** High (Přímý dopad na klíčový byznysový proces zápisu a dostupnou kapacitu kurzů)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:** 
  - [`US-11: Zápis zákazníka na běh kurzu`](požadavky_ust_podle_src.md#us-11-zápis-zákazníka-na-běh-kurzu)
* **Související Test Casy:** 
  - `TC-52-ENR` (v [`tests/enrollment/test_enrollment.py`](../tests/enrollment/test_enrollment.py), testovací funkce `test_tc52_enr_duplicate_enrollment_same_iteration_rejected`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Zákazník, který je již zapsán na konkrétní běh kurzu, se může opakovaně zapsat na tentýž běh kurzu. Frontend ponechává tlačítko „Nezávazná registrace“ aktivní a backendový endpoint `POST /api/courses/enroll/<iteration_id>` nekontroluje existenci vazby `(user_id, course_iteration_id)` — místo odmítnutí vrátí HTTP `200 OK` (`{"message":"Successfully enrolled"}`) a pokaždé navýší obsazenou kapacitu běhu o `+1`.

---

#### ⚙️ Předpoklady (Preconditions)
1. V systému existuje přihlášený zákazník (např. nově registrovaný účet `verify.enr.202612011317@example.com`, heslo `TajneHeslo123`).
2. Na kurzu `http://testovani.kitner.cz/courses/1` existuje volný běh (např. `iteration_id = 1503`, výchozí `Kapacita: 0/12`).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se jako zákazník a otevři detail kurzu `http://testovani.kitner.cz/courses/1`.
2. U volného běhu (`iteration_id = 1503`, `Kapacita: 0/12`) klikni na „Nezávazná registrace“ (`/courses/1503/register`).
3. Vyplň platný telefon `777123456` a platné IČO `25596641` a formulář odešli (1. zápis → kapacita vzroste na `1/12`).
4. Vrať se na detail kurzu `http://testovani.kitner.cz/courses/1`, znovu klikni na „Nezávazná registrace“ u téhož běhu (`1503`) a formulář odešli podruhé se stejnými údaji.
5. Zkontroluj síťovou odpověď `POST /api/courses/enroll/1503`, reakci UI a obsazenost běhu na detailu kurzu.

---

#### ✅ Očekávané chování (Expected Result)
* Systém odmítne duplicitní zápis stejného zákazníka na tentýž běh kurzu (např. HTTP `409 Conflict` nebo `422 Unprocessable Content`).
* Uživateli se zobrazí srozumitelná informace, že je na tento běh již přihlášen (případně se mu tlačítko registrace u daného běhu vůbec nenabízí).
* Obsazenost běhu (`Kapacita`) se nezvýší podruhé (zůstane `1/12`).

---

#### ❌ Skutečné chování (Actual Result)
* `POST http://testovani.kitner.cz/api/courses/enroll/1503` vrátí při druhém pokusu HTTP `200 OK` s JSON tělem `{"message":"Successfully enrolled"}`.
* Zobrazí se úspěšný alert `proběhla úspěšná registrace.` a uživatel je přesměrován na `/my-courses` bez jakékoliv chybové hlášky.
* Na detailu kurzu `/courses/1` se obsazenost běhu `1503` zvýší z `1/12` na `2/12`.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Jeden zákazník může nechtěně i úmyslně (DoS na kapacitu) vyčerpat všechna volná místa v běhu kurzu opakovaným zápisem a zablokovat ostatní zájemce.
* **Bezpečnostní klasifikace:** Business Logic Flaw / nedostatečná integrita dat na backendu.
* **Dopad na testování:** Blokuje přechod automatizovaného testu `TC-52-ENR` (označen `@pytest.mark.xfail(strict=True)`).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-06_20261201_1321.png`
* **Síťový log z prohlížeče:**

```text
POST http://testovani.kitner.cz/api/courses/enroll/1503 -> 200 OK
Response JSON: {"message":"Successfully enrolled"}
Detail /courses/1 (iteration 1503, 4. 12. 2063): Kapacita: 0/12 -> 1/12 -> 2/12
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Backend API & Databáze:**  
   Přidat unikátní index `UNIQUE(user_id, course_iteration_id)` v pivot tabulce zápisů a před vložením kontrolovat existenci zápisu; při duplicitě vrátit HTTP `409 Conflict` s českou hláškou (např. *„Na tento termín kurzu jste již přihlášen.“*).
2. **Frontend (Detail kurzu / EnrollmentPage):**  
   U již zapsaného běhu zobrazit stav *„Již jste přihlášen“* místo tlačítka *„Nezávazná registrace“* a při HTTP `409` zobrazit chybovou hlášku ve formuláři.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-07 [ENR]: Lektor má v navigaci položku „Moje kurzy“ a přímý přístup na /my-courses

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[ENR/RBAC] Lektor má v horní navigaci zobrazenu položku „Moje kurzy“ a přístup na /my-courses`
* **Komponenta:** Frontend / Routing / Autorizace (RBAC) / Backend API
* **Závažnost (Severity):** High (OWASP A01:2021 – Broken Access Control: vystavení zákaznické sekce roli Lektor)
* **Priorita (Priority):** Medium (Porušení RBAC bez úniku cizích dat – API vrací prázdné pole `[]`)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:** 
  - [`US-12: Přehled zapsaných kurzů (Moje kurzy)`](požadavky_ust_podle_src.md#us-12-přehled-zapsaných-kurzů-moje-kurzy)
  - [`US-18: Řízení přístupu na základě rolí (RBAC)`](požadavky_ust_podle_src.md#us-18-řízení-přístupu-na-základě-rolí-rbac)
* **Související Test Casy:** 
  - `TC-53-ENR` (v [`tests/enrollment/test_enrollment.py`](../tests/enrollment/test_enrollment.py), testovací funkce `test_tc53_enr_lecturer_cannot_access_my_courses`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Sekce „Moje kurzy“ (`/my-courses`) má být dle `US-12 AK-1` přístupná z navigace výhradně přihlášeným uživatelům v roli **Zákazník (Customer)**. Přihlášenému **Lektorovi (`role_id: 2`)** se však v horní navigaci odkaz „Moje kurzy“ zobrazuje a po kliknutí (nebo přímém zadání URL `/my-courses`) se bez přesměrování či chyby oprávnění načte zákaznická stránka „Mé zapsané kurzy“.

---

#### ⚙️ Předpoklady (Preconditions)
1. V systému existuje aktivní uživatelský účet v roli **Lektor**:
   - **E-mail:** `lector@lector.com`
   - **Heslo:** `lector@lector.com`

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Otevři `http://testovani.kitner.cz/login` a přihlas se jako Lektor (`lector@lector.com` / `lector@lector.com`).
2. Zkontroluj položky v horní navigační liště.
3. Klikni na položku „Moje kurzy“ (nebo zadej přímo URL `http://testovani.kitner.cz/my-courses`).
4. Zkontroluj výslednou URL, HTTP status volání `GET /api/courses/my` a zobrazený obsah stránky.

---

#### ✅ Očekávané chování (Expected Result)
* Horní navigace pro roli Lektor nezobrazuje odkaz „Moje kurzy“.
* Přímý pokus lektora otevřít `/my-courses` je zablokován přesměrováním (např. na `/courses` nebo `/home`) nebo chybou oprávnění `403 Forbidden`.
* Zákaznická sekce „Mé zapsané kurzy“ se lektorovi nevykreslí.

---

#### ❌ Skutečné chování (Actual Result)
* Horní navigace zobrazuje lektorovi viditelný odkaz „Moje kurzy“ (`http://testovani.kitner.cz/my-courses`).
* Po otevření `/my-courses` zůstane URL `http://testovani.kitner.cz/my-courses`, `GET /api/courses/my` vrátí HTTP `200 OK` (`[]`) a na stránce se vykreslí nadpis `h1` „Mé zapsané kurzy“.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Matoucí rozhraní pro lektory (zobrazuje se prázdná zákaznická sekce, kterou lektor nemůže používat) a nekonzistentní prosazování rolí.
* **Bezpečnostní klasifikace:** OWASP Top 10:2021 – A01 (Broken Access Control).
* **Dopad na testování:** Blokuje přechod automatizovaného testu `TC-53-ENR` (označen `@pytest.mark.xfail(strict=True)`).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-07_20261201_1321.png`
* **Síťový log z prohlížeče:**

```text
GET http://testovani.kitner.cz/api/user -> 200 OK {"id":6,"email":"lector@lector.com","role_id":2,...}
GET http://testovani.kitner.cz/api/courses/my -> 200 OK []
Final URL: http://testovani.kitner.cz/my-courses (Rendered H1: "Mé zapsané kurzy")
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (Navbar & Router Guard):**  
   Skrýt odkaz „Moje kurzy“ pro roli Lektor (`role_id !== 1`) a přidat route guard na `/my-courses`, který lektora přesměruje na `/courses`.
2. **Backend API:**  
   Na endpointu `GET /api/courses/my` vynutit middleware pro roli Customer a pro lektora vracet HTTP `403 Forbidden`.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-08 [ENR]: Přehled „Moje kurzy“ i API /api/courses/my skryjí další zapsané běhy téhož kurzu

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[ENR/Backend] GET /api/courses/my a sekce „Moje kurzy“ zobrazují pouze 1 běh téhož kurzu`
* **Komponenta:** Backend API / Frontend (Moje kurzy)
* **Závažnost (Severity):** High (Zákazník nevidí svůj reálně zapsaný běh kurzu a jeho organizační údaje bez workaroundu)
* **Priorita (Priority):** High (Závažná funkční chyba v přehledu zakoupených/zapsaných termínů zákazníka)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:** 
  - [`US-12: Přehled zapsaných kurzů (Moje kurzy)`](požadavky_ust_podle_src.md#us-12-přehled-zapsaných-kurzů-moje-kurzy)
* **Související Test Casy:** 
  - `TC-54-ENR` (v [`tests/enrollment/test_enrollment.py`](../tests/enrollment/test_enrollment.py), testovací funkce `test_tc54_enr_my_courses_displays_all_enrolled_iterations_of_same_course`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Pokud se zákazník zapíše na dva různé běhy (termíny) téhož kurzu, backendový endpoint `GET /api/courses/my` vrátí pouze jeden záznam (první zapsaný běh) a druhý zapsaný běh je v odpovědi API i v uživatelském rozhraní sekce „Moje kurzy“ (`/my-courses`) zcela skryt.

---

#### ⚙️ Předpoklady (Preconditions)
1. V systému existuje přihlášený zákazník (např. `verify.enr.202612011317@example.com`, heslo `TajneHeslo123`).
2. Na kurzu `http://testovani.kitner.cz/courses/1` („Jak ovládat GIT“) existují alespoň dva různé volné běhy (např. `iteration_id = 1503` s termínem `4. 12. 2063` a `iteration_id = 1504` s termínem `9. 6. 2052`).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se jako zákazník a otevři detail kurzu `http://testovani.kitner.cz/courses/1`.
2. Zapiš se na první volný běh (`iteration_id = 1503`, `4. 12. 2063`) s telefonem `777123456` a IČO `25596641`.
3. Vrať se na `http://testovani.kitner.cz/courses/1` a zapiš se na druhý odlišný volný běh téhož kurzu (`iteration_id = 1504`, `9. 6. 2052`) se stejnými údaji.
4. Otevři sekci „Moje kurzy“ (`http://testovani.kitner.cz/my-courses`) a zkontroluj odpověď `GET /api/courses/my` i vykreslené karty.

---

#### ✅ Očekávané chování (Expected Result)
* Endpoint `GET /api/courses/my` vrátí oba zapsané běhy (`iteration_id = 1503` i `iteration_id = 1504`).
* Sekce „Moje kurzy“ zobrazí oba zapsané běhy s jejich odlišnými termíny (`4. 12. 2063` a `9. 6. 2052`), žádný zapsaný běh není skryt ani sloučen.

---

#### ❌ Skutečné chování (Actual Result)
* Oba zápisy (`POST /api/courses/enroll/1503` i `POST /api/courses/enroll/1504`) proběhly s HTTP `200 OK`.
* `GET http://testovani.kitner.cz/api/courses/my` však vrátí pole obsahující **pouze 1 objekt** (`iteration.id = 1503`, `4. 12. 2063`), zatímco běh `1504` (`9. 6. 2052`) zcela chybí.
* V UI `/my-courses` je vykreslena pouze 1 karta kurzu.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Zákazník zapsaný na více termínů téhož kurzu ztrácí přehled o svém druhém termínu (datum, čas, místo konání), což vede k dotazům na podporu nebo zmeškání výuky.
* **Bezpečnostní klasifikace:** N/A (funkční / datová chyba agregace na backendu).
* **Dopad na testování:** Blokuje přechod automatizovaného testu `TC-54-ENR` (označen `@pytest.mark.xfail(strict=True)`).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-08_20261201_1321.png`
* **Síťový log z prohlížeče:**

```text
POST /api/courses/enroll/1503 -> 200 OK
POST /api/courses/enroll/1504 -> 200 OK
GET  /api/courses/my -> 200 OK (length = 1):
[{"course":{"id":1,"name":"Jak ovládat GIT",...},"iteration":{"id":1503,"course_id":1,"time_from":"2063-12-04 00:00:00",...}}]
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Backend API (`GET /api/courses/my`):**  
   Dotazovat zapsané záznamy podle `course_iteration_id` (iterací z pivot tabulky) namísto deduplikace/seskupení podle `course_id`, aby se pro každý zapsaný běh vrátil samostatný záznam.
2. **Frontend (`MyCoursesPage`):**  
   Použít `iteration.id` jako unikátní `:key` při vykreslování karet v seznamu `v-for` / `.map()`.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-09 [LEC]: Chybějící informační zpráva prázdného stavu (Empty State) na stránce seznamu účastníků

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[LEC/UI] Stránka /courses/:id/participants bez zapsaných studentů nezobrazuje Empty State hlášku`
* **Komponenta:** Frontend / UI (Seznam účastníků)
* **Závažnost (Severity):** Low (UX a informační nedostatek bez blokace funkčnosti či ztráty dat)
* **Priorita (Priority):** Low (Drobná UX úprava zařaditelná do backlogu)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:** 
  - [`US-15: Zobrazení seznamu přihlášených účastníků kurzu`](požadavky_ust_podle_src.md#us-15-zobrazení-seznamu-přihlášených-účastníků-kurzu)
* **Související Test Casy:** 
  - `TC-55-LEC` (v [`tests/lecturer/test_lecturer.py`](../tests/lecturer/test_lecturer.py), testovací funkce `test_tc55_lec_empty_participants_list_state`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Pokud lektor otevře seznam přihlášených účastníků u běhu kurzu, na který se zatím nepřihlásil žádný student (`Kapacita: 0/12`), zobrazí se pouze nadpis „Seznam přihlášených“ a hlavička tabulky s prázdným tělem `<tbody></tbody>`. Stránka nezobrazuje žádnou srozumitelnou informační zprávu prázdného stavu (Empty State) dle `US-15 AK-4`.

---

#### ⚙️ Předpoklady (Preconditions)
1. V systému existuje přihlášený uživatel v roli **Lektor**:
   - **E-mail:** `lector@lector.com`
   - **Heslo:** `lector@lector.com`
2. Na kurzu `http://testovani.kitner.cz/courses/1` existuje vypsaný běh s `0` přihlášenými účastníky (např. `iteration_id = 1502`, `Kapacita: 0/12`).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se na `http://testovani.kitner.cz/login` jako Lektor (`lector@lector.com` / `lector@lector.com`).
2. Otevři detail kurzu `http://testovani.kitner.cz/courses/1`.
3. Najdi běh s obsazeností `Kapacita: 0/12` (`iteration_id = 1502`) a klikni u něj na tlačítko „Přihlášení“ (`/courses/1502/participants`).
4. Zkontroluj vykreslený obsah stránky a tabulky.

---

#### ✅ Očekávané chování (Expected Result)
* Stránka zobrazí srozumitelnou informační zprávu prázdného stavu (např. *„Na tento běh kurzu se zatím nepřihlásil žádný účastník.“*).
* Layout stránky zůstane korektní bez prázdných/rozbitých řádků.

---

#### ❌ Skutečné chování (Actual Result)
* `GET http://testovani.kitner.cz/api/courses/iterations/1502/enrolled` vrátí HTTP `200 OK` s prázdným polem `[]`.
* Stránka vykreslí pouze nadpis „Seznam přihlášených“ a hlavičku tabulky (`JMÉNO`, `EMAIL`, `TELEFON`, `IČO`) s prázdným `<tbody></tbody>` bez jakékoliv informační hlášky.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Lektor na první pohled nepozná, zda na běh skutečně nikdo není přihlášen, nebo zda selhalo načtení dat.
* **Bezpečnostní klasifikace:** N/A (UX vada).
* **Dopad na testování:** Blokuje přechod automatizovaného testu `TC-55-LEC` (označen `@pytest.mark.xfail(strict=True)`).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-09_20261201_1324.png`
* **Síťový log z prohlížeče:**

```text
GET http://testovani.kitner.cz/api/courses/iterations/1502/enrolled -> 200 OK []
DOM: <h1>Seznam přihlášených</h1> + <table><thead>...</thead><tbody></tbody></table> (žádná empty-state zpráva)
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (komponenta seznamu účastníků):**  
   Při `participants.length === 0` vykreslit podmíněný blok s textem *„Na tento běh kurzu se zatím nepřihlásil žádný účastník.“* (a atributem `data-testid="participants_empty_state"`).

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-10 [PRF]: Formulář profilu při prázdném jménu ignoruje chybu API (HTTP 422) a tiše přesměruje na /home

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[PRF/Validace] Formulář /profile při prázdném jménu ignoruje HTTP 422 a tiše přesměruje na /home`
* **Komponenta:** Frontend / Validace / Profil
* **Závažnost (Severity):** Medium (Chybějící klientská validace povinného pole a tiché zahození chyby 422)
* **Priorita (Priority):** Medium (Běžná validační vada s workaroundem – uživatel dostává zavádějící zpětnou vazbu)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:** 
  - [`US-17: Úprava uživatelského profilu`](požadavky_ust_podle_src.md#us-17-úprava-uživatelského-profilu)
* **Související Test Casy:** 
  - `TC-56-PRF` (v [`tests/profile/test_profile.py`](../tests/profile/test_profile.py), testovací funkce `test_tc56_prf_required_name_email_and_email_format_validation[empty-name]`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Při pokusu o uložení profilu (`/profile`) s vymazaným povinným polem „Uživatelské jméno“ (a platným e-mailem, telefonem i IČO) odešle frontend požadavek `POST /api/users/edit`. Backend správně vrátí HTTP `422 Unprocessable Content` (`"The name field is required."`), ale frontend chybovou odpověď ignoruje, nezobrazí žádnou validační hlášku a uživatele tiše přesměruje na `/home`.

---

#### ⚙️ Předpoklady (Preconditions)
1. V systému existuje přihlášený uživatel (např. `verify.enr.202612011317@example.com`, heslo `TajneHeslo123`, jméno `Verify Enr`).
2. Uživatel má v profilu platný e-mail, telefon (`777123456`) a platné IČO (`25596641`).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se a otevři stránku úpravy profilu `http://testovani.kitner.cz/profile`.
2. Vymaž hodnotu v poli „Uživatelské jméno“ na prázdný řetězec (`""`).
3. Ponech platný e-mail, telefon i IČO a klikni na tlačítko „Uložit“.
4. Zkontroluj síťový požadavek `POST /api/users/edit`, konzoli a výslednou stránku.

---

#### ✅ Očekávané chování (Expected Result)
* Formulář se neuloží a uživatel zůstane na stránce `/profile`.
* U pole „Uživatelské jméno“ se zobrazí srozumitelná validační chyba o povinnosti pole.
* Nedojde k přesměrování na `/home`.

---

#### ❌ Skutečné chování (Actual Result)
* `POST http://testovani.kitner.cz/api/users/edit` vrátí HTTP `422 Unprocessable Content` s tělem `{"message":"The name field is required.","errors":{"name":["The name field is required."]}}`.
* Frontend chybu `422` nezpracuje, nezobrazí žádnou validační chybu a tiše přesměruje uživatele na `http://testovani.kitner.cz/home`.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Uživatel je přesměrován stejně jako při úspěšném uložení a nemá žádnou zpětnou vazbu, že jeho akce selhala (porušení `US-17 AK-2` i `US-25 AK-2`).
* **Bezpečnostní klasifikace:** N/A (validační / UX chyba).
* **Dopad na testování:** Blokuje scénář `empty-name` v automatizovaném testu `TC-56-PRF` (označen `@pytest.mark.xfail(strict=True)`).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-10_20261201_1324.png`
* **Síťový a konzolový log z prohlížeče:**

```text
POST http://testovani.kitner.cz/api/users/edit -> 422 Unprocessable Content
Response JSON: {"message":"The name field is required.","errors":{"name":["The name field is required."]}}
Console: Failed to load resource: the server responded with a status of 422 (Unprocessable Content)
Final URL: http://testovani.kitner.cz/home (bez validační hlášky)
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (komponenta `/profile`):**  
   Přidat klientskou validaci neprázdnosti pole `name` před odesláním a v handleru `POST /api/users/edit` provést přesměrování na `/home` výhradně při úspěšné odpovědi `2xx`; při `422` zobrazit chyby z `response.data.errors` u příslušných polí.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-11 [SEC]: Přihlášený uživatel není přesměrován z autentizačních stránek (/login, /register, /forgot-password, /password-reset) na /home

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[SEC/Routing] Chybějící guest guard – přihlášený uživatel zůstává na /login, /register, /forgot-password a /password-reset`
* **Komponenta:** Frontend / Routing / Autentizace
* **Závažnost (Severity):** Medium (Chybějící směrování již přihlášeného uživatele mimo autentizační formuláře dle US-18 AK-7)
* **Priorita (Priority):** Medium (Plánovaná oprava v rámci autentizačních route guardů)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:** 
  - [`US-18: Řízení přístupu na základě rolí (RBAC)`](požadavky_ust_podle_src.md#us-18-řízení-přístupu-na-základě-rolí-rbac)
* **Související Test Casy:** 
  - `TC-57-SEC` (v [`tests/security/test_security.py`](../tests/security/test_security.py), testovací funkce `test_tc57_sec_authenticated_user_redirected_from_auth_pages`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Již přihlášený uživatel (Customer i Lecturer) má být dle `US-18 AK-7` při pokusu otevřít autentizační stránky (`/login`, `/register`, `/forgot-password`, `/password-reset/:token`) automaticky přesměrován na domovskou stránku `/home`. Aplikace však žádný guest guard neprovádí a přihlášenému uživateli vykreslí samotné autentizační formuláře i při aktivní session.

---

#### ⚙️ Předpoklady (Preconditions)
1. Uživatel je již přihlášen v aplikaci (např. Customer `tester@kitner.cz`, heslo `TajneHeslo123`, v navigaci je viditelné tlačítko „Odhlásit se“).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se na `http://testovani.kitner.cz/login` jako Customer (`tester@kitner.cz` / `TajneHeslo123`).
2. V adresním řádku postupně otevři:
   - `http://testovani.kitner.cz/login`
   - `http://testovani.kitner.cz/register`
   - `http://testovani.kitner.cz/forgot-password`
   - `http://testovani.kitner.cz/password-reset/test-token`
3. U každé stránky zkontroluj výslednou URL, zobrazený formulář a stav přihlášení v horní navigaci.

---

#### ✅ Očekávané chování (Expected Result)
* Při otevření každé ze čtyř autentizačních URL je již přihlášený uživatel automaticky přesměrován na `http://testovani.kitner.cz/home`.
* Autentizační formuláře se přihlášenému uživateli nezobrazí a sezení zůstává aktivní.

---

#### ❌ Skutečné chování (Actual Result)
* Ani na jedné ze 4 URL nedojde k přesměrování na `/home` — prohlížeč zůstane na zadané autentizační URL (`200 OK`, `GET /api/user` vrací `200 OK`).
* Vykreslí se příslušný autentizační formulář (`Přihlášení`, `Registrace`, `Zapoměli jste své heslo?`, `Zadejte své nové heslo`) současně s aktivní přihlášenou navigací (`Odhlásit se`).

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Nekonzistentní UX a riziko nechtěného přepsání či zmatení aktivní uživatelské session při návratu tlačítkem Zpět nebo přes záložku `/login`.
* **Bezpečnostní klasifikace:** OWASP Top 10:2021 – A07 (Identification and Authentication Failures – nedostatečná správa autentizačních tras).
* **Dopad na testování:** Blokuje všech 4 parametrizovaných běhů testu `TC-57-SEC` (označeno `@pytest.mark.xfail(strict=True)`).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-11_20261201_1316.png`
* **Pozorování v prohlížeči:**

```text
GET /api/user -> 200 OK (aktivní session, v navigaci viditelné "Odhlásit se")
/login -> zůstává na /login, zobrazen formulář "Přihlášení"
/register -> zůstává na /register, zobrazen formulář "Registrace"
/forgot-password -> zůstává na /forgot-password, zobrazen formulář obnovy hesla
/password-reset/test-token -> zůstává na /password-reset/test-token, zobrazen formulář nového hesla
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (SPA Router):**  
   Přidat `guestOnly` guard pro trasy `/login`, `/register`, `/forgot-password` a `/password-reset/:token`, který po ověření aktivního uživatele provede přesměrování na `/home`.
2. **Backend (Laravel routes):**  
   U serverově obsluhovaných autentizačních tras použít middleware `guest` s přesměrováním na `/home`.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-12 [SEC]: Nechráněné servisní a údržbové endpointy (/clear-cache, /migrate) dostupné veřejně s únikem ladicích dat

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[SEC/Backend] Veřejně dostupné údržbové endpointy /clear-cache (200) a /migrate (500 + Sfdump)`
* **Komponenta:** Backend / Routing / Zabezpečení (Security Misconfiguration)
* **Závažnost (Severity):** Critical (OWASP A01:2021 Broken Access Control & A05:2021 Security Misconfiguration – veřejné spuštění údržbových operací a únik interního výpisu)
* **Priorita (Priority):** High (Kritická bezpečnostní zranitelnost vyžadující okamžitý hotfix)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:** 
  - [`US-18: Řízení přístupu na základě rolí (RBAC)`](požadavky_ust_podle_src.md#us-18-řízení-přístupu-na-základě-rolí-rbac)
* **Související Test Casy:** 
  - `TC-58-SEC` (v [`tests/security/test_security.py`](../tests/security/test_security.py), testovací funkce `test_tc58_sec_maintenance_endpoints_protected`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Servisní a údržbové endpointy aplikace nejsou chráněny proti přístupu neautorizovaných návštěvníků (Guest) ani běžných zákazníků (Customer). Veřejný `GET` požadavek na `/clear-cache` provede vyčištění cache a vrátí HTTP `200 OK` (`Cache cleared successfully`), zatímco `/migrate` spouští migrační trasu v `routes/web.php:19`, končí HTTP `500 Internal Server Error` a odhaluje diagnostický výstup Symfony VarDumper (`Sfdump`, `"migrated!" // routes/web.php:19`). Další cesty `/artisan/migrate` a `/optimize-clear` vracejí HTTP `200 OK` (SPA catch-all) místo `401/403/404`.

---

#### ⚙️ Předpoklady (Preconditions)
1. Aplikace běží na `http://testovani.kitner.cz`.
2. Uživatel je nepřihlášen (Guest) a následně přihlášen jako běžný Customer (`tester@kitner.cz` / `TajneHeslo123`).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Jako nepřihlášený návštěvník (Guest) otevři `http://testovani.kitner.cz/clear-cache` a zkontroluj HTTP status a obsah odpovědi.
2. Otevři `http://testovani.kitner.cz/migrate` a zkontroluj HTTP status a diagnostický výstup.
3. Otevři `http://testovani.kitner.cz/artisan/migrate` a `http://testovani.kitner.cz/optimize-clear`.
4. Přihlas se jako běžný Customer (`tester@kitner.cz` / `TajneHeslo123`) a znovu otevři `http://testovani.kitner.cz/clear-cache`.

---

#### ✅ Očekávané chování (Expected Result)
* Servisní a údržbové endpointy nejsou veřejně vystaveny nepřihlášeným návštěvníkům ani běžným zákazníkům — server požadavky odmítne s HTTP `401`, `403` nebo `404`.
* Nedochází ke spuštění migrací ani čištění cache a odpověď nevrací žádné interní technické ani ladicí výpisy (`Sfdump`, cesty ke zdrojovým souborům).

---

#### ❌ Skutečné chování (Actual Result)
* `GET /clear-cache` (Guest i Customer) vrací HTTP `200 OK` s textem `Cache cleared successfully`.
* `GET /migrate` vrací HTTP `500 Internal Server Error` s ladicím výpisem Symfony VarDumper (`Sfdump`) odhalujícím `"migrated!" // routes/web.php:19`.
* `GET /artisan/migrate` a `GET /optimize-clear` vracejí HTTP `200 OK` (SPA catch-all HTML šablona) místo `401/403/404`.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Kdokoliv z internetu může opakovaně mazat aplikační cache (výkonnostní DoS), spouštět databázové migrace a číst interní strukturu serveru.
* **Bezpečnostní klasifikace:** OWASP Top 10:2021 – A01 (Broken Access Control) a A05 (Security Misconfiguration).
* **Dopad na testování:** Blokuje všech 8 parametrizovaných běhů testu `TC-58-SEC` (označeno `@pytest.mark.xfail(strict=True)`).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-12_20261201_1316.png`
* **Doplňkový screenshot (`/migrate` 500 + Sfdump):** `docs/screenshots/verify_BR-12_migrate_20261201_1316.png`
* **Síťový log z prohlížeče:**

```text
GET http://testovani.kitner.cz/clear-cache (Guest & Customer) -> 200 OK ("Cache cleared successfully")
GET http://testovani.kitner.cz/migrate (Guest) -> 500 Internal Server Error (Symfony VarDumper Sfdump: "migrated!" // routes/web.php:19)
GET http://testovani.kitner.cz/artisan/migrate -> 200 OK (SPA catch-all)
GET http://testovani.kitner.cz/optimize-clear -> 200 OK (SPA catch-all)
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Backend (`routes/web.php`):**  
   Úplně odstranit veřejné webové routy `/clear-cache` a `/migrate` (včetně `dd("migrated!")`) a spouštět údržbové příkazy výhradně přes CLI (`php artisan ...`) v CI/CD pipeline.
2. **Server / Konfigurace:**  
   Vypnout debug výpisy v prostředí (`APP_DEBUG=false`), odstranit hlavičku `x-powered-by` a pro neexistující servisní trasy vracet korektní HTTP `404 Not Found`.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-13 [NAV]: Chybějící stránka 404 a zmizení horní navigace (včetně odkazu „Kitner“) na neexistující URL

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[NAV/Routing] Chybějící stránka 404 a zmizení horní navigace (včetně odkazu „Kitner“) na neexistující URL`
* **Komponenta:** Frontend / Routing / UI (Navigace)
* **Závažnost (Severity):** Medium (Uživatel zůstává na prázdné bílé stránce bez vysvětlení a bez možnosti návratu do aplikace)
* **Priorita (Priority):** Medium (Snižuje použitelnost a spolehlivost navigace při překlepu v URL nebo neplatném odkazu)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:** 
  - [`US-23: Ošetření neexistující adresy (stránka 404)`](požadavky_ust_podle_src.md#us-23-ošetření-neexistující-adresy-stránka-404)
  - [`US-20: Externí odkaz „Kitner“ v horní navigaci`](požadavky_ust_podle_src.md#us-20-externí-odkaz-kitner-v-horní-navigaci)
* **Související Test Casy:** 
  - `TC-65-NAV` (v [`tests/navigation/test_navigation.py`](../tests/navigation/test_navigation.py), testovací funkce `test_tc65_nav_not_found_page_and_return_to_catalog`)
  - `TC-60-NAV` (v [`tests/navigation/test_navigation.py`](../tests/navigation/test_navigation.py), testovací funkce `test_tc60_nav_kitner_link_stability_in_error_and_session_states`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chrome / Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Při přechodu na neexistující URL adresu (např. `/neexistujici-stranka-kitner`) klientský router nevykreslí chybovou stránku `404 Not Found` ani návratový odkaz zpět do katalogu kurzů. Místo toho zobrazí zcela prázdnou bílou stránku (`page_container` bez obsahu) a současně zmizí i celá horní navigační lišta včetně externího odkazu „Kitner“.

---

#### ⚙️ Předpoklady (Preconditions)
1. Uživatel je v odhlášeném nebo přihlášeném stavu a má přístup k aplikaci `http://testovani.kitner.cz`.

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Otevři v prohlížeči neexistující adresu: `http://testovani.kitner.cz/neexistujici-stranka-kitner`.
2. Vyčkej na dokončení načtení stránky.
3. Zkontroluj zobrazený obsah stránky, horní navigační lištu a titulek záložky prohlížeče.

---

#### ✅ Očekávané chování (Expected Result)
* Aplikace zobrazí srozumitelnou chybovou stránku **404** (informace, že požadovaná stránka nebyla nalezena).
* Na stránce je k dispozici funkční návratový odkaz zpět do katalogu kurzů (`/courses`) a horní navigační lišta (včetně odkazu „Kitner“) zůstává viditelná a použitelná.

---

#### ❌ Skutečné chování (Actual Result)
* Stránka se vykreslí jako zcela prázdná bílá plocha (`RootWebArea "Document"` neobsahuje žádné podřízené prvky).
* Horní navigace i odkaz „Kitner“ úplně zmizely.
* Chybí jakákoliv hláška 404 i odkaz pro návrat do aplikace; titulek záložky se změní na výchozí `"Document"`.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Uživatel při překlepu v URL nebo kliknutí na zastaralý odkaz narazí na prázdnou bílou obrazovku bez možnosti návratu, což působí jako výpadek portálu a vede k opuštění stránky.
* **Dopad na testování:** Blokuje úspěšný průchod `TC-60-NAV` a `TC-65-NAV` (označeny `@pytest.mark.xfail(strict=True)`).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-13_20261201_1416.png`
* **Pozorování v Chrome DevTools:**

```text
URL: http://testovani.kitner.cz/neexistujici-stranka-kitner
document.title: "Document"
DOM / A11y tree: RootWebArea "Document" (0 prvků, chybí navbar i odkaz Kitner, chybí text 404)
Console: [issue] Page layout may be unexpected due to Quirks Mode
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (SPA Router):**  
   Přidat catch-all fallback route (`path: '/:pathMatch(.*)*'`) směrující na dedikovanou komponentu `NotFoundPage` (404) v rámci hlavního layoutu se zachovanou horní navigací a tlačítkem „Zpět na přehled kurzů“.
2. **Backend (Laravel):**  
   Ověřit, že fallback route vrací hlavní SPA šablonu se správným HTML dokumentem a stavovým kódem 404 tam, kde je to vhodné.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-14 [NAV]: Nekonzistentní titulek záložky prohlížeče napříč stránkami místo jednotného „Testování“

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[NAV/UI] Nekonzistentní titulek záložky prohlížeče napříč stránkami místo jednotného „Testování“`
* **Komponenta:** Frontend / UI / Routing
* **Závažnost (Severity):** Low (Kosmetická a UX nekonzistence titulku záložky prohlížeče)
* **Priorita (Priority):** Low (Neblokuje byznysové procesy, vhodné k sjednocení v rámci údržby UI)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:** 
  - [`US-26: Jednotný titulek záložky prohlížeče`](požadavky_ust_podle_src.md#us-26-jednotný-titulek-záložky-prohlížeče)
* **Související Test Casy:** 
  - `TC-71-NAV` (v [`tests/navigation/test_navigation.py`](../tests/navigation/test_navigation.py), testovací funkce `test_tc71_nav_consistent_browser_tab_title_across_pages`)
  - `TC-72-NAV` (v [`tests/navigation/test_navigation.py`](../tests/navigation/test_navigation.py), testovací funkce `test_tc72_nav_tab_title_consistency_after_reload_and_errors`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chrome / Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Aplikace nedodržuje požadavek `US-26` na jednotný a konzistentní titulek záložky prohlížeče `"Testování"` napříč všemi stránkami, po obnovení stránky (F5) i v chybových stavech. Jednotlivé stránky nastavují rozdílné titulky s nekonzistentní velikostí písmen a na neexistující URL se zobrazí výchozí `"Document"`.

---

#### ⚙️ Předpoklady (Preconditions)
1. Aplikace je dostupná na `http://testovani.kitner.cz`.

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Otevři postupně stránky `http://testovani.kitner.cz/courses`, `http://testovani.kitner.cz/login` a `http://testovani.kitner.cz/courses/1`.
2. Na každé stránce zkontroluj titulek záložky prohlížeče (`document.title`).
3. Na `/courses` obnov stránku (F5 / reload) a zkontroluj titulek znovu.
4. Otevři neexistující stránku `http://testovani.kitner.cz/neexistujici-stranka-kitner` a zkontroluj titulek.

---

#### ✅ Očekávané chování (Expected Result)
* Napříč všemi veřejnými i chráněnými stránkami, po obnovení stránky i v chybových stavech má záložka prohlížeče jednotný titulek `"Testování"` dle specifikace `US-26`.

---

#### ❌ Skutečné chování (Actual Result)
* Stránky nastavují odlišné titulky a navíc s nekonzistentní kapitalizací za pomlčkou:
  - `/courses` → `"Testování - Přehled kurzů"` (i po reloadu)
  - `/login` → `"Testování - přihlášení"`
  - `/courses/1` → `"Testování - detail kurzu"`
  - `/profile` → `"Testování - profil"`
  - `/home` → `"Testování - domovská stránka"`
  - `/neexistujici-stranka-kitner` → `"Document"`

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Nekonzistentní branding a zobrazení technického `"Document"` v záložce prohlížeče snižují profesionální dojem z portálu.
* **Dopad na testování:** Blokuje průchod `TC-71-NAV` a `TC-72-NAV` (označeny `@pytest.mark.xfail(strict=True)`).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-14_20261201_1416.png`
* **Naměřené hodnoty `document.title` v Chrome:**

```text
/courses                      -> "Testování - Přehled kurzů"
/login                        -> "Testování - přihlášení"
/courses/1                    -> "Testování - detail kurzu"
/courses (po reloadu)         -> "Testování - Přehled kurzů"
/profile                      -> "Testování - profil"
/home                         -> "Testování - domovská stránka"
/neexistujici-stranka-kitner  -> "Document"
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (Router / `index.html`):**  
   Nastavit výchozí `<title>Testování</title>` v hlavní HTML šabloně a sjednotit `router.afterEach` tak, aby `document.title` byl jednotně `"Testování"` (nebo sladit specifikaci US-26 s produktem a sjednotit kapitalizaci i fallback na 404).

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-15 [NAV]: Chybějící chybová zpráva při selhání načítání obsahu z API (GET HTTP 500 / síťová chyba)

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[NAV/ErrorHandling] Chybějící chybová zpráva při selhání načítání obsahu z API (GET HTTP 500 / síťová chyba)`
* **Komponenta:** Frontend / API komunikace / UX
* **Závažnost (Severity):** High (Uživatel při výpadku API vidí prázdnou stránku nebo dojde k tichému přesměrování bez vysvětlení)
* **Priorita (Priority):** Medium (Výrazně zhoršuje uživatelskou zkušenost a diagnostiku chyb při výpadku serveru)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:** 
  - [`US-25: Zpětná vazba a ošetření chyb při komunikaci se serverem`](požadavky_ust_podle_src.md#us-25-zpětná-vazba-a-ošetření-chyb-při-komunikaci-se-serverem)
  - [`US-22: Indikace načítání obsahu stránek`](požadavky_ust_podle_src.md#us-22-indikace-načítání-obsahu-stránek)
* **Související Test Casy:** 
  - `TC-64-NAV` (v [`tests/navigation/test_loading_and_errors.py`](../tests/navigation/test_loading_and_errors.py), testovací funkce `test_tc64_nav_loading_replaced_by_error_state_on_courses_api_failure`)
  - `TC-68-NAV` (v [`tests/navigation/test_loading_and_errors.py`](../tests/navigation/test_loading_and_errors.py), testovací funkce `test_tc68_nav_get_error_displays_user_friendly_message`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chrome / Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Pokud selže načítání dat ze serveru (`GET /api/courses`, detail kurzu nebo profil – např. HTTP `500 Internal Server Error` nebo výpadek sítě), indikátor `"Loading..."` sice zmizí, ale není nahrazen žádnou srozumitelnou chybovou zprávou pro uživatele. Katalog kurzů zůstane prázdný bez vysvětlení (uživatel neví, zda nejsou žádné kurzy, nebo zda došlo k chybě serveru), detail kurzu zobrazí prázdnou obrazovku a profil tiše přesměruje na `/courses`.

---

#### ⚙️ Předpoklady (Preconditions)
1. Uživatel má otevřený prohlížeč s aplikací `http://testovani.kitner.cz`.
2. Požadavek `GET /api/courses` vrací chybu serveru HTTP `500 Internal Server Error` (simulováno přes `initScript` / DevTools nebo `page.route()`).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Otevři v prohlížeči `http://testovani.kitner.cz/login` s nastaveným zachycením požadavku `GET /api/courses` na HTTP `500 Internal Server Error`.
2. Klikni v horní navigaci na odkaz `"Kurzy"` (SPA přechod na `/courses`).
3. Počkej na dokončení požadavku a zmizení indikátoru `"Loading..."`.
4. Zkontroluj zobrazený obsah v katalogu kurzů.

---

#### ✅ Očekávané chování (Expected Result)
* Indikátor `"Loading..."` je po selhání požadavku nahrazen jasnou a srozumitelnou chybovou zprávou v UI (např. *„Nepodařilo se načíst seznam kurzů. Zkuste to prosím později.“*).
* Uživatel není ponechán na prázdné stránce bez zpětné vazby ani tiše přesměrován bez vysvětlení.

---

#### ❌ Skutečné chování (Actual Result)
* Indikátor `"Loading..."` zmizí, ale v katalogu se nevykreslí žádný kurz ani žádná chybová zpráva – zůstane pouze nadpis `"Seznam kurzů"` a spodní patička `"Máte zájem o naše kurzy? Zaregistrujte se zde"`.
* Stejně tak u detailu kurzu při přerušení požadavku zůstane prázdná stránka a u `/profile` při HTTP 500 dojde k tichému přesměrování na `/courses` bez chybového hlášení.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Při dočasném výpadku backendu se katalog tváří jako prázdný (žádné kurzy v nabídce), což mate zákazníky a snižuje důvěryhodnost portálu.
* **Dopad na testování:** Blokuje průchod `TC-64-NAV` (chybová větev) a `TC-68-NAV` (označeny `@pytest.mark.xfail(strict=True)`).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-15_20261201_1416.png`
* **Konzolový log z živého ověření v Chrome:**

```text
[log] MOCKED_XHR_500: http://testovani.kitner.cz/api/courses
Výsledek UI: "Loading..." zmizelo, seznam kurzů je prázdný, v DOM chybí jakýkoliv chybový banner/alert.
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (datové komponenty / Axios interceptor):**  
   V `catch` větvích načítání dat (`CoursesPage`, `CourseDetailPage`, `ProfilePage`) nastavit reaktivní stav `error` a vykreslit jednotnou chybovou komponentu (např. `<div role="alert" data-testid="api_error_banner">...</div>`) s možností opakovat načtení.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-16 [NAV]: Falešný úspěch „proběhla úspěšná registrace“ při chybě POST /api/courses/enroll a tiché přesměrování formulářů při HTTP 500

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[NAV/ErrorHandling] Falešný úspěch „proběhla úspěšná registrace“ při chybě POST /api/courses/enroll a tiché přesměrování při HTTP 500`
* **Komponenta:** Frontend / Formuláře / API komunikace
* **Závažnost (Severity):** High (Uživatel je mylně informován o úspěšném zápisu na kurz a přesměrován, přestože požadavek na serveru selhal)
* **Priorita (Priority):** High (Kritický dopad na obchodní proces zápisu na kurzy – zákazník se domnívá, že je zapsán, ačkoli objednávka neexistuje)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:** 
  - [`US-25: Zpětná vazba a ošetření chyb při komunikaci se serverem`](požadavky_ust_podle_src.md#us-25-zpětná-vazba-a-ošetření-chyb-při-komunikaci-se-serverem)
  - [`US-11: Zápis zákazníka na běh kurzu`](požadavky_ust_podle_src.md#us-11-zápis-zákazníka-na-běh-kurzu)
* **Související Test Casy:** 
  - `TC-69-NAV` (v [`tests/navigation/test_loading_and_errors.py`](../tests/navigation/test_loading_and_errors.py), testovací funkce `test_tc69_nav_post_error_shows_error_without_false_success`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chrome / Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Při selhání odeslání formuláře zápisu na kurz (`POST /api/courses/enroll/:id` – např. HTTP `500 Internal Server Error`, HTTP `429` nebo přerušení sítě) frontend chybu ignoruje, zobrazí uživateli falešný dialog `window.alert("proběhla úspěšná registrace")` a přesměruje jej na `/my-courses`, ačkoliv zápis na serveru vůbec neproběhl. Obdobně formulář profilu (`POST /api/users/edit`) při HTTP `500` tiše přesměruje na `/home` bez zobrazení chyby *(souvisí s `BR-10` pro HTTP 422)*.

---

#### ⚙️ Předpoklady (Preconditions)
1. Existuje přihlášený zákaznický účet:
   - **E-mail:** `tester@kitner.cz`
   - **Heslo:** `TajneHeslo123`
2. Na kurzu `http://testovani.kitner.cz/courses/1` existuje běh s volnou kapacitou.
3. Požadavek `POST /api/courses/enroll/:id` vrací chybu serveru HTTP `500 Internal Server Error` (simulováno přes `initScript` / `page.route()`).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se jako zákazník (`tester@kitner.cz` / `TajneHeslo123`) na `http://testovani.kitner.cz/login`.
2. Otevři `http://testovani.kitner.cz/courses/1` a klikni na `"Nezávazná registrace"` u volného běhu (např. `/courses/1507/register`).
3. Nastav simulaci HTTP `500 Internal Server Error` pro `POST /api/courses/enroll/*`.
4. Vyplň IČO `27082440` a Telefon `777111222` a odešli formulář tlačítkem `"Nezávazná registrace"`.
5. Sleduj zobrazený dialog, konzoli a výslednou URL.

---

#### ✅ Očekávané chování (Expected Result)
* Uživatel zůstává na formuláři zápisu (`/courses/:id/register`), vyplněná data nejsou ztracena.
* Zobrazí se srozumitelná chybová zpráva o neúspěšném odeslání požadavku.
* **Nesmí** se zobrazit potvrzení o úspěšné registraci ani dojít k přesměrování na `/my-courses`.

---

#### ❌ Skutečné chování (Actual Result)
* I přes HTTP `500` z API aplikace vyvolá `window.alert("proběhla úspěšná registrace")` a zaloguje `Registered successfully`.
* Následně uživatele přesměruje na `http://testovani.kitner.cz/my-courses` bez zobrazení jakékoliv chybové hlášky.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Zákazník obdrží explicitní potvrzení, že je zapsán na kurz, ačkoli se objednávka neuložila – přímá ztráta zákazníků, reklamace a poškození důvěryhodnosti portálu.
* **Dopad na testování:** Blokuje průchod smoke testu `TC-69-NAV` (označen `@pytest.mark.xfail(strict=True)`).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-16_20261201_1416.png`
* **Konzolový log z živého ověření v Chrome:**

```text
[log] Registered successfully
[log] MOCKED_ENROLL_XHR_500: http://testovani.kitner.cz/api/courses/enroll/1507
[log] CAPTURED_ALERT: proběhla úspěšná registrace
Výsledná URL: http://testovani.kitner.cz/my-courses (bez chybové zprávy)
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (`EnrollmentPage` / `ProfilePage`):**  
   Spouštět potvrzení úspěchu a `router.push(...)` výhradně po úspěšném `await` / `.then()` s kontrolou stavového kódu `2xx`; v `.catch()` větvi zůstat na formuláři a zobrazit chybovou zprávu v DOM (bez volání `window.alert`).

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-17 [NAV]: Chybějící jednotná potvrzovací zpětná vazba v DOM po úspěšném uložení profilu a odeslání formulářů

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[NAV/UX] Chybějící jednotná potvrzovací zpětná vazba v DOM po úspěšném uložení profilu a odeslání formulářů`
* **Komponenta:** Frontend / UI / UX
* **Závažnost (Severity):** Medium (Uživatel nedostává v rozhraní potvrzení o uložení profilu či odeslání obnovy hesla; zápis na kurz používá nekonzistentní blokující `window.alert`)
* **Priorita (Priority):** Low (Funkcionalita uložení funguje, ale porušuje požadavek US-25 AK-3 na jednotnou zpětnou vazbu v UI)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:** 
  - [`US-25: Zpětná vazba a ošetření chyb při komunikaci se serverem`](požadavky_ust_podle_src.md#us-25-zpětná-vazba-a-ošetření-chyb-při-komunikaci-se-serverem)
  - [`US-17: Úprava uživatelského profilu`](požadavky_ust_podle_src.md#us-17-úprava-uživatelského-profilu)
* **Související Test Casy:** 
  - `TC-70-NAV` (v [`tests/navigation/test_loading_and_errors.py`](../tests/navigation/test_loading_and_errors.py), testovací funkce `test_tc70_nav_consistent_ui_feedback_after_successful_form_submissions`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chrome / Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Po úspěšném uložení formuláře v uživatelském profilu (`/profile`) je uživatel přesměrován na `/home`, aniž by se v DOM zobrazila jakákoliv potvrzovací zpráva (toast, banner nebo status alert) o tom, že změny byly úspěšně uloženy. Stejně tak formulář obnovy hesla (`/forgot-password`) neposkytuje v DOM jasnou potvrzovací zpětnou vazbu, zatímco zápis na kurz používá nativní blokující `window.alert()`. Zpětná vazba po úspěšných akcích tedy není jednotná ani spolehlivá.

---

#### ⚙️ Předpoklady (Preconditions)
1. Existuje přihlášený zákaznický účet:
   - **E-mail:** `tester@kitner.cz`
   - **Heslo:** `TajneHeslo123`

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se jako zákazník (`tester@kitner.cz` / `TajneHeslo123`) na `http://testovani.kitner.cz/login`.
2. Otevři stránku profilu `http://testovani.kitner.cz/profile`.
3. Klikni na tlačítko `"Uložit"`.
4. Sleduj výslednou stránku `/home` a vyhledej v DOM potvrzovací zprávu o uložení profilu.

---

#### ✅ Očekávané chování (Expected Result)
* Po úspěšném uložení profilu (i odeslání ostatních formulářů) aplikace zobrazí jednotnou, neblokující potvrzovací zprávu přímo v rozhraní DOM (např. toast/banner s textem *„Profil byl úspěšně aktualizován“*).

---

#### ❌ Skutečné chování (Actual Result)
* Aplikace okamžitě přesměruje na `http://testovani.kitner.cz/home`, kde je zobrazen pouze standardní pozdrav `"Vítej uživateli Test Tester!"` a horní navigace.
* V DOM se nezobrazí žádný toast, banner ani status alert potvrzující uložení profilu.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Uživatel si nemůže být jistý, zda se úprava profilu skutečně uložila (zvláště v kombinaci s `BR-10`, kdy i při chybě dojde ke stejnému přesměrování na `/home`).
* **Dopad na testování:** Blokuje průchod `TC-70-NAV` (označen `@pytest.mark.xfail(strict=True)`).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-17_20261201_1416.png`
* **Pozorování v Chrome DevTools:**

```text
Akce: Kliknutí na "Uložit" na http://testovani.kitner.cz/profile
Výsledná URL: http://testovani.kitner.cz/home
DOM obsah: Pouze navigace + "Vítej uživateli Test Tester!" (žádný toast / banner / status alert).
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (globální notifikační komponenta):**  
   Zavést jednotný toast/banner systém (např. v root layoutu s `role="status"` / `data-testid="toast_success"`), který nahradí `window.alert()` u zápisu a zobrazí potvrzení po uložení profilu i odeslání obnovy hesla.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*
