# Přehled postupu pokrytí akceptačních kritérií (Fáze 1 – Fáze 3)

Tento dokument zachycuje postupný vývoj pokrytí všech **26 User Stories (`US-01` až `US-26`)** a všech **117 akceptačních kritérií (AK)** ze specifikace [požadavky_ust_podle_src.md](po%C5%BEadavky_ust_podle_src.md) napříč třemi milníky projektu, včetně přehledu defektů (`BR-01` až `BR-27`) odhalených v jednotlivých fázích.

> **Tip k odkazům na bugy:** Kliknutím na libovolný odkaz `BR-XX – …` se otevře interaktivní report [bug_reports.html](bug_reports.html), stránka se automaticky posune na daný bug a rozbalí jeho detail.

---

## 1. Manažerské shrnutí postupu ve 3 fázích

| Metrika | Fáze 1: Výchozí stav projektu (Baseline) | Fáze 2: Doplnění podle zdrojového kódu (100 % pokrytí US) | Fáze 3: Hloubkové rozšíření po zpřísnění pravidel (BVA a edge cases) |
| :--- | :---: | :---: | :---: |
| **Git milník** | `e729384` (TC) / `98276ac` (AT) | `cce3c05` (TC) / `7bab70c` (AT) | `ed97510` (`HEAD`) |
| **Celkem User Stories** | 26 | 26 | 26 |
| **Plně pokryté US** | **12 / 26 (46,2 %)** | **26 / 26 (100,0 %)** | **26 / 26 (100,0 %)** |
| **Částečně pokryté US** | 7 / 26 (26,9 %) | 0 (0,0 %) | 0 (0,0 %) |
| **Nepokryté US** | 7 / 26 (26,9 %) *(Modul 7)* | 0 (0,0 %) | 0 (0,0 %) |
| **Plně pokrytá AK** | **82 / 117 (70,1 %)** | **117 / 117 (100,0 %)** | **117 / 117 (100,0 %)** |
| **Částečně pokrytá AK** | 11 / 117 (9,4 %) | 0 (0,0 %) | 0 (0,0 %) |
| **Nepokrytá AK** | 24 / 117 (20,5 %) | 0 (0,0 %) | 0 (0,0 %) |
| **Celkem Test Cases (TC)** | **48** (`TC-01`–`TC-48`) | **72** (+24: `TC-49`–`TC-72`) | **120** (+48: `TC-73`–`TC-120`) |
| **Nově nalezené bugy ve fázi** | **5** (`BR-01`–`BR-05`) | **+12** (`BR-06`–`BR-17`) | **+10** (`BR-18`–`BR-27`) |
| **Celkem evidovaných bugů** | **5** | **17** | **27** |

### Charakteristika jednotlivých fází
- **Fáze 1: Výchozí stav projektu (Baseline):** Výchozí stav po prvních commitech ve větvích `feat/doplneni-tc-pokryti` (`e729384`) a `feat/doplneni-automatizovanych-testu` (`98276ac`). Pokryto bylo 70,1 % AK plně (a dalších 9,4 % částečně); zcela chyběl Modul 7 (Navigace a UX) a několik novějších AK v Modulech 1–6. Odhaleno 5 defektů (`BR-01`–`BR-05`).
- **Fáze 2: Doplnění podle zdrojového kódu (100 % pokrytí US):** Analýza zdrojových kódů aplikace, doplnění chybějících US/AK, přidání 24 nových TC (`TC-49`–`TC-72`) a oprava 9 existujících TC (`cce3c05`), následované jejich automatizací (`7bab70c`). Pokrytí všech 26 US a všech 117 AK dosáhlo **100,0 %** a přibylo 12 nových defektů (`BR-06`–`BR-17`).
- **Fáze 3: Hloubkové rozšíření po zpřísnění pravidel (BVA a edge cases):** Přidání 48 pokročilých test casů (`TC-73`–`TC-120`) po zpřísnění pravidel pro návrh testů s důrazem na hraniční délky vstupů (BVA/EP), duplicitní akce, neplatné formáty polí, XSS/SQLi, race conditions a mobilní UX (`ed97510`). Při zachování **100,0 %** pokrytí AK bylo odhaleno a v prohlížeči reprodukováno dalších 10 defektů (`BR-18`–`BR-27`).

---

## 2. Souhrnné procentuální pokrytí podle User Stories (`US-01` až `US-26`)

> Ve Fázi 1 je procento počítáno jako podíl **plně pokrytých AK** ku celkovému počtu AK dané US *(v závorce je případný počet částečně pokrytých AK)*.

