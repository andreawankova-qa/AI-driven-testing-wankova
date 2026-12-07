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
| [**BR-18**](#br-18-auth-registrace-přijme-neplatný-e-mail-bez-tld-např-janexample-a-založí-účet) | `AUTH` | Registrace přijme neplatný e-mail bez TLD (např. `jan@example`) a založí účet | **Medium** | **Medium** | US-01 | 🔴 Otevřeno |
| [**BR-19**](#br-19-auth-neošetřený-http-401419-ve-druhé-záložce-po-odhlášení--tiché-přesměrování-na-home-a-přihlášené-ui) | `AUTH / SEC` | Neošetřený HTTP 401/419 ve druhé záložce po odhlášení – tiché přesměrování na `/home` a přihlášené UI | **High** | **Medium** | US-03, US-18 | 🔴 Otevřeno |
| [**BR-20**](#br-20-auth-obnova-hesla-forgot-password-umožňuje-owasp-enumeraci-účtů-422-a-pro-existující-e-mail-padá-na-smtp-http-500) | `AUTH` | Obnova hesla `/forgot-password` umožňuje OWASP enumeraci účtů (422) a pro existující e-mail padá na SMTP HTTP 500 | **High** | **High** | US-04 | 🔴 Otevřeno |
| [**BR-21**](#br-21-crs-neexistující-id-kurzu-courses999999-a-běhu-účastníků-způsobí-pád-reactu-typeerror-a-bílou-stránku) | `CRS / LEC` | Neexistující ID kurzu (`/courses/999999`) a běhu účastníků způsobí pád Reactu (`TypeError`) a bílou stránku | **Medium** | **Medium** | US-09, US-15 | 🔴 Otevřeno |
| [**BR-22**](#br-22-enr-přímý-zápis-přes-url-na-plný-běh-i-souběžný-zápis-na-poslední-místo-překročí-maximální-kapacitu-kurzu) | `ENR / CRS` | Přímý zápis přes URL na plný běh i souběžný zápis na poslední místo překročí maximální kapacitu kurzu | **High** | **High** | US-10, US-11 | 🔴 Otevřeno |
| [**BR-23**](#br-23-enr-chyby-validace-telefonu-a-ičo-při-zápisu--256znakový-telefon-shodí-db-http-500-a-ičo-s-úvodní-nulou-vrací-http-422) | `ENR` | Chyby validace telefonu a IČO při zápisu – 256znakový telefon shodí DB (HTTP 500) a IČO s úvodní nulou vrací HTTP 422 | **High** | **High** | US-11 | 🔴 Otevřeno |
| [**BR-24**](#br-24-lec-formulář-tvorby-kurzu-coursescreate-nevaliduje-typ-souboru-ani-5-toleranci-poměru-stran-169) | `LEC` | Formulář tvorby kurzu (`/courses/create`) nevaliduje typ souboru ani 5% toleranci poměru stran 16:9 | **Medium** | **Medium** | US-13 | 🔴 Otevřeno |
| [**BR-25**](#br-25-lec-vypsání-běhu-kurzu-přijme-datum_konec--datum_zacatek-http-201-povolí-duplicitní-běh-a-ignoruje-422-u-mezerového-místa) | `LEC` | Vypsání běhu kurzu přijme `datum_konec < datum_zacatek` (HTTP 201), povolí duplicitní běh a ignoruje 422 u mezerového místa | **Medium** | **Medium** | US-14 | 🔴 Otevřeno |
| [**BR-26**](#br-26-prf-chybná-validace-profilu--nelze-vymazat-nepovinné-ičotelefon-telefon-akceptuje-písmena-a-e-mail-se-neořezává) | `PRF` | Chybná validace profilu – nelze vymazat nepovinné IČO/telefon, telefon akceptuje písmena a e-mail se neořezává | **Medium** | **Medium** | US-17 | 🔴 Otevřeno |
| [**BR-27**](#br-27-nav-mobilní-navigační-menu-se-po-kliknutí-na-položku-automaticky-nezavře-a-překrývá-obsah-stránky) | `NAV` | Mobilní navigační menu se po kliknutí na položku automaticky nezavře a překrývá obsah stránky | **Low** | **Low** | US-24 | 🔴 Otevřeno |
| [**BR-28**](#br-28-lec-chybějící-klientská-validace-vypsání-běhu-coursesidcreate-iteration-a-tiché-přesměrování-při-http-422) | `LEC` | Chybějící klientská validace vypsání běhu (`/courses/:id/create-iteration`) a tiché přesměrování při HTTP 422 | **Medium** | **Medium** | US-14 | 🔴 Otevřeno |
| [**BR-29**](#br-29-prf-race-condition-při-uložení-profilu-postdata-bez-await-před-navigatehome) | `PRF` | Race condition při uložení profilu – `postData()` bez `await` před `navigate('/home')` | **High** | **High** | US-17 | 🔴 Otevřeno |
| [**BR-30**](#br-30-lec-backend-post-apicourses-přijímá-nulovouzápornou-kapacitu-i-cenu-a-neomezuje-délku-textů) | `LEC` | Backend `POST /api/courses` přijímá nulovou/zápornou kapacitu i cenu a neomezuje délku textů | **Medium** | **Medium** | US-13 | 🔴 Otevřeno |
| [**BR-31**](#br-31-sec-chybějící-frontendová-ochrana-coursesidparticipants-pro-zákazníka-pád-reactu-typeerror-po-api-http-403) | `SEC` | Chybějící frontendová ochrana `/courses/:id/participants` pro Zákazníka → pád Reactu (`TypeError`) po API HTTP 403 | **Medium** | **Medium** | US-15, US-18 | 🔴 Otevřeno |
| [**BR-32**](#br-32-sec-chybějící-frontendová-ochrana-coursesidcreate-iteration-pro-zákazníka-a-coursesidregister-pro-lektora) | `SEC` | Chybějící frontendová ochrana `/courses/:id/create-iteration` pro Zákazníka a `/courses/:id/register` pro Lektora | **High** | **Medium** | US-11, US-14, US-18 | 🔴 Otevřeno |
| [**BR-33**](#br-33-sec-post-apicourses-ukládá-uploaded_file-do-veřejného-úložiště-public-bez-backendové-validace-mime-typu-a-přípony) | `SEC` | `POST /api/courses` ukládá `uploaded_file` do veřejného úložiště `public/` bez backendové validace MIME typu a přípony | **High** | **High** | US-13 | 🔴 Otevřeno |
| [**BR-34**](#br-34-prf-formulář-profilu-profile-přijme-a-uloží-neplatné-krátké-telefonní-číslo-123-bez-validační-chyby) | `PRF` | Formulář profilu (`/profile`) přijme a uloží neplatné krátké telefonní číslo (`123`) bez validační chyby | **Medium** | **Medium** | US-17 | 🔴 Otevřeno |
| [**BR-35**](#br-35-sec-chybějící-přesměrování-url-pro-nepřihlášeného-uživatele-guest-na-chráněných-trasách-v-appjsx) | `SEC` | Chybějící přesměrování URL pro nepřihlášeného uživatele (Guest) na chráněných trasách v `App.jsx` | **Medium** | **Medium** | US-18, US-03 | 🔴 Otevřeno |
| [**BR-36**](#br-36-crs-chybějící-textová-a-vizuální-indikace-plně-obsazeného-běhu-na-detailu-kurzu-coursesid) | `CRS` | Chybějící textová a vizuální indikace plně obsazeného běhu na detailu kurzu (`/courses/:id`) | **Low** | **Low** | US-10 | 🔴 Otevřeno |
| [**BR-37**](#br-37-enr-chybějící-informační-zpráva-prázdného-stavu-empty-state-na-stránce-moje-kurzy-my-courses) | `ENR` | Chybějící informační zpráva prázdného stavu (Empty State) na stránce „Moje kurzy“ (`/my-courses`) | **Low** | **Low** | US-12 | 🔴 Otevřeno |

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

![Screenshot BR-01 (verify_BR-01_20261124_1318.png)](screenshots/verify_BR-01_20261124_1318.png)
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

![Screenshot BR-02 (verify_BR-02_20261124_1322.png)](screenshots/verify_BR-02_20261124_1322.png)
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
  - `TC-14-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc14_auth_successful_password_reset_with_valid_token`)
  - `TC-15-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc15_auth_password_reset_invalid_or_expired_token`)
  - `TC-16-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc16_auth_password_reset_mismatched_confirmation`, `test_tc16_auth_password_reset_short_password`)
  - `TC-82-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc82_auth_password_reset_boundary_lengths_whitespace_and_special_chars`)
  - `TC-83-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc83_auth_password_reset_consumed_token_reuse_and_double_click`)
  - `TC-84-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc84_auth_password_reset_missing_or_malformed_token_in_url`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 1. 11. 2026
* **Ověření v prohlížeči:** Reprodukováno (24. 11. 2026)

---

#### 📝 Popis problému (Description)
Aplikace má funkční odeslání žádosti o reset zapomenutého hesla na `/forgot-password` (US-04). 
Pokud však uživatel otevře odkaz pro dokončení resetu hesla s tokenem (např. `/reset-password?token=XYZ&email=tester@kitner.cz`), klientská SPA aplikace vykreslí pouze prázdnou stránku (`<div data-testid="page_container">`) bez jakéhokoliv formuláře, vstupních polí pro nové heslo a potvrzení hesla, i bez tlačítka pro odeslání.

---

#### ⚙️ Předpoklady (Preconditions)
1. Testovací prostředí `http://testovani.kitner.cz` je dostupné.
2. V systému existuje registrovaný uživatelský účet (např. `tester@kitner.cz`), pro který je otevírán odkaz pro dokončení obnovy hesla s parametrem `token`.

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

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Uživatelé, kteří zapomněli heslo, nemohou dokončit jeho obnovu a zůstávají bez přístupu ke svému účtu i zakoupeným kurzům bez manuálního zásahu administrátora.
* **Bezpečnostní klasifikace:** Zásadní selhání procesu obnovy účtu (Account Recovery / `US-05`).
* **Dopad na testování:** Blokuje automatizované testy `TC-14-AUTH`, `TC-16-AUTH`, `TC-82-AUTH`, `TC-83-AUTH` a `TC-84-AUTH` v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py).

---

#### 💻 Technický důkaz (Failure Log)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-03_20261124_1322.png`

![Screenshot BR-03 (verify_BR-03_20261124_1322.png)](screenshots/verify_BR-03_20261124_1322.png)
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

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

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

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Zcela znemožňuje nezávaznou registraci na kurzy všem soukromým osobám a studentům bez IČO, což přímo vede ke ztrátě přihlášek a konverzí.
* **Bezpečnostní klasifikace:** Nejde o bezpečnostní zranitelnost; jde o závažnou vadu klientské validační a byznysové logiky (`US-11 AK-3`).
* **Dopad na testování:** Blokuje přechod automatizovaného testu `TC-28-ENR` v [`tests/enrollment/test_enrollment.py`](../tests/enrollment/test_enrollment.py).

---

#### 💻 Technický důkaz (Failure Log)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-04_20261124_1322.png`

![Screenshot BR-04 (verify_BR-04_20261124_1322.png)](screenshots/verify_BR-04_20261124_1322.png)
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

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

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
  - `TC-17-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc17_auth_email_verification_success`)
  - `TC-18-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc18_auth_email_verification_invalid_link`)
  - `TC-19-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc19_auth_resend_verification_email_rate_limit`)
  - `TC-85-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc85_auth_email_verification_reopen_used_link_and_resend_for_verified_account`)
  - `TC-86-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc86_auth_email_verification_malformed_url_params_and_resend_cooldown`)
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

![Screenshot BR-05 (verify_BR-05_20261124_1322.png)](screenshots/verify_BR-05_20261124_1322.png)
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
* *23. 11. 2026:* Chyba potvrzena v testovacím prostředí (testy `TC-17-AUTH`, `TC-18-AUTH`, `TC-19-AUTH` na defektu padají asercí). Čeká na opravu.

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
  - `TC-95-ENR` (v [`tests/enrollment/test_enrollment.py`](../tests/enrollment/test_enrollment.py), testovací funkce `test_tc95_enr_submit_idempotency_on_double_click_and_back`)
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
* **Dopad na testování:** Blokuje přechod automatizovaného testu `TC-52-ENR` (test na defektu padá asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-06_20261201_1321.png`

![Screenshot BR-06 (verify_BR-06_20261201_1321.png)](screenshots/verify_BR-06_20261201_1321.png)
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
  - `TC-67-NAV` (v [`tests/navigation/test_mobile_navigation.py`](../tests/navigation/test_mobile_navigation.py), testovací funkce `test_tc67_nav_lecturer_boundary_viewports_rbac_hides_my_courses`)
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
* **Dopad na testování:** Blokuje přechod automatizovaného testu `TC-53-ENR` (test na defektu padá asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-07_20261201_1321.png`

![Screenshot BR-07 (verify_BR-07_20261201_1321.png)](screenshots/verify_BR-07_20261201_1321.png)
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
* **Dopad na testování:** Blokuje přechod automatizovaného testu `TC-54-ENR` (test na defektu padá asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-08_20261201_1321.png`

![Screenshot BR-08 (verify_BR-08_20261201_1321.png)](screenshots/verify_BR-08_20261201_1321.png)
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
* **Dopad na testování:** Blokuje přechod automatizovaného testu `TC-55-LEC` (test na defektu padá asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-09_20261201_1324.png`

![Screenshot BR-09 (verify_BR-09_20261201_1324.png)](screenshots/verify_BR-09_20261201_1324.png)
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
  - `TC-42-PRF` (v [`tests/profile/test_profile.py`](../tests/profile/test_profile.py), testovací funkce `test_tc42_prf_duplicate_email_change_rejected`)
  - `TC-56-PRF` (v [`tests/profile/test_profile.py`](../tests/profile/test_profile.py), testovací funkce `test_tc56_prf_required_name_email_and_email_format_validation[empty-name]`)
  - `TC-110-PRF` (v [`tests/profile/test_profile.py`](../tests/profile/test_profile.py), testovací funkce `test_tc110_prf_duplicate_email_case_insensitive_rejected` a `test_tc110_prf_double_click_and_back_resubmit_idempotent`)
  - `TC-119-NAV` (v [`tests/navigation/test_loading_and_errors.py`](../tests/navigation/test_loading_and_errors.py), testovací funkce `test_tc119_nav_profile_form_retry_after_server_500_preserves_data`)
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
* **Dopad na testování:** Blokuje scénář `empty-name` v automatizovaném testu `TC-56-PRF` (test na defektu padá asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-10_20261201_1324.png`

![Screenshot BR-10 (verify_BR-10_20261201_1324.png)](screenshots/verify_BR-10_20261201_1324.png)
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
  - `TC-112-SEC` (v [`tests/security/test_security.py`](../tests/security/test_security.py), testovací funkce `test_tc112_sec_rbac_url_resilience_and_lecturer_maintenance_blocked`)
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
* **Dopad na testování:** Blokuje všech 4 parametrizovaných běhů testu `TC-57-SEC` (testy na defektu padají asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-11_20261201_1316.png`

![Screenshot BR-11 (verify_BR-11_20261201_1316.png)](screenshots/verify_BR-11_20261201_1316.png)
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
  - `TC-112-SEC` (v [`tests/security/test_security.py`](../tests/security/test_security.py), testovací funkce `test_tc112_sec_rbac_url_resilience_and_lecturer_maintenance_blocked`)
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
* **Dopad na testování:** Blokuje všech 8 parametrizovaných běhů testu `TC-58-SEC` (testy na defektu padají asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-12_20261201_1316.png`

![Screenshot BR-12 (verify_BR-12_20261201_1316.png)](screenshots/verify_BR-12_20261201_1316.png)
* **Doplňkový screenshot (`/migrate` 500 + Sfdump):** `docs/screenshots/verify_BR-12_migrate_20261201_1316.png`

![Screenshot BR-12 (verify_BR-12_migrate_20261201_1316.png)](screenshots/verify_BR-12_migrate_20261201_1316.png)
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
  - `TC-116-NAV` (v [`tests/navigation/test_navigation.py`](../tests/navigation/test_navigation.py), testovací funkce `test_tc116_nav_not_found_404_on_whitespace_and_extreme_long_url`)
  - `TC-117-NAV` (v [`tests/navigation/test_navigation.py`](../tests/navigation/test_navigation.py), testovací funkce `test_tc117_nav_invalid_course_id_and_xss_payload_in_url_404`)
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
* **Dopad na testování:** Blokuje úspěšný průchod `TC-60-NAV` a `TC-65-NAV` (testy na defektu padají asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-13_20261201_1416.png`

![Screenshot BR-13 (verify_BR-13_20261201_1416.png)](screenshots/verify_BR-13_20261201_1416.png)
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
  - `TC-06-AUTH` (v [`tests/auth/test_login.py`](../tests/auth/test_login.py), testovací funkce `test_tc06_auth_title_and_password_masking`)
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
* **Dopad na testování:** Blokuje průchod `TC-71-NAV` a `TC-72-NAV` (testy na defektu padají asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-14_20261201_1416.png`

![Screenshot BR-14 (verify_BR-14_20261201_1416.png)](screenshots/verify_BR-14_20261201_1416.png)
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
  - `TC-120-NAV` (v [`tests/navigation/test_loading_and_errors.py`](../tests/navigation/test_loading_and_errors.py), testovací funkce `test_tc120_nav_non_json_and_empty_server_error_responses_handled_gracefully`)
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
* **Dopad na testování:** Blokuje průchod `TC-64-NAV` (chybová větev) a `TC-68-NAV` (testy na defektu padají asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-15_20261201_1416.png`

![Screenshot BR-15 (verify_BR-15_20261201_1416.png)](screenshots/verify_BR-15_20261201_1416.png)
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
  - `TC-119-NAV` (v [`tests/navigation/test_loading_and_errors.py`](../tests/navigation/test_loading_and_errors.py), testovací funkce `test_tc119_nav_profile_form_retry_after_server_500_preserves_data`)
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
* **Dopad na testování:** Blokuje průchod smoke testu `TC-69-NAV` (test na defektu padá asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-16_20261201_1416.png`

![Screenshot BR-16 (verify_BR-16_20261201_1416.png)](screenshots/verify_BR-16_20261201_1416.png)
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
* **Dopad na testování:** Blokuje průchod `TC-70-NAV` (test na defektu padá asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-17_20261201_1416.png`

![Screenshot BR-17 (verify_BR-17_20261201_1416.png)](screenshots/verify_BR-17_20261201_1416.png)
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


---

### 🐞 BR-18 [AUTH]: Registrace přijme neplatný e-mail bez TLD (např. jan@example) a založí účet

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[AUTH/Validace] Registrační formulář přijme neplatný e-mail bez domény nejvyšší úrovně (TLD) a vytvoří účet`
* **Komponenta:** Frontend / Backend API / Registrace
* **Závažnost (Severity):** Medium (Umožňuje registraci účtů s nedoručitelnou e-mailovou adresou bez TLD)
* **Priorita (Priority):** Medium (Porušení validačních pravidel formátu e-mailu v US-01)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:**
  - [`US-01: Registrace zákaznického účtu s automatickým přihlášením`](požadavky_ust_podle_src.md#us-01-registrace-zákaznického-účtu-s-automatickým-přihlášením)
* **Související Test Casy:**
  - `TC-74-AUTH` (v [`tests/auth/test_register.py`](../tests/auth/test_register.py), `test_tc74_auth_registration_invalid_email_formats_and_xss_name`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Google Chrome / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Registrační formulář na `/register` i backendový endpoint `POST /register` akceptují formálně neplatnou e-mailovou adresu bez domény nejvyšší úrovně (TLD), např. `verify.tld.20261201.1804@example`. Místo zobrazení validační chyby u pole E-mail dojde k založení účtu (`HTTP 204`) a automatickému přihlášení uživatele na `/home`.

---

#### ⚙️ Předpoklady (Preconditions)
1. Uživatel je nepřihlášen (Guest) na stránce `http://testovani.kitner.cz/register`.

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Otevři `http://testovani.kitner.cz/register`.
2. Vyplň Jméno `Verify TLD`, E-mail `verify.tld.20261201.1804@example`, Heslo i Potvrzení hesla `BezpecneHeslo123`.
3. Klikni na tlačítko „Zaregistrovat se“.
4. Sleduj síťovou odpověď `POST /register` a výslednou stránku.

---

#### ✅ Očekávané chování (Expected Result)
* Klientská i serverová validace odmítne e-mail bez TLD (`HTTP 422`), uživatel zůstane na `/register` a u pole E-mail se zobrazí validační chybová hláška.

---

#### ❌ Skutečné chování (Actual Result)
* `POST http://testovani.kitner.cz/register` vrátí `HTTP 204`, následné `GET /api/user` vrátí `HTTP 200` a uživatel je přihlášen a přesměrován na `/home` (`Vítej uživateli Verify TLD!`).

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Vznikají účty s nedoručitelnou e-mailovou adresou (nemožnost obnovy hesla ani doručení organizačních informací ke kurzům).
* **Dopad na testování:** Blokuje průchod `TC-74-AUTH` (test na defektu padá asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-18_20261201_1811.png`

![Screenshot BR-18 (verify_BR-18_20261201_1811.png)](screenshots/verify_BR-18_20261201_1811.png)
* **Síťový log z prohlížeče:**

```text
POST http://testovani.kitner.cz/register -> 204 No Content (email: "verify.tld.20261201.1804@example")
GET http://testovani.kitner.cz/api/user -> 200 OK
Final URL: http://testovani.kitner.cz/home ("Vítej uživateli Verify TLD!")
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Backend (Laravel Validation):** Zpřísnit pravidlo validace e-mailu z `email` na `email:rfc,dns` nebo explicitně vyžadovat platnou TLD část domény (regex s tečkou a min. 2 znaky TLD).
2. **Frontend:** Sjednotit klientskou validaci pole E-mail s backendovým pravidlem.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-19 [AUTH]: Neošetřený HTTP 401/419 ve druhé záložce po odhlášení – tiché přesměrování na /home a přihlášené UI

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[AUTH/SEC] Po odhlášení v jiné záložce frontend ignoruje HTTP 401/419, tiše přesměruje na /home a ponechá přihlášené UI`
* **Komponenta:** Frontend / Správa sezení / Autentizace
* **Závažnost (Severity):** High (Zavádějící stav autentizace a falešný dojem úspěšného uložení privátní operace po zániku relace)
* **Priorita (Priority):** Medium (Problém při práci ve více záložkách prohlížeče)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:**
  - [`US-03: Bezpečné odhlášení ze systému`](požadavky_ust_podle_src.md#us-03-bezpečné-odhlášení-ze-systému)
  - [`US-18: Řízení přístupu na základě rolí (RBAC)`](požadavky_ust_podle_src.md#us-18-řízení-přístupu-na-základě-rolí-rbac)
* **Související Test Casy:**
  - `TC-78-AUTH` (v [`tests/auth/test_logout.py`](../tests/auth/test_logout.py), `test_tc78_auth_duplicate_logout_double_click_and_two_tabs`)
  - `TC-111-SEC` (v [`tests/security/test_security.py`](../tests/security/test_security.py))
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Google Chrome / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Pokud má přihlášený uživatel otevřenou aplikaci ve dvou záložkách (Záložka A na `/profile`, Záložka B na `/home`) a v Záložce B se odhlásí, následné kliknutí na „Uložit“ v Záložce A (nebo na „Odhlásit se“) obdrží ze serveru zamítnutí `HTTP 401 Unauthorized` (příp. `HTTP 419 CSRF token mismatch`). Frontend však tuto chybu vůbec nezpracuje: nevymaže lokální auth stav, nezobrazí informaci o vypršelém sezení, bez upozornění přesměruje Záložku A na `/home` a nadále zobrazuje přihlášené rozhraní (`Odhlásit se`, `Můj Profil`, `Vítej uživateli Test Tester!`).

---

#### ⚙️ Předpoklady (Preconditions)
1. Přihlášený zákazník (`tester@kitner.cz` / `TajneHeslo123`) se dvěma otevřenými záložkami: Záložka A na `/profile`, Záložka B na `/home`.

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se jako zákazník (`tester@kitner.cz` / `TajneHeslo123`) a otevři `http://testovani.kitner.cz/profile` (Záložka A) a `http://testovani.kitner.cz/home` (Záložka B).
2. V Záložce B klikni na „Odhlásit se“ a vyčkej na dokončení odhlášení.
3. Přepni zpět do Záložky A a klikni na tlačítko „Uložit“ (příp. „Odhlásit se“).
4. Sleduj síťovou odpověď v DevTools a výsledný stav UI v Záložce A.

---

#### ✅ Očekávané chování (Expected Result)
* Při odpovědi `HTTP 401`/`419` frontend okamžitě vyčistí lokální stav přihlášení, zobrazí informaci o ukončení sezení (neuloží změnu) a přesměruje uživatele na veřejnou stránku `/courses` nebo `/login` se zobrazením tlačítka „Přihlásit se“.

---

#### ❌ Skutečné chování (Actual Result)
* `POST http://testovani.kitner.cz/api/users/edit` vrátí `HTTP 401 Unauthorized` (resp. `HTTP 419` dle stavu tokenu), ale frontend chybu ignoruje, tiše přesměruje na `/home` a ponechá v navigaci `Odhlásit se` a `Můj Profil`.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Uživatel se mylně domnívá, že změny profilu byly uloženy a že je stále přihlášen.
* **Dopad na testování:** Blokuje průchod `TC-78-AUTH` a `TC-111-SEC` (testy na defektu padají asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-19_20261201_1820.png`

![Screenshot BR-19 (verify_BR-19_20261201_1820.png)](screenshots/verify_BR-19_20261201_1820.png)
* **Síťový log z prohlížeče:**

```text
POST http://testovani.kitner.cz/api/users/edit -> 401 Unauthorized
Console: Failed to load resource: the server responded with a status of 401 (Unauthorized)
Final URL in Tab A: http://testovani.kitner.cz/home (UI stále zobrazuje "Vítej uživateli Test Tester!" a "Odhlásit se")
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (Axios / Fetch interceptor):** Přidat globální response interceptor pro `HTTP 401` a `HTTP 419`, který vynuluje uživatelský stav (auth store), zruší tiché přesměrování na `/home` a přesměruje na `/login` nebo `/courses` s hláškou o vypršení relace.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-20 [AUTH]: Obnova hesla /forgot-password umožňuje OWASP enumeraci účtů (422) a pro existující e-mail padá na SMTP HTTP 500

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[AUTH/Security] /forgot-password prozrazuje neexistující účty (HTTP 422) a pro existující účet padá na SMTP HTTP 500`
* **Komponenta:** Backend API / Autentizace / Obnova hesla
* **Závažnost (Severity):** High (Nefunkční obnova hesla pro existující účty + bezpečnostní zranitelnost enumerace účtů)
* **Priorita (Priority):** High (Blokuje kompletní proces obnovy zapomenutého hesla v US-04)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:**
  - [`US-04: Žádost o obnovu zapomenutého hesla`](požadavky_ust_podle_src.md#us-04-žádost-o-obnovu-zapomenutého-hesla)
* **Související Test Casy:**
  - `TC-12-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc12_auth_forgot_password_request_submission`)
  - `TC-79-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc79_auth_forgot_password_normalized_email_accepted`)
  - `TC-80-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc80_auth_forgot_password_nonexistent_email_neutral_response`)
  - `TC-81-AUTH` (v [`tests/auth/test_password_reset.py`](../tests/auth/test_password_reset.py), `test_tc81_auth_forgot_password_duplicate_request_double_click_and_cooldown`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Google Chrome / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Formulář obnovy hesla na `/forgot-password` vykazuje dvě závažné vady:
1. Při zadání formálně platného, ale **neregistrovaného** e-mailu vrátí backend `HTTP 422` a UI zobrazí anglickou zprávu `We can't find a user with that email address.`, čímž útočníkovi umožňuje spolehlivě ověřovat existenci registrovaných e-mailů (OWASP User Enumeration).
2. Při zadání **existujícího** e-mailu (např. `tester@kitner.cz`) spadne `POST /forgot-password` s `HTTP 500 Internal Server Error` (selhání autentizace na SMTP serveru) a uživatel neobdrží žádné potvrzení ani chybovou zprávu.

---

#### ⚙️ Předpoklady (Preconditions)
1. Nepřihlášený uživatel na `http://testovani.kitner.cz/forgot-password`.

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Otevři `http://testovani.kitner.cz/forgot-password`.
2. Zadej neregistrovaný e-mail `neexistujici.verify.20261201@example.com` a odešli formulář; zkontroluj zprávu v UI a HTTP status.
3. Následně zadej existující e-mail `tester@kitner.cz` a odešli formulář; zkontroluj síťovou odpověď `POST /forgot-password`.

---

#### ✅ Očekávané chování (Expected Result)
* Pro existující i neexistující formálně platný e-mail vrátí aplikace jednotnou neutrální zprávu (ochrana proti enumeraci účtů) a pro existující e-mail spolehlivě odešle resetovací odkaz bez chyby `HTTP 500`.

---

#### ❌ Skutečné chování (Actual Result)
* Neexistující e-mail: `HTTP 422` + zobrazení `We can't find a user with that email address.`
* Existující e-mail: `HTTP 500 Internal Server Error` (chyba SMTP autentizace na backendu) bez uživatelské zpětné vazby.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Bezpečnostní klasifikace:** OWASP Identification and Authentication Failures (Account Enumeration).
* **Byznysový dopad:** Žádný uživatel si nemůže obnovit zapomenuté heslo.
* **Dopad na testování:** Blokuje průchod `TC-79-AUTH`, `TC-80-AUTH` a `TC-81-AUTH` (testy na defektu padají asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-20_20261201_1811.png`

![Screenshot BR-20 (verify_BR-20_20261201_1811.png)](screenshots/verify_BR-20_20261201_1811.png)
* **Síťový log z prohlížeče:**

```text
1) POST http://testovani.kitner.cz/forgot-password (neexistujici.verify.20261201@example.com) -> 422 Unprocessable Content
   UI text: "We can't find a user with that email address."
2) POST http://testovani.kitner.cz/forgot-password (tester@kitner.cz) -> 500 Internal Server Error (SMTP auth failure)
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Backend (SMTP konfigurace):** Opravit přihlašovací údaje SMTP serveru (příp. přepnout testovací prostředí na Mailpit/Log mailer).
2. **Backend (Anti-enumeration):** Při `Password::INVALID_USER` i `Password::RESET_LINK_SENT` vracet jednotnou úspěšnou odpověď a jednotný český text v UI.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-21 [CRS]: Neexistující ID kurzu (/courses/999999) a běhu účastníků způsobí pád Reactu (TypeError) a bílou stránku

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[CRS/LEC] Neexistující ID kurzu (/courses/999999) i běhu účastníků shodí React komponentu (TypeError) na bílou stránku`
* **Komponenta:** Frontend / Detail kurzu / Seznam účastníků
* **Závažnost (Severity):** Medium (Neošetřená runtime výjimka v Reactu způsobí pád celého UI na bílou obrazovku)
* **Priorita (Priority):** Medium (Závažná UX chyba při neplatném/zastaralém odkazu na kurz nebo běh)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:**
  - [`US-09: Zobrazení detailu kurzu a vypsaných termínů`](požadavky_ust_podle_src.md#us-09-zobrazení-detailu-kurzu-a-vypsaných-termínů)
  - [`US-15: Zobrazení seznamu přihlášených účastníků pro lektora`](požadavky_ust_podle_src.md#us-15-zobrazení-seznamu-přihlášených-účastníků-pro-lektora)
* **Související Test Casy:**
  - `TC-90-CRS` (v [`tests/courses/test_courses.py`](../tests/courses/test_courses.py))
  - `TC-105-LEC` (v [`tests/lecturer/test_lecturer.py`](../tests/lecturer/test_lecturer.py))
  - `TC-117-NAV` (v [`tests/navigation/test_navigation.py`](../tests/navigation/test_navigation.py))
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Google Chrome / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Při otevření detailu neexistujícího kurzu (`/courses/999999`) nebo neexistujícího/nečíselného ID běhu v seznamu účastníků (`/courses/999999/participants`, `/courses/abc/participants`) vrátí backend korektně `HTTP 404 Not Found`. Frontendová React komponenta však předpokládá nenulový datový objekt a bez kontroly přistupuje k vlastnostem (`null.uploaded_file` resp. `null.map`), což vyvolá neošetřenou výjimku `Uncaught TypeError` a kompletně zbourá celý DOM na bílou prázdnou stránku.

---

#### ⚙️ Předpoklady (Preconditions)
1. Testovací prostředí `http://testovani.kitner.cz` je dostupné (pro `/courses/999999/participants` přihlášený lektor).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Otevři v prohlížeči URL `http://testovani.kitner.cz/courses/999999`.
2. Zkontroluj zobrazený obsah stránky, záložku Network a Console v Chrome DevTools.
3. *(Obdobně jako lektor otevři `http://testovani.kitner.cz/courses/999999/participants`.)*

---

#### ✅ Očekávané chování (Expected Result)
* Aplikace bezpečně zpracuje odpověď `HTTP 404` z API, zobrazí srozumitelnou stránku 404 / chybovou hlášku (*„Kurz nebyl nalezen“*) s odkazem pro návrat do katalogu a nevyhodí neošetřený `TypeError`.

---

#### ❌ Skutečné chování (Actual Result)
* `GET /api/courses/999999/iterations` vrátí `HTTP 404`, v konzoli se vypíše `Uncaught TypeError: Cannot read properties of null (reading 'uploaded_file')` (u účastníků `reading 'map'`) a zobrazí se čistá bílá stránka bez navigace i obsahu.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Uživatel s neplatným nebo starým odkazem na kurz zůstane na prázdné bílé obrazovce bez možnosti návratu do aplikace.
* **Dopad na testování:** Blokuje průchod `TC-90-CRS` a `TC-105-LEC` (testy na defektu padají asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-21_20261201_1811.png`

![Screenshot BR-21 (verify_BR-21_20261201_1811.png)](screenshots/verify_BR-21_20261201_1811.png)
* **Konzole a síť v prohlížeči:**

```text
GET http://testovani.kitner.cz/api/courses/999999/iterations -> 404 Not Found
Console: Uncaught TypeError: Cannot read properties of null (reading 'uploaded_file')
UI: Prázdná bílá stránka (RootWebArea bez obsahu)
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (Error Boundary & Null Guards):** Přidat kontrolu `!course` / `error === 404` před vykreslením detailu kurzu a seznamu účastníků, a obalit router React `ErrorBoundary` komponentou s fallbackem na stránku 404.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-22 [ENR]: Přímý zápis přes URL na plný běh i souběžný zápis na poslední místo překročí maximální kapacitu kurzu

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[ENR/CRS] Backend nekontroluje maximální kapacitu běhu – přímý zápis přes URL i souběh překročí kapacitu (např. 13/12)`
* **Komponenta:** Backend API / Zápis na kurz (Enrollment)
* **Závažnost (Severity):** High (Porušení klíčového byznys pravidla kapacity kurzů – overbooking bez ochrany na serveru)
* **Priorita (Priority):** High (Přímý dopad na kapacitu výuky a integritu objednávek)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:**
  - [`US-10: Vizuální indikace a zamezení zápisu při naplněné kapacitě`](požadavky_ust_podle_src.md#us-10-vizuální-indikace-a-zamezení-zápisu-při-naplněné-kapacitě)
  - [`US-11: Nezávazná registrace na běh kurzu s validací IČO a telefonu`](požadavky_ust_podle_src.md#us-11-nezávazná-registrace-na-běh-kurzu-s-validací-ičo-a-telefonu)
* **Související Test Casy:**
  - `TC-91-CRS` (v [`tests/courses/test_courses.py`](../tests/courses/test_courses.py))
  - `TC-96-ENR` (v [`tests/enrollment/test_enrollment.py`](../tests/enrollment/test_enrollment.py))
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Google Chrome / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Omezení kapacity běhu kurzu je řešeno pouze skrytím tlačítka registrace na frontendu. Pokud zákazník otevře přímo URL objednávkového formuláře plně obsazeného běhu (`/courses/<iteration_id>/register`, např. při `12/12`), nebo pokud dva zákazníci odešlou zápis současně na poslední volné místo `(N-1)/N`, backendový endpoint `POST /api/courses/enroll/<iteration_id>` neověřuje volnou kapacitu (ani atomicky v transakci), vrátí `HTTP 200 OK` (`{"message":"Successfully enrolled"}`) a zvýší obsazenost nad maximální limit (např. `13/12`, `2/1`, na `/courses/1` dokonce `206/12`).

---

#### ⚙️ Předpoklady (Preconditions)
1. Přihlášený zákazník (`tester@kitner.cz` / `TajneHeslo123`).
2. Na `/courses/1` existuje plně obsazený běh (`iteration_id = 3`, výchozí `Kapacita: 12/12`).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se jako zákazník (`tester@kitner.cz` / `TajneHeslo123`).
2. Zadej přímo do adresního řádku URL objednávkového formuláře plně obsazeného běhu: `http://testovani.kitner.cz/courses/3/register`.
3. Vyplň platný telefon `777123456` a IČO `25596641` a klikni na „Nezávazná registrace“.
4. Zkontroluj odpověď `POST /api/courses/enroll/3` a výslednou obsazenost běhu na `http://testovani.kitner.cz/courses/1`.

---

#### ✅ Očekávané chování (Expected Result)
* Backend atomicky ověří volnou kapacitu běhu, přímý zápis na plný běh odmítne (`HTTP 409 Conflict` / `422`) s hláškou o naplněné kapacitě a obsazenost nikdy nepřekročí maximum (`12/12`).

---

#### ❌ Skutečné chování (Actual Result)
* `POST http://testovani.kitner.cz/api/courses/enroll/3` vrátí `HTTP 200 OK` (`{"message":"Successfully enrolled"}`), zobrazí se `alert: proběhla úspěšná registrace.` a na `/courses/1` vzroste kapacita běhu na **`13/12`**.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Overbooking kurzů nad fyzickou/organizační kapacitu učeben a lektorů.
* **Bezpečnostní klasifikace:** Business Logic Flaw / Race Condition (chybějící server-side enforcement).
* **Dopad na testování:** Blokuje průchod `TC-91-CRS` a `TC-96-ENR` (testy na defektu padají asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-22_20261201_1820.png`

![Screenshot BR-22 (verify_BR-22_20261201_1820.png)](screenshots/verify_BR-22_20261201_1820.png)
* **Síťový log z prohlížeče:**

```text
POST http://testovani.kitner.cz/api/courses/enroll/3 -> 200 OK {"message":"Successfully enrolled"}
Detail /courses/1 (iteration_id=3): Kapacita: 12/12 -> 13/12 (a 1. běh vykazuje 206/12)
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Backend API:** Zápis obalit do DB transakce s pesimistickým zámkem (`SELECT ... FOR UPDATE` na řádku iterace), zkontrolovat `enrolled_count < course.capacity` a při naplnění vrátit `HTTP 409 Conflict`.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-23 [ENR]: Chyby validace telefonu a IČO při zápisu – 256znakový telefon shodí DB (HTTP 500) a IČO s úvodní nulou vrací HTTP 422

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[ENR/Validace] Zápis na kurz: 256znakový telefon shodí DB (HTTP 500 SQLSTATE 22001), IČO s úvodní nulou vrací HTTP 422 a FE hlásí falešný úspěch`
* **Komponenta:** Backend API / Frontend / Zápis na kurz (Enrollment)
* **Závažnost (Severity):** High (Pád DB s únikem stack trace při dlouhém telefonu + odmítání reálných českých IČO s úvodní nulou)
* **Priorita (Priority):** High (Blokuje firmy/organizace s IČO začínajícím nulou, např. UK `00216208`, a způsobuje SQL 500 chyby)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:**
  - [`US-11: Nezávazná registrace na běh kurzu s validací IČO a telefonu`](požadavky_ust_podle_src.md#us-11-nezávazná-registrace-na-běh-kurzu-s-validací-ičo-a-telefonu)
* **Související Test Casy:**
  - `TC-92-ENR`, `TC-93-ENR`, `TC-94-ENR` (v [`tests/enrollment/test_enrollment.py`](../tests/enrollment/test_enrollment.py))
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Google Chrome / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Validace polí Telefon a IČO na formuláři zápisu `/courses/<id>/register` a endpointu `POST /api/courses/enroll/<id>` obsahuje tři závažné chyby:
1. **Chybějící max. délka telefonu:** Telefon o délce 256 číslic projde na server, kde databáze spadne s `HTTP 500` (`SQLSTATE[22001]: Data too long for column 'phone'`) včetně výpisu plného Laravel stack trace.
2. **Platné IČO s úvodní nulou (`00216208`):** Klientská validace jej správně přijme, ale backend jej odmítne s `HTTP 422` (`The ico field must be an integer.`), protože IČO chybně validuje jako integer místo 8znakového řetězce.
3. **Chybějící `trim` a falešný úspěch:** Hodnoty s okrajovými mezerami (`"  25596641  "`) nejsou oříznuty a při obou chybách (`422` i `500`) frontend zobrazí falešné `alert: proběhla úspěšná registrace.` a přesměruje na `/my-courses`.

---

#### ⚙️ Předpoklady (Preconditions)
1. Přihlášený zákazník (`tester@kitner.cz` / `TajneHeslo123`) na objednávkovém formuláři volného běhu (např. `http://testovani.kitner.cz/courses/1577/register`).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Otevři `http://testovani.kitner.cz/courses/1577/register`, zadej IČO `00216208` a telefon `777123456` a formulář odešli; zkontroluj odpověď `POST /api/courses/enroll/1577`.
2. Znovu otevři tentýž formulář, zadej IČO `25596641` a telefon délky 256 číslic (`7` × 256) a formulář odešli; zkontroluj odpověď `POST /api/courses/enroll/1577`.

---

#### ✅ Očekávané chování (Expected Result)
* Platné 8místné IČO s úvodními nulami (`00216208`) je přijato a uloženo jako řetězec včetně úvodních nul.
* Nadměrně dlouhý telefon (256 číslic) je odmítnut validační chybou (`HTTP 422`) bez pádu DB (`HTTP 500`) a bez falešného potvrzení registrace.

---

#### ❌ Skutečné chování (Actual Result)
* Pro `00216208`: `HTTP 422 {"message":"The ico field must be an integer."}`, UI přesto hlásí úspěšnou registraci.
* Pro 256znakový telefon: `HTTP 500 SQLSTATE[22001]: String data, right truncated: 1406 Data too long for column 'phone'`, UI přesto hlásí úspěšnou registraci.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Veřejné instituce a starší subjekty s IČO začínajícím `0` (např. univerzity, obce) nemohou dokončit zápis se svým IČO.
* **Bezpečnostní dopad:** Únik detailů databázového schématu a stack trace v `HTTP 500` odpovědi.
* **Dopad na testování:** Blokuje průchod `TC-92-ENR`, `TC-93-ENR` a `TC-94-ENR` (testy na defektu padají asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-23_20261201_1820.png`

![Screenshot BR-23 (verify_BR-23_20261201_1820.png)](screenshots/verify_BR-23_20261201_1820.png)
* **Síťový log z prohlížeče:**

```text
Test A (ico="00216208"): POST /api/courses/enroll/1577 -> 422 {"message":"The ico field must be an integer."}
Test B (phone=256 digits): POST /api/courses/enroll/1577 -> 500 SQLSTATE[22001]: Data too long for column 'phone'
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Backend:** Změnit validaci `ico` z `integer` na `nullable|string|regex:/^\d{8}$/` + modulo 11; přidat `max:20` na pole `phone`; aplikovat `trim` na oba vstupy.
2. **Frontend:** Zpracovat chybové stavy `422`/`500` a nezobrazovat falešné potvrzení úspěchu.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-24 [LEC]: Formulář tvorby kurzu (/courses/create) nevaliduje typ souboru ani 5% toleranci poměru stran 16:9

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[LEC/Validace] Vytvoření kurzu (/courses/create) přijme neobrazový soubor (.txt) i obrázek mimo 5% toleranci 16:9 (HTTP 201)`
* **Komponenta:** Frontend / Backend API / Správa kurzů (Lektor)
* **Závažnost (Severity):** Medium (Porušení validace nahrávaných souborů a poměru stran náhledu v US-13)
* **Priorita (Priority):** Medium (Riziko nahrání neplatných souborů a rozbitých náhledů v katalogu)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:**
  - [`US-13: Vytvoření nového kurzu s kontrolou poměru stran obrázku`](požadavky_ust_podle_src.md#us-13-vytvoření-nového-kurzu-s-kontrolou-poměru-stran-obrázku)
* **Související Test Casy:**
  - `TC-99-LEC` (v [`tests/lecturer/test_lecturer.py`](../tests/lecturer/test_lecturer.py))
  - `TC-33-LEC` (v [`tests/lecturer/test_lecturer.py`](../tests/lecturer/test_lecturer.py))
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Google Chrome / Chrome DevTools & Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Formulář pro založení nového kurzu na `/courses/create` ani backendový endpoint `POST /api/courses` neprovádějí validaci MIME typu/přípony souboru ani požadované 5% tolerance poměru stran 16:9. Nahrání textového souboru (`.txt`) i obrázku mimo toleranci (`1920x1150`, odchylka > 5 %) projde s `HTTP 201 Created` bez jakékoliv validační chyby a uloží se do katalogu.

---

#### ⚙️ Předpoklady (Preconditions)
1. Přihlášený uživatel v roli Lektor (`lector@lector.com` / `lector@lector.com`) na `http://testovani.kitner.cz/courses/create`.

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se jako lektor a otevři `http://testovani.kitner.cz/courses/create`.
2. Vyplň platný název, popis, kapacitu (`10`) a cenu (`1000`).
3. Do pole pro náhledový obrázek nahraj neobrazový soubor (`.txt`) nebo obrázek mimo 5% toleranci 16:9 (`1920x1150`) a odešli formulář.
4. Sleduj odpověď `POST /api/courses` a nově vytvořený kurz v katalogu `/courses`.

---

#### ✅ Očekávané chování (Expected Result)
* Neobrazový soubor (`.txt`) i obrázek mimo 5% toleranci poměru 16:9 jsou odmítnuty s jasnou validační hláškou a kurz se neuloží.

---

#### ❌ Skutečné chování (Actual Result)
* File input nemá omezení povolených typů ani kontrolu rozměrů; `POST /api/courses` vrátí `HTTP 201` pro `.txt` i `1920x1150` a v katalogu vzniknou kurzy s rozbitými/neplatnými náhledy.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Bezpečnostní dopad:** Chybějící validace typu nahrávaných souborů (Unrestricted File Upload riziko).
* **Dopad na testování:** Blokuje průchod `TC-99-LEC` (test na defektu padá asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-24_20261201_1820.png`

![Screenshot BR-24 (verify_BR-24_20261201_1820.png)](screenshots/verify_BR-24_20261201_1820.png)
* **Síťový log:**

```text
POST http://testovani.kitner.cz/api/courses -> 201 Created (bez validace typu souboru .txt a tolerance 16:9 ±5 %)
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend:** Přidat `accept="image/jpeg,image/png,image/webp"` a před odesláním ověřit poměr `width / height` vůči `16/9` (±5 %).
2. **Backend:** Přidat validaci `mimes:jpg,jpeg,png,webp|max:5120` a serverovou kontrolu rozměrů obrázku (`getimagesize`).

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-25 [LEC]: Vypsání běhu kurzu přijme datum_konec < datum_zacatek (HTTP 201), povolí duplicitní běh a ignoruje 422 u mezerového místa

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[LEC/Validace] Formulář vypsání běhu kurzu přijme konec před začátkem (HTTP 201), duplicitní termín a ignoruje 422 u prázdných mezer`
* **Komponenta:** Backend API / Frontend / Vypsání běhu kurzu
* **Závažnost (Severity):** Medium (Ukládání logicky nesmyslných a duplicitních termínů do veřejné nabídky kurzů)
* **Priorita (Priority):** Medium (Znehodnocení dat termínů zobrazovaných studentům)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:**
  - [`US-14: Vypsání nového běhu (termínu) kurzu`](požadavky_ust_podle_src.md#us-14-vypsání-nového-běhu-termínu-kurzu)
* **Související Test Casy:**
  - `TC-102-LEC`, `TC-103-LEC`, `TC-104-LEC` (v [`tests/lecturer/test_lecturer.py`](../tests/lecturer/test_lecturer.py))
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Google Chrome / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Formulář pro vypsání nového termínu kurzu (`/courses/:id/create-iteration`) a API `POST /api/courses/:id/iterations` vykazují tři validační nedostatky:
1. **Obrácená data (`datum_konec < datum_zacatek`):** Zadání `2026-12-20` až `2026-12-01` projde s `HTTP 201` a zobrazí se na detailu kurzu jako nesmyslný termín `Zahájení: 20. 12. 2026, Ukončení: 1. 12. 2026`.
2. **Duplicitní běh:** Opakované odeslání zcela shodného termínu založí duplicitní běh bez varování.
3. **Mezerové pole „Místo“ (`"   "`):** Backend vrátí `HTTP 422`, ale frontend chybu nezobrazí a tiše přesměruje na detail kurzu.

---

#### ⚙️ Předpoklady (Preconditions)
1. Přihlášený uživatel v roli Lektor (`lector@lector.com` / `lector@lector.com`) na `http://testovani.kitner.cz/courses/1/create-iteration`.

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se jako lektor a otevři `http://testovani.kitner.cz/courses/1/create-iteration`.
2. Vyplň Zahájení `2026-12-20`, Ukončení `2026-12-01`, Den `Úterý`, Čas `18:00`, Místo `Online Verify` a klikni na „Přidat iteraci“.
3. Zkontroluj odpověď `POST /api/courses/1/iterations` a detail kurzu `/courses/1`.

---

#### ✅ Očekávané chování (Expected Result)
* Formulář i backend odmítnou `datum_konec < datum_zacatek` (`HTTP 422`) s validační hláškou u pole Ukončení, zabrání uložení duplicitního termínu a při `HTTP 422` (např. mezerové Místo) zobrazí chybu přímo ve formuláři bez přesměrování.

---

#### ❌ Skutečné chování (Actual Result)
* `POST http://testovani.kitner.cz/api/courses/1/iterations` vrátí `HTTP 201` (`"time_from":"2026-12-20","time_to":"2026-12-01"`) a neplatný termín se ihned zobrazí v seznamu běhů na `/courses/1`.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Studenti vidí nesmyslné nebo duplicitní termíny výuky.
* **Dopad na testování:** Blokuje průchod `TC-102-LEC`, `TC-103-LEC` a `TC-104-LEC` (testy na defektu padají asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-25_20261201_1820.png`

![Screenshot BR-25 (verify_BR-25_20261201_1820.png)](screenshots/verify_BR-25_20261201_1820.png)
* **Síťový log z prohlížeče:**

```text
POST http://testovani.kitner.cz/api/courses/1/iterations -> 201 Created
Response: {"time_from":"2026-12-20","time_to":"2026-12-01","day_of_week":"Úterý","time":"18:00","location":"Online Verify","course_id":"1","id":1579}
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Backend:** Přidat validační pravidlo `time_to => 'required|date|after_or_equal:time_from'` a kontrolu unikátnosti shodného termínu v rámci kurzu.
2. **Frontend:** Zobrazit validační chyby při `HTTP 422` a nepřesměrovávat z formuláře.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-26 [PRF]: Chybná validace profilu – nelze vymazat nepovinné IČO/telefon, telefon akceptuje písmena a e-mail se neořezává

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[PRF/Validace] Profil neumožňuje vymazat nepovinné IČO/telefon, akceptuje písmena v telefonu (HTTP 200) a neořezává mezery v e-mailu`
* **Komponenta:** Frontend / Backend API / Uživatelský profil
* **Závažnost (Severity):** Medium (Uživatel nemůže odstranit doplňkové fakturační údaje a do telefonu lze uložit neplatný text s písmeny)
* **Priorita (Priority):** Medium (Narušení datové kvality kontaktů v profilu dle US-17)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:**
  - [`US-17: Zobrazení a aktualizace uživatelského profilu`](požadavky_ust_podle_src.md#us-17-zobrazení-a-aktualizace-uživatelského-profilu)
* **Související Test Casy:**
  - `TC-107-PRF`, `TC-108-PRF`, `TC-109-PRF` (v [`tests/profile/test_profile.py`](../tests/profile/test_profile.py))
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Google Chrome / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
Validace formuláře uživatelského profilu na `/profile` má tři nesoulady vůči `US-17`:
1. **Nelze vymazat nepovinná pole:** Vymazání dříve uloženého IČO a telefonu na prázdný řetězec je blokováno klientskými chybami `Neplatné IČO` a `Neplatné telefonní číslo`.
2. **Nevalidovaný formát telefonu:** Pole Telefon akceptuje text s písmeny (`+420 ABC 123 456`) i neplatné délky (8 nebo 30 číslic) a uloží jej přes `POST /api/users/edit` s `HTTP 200`.
3. **Chybějící trimming e-mailu:** Platný e-mail s okrajovými mezerami (`"  platny@example.com  "`) se neořízne a je odmítnut chybou `Neplatný email`.

---

#### ⚙️ Předpoklady (Preconditions)
1. Přihlášený uživatel (`tester@kitner.cz` / `TajneHeslo123`) na stránce `http://testovani.kitner.cz/profile`.

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Otevři `http://testovani.kitner.cz/profile`.
2. Vymaž obsah polí `IČO` a `Telefon` a klikni na „Uložit“ — ověř blokující validační chyby.
3. Vyplň platné IČO `25596641` a do pole `Telefon` zadej `+420 ABC 123 456` a klikni na „Uložit“ — ověř `HTTP 200` a perzistenci po návratu na `/profile`.

---

#### ✅ Očekávané chování (Expected Result)
* Prázdná nepovinná pole IČO a Telefon lze v profilu uložit (vymazat).
* Telefon s písmeny či mimo platný rozsah číslic je odmítnut validační chybou.
* Okrajové mezery u e-mailu jsou před validací automaticky oříznuty (`trim`).

---

#### ❌ Skutečné chování (Actual Result)
* Prázdné IČO a Telefon zablokují uložení chybami `Neplatné IČO` a `Neplatné telefonní číslo`.
* Telefon `+420 ABC 123 456` projde a uloží se s `HTTP 200` (`{"message":"Profile updated successfully."}`).

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Uživatel nemůže odstranit staré firemní IČO z profilu a v databázi vznikají nevalidní telefonní čísla s písmeny.
* **Dopad na testování:** Blokuje průchod `TC-107-PRF`, `TC-108-PRF` a `TC-109-PRF` (testy na defektu padají asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-26_20261201_1811.png`

![Screenshot BR-26 (verify_BR-26_20261201_1811.png)](screenshots/verify_BR-26_20261201_1811.png)
* **Pozorování v Chrome DevTools:**

```text
1) Prázdné IČO & Telefon -> UI blokuje uložení ("Neplatné IČO", "Neplatné telefonní číslo")
2) Telefon "+420 ABC 123 456" -> POST /api/users/edit -> 200 OK {"message":"Profile updated successfully."}
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend & Backend:** Validovat IČO a Telefon pouze pokud jsou po `trim()` neprázdné; u telefonu vynutit regex povolující pouze volitelné `+`, číslice a mezery (9–20 znaků); ořezat okrajové mezery u pole E-mail.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-27 [NAV]: Mobilní navigační menu se po kliknutí na položku automaticky nezavře a překrývá obsah stránky

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[NAV/Mobile] Rozbalené mobilní menu (< 768px) zůstává po kliknutí na položku otevřené a zakrývá obsah cílové stránky`
* **Komponenta:** Frontend / Mobilní navigace (UX)
* **Závažnost (Severity):** Low (UX komplikace na mobilních zařízeních – uživatel musí menu ručně zavřít po každém přechodu)
* **Priorita (Priority):** Low (Existuje workaround ručním kliknutím na ikonu zavření)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (01. 12. 2026)
* **Vázané User Stories:**
  - [`US-24: Dostupnost navigace na mobilních zařízeních`](požadavky_ust_podle_src.md#us-24-dostupnost-navigace-na-mobilních-zařízeních)
* **Související Test Casy:**
  - `TC-118-NAV` (v [`tests/navigation/test_mobile_navigation.py`](../tests/navigation/test_mobile_navigation.py))
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Google Chrome (mobilní emulace `375×667` px)
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 01. 12. 2026

---

#### 📝 Popis problému (Description)
V mobilním zobrazení (viewport `375×667` px, pod breakpointem `768px`) po rozbalení hamburger menu (`☰`) a kliknutí na libovolnou navigační položku (např. „Moje kurzy“) sice proběhne navigace na cílovou trasu (`/my-courses`), ale rozbalené navigační menu (`navigation_links_div`) se automaticky nezavře a nadále překrývá obsah načtené stránky.

---

#### ⚙️ Předpoklady (Preconditions)
1. Přihlášený zákazník (`tester@kitner.cz` / `TajneHeslo123`) v mobilním viewportu `375×667` px.

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Nastav rozlišení prohlížeče na `375×667` px a přihlas se jako zákazník.
2. Klikni na tlačítko mobilního hamburger menu (`☰`).
3. Klikni v rozbaleném menu na položku „Moje kurzy“.
4. Zkontroluj URL a viditelnost rozbaleného menu na cílové stránce.

---

#### ✅ Očekávané chování (Expected Result)
* Prohlížeč přejde na `/my-courses` a mobilní menu se ihned automaticky zavře, aby nezakrývalo obsah stránky.

---

#### ❌ Skutečné chování (Actual Result)
* URL se změní na `http://testovani.kitner.cz/my-courses`, ale panel mobilního menu zůstane rozbalený přes obsah stránky.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Zhoršená použitelnost aplikace na mobilních telefonech.
* **Dopad na testování:** Blokuje průchod `TC-118-NAV` (test na defektu padá asercí).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-27_20261201_1811.png`

![Screenshot BR-27 (verify_BR-27_20261201_1811.png)](screenshots/verify_BR-27_20261201_1811.png)
* **Pozorování v Chrome DevTools:**

```text
Viewport: 375x667 px (mobile)
Akce: Otevření hamburger menu -> kliknutí na "Moje kurzy"
Výsledná URL: http://testovani.kitner.cz/my-courses
Stav menu: navigation_links_div zůstává aktivní a viditelné přes obsah stránky.
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (Navbar komponenta):** Přidat `onClick={() => setIsMenuOpen(false)}` na navigační odkazy (příp. zavírat menu v `useEffect` při změně `location.pathname`).

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-28 [LEC]: Chybějící klientská validace vypsání běhu (`/courses/:id/create-iteration`) a tiché přesměrování při HTTP 422

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[LEC/Validace] Chybějící klientská validace formuláře /courses/:id/create-iteration a tiché přesměrování na detail kurzu při HTTP 422`
* **Komponenta:** Frontend / Validace / Routing
* **Závažnost (Severity):** Medium (Chybějící validace formuláře a klamavé tiché přesměrování bez chybové zpětné vazby; s workaroundem vyplnění všech polí)
* **Priorita (Priority):** Medium (Plánovaná oprava v následujícím sprintu – zhoršuje UX pro lektory při vypisování termínů)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (07. 12. 2026)
* **Vázané User Stories:**
  - [`US-14: Vytvoření nového termínu / běhu kurzu lektorem`](požadavky_ust_podle_src.md#us-14-vytvoření-nového-termínu--běhu-kurzu-lektorem)
* **Související Test Casy:**
  - `TC-36-LEC` (v [`tests/lecturer/test_lecturer.py`](../tests/lecturer/test_lecturer.py), testovací funkce `test_tc36_lec_validation_iteration_required_fields`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Playwright & Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 07. 12. 2026

---

#### 📝 Popis problému (Description)
Formulář pro vypsání nového termínu (běhu) kurzu na trase `/courses/:id/create-iteration` neprovádí žádnou klientskou validaci povinných polí. Při odeslání prázdného formuláře odešle frontend požadavek `POST /api/courses/:id/iterations` (včetně rozbité hodnoty `time: ":undefined"`), backend korektně vrátí **HTTP 422 Unprocessable Content** s výpisem 5 validačních chyb, ale SPA tyto chyby ignoruje a uživatele okamžitě tiše přesměruje na detail kurzu `/courses/:id`, čímž vyvolá klamný dojem, že byl termín uložen.

---

#### ⚙️ Předpoklady (Preconditions)
1. Existuje přihlášený uživatel s rolí **Lektor** a v katalogu existuje kurz s ID `1`.
   - **E-mail:** `lector@lector.com`
   - **Heslo:** `lector@lector.com`

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se do aplikace jako Lektor na `http://testovani.kitner.cz/login`.
2. Otevři v prohlížeči URL: `http://testovani.kitner.cz/courses/1/create-iteration`.
3. Nevyplňuj žádná pole formuláře a klikni na tlačítko odeslání („Přidat iteraci“).
4. Zkontroluj výslednou URL, UI zpětnou vazbu a odpověď požadavku `POST /api/courses/1/iterations` v DevTools Network.

---

#### ✅ Očekávané chování (Expected Result)
* Dle `US-14 AK-3` má systém zůstat na stránce `/courses/1/create-iteration`.
* Zobrazí se srozumitelná validační hláška označující chybějící povinná pole (`timeFrom`, `timeTo`, `dayOfWeek`, `time`, `location`).
* Nesmí dojít k tichému přesměrování na `/courses/1`.

---

#### ❌ Skutečné chování (Actual Result)
* Frontend odešle `POST /api/courses/1/iterations` s prázdnými hodnotami a `time: ":undefined"`.
* Backend vrátí **HTTP 422 Unprocessable Content** s JSON chybami pro všechna 5 polí.
* SPA chybu 422 nezpracuje, nezobrazí žádnou validační hlášku a okamžitě přesměruje prohlížeč na `http://testovani.kitner.cz/courses/1`.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Lektor nemá žádnou zpětnou vazbu o tom, že termín nebyl uložen ani která pole chybí, což vede ke zmatení a chybně nevypsaným kurzům.
* **Bezpečnostní klasifikace:** Není přímá bezpečnostní zranitelnost (chyba validace a řízení stavu formuláře).
* **Dopad na testování:** Blokuje průchod regresního testu `TC-36-LEC`.

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-28_20261207_0923.png`

![Screenshot BR-28 (verify_BR-28_20261207_0923.png)](screenshots/verify_BR-28_20261207_0923.png)
* **Síťová odpověď (`POST /api/courses/1/iterations` -> HTTP 422):**

```json
{
  "message": "The time from field is required. (and 4 more errors)",
  "errors": {
    "timeFrom": ["The time from field is required."],
    "timeTo": ["The time to field is required."],
    "dayOfWeek": ["The day of week field is required."],
    "time": ["The time field must match the format H:i."],
    "location": ["The location field is required."]
  }
}
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (komponenta tvorby iterace):**
   Doplnit klientskou validaci povinných polí před odesláním, ošetřit skládání hodnoty `time` (zamezit `":undefined"`), vyčkat přes `await` na odpověď `POST /api/courses/:id/iterations` a přesměrovat na `/courses/:id` výhradně při HTTP 201; při HTTP 422 vykreslit validační chyby u jednotlivých polí.
2. **Backend API:**
   Backend již správně vrací HTTP 422 s mapou `errors` – stačí jej ponechat beze změny a napojit na něj UI.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-29 [PRF]: Race condition při uložení profilu – `postData()` bez `await` před `navigate('/home')`

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[PRF/Frontend] Formulář profilu volá postData() bez await před navigate('/home') (race condition a ztráta chyb)`
* **Komponenta:** Frontend / Datová konzistence / Routing
* **Závažnost (Severity):** High (Závažné riziko ztráty uložených dat a tichého zahození chyb uložení profilu při latenci nebo souběhu)
* **Priorita (Priority):** High (Ovlivňuje základní uživatelskou správu profilu a způsobuje nestabilitu smoke testu `TC-40-PRF`)
* **Reprodukovatelnost:** Vždy (100 %) – fire-and-forget přesměrování před dokončením `POST` nastává při každém odeslání; projevení starých dat závisí na latenci/souběhu
* **Ověření v prohlížeči:** Reprodukováno (07. 12. 2026)
* **Vázané User Stories:**
  - [`US-17: Úprava osobních údajů v uživatelském profilu`](požadavky_ust_podle_src.md#us-17-úprava-osobních-údajů-v-uživatelském-profilu)
* **Související Test Casy:**
  - `TC-40-PRF` (v [`tests/profile/test_profile.py`](../tests/profile/test_profile.py), testovací funkce `test_tc40_prf_display_and_update_profile`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Playwright & Chrome DevTools (ověřeno i pod `Slow 3G`)
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 07. 12. 2026

---

#### 📝 Popis problému (Description)
V komponentě `Profile.jsx` (ř. 91–97) volá obsluha odeslání formuláře `handleSubmit` asynchronní funkci `postData()` bez klíčového slova `await` a bezprostředně poté provede `navigate('/home')`. Aplikace tak přesměruje uživatele na domovskou stránku ještě v době, kdy je požadavek `POST /api/users/edit` ve stavu `pending`. Při pomalejším připojení, rychlém návratu na `/profile`, souběžných požadavcích nebo chybě serveru (HTTP 422/500) uživatel vidí staré neaktualizované údaje (v běhu `TC-40-PRF` zůstalo IČO `'19429410'` místo `'75909448'`) a případná chyba uložení je zcela tiše zahozena.

---

#### ⚙️ Předpoklady (Preconditions)
1. Existuje přihlášený uživatel s rolí **Zákazník**.
   - **E-mail:** `tester@kitner.cz`
   - **Heslo:** `TajneHeslo123`

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se do aplikace jako Zákazník na `http://testovani.kitner.cz/login`.
2. Otevři v prohlížeči URL: `http://testovani.kitner.cz/profile` a otevři DevTools -> Network (volitelně nastav throttling `Slow 3G`).
3. Změň hodnotu IČO na jiné platné IČO (např. `25596641`) a telefon na `+420 777 888 999`.
4. Klikni na tlačítko „Uložit“ a okamžitě sleduj adresní řádek a stav požadavku `POST /api/users/edit` v Network panelu.

---

#### ✅ Očekávané chování (Expected Result)
* Aplikace vyčká (`await`) na dokončení požadavku `POST /api/users/edit`.
* Teprve po potvrzení úspěšného uložení (HTTP 200) aktualizuje stav uživatele a přesměruje na `/home`.
* Při chybě serveru zůstane na `/profile` a zobrazí chybovou hlášku; po následném otevření `/profile` musí být vždy zobrazena nově uložená data.

---

#### ❌ Skutečné chování (Actual Result)
* Ihned po kliknutí na „Uložit“ dojde k přesměrování URL na `http://testovani.kitner.cz/home`, zatímco požadavek `POST http://testovani.kitner.cz/api/users/edit` je v síťovém panelu stále ve stavu **`[pending]`**.
* Přesměrování probíhá stylem fire-and-forget bez ověření, zda server data skutečně uložil, což vytváří race condition vůči následnému `GET /api/user` a může způsobit zobrazení starých dat nebo tiché zahození chyby.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Uživatel se domnívá, že změny profilu (IČO, telefon, e-mail) byly uloženy, přestože požadavek ještě nedoběhl nebo selhal. Vede to k nekonzistentním fakturačním/kontaktním údajům.
* **Bezpečnostní klasifikace:** Spolehlivost a integrita dat (Race Condition v klientovi).
* **Dopad na testování:** Způsobuje flakiness a pády smoke testu `TC-40-PRF`.

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-29_20261207_0923.png`

![Screenshot BR-29 (verify_BR-29_20261207_0923.png)](screenshots/verify_BR-29_20261207_0923.png)
* **Zdrojový kód (`app_src/kitner/resources/js/pages/Profile.jsx:91-97`):**

```javascript
const handleSubmit = (e) => {
    e.preventDefault();
    if (validateInputs()) {
        postData();
        navigate(`/home`);
    }
};
```

* **Pozorování ze sítě (DevTools `Slow 3G`):** Po kliknutí na „Uložit“ se URL okamžitě změnila na `/home`, přičemž `POST /api/users/edit` byl stále ve stavu `[pending]`.

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (`Profile.jsx`):**
   Změnit `handleSubmit` na `async`, zavolat `await postData()`, ověřit úspěšný návratový stav (HTTP 2xx), aktualizovat kontext uživatele (`getUser()`) a teprve poté zavolat `navigate('/home')`. Během ukládání deaktivovat tlačítko „Uložit“ (ochrana proti dvojkliku).
2. **Backend API:**
   Ponechat `POST /api/users/edit` s návratem aktualizovaného objektu uživatele v JSON odpovědi.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-30 [LEC]: Backend `POST /api/courses` přijímá nulovou/zápornou kapacitu i cenu a neomezuje délku textů

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[LEC/Validace] POST /api/courses přijímá nulovou kapacitu (0), zápornou cenu (-1) a neomezuje délku textových polí`
* **Komponenta:** Backend / Frontend / Validace
* **Závažnost (Severity):** Medium (Chybějící validační omezení číselných a textových polí umožňuje uložit byznysově nesmyslné kurzy)
* **Priorita (Priority):** Medium (Plánovaná oprava v následujícím sprintu – integrita katalogu kurzů)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (07. 12. 2026)
* **Vázané User Stories:**
  - [`US-13: Vytvoření nového kurzu lektorem`](požadavky_ust_podle_src.md#us-13-vytvoření-nového-kurzu-lektorem)
* **Související Test Casy:**
  - `TC-98-LEC` (v [`tests/lecturer/test_lecturer.py`](../tests/lecturer/test_lecturer.py), testovací funkce `test_tc98_lec_course_boundary_values_and_whitespace`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Playwright & Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 07. 12. 2026

---

#### 📝 Popis problému (Description)
Endpoint `POST /api/courses` (`CourseController.php:52-57`) validuje pole `capacity` pouze jako `required|integer` a pole `price` jako `required|numeric` bez minimálních limitů (`min:1`, resp. `min:0`), a pro `name` a `description` neobsahuje žádné omezení maximální délky (`max:255`). Ani frontend tyto hodnoty neblokuje. Lektor tak může uložit kurz s kapacitou `0` a zápornou cenou `-1 Kč`, který se okamžitě zobrazí ve veřejném katalogu kurzů.

---

#### ⚙️ Předpoklady (Preconditions)
1. Existuje přihlášený uživatel s rolí **Lektor**.
   - **E-mail:** `lector@lector.com`
   - **Heslo:** `lector@lector.com`

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se do aplikace jako Lektor na `http://testovani.kitner.cz/login`.
2. Otevři v prohlížeči URL: `http://testovani.kitner.cz/courses/create`.
3. Vyplň pole:
   - Název kurzu: `BR30 Verify BVA Kurz`
   - Popis: `Test nulove kapacity a zaporne ceny`
   - Kapacita: `0`
   - Cena: `-1`
4. Klikni na tlačítko „Vytvořit kurz“ a zkontroluj odpověď `POST /api/courses` i katalog na `/courses`.

---

#### ✅ Očekávané chování (Expected Result)
* Formulář i backend API odmítnou kapacitu menší než `1` (např. `0`, záporná či desetinná čísla) a zápornou cenu (`-1`), případně extrémně dlouhý název (>255 znaků).
* Backend vrátí **HTTP 422 Unprocessable Content** s validačními chybami a uživatel zůstane na `/courses/create`.
* Kurz s nulovou kapacitou a zápornou cenou nesmí být uložen do databáze ani zobrazen v katalogu.

---

#### ❌ Skutečné chování (Actual Result)
* Požadavek `POST http://testovani.kitner.cz/api/courses` vrátil **HTTP 201 Created** (`id: 1854`).
* Uživatel byl přesměrován na `/courses/` a v katalogu se veřejně zobrazuje kurz `BR30 Verify BVA Kurz` s hodnotami `Kapacita: 0` a `Cena: -1 Kč`.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Zveřejnění kurzů se zápornou cenou a nulovou kapacitou poškozuje důvěryhodnost portálu a může způsobit chyby v následném zápisu nebo fakturaci.
* **Bezpečnostní klasifikace:** Nedostatečná validace vstupů (CWE-20: Improper Input Validation).
* **Dopad na testování:** Blokuje průchod regresního BVA testu `TC-98-LEC`.

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-30_20261207_0923.png`

![Screenshot BR-30 (verify_BR-30_20261207_0923.png)](screenshots/verify_BR-30_20261207_0923.png)
* **Síťová odpověď (`POST /api/courses` -> HTTP 201 Created):**

```json
{
  "name": "BR30 Verify BVA Kurz",
  "description": "Test nulove kapacity a zaporne ceny",
  "capacity": "0",
  "price": "-1",
  "updated_at": "2026-12-07T08:17:36.000000Z",
  "created_at": "2026-12-07T08:17:36.000000Z",
  "id": 1854
}
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Backend API (`CourseController.php:52-57`):**
   Zpřísnit pravidla validace na:
   `'name' => 'required|string|max:255'`, `'description' => 'required|string|max:5000'`, `'capacity' => 'required|integer|min:1'`, `'price' => 'required|numeric|min:0'`.
2. **Frontend (`CreateCourse.jsx`):**
   Doplnit odpovídající klientskou validaci (`min="1"` pro kapacitu, `min="0"` pro cenu) a zobrazovat validační chyby z HTTP 422.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-31 [SEC]: Chybějící frontendová ochrana `/courses/:id/participants` pro Zákazníka → pád Reactu (`TypeError`) po API HTTP 403

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[SEC/RBAC] Chybějící SPA role guard na /courses/:id/participants způsobí u Zákazníka pád Reactu (TypeError) na bílou obrazovku po HTTP 403`
* **Komponenta:** Frontend / Autorizace (RBAC) / Routing
* **Závažnost (Severity):** Medium (Pád celé SPA na bílou obrazovku bez navigace při neoprávněném přístupu; backend PII chrání přes HTTP 403)
* **Priorita (Priority):** Medium (Plánovaná oprava v následujícím sprintu – narušuje RBAC UX i stabilitu frontendu)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (07. 12. 2026)
* **Vázané User Stories:**
  - [`US-15: Zobrazení seznamu přihlášených účastníků kurzu`](požadavky_ust_podle_src.md#us-15-zobrazení-seznamu-přihlášených-účastníků-kurzu)
  - [`US-18: Kontrola oprávnění a ochrana tras (RBAC)`](požadavky_ust_podle_src.md#us-18-kontrola-oprávnění-a-ochrana-tras-rbac)
* **Související Test Casy:**
  - `TC-38-LEC` (v [`tests/lecturer/test_lecturer.py`](../tests/lecturer/test_lecturer.py), testovací funkce `test_tc38_lec_unauthorized_cannot_access_participants`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Playwright & Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 07. 12. 2026

---

#### 📝 Popis problému (Description)
V routeru `App.jsx:47` není trasa `/courses/:id/participants` chráněna kontrolou role `user.role_id` (pouze přihlášením uživatele). Když přihlášený **Zákazník** otevře URL `/courses/1/participants`, komponenta `CourseParticipants` provede požadavek `GET /api/courses/iterations/1/enrolled`, na který backend správně odpoví **HTTP 403 Forbidden** (`{"error":"Only lecturers can view enrolled customers"}`). Frontend však stav 403 ani `null` hodnotu neošetří a zavolá `data.map(...)` nad `null`, čímž celá React aplikace spadne s neošetřenou výjimkou `TypeError` na prázdnou bílou obrazovku bez horní navigace.

---

#### ⚙️ Předpoklady (Preconditions)
1. Existuje přihlášený uživatel s rolí **Zákazník**.
   - **E-mail:** `tester@kitner.cz`
   - **Heslo:** `TajneHeslo123`

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se do aplikace jako Zákazník na `http://testovani.kitner.cz/login`.
2. Zadej do adresního řádku prohlížeče URL: `http://testovani.kitner.cz/courses/1/participants` a potvrď.
3. Sleduj vykreslenou stránku, síťovou odpověď `GET /api/courses/iterations/1/enrolled` a výpis JS konzole v DevTools.

---

#### ✅ Očekávané chování (Expected Result)
* Dle `US-15 AK-5` a `US-18` má frontend Zákazníka přesměrovat na katalog `/courses` (nebo zobrazit korektní stránku 403 se zachovanou navigací).
* Nesmí dojít k pádu Reactu (`Uncaught TypeError`) ani ke zmizení navigační lišty.

---

#### ❌ Skutečné chování (Actual Result)
* URL zůstane na `http://testovani.kitner.cz/courses/1/participants`.
* Backend vrátí `GET /api/courses/iterations/1/enrolled` -> **HTTP 403 Forbidden** (`{"error":"Only lecturers can view enrolled customers"}`).
* V JS konzoli vznikne neošetřená chyba `Uncaught TypeError: Cannot read properties of null (reading 'map')` a celá stránka se vykreslí jako prázdná bílá obrazovka bez navigace.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Neoprávněný přechod na URL zcela rozbije SPA relaci (bílá obrazovka bez možnosti navigace zpět mimo ruční přepsání URL).
* **Bezpečnostní klasifikace:** OWASP Top 10:2021 – A01 (Broken Access Control – chybějící klientský role guard) + neošetřené chybové stavy (Improper Error Handling). Osobní údaje (PII) účastníků neunikají díky backendové kontrole HTTP 403.
* **Dopad na testování:** Blokuje průchod smoke testu `TC-38-LEC`.

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-31_20261207_0923.png`

![Screenshot BR-31 (verify_BR-31_20261207_0923.png)](screenshots/verify_BR-31_20261207_0923.png)
* **Chybový výpis z JS konzole a sítě:**

```text
GET http://testovani.kitner.cz/api/courses/iterations/1/enrolled -> 403 (Forbidden)
Response: {"error":"Only lecturers can view enrolled customers"}

Console:
Failed to load resource: the server responded with a status of 403 (Forbidden)
TypeError: Cannot read properties of null (reading 'map')
Uncaught TypeError: Cannot read properties of null (reading 'map')
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (`App.jsx` + `CourseParticipants.jsx`):**
   Přidat role guard (`RequireLecturer`) na všechny lektorské routy (včetně `/courses/:id/participants`) s přesměrováním na `/courses`. Současně v `CourseParticipants.jsx` defenzivně kontrolovat `Array.isArray(data)` a ošetřit HTTP 403 v `catch` bloku (plus přidat React Error Boundary).
2. **Backend API:**
   Backend již korektně vrací HTTP 403 – ponechat beze změny.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-32 [SEC]: Chybějící frontendová ochrana `/courses/:id/create-iteration` pro Zákazníka a `/courses/:id/register` pro Lektora

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[SEC/RBAC] Chybějící SPA role guard – /courses/:id/create-iteration přístupné Zákazníkovi a /courses/:id/register přístupné Lektorovi`
* **Komponenta:** Frontend / Autorizace (RBAC) / Routing
* **Závažnost (Severity):** High (Porušení oddělení rolí RBAC v obou směrech – neoprávněným rolím se vykreslí kompletní formuláře cizích operací)
* **Priorita (Priority):** Medium (Plánovaná oprava v následujícím sprintu v návaznosti na centrální opravu RBAC guardů spolu s `BR-01` a `BR-31`)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (07. 12. 2026)
* **Vázané User Stories:**
  - [`US-11: Přihlášení (zápis) zákazníka na termín kurzu`](požadavky_ust_podle_src.md#us-11-přihlášení-zápis-zákazníka-na-termín-kurzu)
  - [`US-14: Vytvoření nového termínu / běhu kurzu lektorem`](požadavky_ust_podle_src.md#us-14-vytvoření-nového-termínu--běhu-kurzu-lektorem)
  - [`US-18: Kontrola oprávnění a ochrana tras (RBAC)`](požadavky_ust_podle_src.md#us-18-kontrola-oprávnění-a-ochrana-tras-rbac)
* **Související Test Casy:**
  - `TC-44-SEC` (v [`tests/security/test_security.py`](../tests/security/test_security.py), testovací funkce `test_tc44_sec_customer_cannot_access_create_course`)
  - `TC-45-SEC` (v [`tests/security/test_security.py`](../tests/security/test_security.py), testovací funkce `test_tc45_sec_lecturer_cannot_enroll_in_courses`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Playwright & Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 07. 12. 2026

---

#### 📝 Popis problému (Description)
Klientský router `App.jsx` (ř. 44 a 46) zpřístupňuje všechny routy uvnitř `<AuthLayout/>` jakémukoliv přihlášenému uživateli bez kontroly jeho role (`customer` vs. `lector`). V důsledku toho dochází k obousměrnému narušení RBAC na frontendu (rozšíření nálezu `BR-01`):
1. **Lektor** může přímým zadáním URL `/courses/1/register` otevřít zákaznický formulář „Registrace kurzu“ (`IČ`, `Telefon`, `Nezávazná registrace`).
2. **Zákazník** může přímým zadáním URL `/courses/1/create-iteration` otevřít lektorský formulář „Přidat iteraci“ (`Zahájení kurzu`, `Ukončení kurzu`, `Den konání`, `Čas konání`, `Místo/forma kurzu`).

---

#### ⚙️ Předpoklady (Preconditions)
1. Existují účty pro role **Lektor** i **Zákazník** a v katalogu existuje kurz s ID `1`.
   - **Lektor:** `lector@lector.com` / `lector@lector.com`
   - **Zákazník:** `tester@kitner.cz` / `TajneHeslo123`

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. **Scénář A (Lektor -> zápis na kurz):** Přihlas se jako Lektor (`lector@lector.com`) a otevři přímo URL `http://testovani.kitner.cz/courses/1/register`.
2. Ověř, zda se zobrazí formulář „Registrace kurzu“.
3. **Scénář B (Zákazník -> vypsání termínu):** Odhlas se, přihlas se jako Zákazník (`tester@kitner.cz`) a otevři přímo URL `http://testovani.kitner.cz/courses/1/create-iteration`.
4. Ověř, zda se zobrazí formulář „Přidat iteraci“.

---

#### ✅ Očekávané chování (Expected Result)
* Dle `US-11 AK-5`, `US-14 AK-1` a `US-18` nesmí Lektor přistoupit k registračnímu formuláři `/courses/:id/register` a Zákazník nesmí přistoupit k formuláři `/courses/:id/create-iteration`.
* Neoprávněná role musí být okamžitě přesměrována (např. na `/courses`) nebo obdržet stránku `403 Forbidden`, a formulář se nesmí vůbec vykreslit.

---

#### ❌ Skutečné chování (Actual Result)
* **Scénář A:** Lektor zůstane na `http://testovani.kitner.cz/courses/1/register` a vykreslí se mu kompletní zákaznický formulář „Registrace kurzu“.
* **Scénář B:** Zákazník zůstane na `http://testovani.kitner.cz/courses/1/create-iteration` a vykreslí se mu kompletní lektorský formulář pro vypsání běhu kurzu („Přidat iteraci“).

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Uživatelé obou rolí mají přístup k rozhraním určeným pro jinou roli, což porušuje specifikaci RBAC a mate uživatele.
* **Bezpečnostní klasifikace:** OWASP Top 10:2021 – A01 (Broken Access Control – chybějící role-based route guards v SPA).
* **Dopad na testování:** Blokuje průchod bezpečnostních testů `TC-44-SEC` a `TC-45-SEC`.

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-32_20261207_0923.png`

![Screenshot BR-32 (verify_BR-32_20261207_0923.png)](screenshots/verify_BR-32_20261207_0923.png)
* **Doplňující screenshot (Zákazník na `/courses/1/create-iteration`):** `docs/screenshots/verify_BR-32_customer_20261207_0923.png`

![Screenshot BR-32 (verify_BR-32_customer_20261207_0923.png)](screenshots/verify_BR-32_customer_20261207_0923.png)
* **Zdrojový kód (`app_src/kitner/resources/js/App.jsx:44-47`):**

```jsx
<Route path="/courses/:id/register" element={<CourseRegistration/>}/>
<Route path="/courses/create" element={<CreateCourse/>}/>
<Route path="/courses/:id/create-iteration" element={<CreateCourseIteration/>}/>
<Route path="/courses/:id/participants" element={<CourseParticipants/>}/>
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (`App.jsx`):**
   Zavést dedikované route guardy podle role uživatele (`RequireRole role="lector"` pro `/courses/create`, `/courses/:id/create-iteration`, `/courses/:id/participants` a `RequireRole role="customer"` pro `/courses/:id/register`, `/my-courses`) s přesměrováním na `/courses`.
2. **Backend API:**
   Ověřit, že všechny odpovídající `POST`/`GET` endpointy (`/api/courses/:id/iterations`, `/api/courses/enroll/:id`) striktně vrací HTTP 403 pro neoprávněnou roli.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-33 [SEC]: `POST /api/courses` ukládá `uploaded_file` do veřejného úložiště `public/` bez backendové validace MIME typu a přípony

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[SEC/Upload] POST /api/courses ukládá libovolný soubor (např. .txt) do public/ bez backendové validace MIME typu a přípony`
* **Komponenta:** Backend / Bezpečnost (Upload) / Validace
* **Závažnost (Severity):** High (Bezpečnostní zranitelnost Unrestricted File Upload – OWASP A04/A03, chybějící serverová validace typu a velikosti souboru)
* **Priorita (Priority):** High (Bezpečnostní riziko ukládání nevalidovaných souborů do veřejného adresáře `storage/app/public/`)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (07. 12. 2026 – samostatný běh v Chromiu/Playwright na výjimku kvůli NFD/NFC chybě MCP `upload_file` na macOS)
* **Vázané User Stories:**
  - [`US-13: Vytvoření nového kurzu lektorem`](požadavky_ust_podle_src.md#us-13-vytvoření-nového-kurzu-lektorem)
* **Související Test Casy:**
  - `TC-99-LEC` (v [`tests/lecturer/test_lecturer.py`](../tests/lecturer/test_lecturer.py), testovací funkce `test_tc99_lec_image_aspect_ratio_tolerance_and_invalid_format`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Playwright (nezávislá reprodukce mimo `pytest`)
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 07. 12. 2026

---

#### 📝 Popis problému (Description)
Endpoint `POST /api/courses` (`app_src/kitner/app/Http/Controllers/API/CourseController.php:67-71`) neobsahuje žádnou backendovou validaci pole `uploaded_file` (chybí pravidla `image`, `mimes:jpeg,png,webp`, `max:...` i kontrola rozměrů/poměru stran). Jakýkoliv soubor odeslaný v `multipart/form-data` (včetně prostého textu `.txt` s `Content-Type: text/plain` či potenciálně nebezpečných typů jako `.html`/`.svg`) je bez kontroly přijat, uložen metodou `$uploadedFile->store('public')` do veřejně servírované složky `storage/app/public/` a navázán na nově vytvořený kurz (`BR-24` pokrývá chybějící FE validaci; `BR-33` eviduje chybějící bezpečnostní validaci na backendu).

---

#### ⚙️ Předpoklady (Preconditions)
1. Existuje přihlášený uživatel s rolí **Lektor** a připravený neobrazový soubor `br33_test.txt` (`text/plain`).
   - **E-mail:** `lector@lector.com`
   - **Heslo:** `lector@lector.com`

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se do aplikace jako Lektor na `http://testovani.kitner.cz/login`.
2. Na stránce `http://testovani.kitner.cz/courses/create` vyplň platné údaje kurzu, nahraj neobrazový soubor `br33_test.txt` a odešli formulář (nebo odešli autentizovaný `multipart/form-data` požadavek `POST http://testovani.kitner.cz/api/courses` s polem `uploaded_file=@br33_test.txt;type=text/plain`).
3. Zkontroluj HTTP status, JSON odpověď a pole `uploaded_file.file_link` na detailu nově založeného kurzu.

---

#### ✅ Očekávané chování (Expected Result)
* Backend `POST /api/courses` musí validovat typ, MIME, příponu i velikost nahraného souboru (povolit výhradně podporované rastrové obrázky, např. `image|mimes:jpeg,png,webp|max:2048`).
* Pro neobrazový `.txt` soubor musí server vrátit **HTTP 422 Unprocessable Content** s validační chybou.
* Soubor nesmí být uložen do `storage/app/public/` ani přiřazen ke kurzu.

---

#### ❌ Skutečné chování (Actual Result)
* Formulář `/courses/create` nezobrazil žádnou validační chybu a kurz byl založen (`HTTP 201`, `id: 1861`).
* Přímý `multipart/form-data` požadavek `POST /api/courses` s `uploaded_file=br33_test.txt` (`text/plain`) vrátil **HTTP 201 Created** (`id: 1862`, `uploaded_file_id: 146`) a uložil neobrazový soubor přímo do veřejného úložiště jako `http://testovani.kitner.cz/storage/app/public/tww4NeBXMPVjIRY71klk9JUlRn8pm93pYHpYElA3.txt`.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Umožňuje ukládat libovolný nevalidovaný obsah do veřejného úložiště portálu, rozbíjí náhledové obrázky kurzů a umožňuje zneužití úložiště (hosting cizího/škodlivého obsahu, Stored XSS při nahrání `.svg`/`.html`).
* **Bezpečnostní klasifikace:** OWASP Top 10:2021 – A04 (Insecure Design) / A03 (Injection – Unrestricted File Upload, CWE-434).
* **Dopad na testování:** Souvisí s pádem testu `TC-99-LEC` (spolu s `BR-24`).

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-33_20261207_0934.png`

![Screenshot BR-33 (verify_BR-33_20261207_0934.png)](screenshots/verify_BR-33_20261207_0934.png)
* **Síťová odpověď (`POST /api/courses` s `uploaded_file=br33_test.txt` -> HTTP 201 Created):**

```json
{
  "name": "BR33 Verify Direct Upload TXT",
  "description": "Direct multipart upload .txt bez MIME validace",
  "capacity": "10",
  "price": "1000",
  "updated_at": "2026-12-07T08:35:14.000000Z",
  "created_at": "2026-12-07T08:35:14.000000Z",
  "id": 1862,
  "uploaded_file_id": 146,
  "uploaded_file": {
    "file_link": "http://testovani.kitner.cz/storage/app/public/tww4NeBXMPVjIRY71klk9JUlRn8pm93pYHpYElA3.txt",
    "id": 146
  }
}
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Backend API (`CourseController.php:52-71`):**
   Doplnit do `$request->validate([...])` striktní pravidlo pro soubor:
   `'uploaded_file' => 'nullable|file|image|mimes:jpeg,jpg,png,webp|max:2048'`
   (plus případnou kontrolu poměru stran 16:9 v 5% toleranci). Nikdy neukládat libovolné soubory bez kontroly MIME/magic bytes.
2. **Frontend (`CreateCourse.jsx`):**
   Přidat `accept="image/jpeg,image/png,image/webp"` a klientskou validaci typu/velikosti s korektním zobrazením HTTP 422 chyb (viz též `BR-24`).

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-34 [PRF]: Formulář profilu (`/profile`) přijme a uloží neplatné krátké telefonní číslo (`123`) bez validační chyby

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[PRF/Validace] Formulář uživatelského profilu na /profile přijme neplatné krátké telefonní číslo ("123") a uloží jej přes POST /api/users/edit s HTTP 200`
* **Komponenta:** Frontend & Backend API / Uživatelský profil (`/profile`, `POST /api/users/edit`)
* **Závažnost (Severity):** Medium (Narušení datové integrity kontaktních údajů v profilu – lze uložit neplatné 3místné telefonní číslo; s workaroundem ručního zadání platného čísla)
* **Priorita (Priority):** Medium (Plánovaná oprava v následujícím sprintu – přímé porušení validačních požadavků `US-17`, souvisí s `BR-26`)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (07. 12. 2026)
* **Vázané User Stories:**
  - [`US-17: Zobrazení a aktualizace uživatelského profilu`](požadavky_ust_podle_src.md#us-17-zobrazení-a-aktualizace-uživatelského-profilu)
* **Související Test Casy:**
  - `TC-41-PRF` (v [`tests/profile/test_profile.py`](../tests/profile/test_profile.py), testovací funkce `test_tc41_prf_ico_and_phone_validation_in_profile[short-phone]`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Google Chrome / Chrome DevTools
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 07. 12. 2026

---

#### 📝 Popis problému (Description)
Formulář pro úpravu uživatelského profilu na trase `/profile` nevaliduje minimální délku ani formát telefonního čísla při zadání krátké hodnoty (např. `123`). Po odeslání formuláře s platným IČO (`25596641`) a 3místným telefonním číslem (`123`) nedojde na frontendu ani na backendu k žádnému odmítnutí: endpoint `POST /api/users/edit` vrátí `HTTP 200 OK`, aplikace uživatele přesměruje na `/home` a po návratu na `/profile` je neplatná hodnota `123` trvale uložena v databázi (souvisí s širším problémem validace profilu v `BR-26`).

---

#### ⚙️ Předpoklady (Preconditions)
1. Existuje přihlášený uživatel s rolí **Zákazník**.
   - **E-mail:** `tester@kitner.cz`
   - **Heslo:** `TajneHeslo123`

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se do aplikace na `http://testovani.kitner.cz/login` účtem `tester@kitner.cz`.
2. Otevři stránku `http://testovani.kitner.cz/profile`.
3. Do pole **IČO** zadej platné IČO `25596641` a do pole **Telefon** zadej krátké neplatné číslo `123`.
4. Klikni na tlačítko **Uložit** a sleduj požadavek `POST /api/users/edit` v DevTools Network.
5. Po přesměrování na `/home` otevři znovu `http://testovani.kitner.cz/profile` a zkontroluj uloženou hodnotu pole **Telefon**.

---

#### ✅ Očekávané chování (Expected Result)
* Formulář zůstane na `/profile` a u pole **Telefon** se zobrazí čitelná validační chyba (`phone_error`) informující o neplatném formátu/délce telefonního čísla (min. 9 číslic).
* Backend `POST /api/users/edit` odmítne krátké neplatné telefonní číslo s `HTTP 422 Unprocessable Content`.
* Neplatná hodnota `123` se do databáze neuloží.

---

#### ❌ Skutečné chování (Actual Result)
* Nezobrazí se žádná klientská ani serverová validační chyba.
* Požadavek `POST http://testovani.kitner.cz/api/users/edit` (`multipart/form-data`) projde s **`HTTP 200 OK`** a odpovědí `{"message":"Profile updated successfully."}`.
* Aplikace okamžitě přesměruje na `http://testovani.kitner.cz/home` a po návratu na `/profile` je v poli **Telefon** trvale uložena hodnota `123`.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Uživatelé si mohou do profilu uložit neplatné/neúplné telefonní číslo, což znemožňuje následný kontakt ze strany organizátora kurzu a degraduje kvalitu zákaznických dat.
* **Dopad na testování:** Blokuje průchod parametrizované varianty `TC-41-PRF` (`test_tc41_prf_ico_and_phone_validation_in_profile[short-phone]`), která na defektu poctivě padá asercí.

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-34_20261207_1035.png`

![Screenshot BR-34 (verify_BR-34_20261207_1035.png)](screenshots/verify_BR-34_20261207_1035.png)
* **Síťová odpověď v Chrome DevTools:**

```text
POST http://testovani.kitner.cz/api/users/edit (multipart/form-data)
Payload: name="Test Tester", email="tester@kitner.cz", ico="25596641", phone="123"
Status: 200 OK
Response: {"message":"Profile updated successfully."}
Result: Redirect na /home; po návratu na /profile je v poli Telefon uloženo "123" bez chybové hlášky.
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (`Profile.jsx`):** Zpřesnit klientskou validaci pole Telefon — pokud není prázdné, vyžadovat platný telefonní formát (např. volitelné `+`, číslice a mezery, min. 9 číslic) a při chybě zobrazit `phone_error` bez odeslání požadavku.
2. **Backend API (`POST /api/users/edit`):** Doplnit odpovídající serverovou validaci (`nullable|regex:/^\+?[0-9\s]{9,20}$/`) vracející `HTTP 422` při neplatném formátu (sjednotit společně s opravou `BR-26`).

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-35 [SEC]: Chybějící přesměrování URL pro nepřihlášeného uživatele (Guest) na chráněných trasách v `App.jsx`

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[SEC/Routing] Nepřihlášený uživatel (Guest) při přímém přístupu na chráněné URL (/profile, /my-courses, /home, /courses/create, /courses/:id/create-iteration, /courses/:id/participants, /courses/:id/register) není přesměrován na /courses ani /login`
* **Komponenta:** Frontend / Routing / Autorizace (`App.jsx`, React Router)
* **Závažnost (Severity):** Medium (Chybné klientské směrování v SPA bez aktualizace URL + neošetřený `GET /api/user [401]` a `Uncaught (in promise)` v konzoli; citlivá data ani privátní formuláře se nepřihlášenému uživateli nevykreslí)
* **Priorita (Priority):** Medium (Plánovaná oprava v následujícím sprintu – porušení požadavků `US-18` a `US-03`, nekonzistentní URL a historie prohlížeče)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (07. 12. 2026)
* **Vázané User Stories:**
  - [`US-18: Řízení přístupu na základě rolí (RBAC)`](požadavky_ust_podle_src.md#us-18-řízení-přístupu-na-základě-rolí-rbac)
  - [`US-03: Odhlášení uživatele`](požadavky_ust_podle_src.md#us-03-odhlášení-uživatele)
* **Související Test Casy:**
  - `TC-43-SEC` (v [`tests/security/test_security.py`](../tests/security/test_security.py), testovací funkce `test_tc43_sec_unauthenticated_private_url_access_blocked` – všech 7 parametrizovaných tras)
  - `TC-11-AUTH` (v [`tests/auth/test_logout.py`](../tests/auth/test_logout.py), testovací funkce `test_tc11_auth_login_and_logout_lifecycle`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Google Chrome / Chrome DevTools & Chromium / Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 07. 12. 2026

---

#### 📝 Popis problému (Description)
Klientský směrovač aplikace (`App.jsx`) při přímém přístupu nepřihlášeného uživatele (**Guest**) na chráněné privátní, zápisové nebo lektorské URL adresy neprovádí skutečné přesměrování (`<Navigate to="/courses" replace />` resp. `/login`).

Místo přesměrování zůstane původní chráněná URL v adresním řádku prohlížeče a aplikace pod ní pouze vykreslí náhradní komponentu (veřejný katalog kurzů u 6 tras, u `/courses/1/register` dokonce formulář registrace nového účtu). Současně na pozadí pokaždé selže požadavek `GET /api/user` s `HTTP 401 Unauthorized` a v konzoli prohlížeče se zaloguje neošetřená výjimka `Uncaught (in promise) I`.

---

#### ⚙️ Předpoklady (Preconditions)
1. Uživatel není přihlášen (role **Návštěvník / Guest** – čistá relace bez aktivního přihlášení, v horní navigaci je vidět odkaz `Přihlásit se`).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Otevři prohlížeč v odhlášeném stavu (Guest) a ověř na `http://testovani.kitner.cz/courses`, že v navigaci je tlačítko `Přihlásit se`.
2. Zadej přímo do adresního řádku prohlížeče kteroukoli z chráněných URL:
   - `http://testovani.kitner.cz/profile`
   - `http://testovani.kitner.cz/my-courses`
   - `http://testovani.kitner.cz/home`
   - `http://testovani.kitner.cz/courses/create`
   - `http://testovani.kitner.cz/courses/1/create-iteration`
   - `http://testovani.kitner.cz/courses/1/participants`
   - `http://testovani.kitner.cz/courses/1/register`
3. Vyčkej na dokončení načítání stránky (`networkidle`).
4. Zkontroluj výslednou URL v adresním řádku prohlížeče, vykreslený obsah a výpis v DevTools Console / Network.

---

#### ✅ Očekávané chování (Expected Result)
* Nepřihlášený uživatel (Guest) je při pokusu o přímý přístup na jakoukoli chráněnou trasu automaticky a deterministicky přesměrován na veřejný katalog kurzů (`http://testovani.kitner.cz/courses`, případně `/login`), takže se změní i URL v adresním řádku prohlížeče.
* Chráněné formuláře, uživatelská data a tabulky účastníků zůstávají skryté.
* V konzoli prohlížeče se nezobrazují neošetřené JavaScriptové výjimky (`Uncaught (in promise)`).

---

#### ❌ Skutečné chování (Actual Result)
* Ani u jedné ze 7 testovaných chráněných tras **nedojde ke změně URL** v adresním řádku – původní chráněná cesta zůstává v URL (např. `http://testovani.kitner.cz/profile`).
* U 6 tras (`/profile`, `/my-courses`, `/home`, `/courses/create`, `/courses/1/create-iteration`, `/courses/1/participants`) se pod původní chráněnou URL vykreslí veřejný katalog kurzů (`Seznam kurzů`).
* U 7. trasy (`/courses/1/register`) se pod původní URL vykreslí registrační formulář nového uživatelského účtu (`Jméno`, `Email`, `Heslo`, `Heslo znovu`, `Registrovat`).
* U všech 7 tras končí na pozadí `GET /api/user` stavem `HTTP 401 Unauthorized` a v konzoli prohlížeče vzniká neošetřená chyba `Uncaught (in promise) I`.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Uživatel vidí v adresním řádku nesoulad mezi URL a obsahem stránky (např. katalog kurzů na `/profile` nebo registraci účtu na `/courses/1/register`), rozbíjí se sdílení odkazů, historie prohlížeče i orientace po odhlášení.
* **Bezpečnostní klasifikace:** OWASP Top 10:2021 – A01 (Broken Access Control – nekonzistentní frontendový route guard) & chybějící error handling autentizačního dotazu (`GET /api/user`).
* **Dopad na testování:** Blokuje průchod všech 7 parametrizovaných variant `TC-43-SEC` v `tests/security/test_security.py` i `TC-11-AUTH` v `tests/auth/test_logout.py`, které na defektu poctivě padají URL asercí.

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-35_20261207_1120.png`

![Screenshot BR-35 (verify_BR-35_20261207_1120.png)](screenshots/verify_BR-35_20261207_1120.png)
* **Chybový výpis z automatizovaného testu (`TC-43-SEC`):**

```text
tests/security/test_security.py:74: in test_tc43_sec_unauthenticated_private_url_access_blocked
    expect(page).to_have_url(courses_page.URL)
E   AssertionError: Page URL expected to be 'http://testovani.kitner.cz/courses'
E   Actual value: http://testovani.kitner.cz/profile
E   Call log:
E     - Expect "to_have_url" with timeout 5000ms
E       11 × unexpected value "http://testovani.kitner.cz/profile"
```

* **Pozorování v Chrome DevTools (živé ověření):**

```text
GET http://testovani.kitner.cz/profile -> 200 OK (URL zůstala /profile, vykreslen katalog kurzů)
GET http://testovani.kitner.cz/api/user -> 401 Unauthorized
Console: Uncaught (in promise) I
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (`App.jsx` / React Router):**
   V chráněných trasách (wrapper `ProtectedRoute` / `RequireAuth`) při chybějící autentizaci namísto pouhého podmíněného vykreslení komponenty `<Courses />` nebo `<Register />` použít deklarativní přesměrování `<Navigate to="/courses" replace />` (případně `<Navigate to="/login" replace />`), aby se správně aktualizovala URL i historie prohlížeče.
2. **Frontend (AuthContext / `GET /api/user`):**
   Ošetřit odpověď `HTTP 401` z `GET /api/user` v bloku `try/catch` jako validní odhlášený stav (`user = null`), aby v konzoli nevznikaly neošetřené výjimky `Uncaught (in promise)`.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-36 [CRS]: Chybějící textová a vizuální indikace plně obsazeného běhu na detailu kurzu (`/courses/:id`)

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[CRS/UI] Chybějící textová a vizuální indikace plně obsazeného běhu na detailu kurzu (/courses/:id)`
* **Komponenta:** Frontend / UI / Detail kurzu
* **Závažnost (Severity):** Low (Chybějící explicitní textová/vizuální indikace stavu plného termínu; samotné tlačítko registrace se korektně nezobrazuje)
* **Priorita (Priority):** Low (UX a srozumitelnost pro zákazníka — lze zařadit do běžného backlogu)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (07. 12. 2026)
* **Vázané User Stories:** 
  - [`US-10: Vizuální indikace a zamezení zápisu při naplněné kapacitě`](požadavky_ust_podle_src.md#us-10-vizuální-indikace-a-zamezení-zápisu-při-naplněné-kapacitě)
* **Související Test Casy:** 
  - `TC-26-CRS` (v [`tests/courses/test_courses.py`](../tests/courses/test_courses.py), testovací funkce `test_tc26_crs_indication_when_capacity_full_or_unauthenticated`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 07. 12. 2026

---

#### 📝 Popis problému (Description)
Na stránce detailu kurzu (`/courses/:id`) v sekci „Vypsané běhy kurzu:“ aplikace u plně obsazených běhů (např. `Kapacita: 1/1` nebo `Kapacita: 12/12`) sice skryje tlačítko „Nezávazná registrace“, ale nezobrazuje žádnou textovou ani vizuální indikaci toho, že je termín plně obsazen (např. štítek „Plně obsazeno“ nebo „Kapacita naplněna“).

Karta plně obsazeného běhu vypadá vizuálně totožně jako karta volného běhu, pouze bez tlačítka — pro zákazníka tak není na první pohled zřejmé, proč se na daný termín nemůže přihlásit.

---

#### ⚙️ Předpoklady (Preconditions)
1. Uživatel je přihlášen v roli **Zákazník (Customer)** (např. `tester@kitner.cz` / `TajneHeslo123` nebo nově registrovaný zákazník).
2. V systému existuje kurz, který má alespoň jeden vypsaný běh s naplněnou kapacitou (např. `/courses/1` s běhy `Kapacita: 12/12` nebo izolovaný kurz s kapacitou `1/1`).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Přihlas se v prohlížeči jako zákazník (`http://testovani.kitner.cz/login`).
2. Otevři detail kurzu s plně obsazeným během: `http://testovani.kitner.cz/courses/1`.
3. V sekci „Vypsané běhy kurzu:“ vyhledej termín s naplněnou kapacitou (např. `Kapacita: 12/12`).
4. Zkontroluj obsah karty daného běhu a přítomnost textové či vizuální indikace plného stavu.

---

#### ✅ Očekávané chování (Expected Result)
* U plně obsazeného běhu se tlačítko „Nezávazná registrace“ nezobrazuje.
* Běh je zároveň jasně textově i vizuálně označen jako plně obsazený (např. štítek/badge „Plně obsazeno“ nebo „Kapacita naplněna“) dle `US-10 AK-3` a `TC-26-CRS`.

---

#### ❌ Skutečné chování (Actual Result)
* Karta plně obsazeného běhu obsahuje pouze texty `Zahájení: ...`, `Ukončení: ...` a `Kapacita: 12/12` (resp. `Kapacita: 1/1`).
* Chybí jakákoliv textová či vizuální indikace plné obsazenosti (žádný štítek „Plně obsazeno“ / „Kapacita naplněna“ ani barevné odlišení stavu).

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Snížená přehlednost a horší uživatelská zkušenost (UX) při výběru termínu kurzu — uživatel musí sám porovnávat číselný poměr obsazenosti, aby zjistil, proč u běhu chybí tlačítko registrace.
* **Bezpečnostní klasifikace:** N/A (čistě funkční/UX defekt).
* **Dopad na testování:** Způsobuje pád regresního testu `TC-26-CRS`.

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-36_20261207_1856.png`

![Screenshot BR-36 (verify_BR-36_20261207_1856.png)](screenshots/verify_BR-36_20261207_1856.png)

* **Chybový výpis z testu (`TC-26-CRS`):**

```text
FAILED tests/courses/test_courses.py::TestCoursesCatalog::test_tc26_crs_indication_when_capacity_full_or_unauthenticated[chromium]
AssertionError: Locator expected to contain text 're.compile('plně\\s+obsazen|kapacita\\s+naplněn|obsazeno|plný', re.IGNORECASE)'
Actual value: Zahájení: 12/1/2026Ukončení: 12/5/2026Kapacita: 1/1
Call log:
  - Expect "to_contain_text" with timeout 5000ms
  - waiting for get_by_test_id("iteration_1")
    14 × locator resolved to <div data-test="iteration_1" data-testid="iteration_1" class="mb-4 p-4 border rounded shadow-md">…</div>
       - unexpected value "Zahájení: 12/1/2026Ukončení: 12/5/2026Kapacita: 1/1"
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (komponenta detailu kurzu / výpisu iterací):**  
   V podmínce `iteration.users_count >= course.capacity` (místo skrytého tlačítka „Nezávazná registrace“) vykreslit srozumitelný stavový štítek/badge s textem `Plně obsazeno` (případně `Kapacita naplněna`) a dedikovaným atributem `data-testid="iteration_full_badge"`.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*

---

### 🐞 BR-37 [ENR]: Chybějící informační zpráva prázdného stavu (Empty State) na stránce „Moje kurzy“ (`/my-courses`)

#### JIRA Ticket Metadata
* **Project:** Demo Login & Courses Portal (`DLCP`)
* **Issue Type:** 🐞 Bug / Defect
* **Summary (Název):** `[ENR/UI] Chybějící informační zpráva prázdného stavu (Empty State) na stránce Moje kurzy (/my-courses)`
* **Komponenta:** Frontend / UI / Moje kurzy
* **Závažnost (Severity):** Low (Chybějící informační text prázdného stavu; stránka jinak nevykazuje chyby ani rozpad layoutu)
* **Priorita (Priority):** Low (UX vylepšení přehlednosti pro nové zákazníky — zařaditelné do backlogu)
* **Reprodukovatelnost:** Vždy (100 %)
* **Ověření v prohlížeči:** Reprodukováno (07. 12. 2026)
* **Vázané User Stories:** 
  - [`US-12: Přehled mých zapsaných kurzů`](požadavky_ust_podle_src.md#us-12-přehled-mých-zapsaných-kurzů)
* **Související Test Casy:** 
  - `TC-48-ENR` (v [`tests/enrollment/test_enrollment.py`](../tests/enrollment/test_enrollment.py), testovací funkce `test_tc48_enr_empty_state_my_courses_without_enrollments`)
* **Prostředí:** Testovací prostředí (`http://testovani.kitner.cz`), Browser: Chromium / Playwright
* **Nahlásil:** Andrea Wanková
* **Datum nálezu:** 07. 12. 2026

---

#### 📝 Popis problému (Description)
Pokud si čerstvě registrovaný zákazník (nebo zákazník bez aktivního zápisu na kurz) otevře sekci „Moje kurzy“ (`/my-courses`), zobrazí se na stránce pouze nadpis `Mé zapsané kurzy` a pod ním zcela prázdný bílý prostor.

Aplikace nezobrazuje žádnou srozumitelnou informační zprávu prázdného stavu (Empty State), která by uživateli sdělila, že zatím nemá žádné zapsané kurzy (případně jej nasměrovala zpět do katalogu kurzů). Jde o obdobný nedostatek jako dříve nahlášený `BR-09` na stránce seznamu účastníků.

---

#### ⚙️ Předpoklady (Preconditions)
1. V systému je zaregistrován a přihlášen nový zákazník bez jakéhokoliv zápisu na kurz (např. `verify_empty_20261207_1855@example.com` / `TajneHeslo123`).

---

#### 👣 Kroky k reprodukci (Steps to Reproduce)
1. Zaregistruj nového uživatele na `http://testovani.kitner.cz/register` (bez zápisu na jakýkoliv kurz).
2. Po přesměrování na `/home` klikni v horní navigaci na položku „Moje kurzy“ (`http://testovani.kitner.cz/my-courses`).
3. Zkontroluj obsah sekce `courses_section` pod nadpisem „Mé zapsané kurzy“.

---

#### ✅ Očekávané chování (Expected Result)
* Stránka `/my-courses` zobrazí nadpis „Mé zapsané kurzy“ a pod ním srozumitelný informační text prázdného stavu (např. *„Zatím nemáte žádné zapsané kurzy.“*) dle `US-12 AK-3` a `TC-48-ENR`.
* Žádná karta kurzu (`course_\d+`) se nezobrazuje.

---

#### ❌ Skutečné chování (Actual Result)
* V kontejneru `courses_section` je přítomen výhradně nadpis `<h1>Mé zapsané kurzy</h1>`.
* Pod nadpisem je prázdná bílá plocha bez jakéhokoliv informačního textu či výzvy k prohlédnutí katalogu.

---

#### ⚠️ Bezpečnostní a byznysový dopad (Security & Business Impact)
* **Byznysový dopad:** Nový uživatel může mít dojem, že se obsah stránky nenačetl nebo došlo k chybě aplikace; chybí přirozená navigace k výběru prvního kurzu.
* **Bezpečnostní klasifikace:** N/A (čistě UX/UI defekt).
* **Dopad na testování:** Způsobuje pád regresního testu `TC-48-ENR`.

---

#### 💻 Technický důkaz a vizuální záznamy (Failure Log & Visual Evidence)
* **Screenshot z živého ověření:** `docs/screenshots/verify_BR-37_20261207_1856.png`

![Screenshot BR-37 (verify_BR-37_20261207_1856.png)](screenshots/verify_BR-37_20261207_1856.png)

* **Chybový výpis z testu (`TC-48-ENR`):**

```text
FAILED tests/enrollment/test_enrollment.py::TestMyCoursesOverview::test_tc48_enr_empty_state_my_courses_without_enrollments[chromium]
AssertionError: Locator expected to contain text 're.compile('nemáte|žádn|prázdn|nejsou|nezapsán|zapsaných\\s+kurzů', re.IGNORECASE)'
Actual value: Mé zapsané kurzy
Call log:
  - Expect "to_contain_text" with timeout 5000ms
  - waiting for get_by_test_id("courses_section")
    14 × locator resolved to <div data-test="courses_section" data-testid="courses_section" class="_coursesSection_1nlxo_1">…</div>
       - unexpected value "Mé zapsané kurzy"
```

---

#### 💡 Doporučené řešení pro vývojáře (Fix Recommendation)
1. **Frontend (komponenta `MyCourses`):**  
   Po dokončení načítání dat z `/api/courses/my` při prázdném poli (`courses.length === 0`) vykreslit informační odstavec s `data-testid="empty_courses_message"`, např.: *„Zatím nemáte zapsané žádné kurzy.“* spolu s odkazem na `/courses`.

---

#### 🔄 Záznam o verifikaci opravy (Verification Log)
* **Datum re-testu:** *(vyplní se po nasazení opravy)*
* **Verifikoval:** *(jméno testera po re-testu)*
* **Výsledek re-testu:** *(zatím neproveden)*