| US | Název User Story | Počet AK | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Počet TC (F1 → F2 → F3) | Nalezené bugy |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **US-01** | Registrace zákaznického účtu s automatickým přihlášením | 9 | **56 %** (5/9, +3 část.) | **100 %** (9/9) | **100 %** (9/9) | 5 → 6 → 9 | [BR-18](bug_reports.html#BR-18) |
| **US-02** | Přihlášení do aplikace | 9 | **78 %** (7/9) | **100 %** (9/9) | **100 %** (9/9) | 5 → 7 → 9 | — |
| **US-03** | Bezpečné odhlášení ze systému | 4 | **100 %** (4/4) | **100 %** (4/4) | **100 %** (4/4) | 1 → 1 → 2 | [BR-19](bug_reports.html#BR-19) |
| **US-04** | Žádost o obnovu zapomenutého hesla | 4 | **100 %** (4/4) | **100 %** (4/4) | **100 %** (4/4) | 2 → 2 → 5 | [BR-20](bug_reports.html#BR-20) |
| **US-05** | Dokončení změny hesla pomocí tokenu | 5 | **100 %** (5/5) | **100 %** (5/5) | **100 %** (5/5) | 3 → 3 → 6 | [BR-03](bug_reports.html#BR-03) |
| **US-06** | Ověření e-mailové adresy (Email Verification) | 5 | **100 %** (5/5) | **100 %** (5/5) | **100 %** (5/5) | 3 → 3 → 5 | [BR-05](bug_reports.html#BR-05) |
| **US-07** | Ochrana proti útokům hrubou silou na přihlášení (Rate Limiting) | 4 | **100 %** (4/4) | **100 %** (4/4) | **100 %** (4/4) | 2 → 2 → 4 | — |
| **US-08** | Prohlížení katalogu kurzů | 5 | **100 %** (5/5) | **100 %** (5/5) | **100 %** (5/5) | 2 → 2 → 3 | — |
| **US-09** | Zobrazení detailu kurzu a vypsaných termínů | 4 | **100 %** (4/4) | **100 %** (4/4) | **100 %** (4/4) | 1 → 1 → 2 | [BR-21](bug_reports.html#BR-21) |
| **US-10** | Vizuální indikace a zamezení zápisu při naplněné kapacitě | 3 | **100 %** (3/3) | **100 %** (3/3) | **100 %** (3/3) | 2 → 2 → 3 | [BR-22](bug_reports.html#BR-22) |
| **US-11** | Nezávazná registrace na běh kurzu s validací IČO a telefonu | 8 | **75 %** (6/8, +1 část.) | **100 %** (8/8) | **100 %** (8/8) | 4 → 5 → 10 | [BR-04](bug_reports.html#BR-04), [BR-06](bug_reports.html#BR-06), [BR-16](bug_reports.html#BR-16), [BR-22](bug_reports.html#BR-22), [BR-23](bug_reports.html#BR-23) |
| **US-12** | Přehled mých zapsaných kurzů | 6 | **50 %** (3/6, +2 část.) | **100 %** (6/6) | **100 %** (6/6) | 2 → 4 → 5 | [BR-07](bug_reports.html#BR-07), [BR-08](bug_reports.html#BR-08) |
| **US-13** | Vytvoření nového kurzu s kontrolou poměru stran obrázku | 6 | **100 %** (6/6) | **100 %** (6/6) | **100 %** (6/6) | 3 → 3 → 7 | [BR-01](bug_reports.html#BR-01), [BR-02](bug_reports.html#BR-02), [BR-24](bug_reports.html#BR-24) |
| **US-14** | Vypsání nového běhu (termínu) kurzu | 5 | **100 %** (5/5) | **100 %** (5/5) | **100 %** (5/5) | 2 → 2 → 5 | [BR-25](bug_reports.html#BR-25) |
| **US-15** | Zobrazení seznamu přihlášených účastníků pro lektora | 5 | **60 %** (3/5, +1 část.) | **100 %** (5/5) | **100 %** (5/5) | 2 → 3 → 4 | [BR-09](bug_reports.html#BR-09), [BR-21](bug_reports.html#BR-21) |
| **US-16** | Domovská uvítací nástěnka po přihlášení | 2 | **100 %** (2/2) | **100 %** (2/2) | **100 %** (2/2) | 1 → 1 → 2 | — |
| **US-17** | Zobrazení a aktualizace uživatelského profilu | 6 | **83 %** (5/6, +1 část.) | **100 %** (6/6) | **100 %** (6/6) | 3 → 4 → 8 | [BR-10](bug_reports.html#BR-10), [BR-17](bug_reports.html#BR-17), [BR-26](bug_reports.html#BR-26) |
| **US-18** | Řízení přístupu na základě rolí (RBAC a autorizace API) | 8 | **38 %** (3/8, +3 část.) | **100 %** (8/8) | **100 %** (8/8) | 3 → 5 → 7 | [BR-01](bug_reports.html#BR-01), [BR-07](bug_reports.html#BR-07), [BR-11](bug_reports.html#BR-11), [BR-12](bug_reports.html#BR-12), [BR-19](bug_reports.html#BR-19) |
| **US-19** | Ochrana proti podvržení požadavků (CSRF) a integrita sezení | 3 | **100 %** (3/3) | **100 %** (3/3) | **100 %** (3/3) | 2 → 2 → 4 | — |
| **US-20** | Externí odkaz na web „Kitner“ v horní navigaci | 2 | **0 %** (0/2) | **100 %** (2/2) | **100 %** (2/2) | 0 → 2 → 2 | [BR-13](bug_reports.html#BR-13) |
| **US-21** | Přímé odkazy na registraci a obnovu hesla z přihlašovací stránky | 3 | **0 %** (0/3) | **100 %** (3/3) | **100 %** (3/3) | 0 → 2 → 2 | — |
| **US-22** | Indikace načítání obsahu stránek | 2 | **0 %** (0/2) | **100 %** (2/2) | **100 %** (2/2) | 0 → 2 → 3 | [BR-15](bug_reports.html#BR-15) |
| **US-23** | Ošetření neexistující adresy (stránka nenalezena – 404) | 2 | **0 %** (0/2) | **100 %** (2/2) | **100 %** (2/2) | 0 → 1 → 3 | [BR-13](bug_reports.html#BR-13) |
| **US-24** | Dostupnost navigace na mobilních zařízeních | 2 | **0 %** (0/2) | **100 %** (2/2) | **100 %** (2/2) | 0 → 2 → 3 | [BR-27](bug_reports.html#BR-27) |
| **US-25** | Zpětná vazba a ošetření chyb při komunikaci se serverem | 3 | **0 %** (0/3) | **100 %** (3/3) | **100 %** (3/3) | 0 → 3 → 5 | [BR-15](bug_reports.html#BR-15), [BR-16](bug_reports.html#BR-16), [BR-17](bug_reports.html#BR-17) |
| **US-26** | Titulek záložky prohlížeče | 2 | **0 %** (0/2) | **100 %** (2/2) | **100 %** (2/2) | 0 → 2 → 2 | [BR-14](bug_reports.html#BR-14) |

---

## 3. Detailní matice pokrytí všech akceptačních kritérií (117 AK)

> **Legenda:**
> - ✅ **Plně pokryto** | 🟡 **Částečně pokryto** *(chyběla část scénáře nebo negativní větev)* | ❌ **Nepokryto**
> - Ve sloupci **Fáze 2** jsou nově přidané TC z balíku `TC-49`–`TC-72` označeny **tučně**.
> - Ve sloupci **Fáze 3** jsou nově přidané TC z balíku `TC-73`–`TC-120` označeny **tučně** (např. **`+TC-74-AUTH`**), aby byl ihned vidět přírůstek.
> - Značka *(F1)* / *(F2)* / *(F3)* za odkazem na bug označuje fázi, ve které byl bug odhalen.

### Modul 1: Autentizace a správa uživatelského sezení (Authentication)

#### US-01: Registrace zákaznického účtu s automatickým přihlášením
*Pokrytí AK: **Fáze 1:** 56 % (5/9, +3 částečně) → **Fáze 2:** 100 % (9/9) → **Fáze 3:** 100 % (9/9)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Registrační formulář obsahuje pole pro jméno, e-mail, heslo a potvrzení hesla. | ✅ `TC-01-AUTH` | ✅ `TC-01-AUTH` | ✅ `TC-01-AUTH` | — |
| **AK-2** | Všechna formulářová pole jsou povinná. | ✅ `TC-04-AUTH` | ✅ `TC-04-AUTH` | ✅ `TC-04-AUTH`, **`+TC-73-AUTH`** | — |
| **AK-3** | E-mailová adresa musí být v platném formátu a v systému unikátní (nelze registrovat již existující e-mail). | ✅ `TC-02-AUTH`, `TC-04-AUTH` | ✅ `TC-02-AUTH`, `TC-04-AUTH` | ✅ `TC-02-AUTH`, `TC-04-AUTH`, **`+TC-74-AUTH`**, **`+TC-75-AUTH`** | [BR-18 – Registrace přijme neplatný e-mail bez TLD (např. jan@example) a založ…](bug_reports.html#BR-18) *(F3)* |
| **AK-4** | Zadaný e-mail je před validací normalizován (odstranění mezer na začátku a konci) a systém je při ověřování unikátnosti necitlivý na velikost písmen. | 🟡 `TC-05-AUTH` | ✅ `TC-05-AUTH` | ✅ `TC-05-AUTH` | — |
| **AK-5** | Heslo musí splňovat definovaná bezpečnostní pravidla a musí se přesně shodovat s potvrzovacím polem. | 🟡 `TC-03-AUTH`, `TC-04-AUTH` | ✅ `TC-03-AUTH`, `TC-04-AUTH` | ✅ `TC-03-AUTH`, `TC-04-AUTH`, **`+TC-73-AUTH`** | — |
| **AK-6** | V případě neplatně vyplněných údajů zůstává uživatel na formuláři a pod příslušnými poli se zobrazí srozumitelná chybová hlášení. | ✅ `TC-02-AUTH`, `TC-03-AUTH`, `TC-04-AUTH` | ✅ `TC-02-AUTH`, `TC-03-AUTH`, `TC-04-AUTH` | ✅ `TC-02-AUTH`, `TC-03-AUTH`, `TC-04-AUTH`, **`+TC-73-AUTH`**, **`+TC-74-AUTH`** | [BR-18 – Registrace přijme neplatný e-mail bez TLD (např. jan@example) a založ…](bug_reports.html#BR-18) *(F3)* |
| **AK-7** | Po úspěšné registraci je uživateli automaticky přiřazena role zákazníka, je rovnou přihlášen do systému a přesměrován na domovskou stránku. | ✅ `TC-01-AUTH` | ✅ `TC-01-AUTH` | ✅ `TC-01-AUTH`, **`+TC-75-AUTH`** | — |
| **AK-8** | Na stránce registrace je k dispozici přímý odkaz pro přihlášení již existujících uživatelů a odkaz pro obnovu zapomenutého hesla. | 🟡 `TC-01-AUTH` | ✅ `TC-01-AUTH` | ✅ `TC-01-AUTH` | — |
| **AK-9** | Při přechodu na registrační formulář z přihlášení se automaticky vymažou předchozí validační chyby z přihlašovacího formuláře. | ❌ — | ✅ **`TC-49-AUTH`** | ✅ `TC-49-AUTH` | — |

#### US-02: Přihlášení do aplikace
*Pokrytí AK: **Fáze 1:** 78 % (7/9) → **Fáze 2:** 100 % (9/9) → **Fáze 3:** 100 % (9/9)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Přihlašovací formulář obsahuje pole pro e-mail a heslo. | ✅ `TC-06-AUTH` | ✅ `TC-06-AUTH` | ✅ `TC-06-AUTH` | — |
| **AK-2** | Obě pole jsou povinná – při odeslání prázdného formuláře je uživatel upozorněn na chybějící údaje. | ✅ `TC-08-AUTH` | ✅ `TC-08-AUTH` | ✅ `TC-08-AUTH`, **`+TC-76-AUTH`** | — |
| **AK-3** | Zadaný e-mail je tolerantní k velikosti písmen (case-insensitive) a systém automaticky ořezává mezery před a za adresou. | ✅ `TC-09-AUTH` | ✅ `TC-09-AUTH` | ✅ `TC-09-AUTH` | — |
| **AK-4** | Při zadání neexistujícího e-mailu nebo chybného hesla systém přístup odmítne a zobrazí jednotnou chybovou zprávu o neplatných údajích (ochrana proti odhadování registrovaných e-mailů). | ✅ `TC-07-AUTH` | ✅ `TC-07-AUTH` | ✅ `TC-07-AUTH`, **`+TC-76-AUTH`** | — |
| **AK-5** | Po úspěšném ověření údajů je uživatel přihlášen a přesměrován do systému na domovskou stránku. | ✅ `TC-06-AUTH` | ✅ `TC-06-AUTH` | ✅ `TC-06-AUTH`, **`+TC-77-AUTH`** | — |
| **AK-6** | Horní navigace se okamžitě přizpůsobí přihlášenému stavu: skryje se volba pro přihlášení a zpřístupní se privátní sekce (přehled kurzů, moje kurzy, domovská stránka, profil, odhlášení). | ✅ `TC-06-AUTH` | ✅ `TC-06-AUTH` | ✅ `TC-06-AUTH`, **`+TC-77-AUTH`** | — |
| **AK-7** | Formulář plně podporuje přístupné ovládání z klávesnice: přechod mezi prvky klávesou `Tab` (Email ➔ Heslo ➔ Přihlásit) a odeslání stiskem klávesy `Enter`. | ✅ `TC-10-AUTH` | ✅ `TC-10-AUTH` | ✅ `TC-10-AUTH` | — |
| **AK-8** | Přihlášení uživatele přetrvává i po obnovení stránky v prohlížeči (reload / F5) a navigace i dostupný obsah odpovídají jeho roli. | ❌ — | ✅ **`TC-50-AUTH`** | ✅ `TC-50-AUTH` | — |
| **AK-9** | Při přechodu na přihlašovací formulář z registrace se automaticky vymažou předchozí validační chyby z registračního formuláře. | ❌ — | ✅ **`TC-51-AUTH`** | ✅ `TC-51-AUTH` | — |

#### US-03: Bezpečné odhlášení ze systému
*Pokrytí AK: **Fáze 1:** 100 % (4/4) → **Fáze 2:** 100 % (4/4) → **Fáze 3:** 100 % (4/4)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Tlačítko pro odhlášení je pro přihlášeného uživatele trvale viditelné v horní navigační liště. | ✅ `TC-11-AUTH` | ✅ `TC-11-AUTH` | ✅ `TC-11-AUTH` | — |
| **AK-2** | Kliknutím na odhlášení dojde k okamžitému zneplatnění uživatelského sezení a smazání přístupových cookies/tokenů. | ✅ `TC-11-AUTH` | ✅ `TC-11-AUTH` | ✅ `TC-11-AUTH`, **`+TC-78-AUTH`** | [BR-19 – Neošetřený HTTP 401/419 ve druhé záložce po odhlášení – tiché přesměr…](bug_reports.html#BR-19) *(F3)* |
| **AK-3** | Uživatel je přesměrován na výchozí veřejnou stránku a v navigaci se opět zobrazí volba pro přihlášení. | ✅ `TC-11-AUTH` | ✅ `TC-11-AUTH` | ✅ `TC-11-AUTH`, **`+TC-78-AUTH`** | [BR-19 – Neošetřený HTTP 401/419 ve druhé záložce po odhlášení – tiché přesměr…](bug_reports.html#BR-19) *(F3)* |
| **AK-4** | Po odhlášení již nelze přistupovat k privátním funkcím ani k profilu uživatele. | ✅ `TC-11-AUTH` | ✅ `TC-11-AUTH` | ✅ `TC-11-AUTH`, **`+TC-78-AUTH`** | [BR-19 – Neošetřený HTTP 401/419 ve druhé záložce po odhlášení – tiché přesměr…](bug_reports.html#BR-19) *(F3)* |

#### US-04: Žádost o obnovu zapomenutého hesla
*Pokrytí AK: **Fáze 1:** 100 % (4/4) → **Fáze 2:** 100 % (4/4) → **Fáze 3:** 100 % (4/4)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Formulář obsahuje pole pro e-mail a odesílací tlačítko. | ✅ `TC-12-AUTH` | ✅ `TC-12-AUTH` | ✅ `TC-12-AUTH` | — |
| **AK-2** | Pole je povinné a ověřuje se platný formát e-mailové adresy. | ✅ `TC-13-AUTH` | ✅ `TC-13-AUTH` | ✅ `TC-13-AUTH`, **`+TC-79-AUTH`** | [BR-20 – Obnova hesla /forgot-password umožňuje OWASP enumeraci účtů (422) a p…](bug_reports.html#BR-20) *(F3)* |
| **AK-3** | Pokud e-mail není zadán nebo má chybný formát, formulář zobrazí validační chybu. | ✅ `TC-13-AUTH` | ✅ `TC-13-AUTH` | ✅ `TC-13-AUTH`, **`+TC-79-AUTH`** | [BR-20 – Obnova hesla /forgot-password umožňuje OWASP enumeraci účtů (422) a p…](bug_reports.html#BR-20) *(F3)* |
| **AK-4** | Po odeslání platné žádosti systém vygeneruje bezpečný, časově omezený resetovací odkaz a v rozhraní zobrazí potvrzení o odeslání požadavku. | ✅ `TC-12-AUTH` | ✅ `TC-12-AUTH` | ✅ `TC-12-AUTH`, **`+TC-79-AUTH`**, **`+TC-80-AUTH`**, **`+TC-81-AUTH`** | [BR-20 – Obnova hesla /forgot-password umožňuje OWASP enumeraci účtů (422) a p…](bug_reports.html#BR-20) *(F3)* |

#### US-05: Dokončení změny hesla pomocí tokenu
*Pokrytí AK: **Fáze 1:** 100 % (5/5) → **Fáze 2:** 100 % (5/5) → **Fáze 3:** 100 % (5/5)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Stránka ověří platnost resetovacího tokenu předaného v odkazu. | ✅ `TC-15-AUTH` | ✅ `TC-15-AUTH` | ✅ `TC-15-AUTH`, **`+TC-83-AUTH`**, **`+TC-84-AUTH`** | — |
| **AK-2** | Formulář vyžaduje zadání nového hesla a jeho kontrolní potvrzení. | ✅ `TC-14-AUTH` | ✅ `TC-14-AUTH` | ✅ `TC-14-AUTH`, **`+TC-82-AUTH`** | [BR-03 – Chybějící klientské rozhraní pro dokončení obnovy hesla na /reset-pas…](bug_reports.html#BR-03) *(F1)* |
| **AK-3** | Heslo musí splňovat bezpečnostní pravidla a obě zadaná pole se musí shodovat. | ✅ `TC-16-AUTH` | ✅ `TC-16-AUTH` | ✅ `TC-16-AUTH`, **`+TC-82-AUTH`** | [BR-03 – Chybějící klientské rozhraní pro dokončení obnovy hesla na /reset-pas…](bug_reports.html#BR-03) *(F1)* |
| **AK-4** | Po úspěšném uložení nového hesla systém zobrazí potvrzovací zprávu a nabídne přímý odkaz pro přihlášení novými údaji. | ✅ `TC-14-AUTH` | ✅ `TC-14-AUTH` | ✅ `TC-14-AUTH`, **`+TC-83-AUTH`** | [BR-03 – Chybějící klientské rozhraní pro dokončení obnovy hesla na /reset-pas…](bug_reports.html#BR-03) *(F1)* |
| **AK-5** | V případě neplatného nebo vypršeného odkazu je uživatel informován o neplatnosti požadavku. | ✅ `TC-15-AUTH` | ✅ `TC-15-AUTH` | ✅ `TC-15-AUTH`, **`+TC-83-AUTH`**, **`+TC-84-AUTH`** | — |

#### US-06: Ověření e-mailové adresy (Email Verification)
*Pokrytí AK: **Fáze 1:** 100 % (5/5) → **Fáze 2:** 100 % (5/5) → **Fáze 3:** 100 % (5/5)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Po registraci systém vygeneruje a odešle na uživatelův e-mail časově omezený, bezpečně podepsaný ověřovací odkaz. | ✅ `TC-17-AUTH` | ✅ `TC-17-AUTH` | ✅ `TC-17-AUTH` | [BR-05 – Chybějící klientské rozhraní pro ověření e-mailu (/overeni-emailu a /…](bug_reports.html#BR-05) *(F1)* |
| **AK-2** | Otevření platného odkazu označí e-mail uživatele za ověřený a uživatel je informován o úspěšném dokončení ověření. | ✅ `TC-17-AUTH` | ✅ `TC-17-AUTH` | ✅ `TC-17-AUTH`, **`+TC-85-AUTH`** | [BR-05 – Chybějící klientské rozhraní pro ověření e-mailu (/overeni-emailu a /…](bug_reports.html#BR-05) *(F1)* |
| **AK-3** | Pokus o ověření s pozměněným nebo vypršeným odkazem je systémem zamítnut. | ✅ `TC-18-AUTH` | ✅ `TC-18-AUTH` | ✅ `TC-18-AUTH`, **`+TC-86-AUTH`** | [BR-05 – Chybějící klientské rozhraní pro ověření e-mailu (/overeni-emailu a /…](bug_reports.html#BR-05) *(F1)* |
| **AK-4** | Uživatel má možnost z aplikace požádat o opětovné zaslání nového ověřovacího odkazu, pokud původní neobdržel nebo expiroval. | ✅ `TC-19-AUTH` | ✅ `TC-19-AUTH` | ✅ `TC-19-AUTH`, **`+TC-85-AUTH`** | [BR-05 – Chybějící klientské rozhraní pro ověření e-mailu (/overeni-emailu a /…](bug_reports.html#BR-05) *(F1)* |
| **AK-5** | Znovuzaslání ověřovacího e-mailu je chráněno časovým limitem proti zahlcení. | ✅ `TC-19-AUTH` | ✅ `TC-19-AUTH` | ✅ `TC-19-AUTH`, **`+TC-86-AUTH`** | [BR-05 – Chybějící klientské rozhraní pro ověření e-mailu (/overeni-emailu a /…](bug_reports.html#BR-05) *(F1)* |

#### US-07: Ochrana proti útokům hrubou silou na přihlášení (Rate Limiting)
*Pokrytí AK: **Fáze 1:** 100 % (4/4) → **Fáze 2:** 100 % (4/4) → **Fáze 3:** 100 % (4/4)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Systém sleduje počet po sobě jdoucích neúspěšných pokusů o přihlášení pro daný e-mail a přístupové místo. | ✅ `TC-20-AUTH` | ✅ `TC-20-AUTH` | ✅ `TC-20-AUTH`, **`+TC-87-AUTH`**, **`+TC-88-AUTH`** | — |
| **AK-2** | Uživatel má povolen limit maximálně 5 neúspěšných pokusů. | ✅ `TC-20-AUTH` | ✅ `TC-20-AUTH` | ✅ `TC-20-AUTH`, **`+TC-87-AUTH`**, **`+TC-88-AUTH`** | — |
| **AK-3** | Při překročení tohoto limitu dojde k dočasné blokaci dalších pokusů a systém uživateli oznámí počet sekund, po které musí vyčkat. | ✅ `TC-20-AUTH` | ✅ `TC-20-AUTH` | ✅ `TC-20-AUTH`, **`+TC-87-AUTH`**, **`+TC-88-AUTH`** | — |
| **AK-4** | Po úspěšném přihlášení se počítadlo neúspěšných pokusů automaticky vynuluje. | ✅ `TC-21-AUTH` | ✅ `TC-21-AUTH` | ✅ `TC-21-AUTH` | — |

### Modul 2: Katalog a detail kurzů (Courses Catalog)

#### US-08: Prohlížení katalogu kurzů
*Pokrytí AK: **Fáze 1:** 100 % (5/5) → **Fáze 2:** 100 % (5/5) → **Fáze 3:** 100 % (5/5)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Stránka katalogu přehledně zobrazuje seznam všech aktuálně nabízených kurzů. | ✅ `TC-22-CRS` | ✅ `TC-22-CRS` | ✅ `TC-22-CRS`, **`+TC-89-CRS`** | — |
| **AK-2** | U každého kurzu je zobrazen název, stručný popis, maximální kapacita účastníků a cena zaokrouhlená na celé koruny. | ✅ `TC-23-CRS` | ✅ `TC-23-CRS` | ✅ `TC-23-CRS`, **`+TC-89-CRS`** | — |
| **AK-3** | Má-li kurz nahrán grafický náhled, zobrazí se u karty kurzu; v opačném případě se zobrazí neutrální výchozí obrázek. | ✅ `TC-23-CRS` | ✅ `TC-23-CRS` | ✅ `TC-23-CRS` | — |
| **AK-4** | Z každé karty kurzu je možné přejít na podrobný detail vybraného kurzu. | ✅ `TC-23-CRS` | ✅ `TC-23-CRS` | ✅ `TC-23-CRS` | — |
| **AK-5** | Pokud si katalog prohlíží nepřihlášený návštěvník, pod nabídkou kurzů se zobrazí výzva k registraci s přímým odkazem. | ✅ `TC-22-CRS` | ✅ `TC-22-CRS` | ✅ `TC-22-CRS`, **`+TC-89-CRS`** | — |

#### US-09: Zobrazení detailu kurzu a vypsaných termínů
*Pokrytí AK: **Fáze 1:** 100 % (4/4) → **Fáze 2:** 100 % (4/4) → **Fáze 3:** 100 % (4/4)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Detail kurzu zobrazuje kompletní název kurzu, podrobný obsahový popis, náhledový obrázek a cenu kurzu. | ✅ `TC-24-CRS` | ✅ `TC-24-CRS` | ✅ `TC-24-CRS`, **`+TC-90-CRS`** | [BR-21 – Neexistující ID kurzu (/courses/999999) a běhu účastníků způsobí pád…](bug_reports.html#BR-21) *(F3)* |
| **AK-2** | Stránka obsahuje sekci se seznamem všech vypsaných termínů (běhů) daného kurzu. | ✅ `TC-24-CRS` | ✅ `TC-24-CRS` | ✅ `TC-24-CRS`, **`+TC-90-CRS`** | [BR-21 – Neexistující ID kurzu (/courses/999999) a běhu účastníků způsobí pád…](bug_reports.html#BR-21) *(F3)* |
| **AK-3** | U každého termínu je zobrazeno datum zahájení, datum ukončení a aktuální poměr obsazenosti vůči celkové kapacitě (např. *3/12*). | ✅ `TC-24-CRS` | ✅ `TC-24-CRS` | ✅ `TC-24-CRS` | — |
| **AK-4** | Nepřihlášeným návštěvníkům se na konci stránky zobrazí výzva k vytvoření účtu. | ✅ `TC-24-CRS` | ✅ `TC-24-CRS` | ✅ `TC-24-CRS`, **`+TC-90-CRS`** | [BR-21 – Neexistující ID kurzu (/courses/999999) a běhu účastníků způsobí pád…](bug_reports.html#BR-21) *(F3)* |

#### US-10: Vizuální indikace a zamezení zápisu při naplněné kapacitě
*Pokrytí AK: **Fáze 1:** 100 % (3/3) → **Fáze 2:** 100 % (3/3) → **Fáze 3:** 100 % (3/3)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Tlačítko pro nezávaznou registraci se přihlášenému zákazníkovi zobrazuje pouze u běhů, které mají volnou kapacitu. | ✅ `TC-25-CRS` | ✅ `TC-25-CRS` | ✅ `TC-25-CRS`, **`+TC-91-CRS`** | [BR-22 – Přímý zápis přes URL na plný běh i souběžný zápis na poslední místo p…](bug_reports.html#BR-22) *(F3)* |
| **AK-2** | Kliknutí na registraci přesměruje zákazníka do objednávkového formuláře daného běhu. | ✅ `TC-25-CRS` | ✅ `TC-25-CRS` | ✅ `TC-25-CRS`, **`+TC-91-CRS`** | [BR-22 – Přímý zápis přes URL na plný běh i souběžný zápis na poslední místo p…](bug_reports.html#BR-22) *(F3)* |
| **AK-3** | Pokud je kapacita běhu zcela naplněna, možnost registrace se nenabízí a termín je indikován jako plně obsazený. | ✅ `TC-26-CRS` | ✅ `TC-26-CRS` | ✅ `TC-26-CRS`, **`+TC-91-CRS`** | [BR-22 – Přímý zápis přes URL na plný běh i souběžný zápis na poslední místo p…](bug_reports.html#BR-22) *(F3)* |

### Modul 3: Zápis na kurz a Moje kurzy (Role: Zákazník)

#### US-11: Nezávazná registrace na běh kurzu s validací IČO a telefonu
*Pokrytí AK: **Fáze 1:** 75 % (6/8, +1 částečně) → **Fáze 2:** 100 % (8/8) → **Fáze 3:** 100 % (8/8)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Registrační formulář obsahuje pole pro IČO, telefonní číslo a potvrzovací tlačítko. | ✅ `TC-27-ENR`, `TC-28-ENR` | ✅ `TC-27-ENR`, `TC-28-ENR` | ✅ `TC-27-ENR`, `TC-28-ENR` | [BR-04 – Chybná validace nepovinného IČO – prázdné pole způsobuje chybu „Nepla…](bug_reports.html#BR-04) *(F1)* |
| **AK-2** | Telefonní číslo je povinné a musí obsahovat alespoň 9 číslic. | ✅ `TC-30-ENR` | ✅ `TC-30-ENR` | ✅ `TC-30-ENR`, **`+TC-92-ENR`**, **`+TC-94-ENR`** | [BR-23 – Chyby validace telefonu a IČO při zápisu – 256znakový telefon shodí D…](bug_reports.html#BR-23) *(F3)* |
| **AK-3** | Pokud uživatel zadá IČO, systém prověří jeho platnost pomocí oficiálního algoritmu kontrolního součtu (8místné číslo s váženým součtem modulo 11). | ✅ `TC-28-ENR`, `TC-29-ENR` | ✅ `TC-28-ENR`, `TC-29-ENR` | ✅ `TC-28-ENR`, `TC-29-ENR`, **`+TC-93-ENR`**, **`+TC-94-ENR`** | [BR-04 – Chybná validace nepovinného IČO – prázdné pole způsobuje chybu „Nepla…](bug_reports.html#BR-04) *(F1)*<br>[BR-23 – Chyby validace telefonu a IČO při zápisu – 256znakový telefon shodí D…](bug_reports.html#BR-23) *(F3)* |
| **AK-4** | V případě neplatného telefonu nebo IČO je uživatel upozorněn chybovou hláškou u daného pole a formulář se neodešle. | ✅ `TC-29-ENR`, `TC-30-ENR` | ✅ `TC-29-ENR`, `TC-30-ENR` | ✅ `TC-29-ENR`, `TC-30-ENR`, **`+TC-92-ENR`**, **`+TC-93-ENR`**, **`+TC-94-ENR`** | [BR-23 – Chyby validace telefonu a IČO při zápisu – 256znakový telefon shodí D…](bug_reports.html#BR-23) *(F3)* |
| **AK-5** | Zápis na kurz je povolen výhradně uživatelům v roli zákazníka. | 🟡 `TC-27-ENR`, `TC-45-SEC` | ✅ `TC-27-ENR` | ✅ `TC-27-ENR` | — |
| **AK-6** | Zákazník se nemůže opakovaně zapsat na stejný běh kurzu, na který je již přihlášen – systém duplicitní zápis odmítne a zobrazí srozumitelnou informaci. | ❌ — | ✅ **`TC-52-ENR`** | ✅ `TC-52-ENR`, **`+TC-95-ENR`**, **`+TC-96-ENR`** | [BR-06 – Aplikace povolí duplicitní zápis stejného zákazníka na tentýž běh kur…](bug_reports.html#BR-06) *(F2)*<br>[BR-22 – Přímý zápis přes URL na plný běh i souběžný zápis na poslední místo p…](bug_reports.html#BR-22) *(F3)* |
| **AK-7** | Zadané IČO a telefon se automaticky uloží do profilu uživatele a vytvoří se vazba přihlášeného studenta na daný běh kurzu. | ✅ `TC-27-ENR` | ✅ `TC-27-ENR` | ✅ `TC-27-ENR`, **`+TC-95-ENR`**, **`+TC-96-ENR`** | [BR-22 – Přímý zápis přes URL na plný běh i souběžný zápis na poslední místo p…](bug_reports.html#BR-22) *(F3)* |
| **AK-8** | Po úspěšném zápisu obdrží zákazník potvrzení o registraci a je přesměrován do sekce svých zapsaných kurzů. | ✅ `TC-27-ENR` | ✅ `TC-27-ENR` | ✅ `TC-27-ENR`, **`+TC-95-ENR`** | — |

#### US-12: Přehled mých zapsaných kurzů
*Pokrytí AK: **Fáze 1:** 50 % (3/6, +2 částečně) → **Fáze 2:** 100 % (6/6) → **Fáze 3:** 100 % (6/6)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Sekce *„Moje kurzy“* je přístupná z navigace pouze pro přihlášené zákazníky. | 🟡 `TC-31-ENR`, `TC-43-SEC`, `TC-48-ENR` | ✅ `TC-31-ENR`, `TC-48-ENR`, **`TC-53-ENR`** | ✅ `TC-31-ENR`, `TC-48-ENR`, `TC-53-ENR`, **`+TC-97-ENR`** | [BR-07 – Lektor má v navigaci položku „Moje kurzy“ a přímý přístup na /my-courses](bug_reports.html#BR-07) *(F2)* |
| **AK-2** | Přehled zobrazuje všechny kurzy, ke kterým má uživatel aktivní zápis. | ✅ `TC-31-ENR` | ✅ `TC-31-ENR` | ✅ `TC-31-ENR`, **`+TC-97-ENR`** | — |
| **AK-3** | Pokud zákazník zatím není zapsán na žádný běh kurzu, zobrazí se srozumitelný prázdný stav (informace, že nemá žádné zapsané kurzy). | 🟡 `TC-48-ENR` | ✅ `TC-48-ENR` | ✅ `TC-48-ENR` | — |
| **AK-4** | Pokud je zákazník zapsán na více různých běhů téhož kurzu, zobrazí se mu v přehledu všechny jeho zapsané běhy (žádný není skryt). | ❌ — | ✅ **`TC-54-ENR`** | ✅ `TC-54-ENR` | [BR-08 – Přehled „Moje kurzy“ i API /api/courses/my skryjí další zapsané běhy…](bug_reports.html#BR-08) *(F2)* |
| **AK-5** | U každého zapsaného kurzu se zobrazují klíčové organizační informace: | ✅ `TC-31-ENR` | ✅ `TC-31-ENR` | ✅ `TC-31-ENR` | — |
| **AK-6** | Z každého kurzu v přehledu je možné přejít na detail daného kurzu. | ✅ `TC-31-ENR` | ✅ `TC-31-ENR` | ✅ `TC-31-ENR` | — |

### Modul 4: Správa kurzů a výuky (Role: Lektor)

#### US-13: Vytvoření nového kurzu s kontrolou poměru stran obrázku
*Pokrytí AK: **Fáze 1:** 100 % (6/6) → **Fáze 2:** 100 % (6/6) → **Fáze 3:** 100 % (6/6)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Možnost vytvořit nový kurz je dostupná výhradně uživatelům s rolí lektora. | ✅ `TC-32-LEC` | ✅ `TC-32-LEC` | ✅ `TC-32-LEC` | — |
| **AK-2** | Formulář vyžaduje vyplnění názvu kurzu, popisu, celkové kapacity a ceny. | ✅ `TC-32-LEC` | ✅ `TC-32-LEC`, **`TC-34-LEC`** | ✅ `TC-32-LEC`, `TC-34-LEC`, **`+TC-98-LEC`**, **`+TC-100-LEC`**, **`+TC-101-LEC`** | [BR-02 – Chybějící klientská validace formuláře kurzu a přesměrování při chybě…](bug_reports.html#BR-02) *(F1)* |
| **AK-3** | Kapacita musí být kladné celé číslo a cena číselná hodnota. | ✅ `TC-34-LEC` | ✅ `TC-34-LEC` | ✅ `TC-34-LEC`, **`+TC-98-LEC`** | [BR-02 – Chybějící klientská validace formuláře kurzu a přesměrování při chybě…](bug_reports.html#BR-02) *(F1)* |
| **AK-4** | Formulář umožňuje nahrát grafický soubor náhledu. | ✅ `TC-32-LEC` | ✅ `TC-32-LEC` | ✅ `TC-32-LEC`, **`+TC-99-LEC`** | [BR-24 – Formulář tvorby kurzu (/courses/create) nevaliduje typ souboru ani 5%…](bug_reports.html#BR-24) *(F3)* |
| **AK-5** | Systém kontroluje poměr stran nahrávaného obrázku (širokoúhlý formát přibližně 16:9 s povolenou odchylkou do 5 %): nevyhovující obrázek je odmítnut s výzvou k výběru správného formátu. | ✅ `TC-33-LEC` | ✅ `TC-33-LEC` | ✅ `TC-33-LEC`, **`+TC-99-LEC`** | [BR-24 – Formulář tvorby kurzu (/courses/create) nevaliduje typ souboru ani 5%…](bug_reports.html#BR-24) *(F3)* |
| **AK-6** | Po úspěšném uložení je nový kurz zařazen do katalogu a lektor je přesměrován do přehledu kurzů. | ✅ `TC-32-LEC` | ✅ `TC-32-LEC` | ✅ `TC-32-LEC`, **`+TC-100-LEC`**, **`+TC-101-LEC`** | — |

#### US-14: Vypsání nového běhu (termínu) kurzu
*Pokrytí AK: **Fáze 1:** 100 % (5/5) → **Fáze 2:** 100 % (5/5) → **Fáze 3:** 100 % (5/5)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Volba pro vypsání nového termínu je dostupná pouze lektorům u jednotlivých karet kurzů. | ✅ `TC-35-LEC` | ✅ `TC-35-LEC` | ✅ `TC-35-LEC` | — |
| **AK-2** | Formulář vyžaduje zadání data zahájení, data ukončení, dne konání v týdnu, času lekce a místa či formy výuky. | ✅ `TC-35-LEC` | ✅ `TC-35-LEC` | ✅ `TC-35-LEC`, **`+TC-102-LEC`**, **`+TC-103-LEC`** | [BR-25 – Vypsání běhu kurzu přijme datum_konec < datum_zacatek (HTTP 201), pov…](bug_reports.html#BR-25) *(F3)* |
| **AK-3** | Všechna pole termínu jsou povinná. | ✅ `TC-36-LEC` | ✅ `TC-36-LEC` | ✅ `TC-36-LEC`, **`+TC-102-LEC`**, **`+TC-103-LEC`** | [BR-25 – Vypsání běhu kurzu přijme datum_konec < datum_zacatek (HTTP 201), pov…](bug_reports.html#BR-25) *(F3)* |
| **AK-4** | Nový termín se automaticky přiřadí k danému kurzu a propojí se s lektorem, který jej vypsal. | ✅ `TC-35-LEC` | ✅ `TC-35-LEC` | ✅ `TC-35-LEC`, **`+TC-104-LEC`** | [BR-25 – Vypsání běhu kurzu přijme datum_konec < datum_zacatek (HTTP 201), pov…](bug_reports.html#BR-25) *(F3)* |
| **AK-5** | Po uložení je lektor přesměrován na detail kurzu, kde je nový termín ihned viditelný. | ✅ `TC-35-LEC` | ✅ `TC-35-LEC` | ✅ `TC-35-LEC`, **`+TC-103-LEC`**, **`+TC-104-LEC`** | [BR-25 – Vypsání běhu kurzu přijme datum_konec < datum_zacatek (HTTP 201), pov…](bug_reports.html#BR-25) *(F3)* |

#### US-15: Zobrazení seznamu přihlášených účastníků pro lektora
*Pokrytí AK: **Fáze 1:** 60 % (3/5, +1 částečně) → **Fáze 2:** 100 % (5/5) → **Fáze 3:** 100 % (5/5)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Možnost zobrazit účastníky běhu je dostupná pouze přihlášeným lektorům z detailu kurzu. | ✅ `TC-37-LEC` | ✅ `TC-37-LEC` | ✅ `TC-37-LEC`, **`+TC-105-LEC`** | [BR-21 – Neexistující ID kurzu (/courses/999999) a běhu účastníků způsobí pád…](bug_reports.html#BR-21) *(F3)* |
| **AK-2** | Seznam přehledně v tabulce zobrazuje: jméno a příjmení, e-mail, telefon a IČO každého zapsaného studenta. | ✅ `TC-37-LEC` | ✅ `TC-37-LEC` | ✅ `TC-37-LEC`, **`+TC-105-LEC`** | [BR-21 – Neexistující ID kurzu (/courses/999999) a běhu účastníků způsobí pád…](bug_reports.html#BR-21) *(F3)* |
| **AK-3** | Pokud student IČO nevyplnil, zobrazí se zástupná hodnota *„Neuvedeno“*. | ✅ `TC-37-LEC` | ✅ `TC-37-LEC` | ✅ `TC-37-LEC` | — |
| **AK-4** | Pokud se na daný běh kurzu zatím nepřihlásil žádný účastník, zobrazí se lektorovi srozumitelný prázdný stav. | ❌ — | ✅ **`TC-55-LEC`** | ✅ `TC-55-LEC` | [BR-09 – Chybějící informační zpráva prázdného stavu (Empty State) na stránce…](bug_reports.html#BR-09) *(F2)* |
| **AK-5** | Běžní zákazníci ani nepřihlášení návštěvníci nemají k seznamu účastníků přístup. | 🟡 `TC-38-LEC` | ✅ `TC-38-LEC` | ✅ `TC-38-LEC` | [BR-01 – Chybějící ochrana URL /courses/create – formulář pro vytvoření kurzu…](bug_reports.html#BR-01) *(F1)* |

### Modul 5: Uživatelský profil a domovská nástěnka (User Profile & Dashboard)

#### US-16: Domovská uvítací nástěnka po přihlášení
*Pokrytí AK: **Fáze 1:** 100 % (2/2) → **Fáze 2:** 100 % (2/2) → **Fáze 3:** 100 % (2/2)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Po přihlášení se uživateli zobrazí uvítací zpráva obsahující jeho jméno. | ✅ `TC-39-PRF` | ✅ `TC-39-PRF` | ✅ `TC-39-PRF`, **`+TC-106-PRF`** | — |
| **AK-2** | Domovská stránka je přihlášenému uživateli trvale dostupná z horní navigace pod volbou *„Domů“*. | ✅ `TC-39-PRF` | ✅ `TC-39-PRF` | ✅ `TC-39-PRF`, **`+TC-106-PRF`** | — |

#### US-17: Zobrazení a aktualizace uživatelského profilu
*Pokrytí AK: **Fáze 1:** 83 % (5/6, +1 částečně) → **Fáze 2:** 100 % (6/6) → **Fáze 3:** 100 % (6/6)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Formulář profilu předvyplní stávající data uživatele: jméno, e-mail, IČO a telefon. | ✅ `TC-40-PRF` | ✅ `TC-40-PRF` | ✅ `TC-40-PRF` | — |
| **AK-2** | Jméno a e-mail jsou povinná pole; e-mail musí mít platný formát a nesmí být obsazen jiným uživatelem. | 🟡 `TC-42-PRF` | ✅ `TC-42-PRF`, **`TC-56-PRF`** | ✅ `TC-42-PRF`, `TC-56-PRF`, **`+TC-107-PRF`**, **`+TC-108-PRF`**, **`+TC-109-PRF`**, **`+TC-110-PRF`** | [BR-10 – Formulář profilu při prázdném jménu ignoruje chybu API (HTTP 422) a t…](bug_reports.html#BR-10) *(F2)*<br>[BR-26 – Chybná validace profilu – nelze vymazat nepovinné IČO/telefon, telefo…](bug_reports.html#BR-26) *(F3)* |
| **AK-3** | IČO a telefon slouží jako doplňkové fakturační údaje. | ✅ `TC-40-PRF` | ✅ `TC-40-PRF` | ✅ `TC-40-PRF`, **`+TC-107-PRF`** | [BR-26 – Chybná validace profilu – nelze vymazat nepovinné IČO/telefon, telefo…](bug_reports.html#BR-26) *(F3)* |
| **AK-4** | Pokud je IČO vyplněno, systém kontroluje jeho formální platnost (kontrolní součet). | ✅ `TC-41-PRF` | ✅ `TC-41-PRF` | ✅ `TC-41-PRF`, **`+TC-108-PRF`**, **`+TC-109-PRF`** | [BR-26 – Chybná validace profilu – nelze vymazat nepovinné IČO/telefon, telefo…](bug_reports.html#BR-26) *(F3)* |
| **AK-5** | Pokud je telefon vyplněn, ověřuje se platný formát telefonního čísla. | ✅ `TC-41-PRF` | ✅ `TC-41-PRF` | ✅ `TC-41-PRF`, **`+TC-108-PRF`**, **`+TC-109-PRF`** | [BR-26 – Chybná validace profilu – nelze vymazat nepovinné IČO/telefon, telefo…](bug_reports.html#BR-26) *(F3)* |
| **AK-6** | Po úspěšném uložení formuláře je uživatel informován o provedené aktualizaci a přesměrován na domovskou stránku. | ✅ `TC-40-PRF` | ✅ `TC-40-PRF` | ✅ `TC-40-PRF`, **`+TC-107-PRF`**, **`+TC-110-PRF`** | [BR-26 – Chybná validace profilu – nelze vymazat nepovinné IČO/telefon, telefo…](bug_reports.html#BR-26) *(F3)* |

### Modul 6: Bezpečnost a autorizace (Security & Architecture)

#### US-18: Řízení přístupu na základě rolí (RBAC a autorizace API)
*Pokrytí AK: **Fáze 1:** 38 % (3/8, +3 částečně) → **Fáze 2:** 100 % (8/8) → **Fáze 3:** 100 % (8/8)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Veřejně přístupný bez přihlášení je pouze katalog kurzů, základní detail kurzu a formuláře přihlášení/registrace. | 🟡 `TC-43-SEC` | ✅ `TC-43-SEC` | ✅ `TC-43-SEC` | — |
| **AK-2** | Veškeré privátní operace (zápis na termín, zobrazení mých kurzů, úprava profilu, správa kurzů) vyžadují aktivní přihlášení uživatele; neautentizovaný přístup je odmítnut. | 🟡 `TC-43-SEC` | ✅ `TC-43-SEC` | ✅ `TC-43-SEC`, **`+TC-111-SEC`** | [BR-19 – Neošetřený HTTP 401/419 ve druhé záložce po odhlášení – tiché přesměr…](bug_reports.html#BR-19) *(F3)* |
| **AK-3** | Lektorské akce (tvorba kurzu, vypisování termínů, zobrazení účastníků) jsou povoleny výhradně uživatelům s rolí lektora. | ✅ `TC-44-SEC` | ✅ `TC-44-SEC` | ✅ `TC-44-SEC` | [BR-01 – Chybějící ochrana URL /courses/create – formulář pro vytvoření kurzu…](bug_reports.html#BR-01) *(F1)* |
| **AK-4** | Běžný zákazník se nemůže dostat k lektorským operacím (požadavek je odmítnut s chybou oprávnění). | ✅ `TC-44-SEC` | ✅ `TC-44-SEC` | ✅ `TC-44-SEC` | [BR-01 – Chybějící ochrana URL /courses/create – formulář pro vytvoření kurzu…](bug_reports.html#BR-01) *(F1)* |
| **AK-5** | Lektor se nemůže zapisovat na běhy kurzů (zápis je vyhrazen zákazníkům). | ✅ `TC-45-SEC` | ✅ `TC-45-SEC` | ✅ `TC-45-SEC` | — |
| **AK-6** | Nepřihlášený uživatel pokoušející se přistoupit na privátní stránky (profil, moje kurzy) je automaticky přesměrován na katalog kurzů. | 🟡 `TC-43-SEC` | ✅ `TC-43-SEC` | ✅ `TC-43-SEC`, **`+TC-111-SEC`** | [BR-19 – Neošetřený HTTP 401/419 ve druhé záložce po odhlášení – tiché přesměr…](bug_reports.html#BR-19) *(F3)* |
| **AK-7** | Již přihlášený uživatel nemá mít přístup k autentizačním stránkám (`/login`, `/register`, `/forgot-password`, `/password-reset/:token`) – při pokusu o jejich otevření je automaticky přesměrován na domovskou stránku (`/home`). | ❌ — | ✅ **`TC-57-SEC`** | ✅ `TC-57-SEC`, **`+TC-112-SEC`** | [BR-11 – Přihlášený uživatel není přesměrován z autentizačních stránek (/login…](bug_reports.html#BR-11) *(F2)* |
| **AK-8** | Servisní a údržbové funkce systému (migrace, čištění cache) nesmí být volně vystaveny neautorizovaným návštěvníkům v produkčním prostředí. | ❌ — | ✅ **`TC-58-SEC`** | ✅ `TC-58-SEC`, **`+TC-112-SEC`** | [BR-12 – Nechráněné servisní a údržbové endpointy (/clear-cache, /migrate) dos…](bug_reports.html#BR-12) *(F2)* |

#### US-19: Ochrana proti podvržení požadavků (CSRF) a integrita sezení
*Pokrytí AK: **Fáze 1:** 100 % (3/3) → **Fáze 2:** 100 % (3/3) → **Fáze 3:** 100 % (3/3)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Veškeré formulářové požadavky odesílané z klientského rozhraní jsou chráněny platným bezpečnostním CSRF tokenem. | ✅ `TC-46-SEC` | ✅ `TC-46-SEC` | ✅ `TC-46-SEC`, **`+TC-113-SEC`** | — |
| **AK-2** | Požadavky s neplatným nebo chybějícím tokenem jsou serverem neprodleně odmítnuty. | ✅ `TC-46-SEC` | ✅ `TC-46-SEC` | ✅ `TC-46-SEC`, **`+TC-113-SEC`**, **`+TC-114-SEC`** | — |
| **AK-3** | Při každém přihlášení a odhlášení je sezení regenerováno, což zabraňuje únosu sezení (Session Fixation). | ✅ `TC-47-SEC` | ✅ `TC-47-SEC` | ✅ `TC-47-SEC`, **`+TC-113-SEC`** | — |

### Modul 7: Navigace a uživatelský zážitek (Navigation & UX)

#### US-20: Externí odkaz na web „Kitner“ v horní navigaci
*Pokrytí AK: **Fáze 1:** 0 % (0/2) → **Fáze 2:** 100 % (2/2) → **Fáze 3:** 100 % (2/2)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | V levé části horní navigační lišty je trvale viditelný brandový odkaz **„Kitner“** pro nepřihlášené i přihlášené uživatele. | ❌ — | ✅ **`TC-59-NAV`**, **`TC-60-NAV`** | ✅ `TC-59-NAV`, `TC-60-NAV` | [BR-13 – Chybějící stránka 404 a zmizení horní navigace (včetně odkazu „Kitner…](bug_reports.html#BR-13) *(F2)* |
| **AK-2** | Kliknutí na tento odkaz přesměruje uživatele na externí web `https://kitner.cz/`. | ❌ — | ✅ **`TC-59-NAV`**, **`TC-60-NAV`** | ✅ `TC-59-NAV`, `TC-60-NAV` | [BR-13 – Chybějící stránka 404 a zmizení horní navigace (včetně odkazu „Kitner…](bug_reports.html#BR-13) *(F2)* |

#### US-21: Přímé odkazy na registraci a obnovu hesla z přihlašovací stránky
*Pokrytí AK: **Fáze 1:** 0 % (0/3) → **Fáze 2:** 100 % (3/3) → **Fáze 3:** 100 % (3/3)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Přihlašovací stránka obsahuje přímý odkaz na stránku obnovy zapomenutého hesla. | ❌ — | ✅ **`TC-61-NAV`**, **`TC-62-NAV`** | ✅ `TC-61-NAV`, `TC-62-NAV` | — |
| **AK-2** | Přihlašovací stránka obsahuje přímý odkaz na registrační formulář pro vytvoření nového uživatelského účtu. | ❌ — | ✅ **`TC-61-NAV`**, **`TC-62-NAV`** | ✅ `TC-61-NAV`, `TC-62-NAV` | — |
| **AK-3** | Kliknutí na příslušný odkaz spolehlivě otevře cílový formulář (obnova hesla / registrace). | ❌ — | ✅ **`TC-61-NAV`**, **`TC-62-NAV`** | ✅ `TC-61-NAV`, `TC-62-NAV` | — |

#### US-22: Indikace načítání obsahu stránek
*Pokrytí AK: **Fáze 1:** 0 % (0/2) → **Fáze 2:** 100 % (2/2) → **Fáze 3:** 100 % (2/2)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Během načítání dat na stránkách katalogu kurzů, detailu kurzu, *Mých kurzů*, seznamu účastníků a uživatelského profilu se uživateli zobrazuje indikátor načítání (*„Loading…“*). | ❌ — | ✅ **`TC-63-NAV`**, **`TC-64-NAV`** | ✅ `TC-63-NAV`, `TC-64-NAV`, **`+TC-115-NAV`** | [BR-15 – Chybějící chybová zpráva při selhání načítání obsahu z API (GET HTTP…](bug_reports.html#BR-15) *(F2)* |
| **AK-2** | Jakmile jsou data připravena, indikátor načítání zmizí a nahradí jej samotný obsah stránky. | ❌ — | ✅ **`TC-63-NAV`**, **`TC-64-NAV`** | ✅ `TC-63-NAV`, `TC-64-NAV`, **`+TC-115-NAV`** | [BR-15 – Chybějící chybová zpráva při selhání načítání obsahu z API (GET HTTP…](bug_reports.html#BR-15) *(F2)* |

#### US-23: Ošetření neexistující adresy (stránka nenalezena – 404)
*Pokrytí AK: **Fáze 1:** 0 % (0/2) → **Fáze 2:** 100 % (2/2) → **Fáze 3:** 100 % (2/2)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Při otevření neexistující adresy v rámci portálu se uživateli zobrazí srozumitelná stránka s informací, že požadovaná stránka nebyla nalezena (namísto prázdné bílé obrazovky). | ❌ — | ✅ **`TC-65-NAV`** | ✅ `TC-65-NAV`, **`+TC-116-NAV`**, **`+TC-117-NAV`** | [BR-13 – Chybějící stránka 404 a zmizení horní navigace (včetně odkazu „Kitner…](bug_reports.html#BR-13) *(F2)* |
| **AK-2** | Stránka nabízí přehledný způsob návratu zpět do katalogu kurzů nebo na hlavní rozcestník. | ❌ — | ✅ **`TC-65-NAV`** | ✅ `TC-65-NAV`, **`+TC-116-NAV`**, **`+TC-117-NAV`** | [BR-13 – Chybějící stránka 404 a zmizení horní navigace (včetně odkazu „Kitner…](bug_reports.html#BR-13) *(F2)* |

#### US-24: Dostupnost navigace na mobilních zařízeních
*Pokrytí AK: **Fáze 1:** 0 % (0/2) → **Fáze 2:** 100 % (2/2) → **Fáze 3:** 100 % (2/2)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Na mobilních zařízeních a úzkých oknech prohlížeče zůstávají položky navigace uživateli dostupné (např. prostřednictvím rozbalovacího mobilního menu). | ❌ — | ✅ **`TC-66-NAV`**, **`TC-67-NAV`** | ✅ `TC-66-NAV`, `TC-67-NAV`, **`+TC-118-NAV`** | [BR-27 – Mobilní navigační menu se po kliknutí na položku automaticky nezavře…](bug_reports.html#BR-27) *(F3)* |
| **AK-2** | Uživatel se z mobilního rozhraní dostane ke všem sekcím odpovídajícím své roli (přehled kurzů, přihlášení/odhlášení, moje kurzy, profil). | ❌ — | ✅ **`TC-66-NAV`**, **`TC-67-NAV`** | ✅ `TC-66-NAV`, `TC-67-NAV`, **`+TC-118-NAV`** | [BR-27 – Mobilní navigační menu se po kliknutí na položku automaticky nezavře…](bug_reports.html#BR-27) *(F3)* |

#### US-25: Zpětná vazba a ošetření chyb při komunikaci se serverem
*Pokrytí AK: **Fáze 1:** 0 % (0/3) → **Fáze 2:** 100 % (3/3) → **Fáze 3:** 100 % (3/3)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Při selhání načtení obsahu ze serveru (`GET`) nebo při chybě odeslání formuláře (`POST`, např. chyba serveru, překročení limitu požadavků nebo výpadek připojení) zobrazí aplikace uživateli srozumitelnou chybovou zprávu. | ❌ — | ✅ **`TC-68-NAV`**, **`TC-69-NAV`** | ✅ `TC-68-NAV`, `TC-69-NAV`, **`+TC-119-NAV`**, **`+TC-120-NAV`** | [BR-15 – Chybějící chybová zpráva při selhání načítání obsahu z API (GET HTTP…](bug_reports.html#BR-15) *(F2)*<br>[BR-16 – Falešný úspěch „proběhla úspěšná registrace“ při chybě POST /api/cour…](bug_reports.html#BR-16) *(F2)* |
| **AK-2** | Při chybě odeslání formuláře aplikace nikdy nezobrazí falešné potvrzení úspěchu a neprovede tiché přesměrování pryč z formuláře (uživatel neztratí přehled o tom, že akce selhala). | ❌ — | ✅ **`TC-69-NAV`** | ✅ `TC-69-NAV`, **`+TC-119-NAV`**, **`+TC-120-NAV`** | [BR-16 – Falešný úspěch „proběhla úspěšná registrace“ při chybě POST /api/cour…](bug_reports.html#BR-16) *(F2)* |
| **AK-3** | Po úspěšném uložení či odeslání formulářů poskytuje aplikace jednotnou a srozumitelnou uživatelskou zpětnou vazbu přímo v rozhraní aplikace (nikoli nekonzistentní směs nativních dialogů prohlížeče a tichého přesměrování bez potvrzení). | ❌ — | ✅ **`TC-70-NAV`** | ✅ `TC-70-NAV`, **`+TC-119-NAV`** | [BR-17 – Chybějící jednotná potvrzovací zpětná vazba v DOM po úspěšném uložení…](bug_reports.html#BR-17) *(F2)* |

#### US-26: Titulek záložky prohlížeče
*Pokrytí AK: **Fáze 1:** 0 % (0/2) → **Fáze 2:** 100 % (2/2) → **Fáze 3:** 100 % (2/2)*

| AK | Akceptační kritérium | Fáze 1 (48 TC) | Fáze 2 (72 TC) | Fáze 3 (120 TC) | Vzniklé bugy |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **AK-1** | Po načtení aplikace je v záložce prohlížeče (`<title>`) nastaven jednotný titulek „Testování“. | ❌ — | ✅ **`TC-71-NAV`**, **`TC-72-NAV`** | ✅ `TC-71-NAV`, `TC-72-NAV` | [BR-14 – Nekonzistentní titulek záložky prohlížeče napříč stránkami místo jedn…](bug_reports.html#BR-14) *(F2)* |
| **AK-2** | Titulek záložky zůstává konzistentní napříč stránkami portálu pro nepřihlášeného i přihlášeného uživatele. | ❌ — | ✅ **`TC-71-NAV`**, **`TC-72-NAV`** | ✅ `TC-71-NAV`, `TC-72-NAV` | [BR-14 – Nekonzistentní titulek záložky prohlížeče napříč stránkami místo jedn…](bug_reports.html#BR-14) *(F2)* |

---

## 4. Přehled všech nalezených bugů podle fáze vzniku (`BR-01` až `BR-27`)

### Fáze 1: Výchozí stav projektu (Baseline) – `BR-01` až `BR-05` (5 bugů)

| Bug (odkaz do HTML reportu) | Vázané US | Související Test Casy |
| :--- | :--- | :--- |
| [BR-01 – Chybějící ochrana URL /courses/create – formulář pro vytvoření kurzu je přístupný pro roli Zákazník](bug_reports.html#BR-01) | `US-13`, `US-18` | `TC-38-LEC`, `TC-44-SEC` |
| [BR-02 – Chybějící klientská validace formuláře kurzu a přesměrování při chybě API (HTTP 422)](bug_reports.html#BR-02) | `US-13` | `TC-34-LEC` |
| [BR-03 – Chybějící klientské rozhraní pro dokončení obnovy hesla na /reset-password](bug_reports.html#BR-03) | `US-05` | `TC-14-AUTH`, `TC-16-AUTH` |
| [BR-04 – Chybná validace nepovinného IČO – prázdné pole způsobuje chybu „Neplatné IČO“ a blokuje zápis](bug_reports.html#BR-04) | `US-11` | `TC-28-ENR` |
| [BR-05 – Chybějící klientské rozhraní pro ověření e-mailu (/overeni-emailu a /email/verify)](bug_reports.html#BR-05) | `US-06` | `TC-17-AUTH`, `TC-18-AUTH`, `TC-19-AUTH` |

### Fáze 2: Doplnění podle zdrojového kódu (100 % pokrytí US) – `BR-06` až `BR-17` (+12 bugů)

| Bug (odkaz do HTML reportu) | Vázané US | Související Test Casy |
| :--- | :--- | :--- |
| [BR-06 – Aplikace povolí duplicitní zápis stejného zákazníka na tentýž běh kurzu a navyšuje obsazenost kapacity](bug_reports.html#BR-06) | `US-11` | `TC-52-ENR` |
| [BR-07 – Lektor má v navigaci položku „Moje kurzy“ a přímý přístup na /my-courses](bug_reports.html#BR-07) | `US-12`, `US-18` | `TC-53-ENR` |
| [BR-08 – Přehled „Moje kurzy“ i API /api/courses/my skryjí další zapsané běhy téhož kurzu](bug_reports.html#BR-08) | `US-12` | `TC-54-ENR` |
| [BR-09 – Chybějící informační zpráva prázdného stavu (Empty State) na stránce seznamu účastníků](bug_reports.html#BR-09) | `US-15` | `TC-55-LEC` |
| [BR-10 – Formulář profilu při prázdném jménu ignoruje chybu API (HTTP 422) a tiše přesměruje na /home](bug_reports.html#BR-10) | `US-17` | `TC-56-PRF` |
| [BR-11 – Přihlášený uživatel není přesměrován z autentizačních stránek (/login, /register, /forgot-password, /password-reset) na /home](bug_reports.html#BR-11) | `US-18` | `TC-57-SEC` |
| [BR-12 – Nechráněné servisní a údržbové endpointy (/clear-cache, /migrate) dostupné veřejně s únikem ladicích dat](bug_reports.html#BR-12) | `US-18` | `TC-58-SEC` |
| [BR-13 – Chybějící stránka 404 a zmizení horní navigace (včetně odkazu „Kitner“) na neexistující URL](bug_reports.html#BR-13) | `US-20`, `US-23` | `TC-60-NAV`, `TC-65-NAV` |
| [BR-14 – Nekonzistentní titulek záložky prohlížeče napříč stránkami místo jednotného „Testování“](bug_reports.html#BR-14) | `US-26` | `TC-71-NAV`, `TC-72-NAV` |
| [BR-15 – Chybějící chybová zpráva při selhání načítání obsahu z API (GET HTTP 500 / síťová chyba)](bug_reports.html#BR-15) | `US-22`, `US-25` | `TC-64-NAV`, `TC-68-NAV` |
| [BR-16 – Falešný úspěch „proběhla úspěšná registrace“ při chybě POST /api/courses/enroll a tiché přesměrování formulářů při HTTP 500](bug_reports.html#BR-16) | `US-11`, `US-25` | `TC-69-NAV` |
| [BR-17 – Chybějící jednotná potvrzovací zpětná vazba v DOM po úspěšném uložení profilu a odeslání formulářů](bug_reports.html#BR-17) | `US-17`, `US-25` | `TC-70-NAV` |

### Fáze 3: Hloubkové rozšíření po zpřísnění pravidel (BVA a edge cases) – `BR-18` až `BR-27` (+10 bugů)

| Bug (odkaz do HTML reportu) | Vázané US | Související Test Casy |
| :--- | :--- | :--- |
| [BR-18 – Registrace přijme neplatný e-mail bez TLD (např. jan@example) a založí účet](bug_reports.html#BR-18) | `US-01` | `TC-74-AUTH` |
| [BR-19 – Neošetřený HTTP 401/419 ve druhé záložce po odhlášení – tiché přesměrování na /home a přihlášené UI](bug_reports.html#BR-19) | `US-03`, `US-18` | `TC-78-AUTH`, `TC-111-SEC` |
| [BR-20 – Obnova hesla /forgot-password umožňuje OWASP enumeraci účtů (422) a pro existující e-mail padá na SMTP HTTP 500](bug_reports.html#BR-20) | `US-04` | `TC-79-AUTH`, `TC-80-AUTH`, `TC-81-AUTH` |
| [BR-21 – Neexistující ID kurzu (/courses/999999) a běhu účastníků způsobí pád Reactu (TypeError) a bílou stránku](bug_reports.html#BR-21) | `US-09`, `US-15` | `TC-90-CRS`, `TC-105-LEC` |
| [BR-22 – Přímý zápis přes URL na plný běh i souběžný zápis na poslední místo překročí maximální kapacitu kurzu](bug_reports.html#BR-22) | `US-10`, `US-11` | `TC-91-CRS`, `TC-96-ENR` |
| [BR-23 – Chyby validace telefonu a IČO při zápisu – 256znakový telefon shodí DB (HTTP 500) a IČO s úvodní nulou vrací HTTP 422](bug_reports.html#BR-23) | `US-11` | `TC-92-ENR`, `TC-93-ENR`, `TC-94-ENR` |
| [BR-24 – Formulář tvorby kurzu (/courses/create) nevaliduje typ souboru ani 5% toleranci poměru stran 16:9](bug_reports.html#BR-24) | `US-13` | `TC-99-LEC` |
| [BR-25 – Vypsání běhu kurzu přijme datum_konec < datum_zacatek (HTTP 201), povolí duplicitní běh a ignoruje 422 u mezerového místa](bug_reports.html#BR-25) | `US-14` | `TC-102-LEC`, `TC-103-LEC`, `TC-104-LEC` |
| [BR-26 – Chybná validace profilu – nelze vymazat nepovinné IČO/telefon, telefon akceptuje písmena a e-mail se neořezává](bug_reports.html#BR-26) | `US-17` | `TC-107-PRF`, `TC-108-PRF`, `TC-109-PRF` |
| [BR-27 – Mobilní navigační menu se po kliknutí na položku automaticky nezavře a překrývá obsah stránky](bug_reports.html#BR-27) | `US-24` | `TC-118-NAV` |
