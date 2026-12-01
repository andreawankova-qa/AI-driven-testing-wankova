# Testovací případy (Test Cases) – Demo-login

Tento dokument obsahuje ucelenou sadu testovacích případů navrženou na základě specifikace požadavků v [`docs/požadavky_ust_podle_src.md`](požadavky_ust_podle_src.md).  
Testovací případy používají průběžné číslování ve formátu **`TC-01-MODUL`** až **`TC-72-MODUL`** a pokrývají 100 % všech 26 User Stories (US-01 až US-26) včetně pozitivních, negativních, validačních, hraničních, bezpečnostních i UX/navigačních scénářů.

> [!NOTE]
> **Stav testovací sady po doplnění pokrytí (30. 11. 2026):**
> * **Celkový počet testovacích případů v katalogu:** **72** (`TC-01` až `TC-72`)
> * **Pokrytí požadavků:** **26/26 User Stories (100 %)** – všechna akceptační kritéria plně pokryta
> * **Rozpad testů podle modulů:**
>   * Modul 1 (AUTH): 24 testů (`TC-01` až `TC-21`, `TC-49` až `TC-51`)
>   * Modul 2 (CRS): 5 testů (`TC-22` až `TC-26`)
>   * Modul 3 (ENR): 9 testů (`TC-27` až `TC-31`, `TC-48`, `TC-52` až `TC-54`)
>   * Modul 4 (LEC): 8 testů (`TC-32` až `TC-38`, `TC-55`)
>   * Modul 5 (PRF): 5 testů (`TC-39` až `TC-42`, `TC-56`)
>   * Modul 6 (SEC): 7 testů (`TC-43` až `TC-47`, `TC-57`, `TC-58`)
>   * Modul 7 (NAV): 14 testů (`TC-59` až `TC-72`)

---

## 📋 Přehledová matice pokrytí (Traceability Matrix)

| Modul | User Story | Kód testovacího případu | Pokrytá AK | Název Test Casu | Typ / Priorita |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Autentizace (AUTH)** | **US-01** (Registrace) | `TC-01-AUTH` | AK-1, AK-7, AK-8 | Úspěšná registrace zákaznického účtu | Smoke / P1 |
| | | `TC-02-AUTH` | AK-3, AK-6 | Registrace s již existujícím e-mailem | Negativní / P2 |
| | | `TC-03-AUTH` | AK-5, AK-6 | Registrace s neshodujícími se hesly | Validační / P2 |
| | | `TC-04-AUTH` | AK-2, AK-3, AK-5, AK-6 | Validace povinných polí, neplatného e-mailu a krátkého hesla | Validační / P2 |
| | | `TC-05-AUTH` | AK-4 | Normalizace e-mailu (ořezání mezer, case-insensitive) | Hraniční / P3 |
| | | `TC-49-AUTH` | AK-9 | Vymazání validačních chyb při přechodu z přihlášení na registraci | Validační / P3 |
| | **US-02** (Přihlášení) | `TC-06-AUTH` | AK-1, AK-5, AK-6 | Úspěšné přihlášení uživatele s platnými údaji | Smoke / P1 |
| | | `TC-07-AUTH` | AK-4 | Přihlášení s neplatným heslem / neexistujícím e-mailem | Negativní / P1 |
| | | `TC-08-AUTH` | AK-2 | Odeslání prázdného přihlašovacího formuláře | Validační / P2 |
| | | `TC-09-AUTH` | AK-3 | Přihlášení s velkými písmeny a mezerami v e-mailu | Hraniční / P2 |
| | | `TC-10-AUTH` | AK-7 | Navigace klávesnicí (Tab + Enter) ve formuláři | Přístupnost / P3 |
| | | `TC-50-AUTH` | AK-8 | Přetrvání přihlášení po obnovení stránky (F5 / reload) | Funkční / P1 |
| | | `TC-51-AUTH` | AK-9 | Vymazání validačních chyb při přechodu z registrace na přihlášení | Validační / P3 |
| | **US-03** (Odhlášení) | `TC-11-AUTH` | AK-1, AK-2, AK-3, AK-4 | Bezpečné odhlášení z horní navigace | Smoke / P1 |
| | **US-04** (Žádost o reset) | `TC-12-AUTH` | AK-1, AK-4 | Odeslání platné žádosti o reset hesla | Funkční / P2 |
| | | `TC-13-AUTH` | AK-2, AK-3 | Žádost o reset s neplatným / prázdným e-mailem | Validační / P3 |
| | **US-05** (Změna hesla) | `TC-14-AUTH` | AK-2, AK-4 | Úspěšná změna hesla pomocí platného tokenu | Funkční / P2 |
| | | `TC-15-AUTH` | AK-1, AK-5 | Pokus o změnu hesla s neplatným nebo expirovaným tokenem | Bezpečnostní / P2 |
| | | `TC-16-AUTH` | AK-3 | Změna hesla s neshodným potvrzením nebo krátkým heslem | Validační / P3 |
| | **US-06** (Ověření e-mailu) | `TC-17-AUTH` | AK-1, AK-2 | Úspěšné ověření e-mailu přes platný odkaz | Funkční / P2 |
| | | `TC-18-AUTH` | AK-3 | Pokus o ověření e-mailu s neplatným odkazem | Negativní / P2 |
| | | `TC-19-AUTH` | AK-4, AK-5 | Znovuzaslání ověřovacího e-mailu a časový limit | Funkční / P3 |
| | **US-07** (Rate Limiting) | `TC-20-AUTH` | AK-1, AK-2, AK-3 | Dočasná blokace po 5 neúspěšných pokusech o přihlášení | Bezpečnostní / P1 |
| | | `TC-21-AUTH` | AK-4 | Vynulování počítadla neúspěchů po úspěšném přihlášení | Funkční / P2 |
| **2. Katalog kurzů (CRS)**| **US-08** (Katalog) | `TC-22-CRS` | AK-1, AK-5 | Zobrazení katalogu kurzů pro nepřihlášeného návštěvníka | Smoke / P1 |
| | | `TC-23-CRS` | AK-2, AK-3, AK-4 | Ověření zobrazení atributů kurzu (cena, kapacita, náhled) | Funkční / P2 |
| | **US-09** (Detail kurzu) | `TC-24-CRS` | AK-1, AK-2, AK-3, AK-4 | Zobrazení detailu kurzu a seznamu vypsaných termínů | Funkční / P1 |
| | **US-10** (Kapacita) | `TC-25-CRS` | AK-1, AK-2 | Zobrazení tlačítka zápisu u termínu s volnou kapacitou | Funkční / P1 |
| | | `TC-26-CRS` | AK-3 | Zamezení registrace a indikace plně obsazeného běhu | Hraniční / P2 |
| **3. Zápis na kurz (ENR)**| **US-11** (Zápis s IČO/tel) | `TC-27-ENR` | AK-1, AK-5, AK-7, AK-8 | Úspěšný zápis na kurz s platným telefonem a platným IČO | Smoke / P1 |
| | | `TC-28-ENR` | AK-1, AK-3 | Úspěšný zápis na kurz bez vyplněného IČO | Funkční / P2 |
| | | `TC-29-ENR` | AK-3, AK-4 | Zápis s neplatným IČO (chyba kontrolního součtu modulo 11) | Validační / P2 |
| | | `TC-30-ENR` | AK-2, AK-4 | Zápis s neplatným telefonem (méně než 9 číslic) | Validační / P2 |
| | | `TC-52-ENR` | AK-6 | Odmítnutí duplicitního zápisu na tentýž běh kurzu | Negativní / P2 |
| | **US-12** (Moje kurzy) | `TC-31-ENR` | AK-1, AK-2, AK-5 až AK-10 | Zobrazení přehledu mých zapsaných kurzů a detailu lekcí | Funkční / P1 |
| | | `TC-48-ENR` | AK-1, AK-3 | Zobrazení sekce Moje kurzy bez aktivních zápisů (Empty State) | Negativní / P2 |
| | | `TC-53-ENR` | AK-1 | Zamezení přístupu lektora k sekci „Moje kurzy“ | Bezpečnostní / P2 |
| | | `TC-54-ENR` | AK-4 | Zobrazení všech zapsaných běhů téhož kurzu v „Moje kurzy“ | Hraniční / P2 |
| **4. Správa lektorem (LEC)**| **US-13** (Tvorba kurzu) | `TC-32-LEC` | AK-1, AK-2, AK-4, AK-6 | Vytvoření nového kurzu s náhledem s poměrem stran 16:9 | Funkční / P2 |
| | | `TC-33-LEC` | AK-5 | Odmítnutí náhledového obrázku s nevyhovujícím poměrem stran | Validační / P2 |
| | | `TC-34-LEC` | AK-2, AK-3 | Validace povinných polí a číselné kapacity/ceny kurzu | Validační / P2 |
| | **US-14** (Vypsání běhu) | `TC-35-LEC` | AK-1, AK-2, AK-4, AK-5 | Úspěšné vypsání nového termínu kurzu lektorem | Funkční / P2 |
| | | `TC-36-LEC` | AK-3 | Validace povinných polí při vypsání termínu | Validační / P3 |
| | **US-15** (Účastníci) | `TC-37-LEC` | AK-1, AK-2, AK-3 | Zobrazení tabulky přihlášených účastníků pro lektora | Funkční / P2 |
| | | `TC-38-LEC` | AK-5 | Zamezení přístupu k účastníkům pro zákazníka i nepřihlášeného návštěvníka | Bezpečnostní / P1 |
| | | `TC-55-LEC` | AK-4 | Prázdný stav seznamu účastníků bez zapsaných studentů (Empty State) | Hraniční / P3 |
| **5. Profil a nástěnka (PRF)**| **US-16** (Nástěnka) | `TC-39-PRF` | AK-1, AK-2 | Zobrazení personalizovaného uvítání na domovské nástěnce | Smoke / P2 |
| | **US-17** (Úprava profilu) | `TC-40-PRF` | AK-1, AK-3, AK-6 | Úspěšná aktualizace údajů profilu (jméno, IČO, telefon) | Funkční / P2 |
| | | `TC-41-PRF` | AK-4, AK-5 | Validace formátu IČO a telefonu v profilu | Validační / P2 |
| | | `TC-42-PRF` | AK-2 | Pokus o změnu e-mailu na již obsazenou adresu | Negativní / P2 |
| | | `TC-56-PRF` | AK-2 | Validace povinnosti jména/e-mailu a neplatného formátu e-mailu v profilu | Validační / P2 |
| **6. Bezpečnost (SEC)** | **US-18** (RBAC) | `TC-43-SEC` | AK-1, AK-2, AK-6 | Přesměrování nepřihlášeného z privátních, zápisových a lektorských URL | Bezpečnostní / P1 |
| | | `TC-44-SEC` | AK-3, AK-4 | Zákaz lektorských operací pro uživatele v roli zákazníka | Bezpečnostní / P1 |
| | | `TC-45-SEC` | AK-5 | Zákaz zápisu na kurz pro uživatele v roli lektora | Bezpečnostní / P2 |
| | | `TC-57-SEC` | AK-7 | Přesměrování již přihlášeného uživatele z autentizačních stránek na `/home` | Bezpečnostní / P2 |
| | | `TC-58-SEC` | AK-8 | Zabezpečení servisních a údržbových funkcí před neautorizovaným přístupem | Bezpečnostní / P1 |
| | **US-19** (CSRF/Sezení) | `TC-46-SEC` | AK-1, AK-2 | Ochrana formulářů CSRF tokenem a odmítnutí neplatného požadavku | Bezpečnostní / P1 |
| | | `TC-47-SEC` | AK-3 | Regenerace session ID při přihlášení a odhlášení | Bezpečnostní / P2 |
| **7. Navigace a UX (NAV)** | **US-20** (Odkaz Kitner) | `TC-59-NAV` | AK-1, AK-2 | Zobrazení a přesměrování externího odkazu „Kitner“ v horní navigaci | Smoke / P2 |
| | | `TC-60-NAV` | AK-1, AK-2 | Stabilita odkazu „Kitner“ v chybových a přechodových stavech sezení | Hraniční / P3 |
| | **US-21** (Odkazy na přihlášení) | `TC-61-NAV` | AK-1, AK-2, AK-3 | Přímé odkazy na obnovu hesla a registraci z přihlašovací stránky | Smoke / P2 |
| | | `TC-62-NAV` | AK-1, AK-2, AK-3 | Funkčnost odkazů na registraci a obnovu hesla po validační chybě přihlášení | Negativní / P3 |
| | **US-22** (Indikátor načítání) | `TC-63-NAV` | AK-1, AK-2 | Zobrazení indikátoru „Loading…“ a jeho nahrazení obsahem na datových stránkách | Funkční / P2 |
| | | `TC-64-NAV` | AK-1, AK-2 | Chování indikátoru „Loading…“ při prázdných datech a při chybě načtení | Hraniční / P3 |
| | **US-23** (Stránka 404) | `TC-65-NAV` | AK-1, AK-2 | Ošetření neexistující adresy (404) a návrat zpět do aplikace | Negativní / P2 |
| | **US-24** (Mobilní navigace) | `TC-66-NAV` | AK-1, AK-2 | Dostupnost navigace a přechod mezi sekcemi na mobilních zařízeních | Funkční / P2 |
| | | `TC-67-NAV` | AK-1, AK-2 | Hraniční šířky viewportu a zachování RBAC omezení v mobilní navigaci | Hraniční / P3 |
| | **US-25** (Chyby a zpětná vazba) | `TC-68-NAV` | AK-1 | Zobrazení srozumitelné chybové zprávy při selhání načtení obsahu (GET) | Negativní / P2 |
| | | `TC-69-NAV` | AK-1, AK-2 | Ošetření chyby odeslání formuláře (POST) bez falešného úspěchu a přesměrování | Negativní / P1 |
| | | `TC-70-NAV` | AK-3 | Jednotná uživatelská zpětná vazba v rozhraní po úspěšném odeslání formulářů | Funkční / P2 |
| | **US-26** (Titulek záložky) | `TC-71-NAV` | AK-1, AK-2 | Jednotný a konzistentní titulek záložky „Testování“ napříč stránkami | Funkční / P3 |
| | | `TC-72-NAV` | AK-1, AK-2 | Konzistence titulku záložky „Testování“ po obnovení stránky a v chybových stavech | Hraniční / P3 |
---

## 🔍 Detailní specifikace Test Cases

---

### Modul 1: Autentizace a správa uživatelského sezení (AUTH)

#### `TC-01-AUTH`: Úspěšná registrace zákaznického účtu
* **Pokrytí:** US-01, AK-1, AK-7, AK-8
* **Předpoklady:** Uživatel je nepřihlášen a nachází se na registrační stránce `/registrace` (`/register`).
* **Testovací data:** Jméno: `Jan Novák`, E-mail: `jan.novak.test@example.com` (unikátní), Heslo: `BezpecneHeslo123`, Potvrzení hesla: `BezpecneHeslo123`.
* **Kroky:**
  1. Ověřte, že na registrační stránce jsou zobrazeny přímé odkazy pro přihlášení již existujících uživatelů a pro obnovu zapomenutého hesla.
  2. Do pole „Jméno“ zadejte `Jan Novák`.
  3. Do pole „E-mail“ zadejte unikátní e-mail.
  4. Do pole „Heslo“ zadejte `BezpecneHeslo123`.
  5. Do pole „Potvrzení hesla“ zadejte `BezpecneHeslo123`.
  6. Klikněte na tlačítko „Zaregistrovat se“.
* **Očekávaný výsledek:**
  - Na registrační stránce jsou viditelné a funkční přímé odkazy na přihlášení i na obnovu zapomenutého hesla.
  - Účet je úspěšně vytvořen s rolí Zákazník.
  - Uživatel je automaticky přihlášen.
  - Uživatel je přesměrován na domovskou stránku.
  - V horní navigaci se zobrazí jméno uživatele a tlačítko „Odhlásit se“.

#### `TC-02-AUTH`: Registrace s již existujícím e-mailem
* **Pokrytí:** US-01, AK-3, AK-6
* **Předpoklady:** V systému již existuje registrovaný uživatel s e-mailem `existujici@example.com`.
* **Testovací data:** E-mail: `existujici@example.com`.
* **Kroky:**
  1. Vyplňte registrační formulář s e-mailem `existujici@example.com`.
  2. Vyplňte platné jméno a shodná hesla.
  3. Klikněte na „Zaregistrovat se“.
* **Očekávaný výsledek:**
  - Registrace se neprovede.
  - Uživatel zůstává na stránce registrace.
  - U pole e-mailu se zobrazí chybová hláška informující, že zadaný e-mail je již registrován.

#### `TC-03-AUTH`: Registrace s neshodujícími se hesly
* **Pokrytí:** US-01, AK-5, AK-6
* **Předpoklady:** Uživatel je na registrační stránce.
* **Testovací data:** Heslo: `Heslo123`, Potvrzení hesla: `JineHeslo456`.
* **Kroky:**
  1. Vyplňte jméno a platný unikátní e-mail.
  2. Do pole „Heslo“ zadejte `Heslo123`.
  3. Do pole „Potvrzení hesla“ zadejte `JineHeslo456`.
  4. Klikněte na „Zaregistrovat se“.
* **Očekávaný výsledek:**
  - Formulář se neodešle.
  - Zobrazí se validační chybová zpráva o neshodě hesel.

#### `TC-04-AUTH`: Validace povinných polí, neplatného e-mailu a krátkého hesla
* **Pokrytí:** US-01, AK-2, AK-3, AK-5, AK-6
* **Předpoklady:** Uživatel je na registrační stránce.
* **Testovací data:**
  - Neplatný e-mail: `neplatny-email-bez-zavinace`
  - Krátké heslo (pod limitem 8 znaků): `1234567` (7 znaků), Potvrzení hesla: `1234567`
* **Kroky:**
  1. Ponechte pole prázdná a klikněte na „Zaregistrovat se“.
  2. Zkontrolujte indikaci povinných polí.
  3. Vyplňte jméno a platná shodná hesla, ale do e-mailu zadejte `neplatny-email-bez-zavinace`.
  4. Klikněte na „Zaregistrovat se“.
  5. Vyplňte platné jméno, unikátní e-mail a do obou polí pro heslo zadejte krátké heslo `1234567` (méně než 8 znaků).
  6. Klikněte na „Zaregistrovat se“.
* **Očekávaný výsledek:**
  - Při prázdných polích systém zobrazí hlášení o povinnosti vyplnit všechna pole.
  - Při neplatném formátu e-mailu systém zobrazí chybu formátu e-mailové adresy.
  - Při zadání krátkého hesla (< 8 znaků) se formulář neodešle, uživatel zůstává na registrační stránce a u pole hesla se zobrazí validační chyba o nesplnění minimální délky hesla.

#### `TC-05-AUTH`: Normalizace e-mailu při registraci
* **Pokrytí:** US-01, AK-4
* **Předpoklady:** V systému neexistuje e-mail `petr@example.com`.
* **Testovací data:**
  - První registrace (mezery a velká písmena): `  PETR@EXAMPLE.COM  `
  - Duplicitní registrace v jiném case: `PeTr@Example.com`
* **Kroky:**
  1. Zaregistrujte účet s e-mailem `  PETR@EXAMPLE.COM  `.
  2. Odhlaste se.
  3. Zkuste se přihlásit s malými písmeny `petr@example.com`.
  4. Odhlaste se, přejděte znovu na registrační stránku a pokuste se zaregistrovat nový účet se stejným e-mailem v jiném velikostním zápisu `PeTr@Example.com`.
  5. Klikněte na tlačítko „Zaregistrovat se“.
* **Očekávaný výsledek:**
  - Účet je registrován s oříznutými mezerami a normalizovaným e-mailem.
  - Přihlášení s `petr@example.com` proběhne úspěšně.
  - Pokus o duplicitní registraci s e-mailem `PeTr@Example.com` je systémem zamítnut s chybovou hláškou o již existujícím e-mailu (ověřování unikátnosti je necitlivé na velikost písmen).

#### `TC-49-AUTH`: Vymazání validačních chyb při přechodu z přihlášení na registraci
* **Pokrytí:** US-01, AK-9
* **Předpoklady:** Uživatel je nepřihlášen a nachází se na přihlašovací stránce `/login`.
* **Testovací data:** Prázdný formulář nebo neplatné přihlašovací údaje (`neexistuje@example.com` / `spatneheslo`).
* **Kroky:**
  1. Na stránce `/login` odešlete prázdný formulář (nebo zadejte neplatné údaje a klikněte na „Přihlásit se“), aby se zobrazily validační/chybové hlášky.
  2. Ověřte, že jsou chybové hlášky na přihlašovací stránce viditelné.
  3. Klikněte na odkaz pro registraci nového účtu (přechod na `/register`).
  4. Zkontrolujte stav registračního formuláře po načtení.
* **Očekávaný výsledek:**
  - Uživatel je přesměrován na registrační stránku `/register`.
  - Všechny předchozí validační a chybové hlášky z přihlašovacího formuláře jsou automaticky vymazány a na registračním formuláři se nezobrazuje žádná chyba.

#### `TC-06-AUTH`: Úspěšné přihlášení uživatele s platnými údaji
* **Pokrytí:** US-02, AK-1, AK-5, AK-6
* **Předpoklady:** V systému existuje aktivní uživatel (např. `student@kitner.cz` / `heslo123`).
* **Kroky:**
  1. Přejděte na přihlašovací stránku `/prihlaseni`.
  2. Zadejte e-mail `student@kitner.cz`.
  3. Zadejte heslo `heslo123`.
  4. Klikněte na tlačítko „Přihlásit se“.
* **Očekávaný výsledek:**
  - Uživatel je úspěšně autentizován.
  - Uživatel je přesměrován na domovskou stránku.
  - V navigaci zmizí odkaz na „Přihlásit se“ a zobrazí se „Můj profil“, „Moje kurzy“ a „Odhlásit se“.

#### `TC-07-AUTH`: Přihlášení s neplatným heslem / neexistujícím e-mailem
* **Pokrytí:** US-02, AK-4
* **Předpoklady:** Uživatel je na `/prihlaseni`.
* **Testovací data:** 
  - Scénář A: Neexistující e-mail `neexistuje@example.com`, heslo `cokoliv`.
  - Scénář B: Existující e-mail, ale špatné heslo `spatneheslo`.
* **Kroky:**
  1. Na stránce `/prihlaseni` zadejte testovací data (neexistující e-mail nebo chybné heslo).
  2. Klikněte na tlačítko „Přihlásit se“.
* **Očekávaný výsledek:**
  - V obou scénářích systém odmítne přihlášení a zobrazí jednotnou zprávu o neplatných přihlašovacích údajích (z důvodu bezpečnosti nerozlišuje, zda neexistuje e-mail nebo je špatné heslo).

#### `TC-08-AUTH`: Odeslání prázdného přihlašovacího formuláře
* **Pokrytí:** US-02, AK-2
* **Předpoklady:** Uživatel je na `/prihlaseni`.
* **Kroky:**
  1. Ponechte pole e-mail i heslo prázdná.
  2. Klikněte na tlačítko „Přihlásit se“.
* **Očekávaný výsledek:**
  - Formulář se neodešle.
  - Zobrazí se validační upozornění vyžadující vyplnění obou polí.

#### `TC-09-AUTH`: Přihlášení s tolerancí mezer a velikosti písmen
* **Pokrytí:** US-02, AK-3
* **Předpoklady:** Existuje účet `student@kitner.cz`.
* **Kroky:**
  1. Do pole e-mail zadejte `  STUDENT@KITNER.CZ  `.
  2. Zadejte platné heslo a odešlete formulář.
* **Očekávaný výsledek:**
  - Přihlášení proběhne úspěšně (mezery jsou oříznuty, velikost písmen ignorována).

#### `TC-10-AUTH`: Ovládání přihlašovacího formuláře klávesnicí
* **Pokrytí:** US-02, AK-7
* **Předpoklady:** Uživatel otevře přihlašovací stránku.
* **Kroky:**
  1. Umístěte kurzor do pole E-mail a zadejte e-mail.
  2. Stiskněte klávesu `Tab`.
  3. Zadejte heslo do nově zafokusovaného pole Heslo.
  4. Stiskněte klávesu `Enter`.
* **Očekávaný výsledek:**
  - Fokus se korektně přesune z pole e-mailu na heslo.
  - Stisk `Enter` formulář odešle a provede přihlášení.

#### `TC-50-AUTH`: Přetrvání přihlášení po obnovení stránky (F5 / reload)
* **Pokrytí:** US-02, AK-8
* **Předpoklady:** V systému existuje aktivní registrovaný účet (zákazník nebo lektor) a uživatel je nepřihlášen.
* **Testovací data:** Platné přihlašovací údaje zákazníka (`student@kitner.cz` / platné heslo) nebo lektora.
* **Kroky:**
  1. Přihlaste se na stránce `/login` platnými údaji a ověřte přesměrování na `/home`.
  2. Obnovte stránku v prohlížeči (stiskem `F5` / reload).
  3. Zkontrolujte obsah stránky a položky v horní navigační liště.
  4. Přejděte do privátní sekce odpovídající roli uživatele (např. `/profile` nebo `/my-courses`) a znovu stránku obnovte (`F5` / reload).
* **Očekávaný výsledek:**
  - Uživatelské sezení přetrvává i po obnovení stránky – uživatel není odhlášen ani přesměrován na `/login` či katalog.
  - Horní navigace (včetně tlačítka „Odhlásit se“ a privátních sekcí) i zobrazený obsah nadále plně odpovídají roli přihlášeného uživatele.

#### `TC-51-AUTH`: Vymazání validačních chyb při přechodu z registrace na přihlášení
* **Pokrytí:** US-02, AK-9
* **Předpoklady:** Uživatel je nepřihlášen a nachází se na registrační stránce `/register`.
* **Testovací data:** Prázdný registrační formulář nebo neplatný e-mail `chybny-email`.
* **Kroky:**
  1. Na stránce `/register` odešlete prázdný nebo neplatně vyplněný formulář, aby se zobrazily validační chyby.
  2. Ověřte, že jsou validační chyby na registrační stránce viditelné.
  3. Klikněte na odkaz pro přihlášení existujícího uživatele (přechod na `/login`).
  4. Zkontrolujte stav přihlašovacího formuláře po načtení.
* **Očekávaný výsledek:**
  - Uživatel je přesměrován na přihlašovací stránku `/login`.
  - Všechny předchozí validační chyby z registračního formuláře jsou automaticky vymazány a na přihlašovacím formuláři se nezobrazuje žádná chyba.

#### `TC-11-AUTH`: Bezpečné odhlášení ze systému
* **Pokrytí:** US-03, AK-1, AK-2, AK-3, AK-4
* **Předpoklady:** Uživatel je přihlášen.
* **Kroky:**
  1. V horní navigační liště klikněte na tlačítko „Odhlásit se“.
  2. Po přesměrování zkuste stisknout tlačítko „Zpět“ v prohlížeči nebo přejít přímo na URL chráněné sekce (např. `/profil`).
* **Očekávaný výsledek:**
  - Uživatelské sezení je okamžitě ukončeno.
  - Uživatel je přesměrován na veřejnou stránku (katalog).
  - V navigaci se opět zobrazuje volba pro přihlášení.
  - Návrat na privátní stránku je odmítnut.

#### `TC-12-AUTH`: Odeslání platné žádosti o reset hesla
* **Pokrytí:** US-04, AK-1, AK-4
* **Předpoklady:** Uživatel je na stránce zapomenutého hesla `/obnova-hesla`. V systému existuje e-mail `student@kitner.cz`.
* **Kroky:**
  1. Do pole E-mail zadejte `student@kitner.cz`.
  2. Klikněte na „Odeslat žádost o obnovu“.
* **Očekávaný výsledek:**
  - Systém vygeneruje bezpečný resetovací odkaz.
  - Zobrazí se potvrzovací hlášení o odeslání instrukcí k obnově hesla na zadaný e-mail.

#### `TC-13-AUTH`: Žádost o reset s neplatným / prázdným e-mailem
* **Pokrytí:** US-04, AK-2, AK-3
* **Předpoklady:** Uživatel je na `/obnova-hesla`.
* **Kroky:**
  1. Ponechte pole e-mail prázdné a odešlete.
  2. Zadejte neplatný e-mail `chybny-format` a odešlete.
* **Očekávaný výsledek:**
  - Systém formulář neodešle a zobrazí validační chybu o neplatném formátu e-mailu.

#### `TC-14-AUTH`: Úspěšná změna hesla pomocí platného tokenu
* **Pokrytí:** US-05, AK-2, AK-4
* **Předpoklady:** Uživatel otevře odkaz s platným resetovacím tokenem `/reset-hesla?token=PLATNY_TOKEN`.
* **Kroky:**
  1. Zadejte nové heslo `NoveSuperHeslo123`.
  2. Zadejte totéž heslo do potvrzovacího pole.
  3. Klikněte na „Uložit nové heslo“.
* **Očekávaný výsledek:**
  - Nové heslo je uloženo do systému.
  - Zobrazí se zpráva o úspěšné změně s odkazem na přihlášení.
  - Uživatel se nyní může úspěšně přihlásit novým heslem.

#### `TC-15-AUTH`: Změna hesla s neplatným nebo expirovaným tokenem
* **Pokrytí:** US-05, AK-1, AK-5
* **Předpoklady:** Otevřen odkaz s neplatným nebo expirovaným tokenem `/reset-hesla?token=NEPLATNY_NEBO_VYPRSENY`.
* **Kroky:**
  1. Otevřete odkaz `/reset-hesla?token=NEPLATNY_NEBO_VYPRSENY`.
  2. Vyplňte pole nového hesla a klikněte na „Uložit nové heslo“.
* **Očekávaný výsledek:**
  - Změna hesla je zamítnuta.
  - Systém zobrazí chybové hlášení o neplatnosti nebo expiraci odkazu.

#### `TC-16-AUTH`: Změna hesla s neshodným potvrzením nebo krátkým heslem
* **Pokrytí:** US-05, AK-3
* **Předpoklady:** Uživatel otevře stránku pro nastavení nového hesla s platným resetovacím tokenem.
* **Testovací data:**
  - Scénář A (neshoda hesel): Nové heslo `HesloA123`, Potvrzení hesla `HesloB456`.
  - Scénář B (krátké heslo < 8 znaků): Nové heslo `1234567`, Potvrzení hesla `1234567`.
* **Kroky:**
  1. Zadejte do nového hesla `HesloA123` a do potvrzení `HesloB456`, poté klikněte na „Uložit nové heslo“.
  2. Následně zadejte do obou polí krátké heslo `1234567` (7 znaků, pod limitem 8 znaků) a klikněte na „Uložit nové heslo“.
* **Očekávaný výsledek:**
  - Ve scénáři A systém požadavek zamítne a zobrazí validační chybu o neshodě hesel.
  - Ve scénáři B systém požadavek zamítne a zobrazí validační chybu o nesplnění bezpečnostních pravidel / minimální délky hesla.

#### `TC-17-AUTH`: Úspěšné ověření e-mailu přes platný odkaz
* **Pokrytí:** US-06, AK-1, AK-2
* **Předpoklady:** Uživatel má čerstvě registrovaný účet s neověřeným e-mailem a obdržel platný odkaz.
* **Kroky:**
  1. Otevřete v prohlížeči platný verifikační odkaz `/overeni-emailu?token=PLATNY_VERIFIKACNI_TOKEN`.
  2. Zkontrolujte reakci rozhraní a potvrzení o úspěšném ověření účtu.
* **Očekávaný výsledek:**
  - E-mail uživatele je označen jako ověřený.
  - Zobrazí se informace o úspěšném ověření e-mailu.

#### `TC-18-AUTH`: Ověření e-mailu s neplatným odkazem
* **Pokrytí:** US-06, AK-3
* **Předpoklady:** Uživatel disponuje neplatným, pozměněným nebo expirovaným verifikačním tokenem.
* **Kroky:**
  1. Otevřete v prohlížeči neplatný verifikační odkaz `/overeni-emailu?token=NEPLATNY_TOKEN`.
  2. Zkontrolujte odmítnutí požadavku a zobrazení chybového hlášení.
* **Očekávaný výsledek:**
  - Systém požadavek odmítne a zobrazí informaci o neplatném či expirovaném ověřovacím odkazu.

#### `TC-19-AUTH`: Znovuzaslání ověřovacího e-mailu a rate limit
* **Pokrytí:** US-06, AK-4, AK-5
* **Předpoklady:** Přihlášený uživatel s neověřeným e-mailem.
* **Kroky:**
  1. V rozhraní klikněte na „Znovu odeslat ověřovací e-mail“.
  2. Zkontrolujte odeslání.
  3. Okamžitě klikněte na tlačítko znovu.
* **Očekávaný výsledek:**
  - První požadavek odešle nový e-mail.
  - Druhý okamžitý požadavek je omezen časovým limitem (ochrana proti zahlcení).

#### `TC-20-AUTH`: Dočasná blokace po 5 neúspěšných pokusech o přihlášení
* **Pokrytí:** US-07, AK-1, AK-2, AK-3
* **Předpoklady:** Uživatel je na přihlašovací stránce.
* **Kroky:**
  1. Zadejte existující e-mail a chybné heslo.
  2. Odešlete formulář celkem 5× za sebou.
  3. Proveďte 6. pokus o přihlášení.
* **Očekávaný výsledek:**
  - Po 5. neúspěšném pokusu systém zablokuje další přihlašování.
  - Při 6. pokusu se zobrazí chybová zpráva o dočasném zablokování s uvedením počtu sekund, po které musí vyčkat.

#### `TC-21-AUTH`: Vynulování počítadla po úspěšném přihlášení
* **Pokrytí:** US-07, AK-4
* **Předpoklady:** Uživatel provedl 3 neúspěšné pokusy o přihlášení.
* **Kroky:**
  1. Při 4. pokusu zadejte správné heslo a přihlaste se.
  2. Odhlaste se.
  3. Proveďte další 3 neúspěšné pokusy.
* **Očekávaný výsledek:**
  - Úspěšným přihlášením se počítadlo neúspěchů vynulovalo, takže uživatel není zablokován po celkových 6 neúspěšných pokusech rozdělených úspěšným přihlášením.

---

### Modul 2: Katalog a detail kurzů (CRS)

#### `TC-22-CRS`: Zobrazení katalogu kurzů pro nepřihlášeného návštěvníka
* **Pokrytí:** US-08, AK-1, AK-5
* **Předpoklady:** Nepřihlášený uživatel otevře hlavní stránku katalogu kurzů `/kurzy`.
* **Kroky:**
  1. Zkontrolujte přítomnost karet všech nabízených kurzů.
  2. Zkontrolujte dolní část stránky.
* **Očekávaný výsledek:**
  - Všechny aktivní kurzy jsou přehledně zobrazeny.
  - Pod nabídkou kurzů se zobrazuje výzva k registraci s přímým odkazem na registrační formulář.

#### `TC-23-CRS`: Ověření zobrazení atributů kurzu v katalogu
* **Pokrytí:** US-08, AK-2, AK-3, AK-4
* **Předpoklady:** Otevřen katalog kurzů.
* **Kroky:**
  1. Prohlédněte jednotlivé karty kurzů v katalogu a zkontrolujte název, popis, kapacitu a zaokrouhlenou cenu.
  2. Zkontrolujte přítomnost náhledového obrázku a ověřte klikatelnost odkazu na detail kurzu.
* **Očekávaný výsledek:**
  - Každá karta obsahuje název kurzu, stručný popis, maximální kapacitu účastníků.
  - Cena je zobrazena ve formátu zaokrouhleném na celé koruny (např. `12 500 Kč`).
  - U kurzů bez vlastního obrázku je zobrazen výchozí neutrální zástupný obrázek.
  - Z každé karty vede funkční odkaz na detail kurzu.

#### `TC-24-CRS`: Zobrazení detailu kurzu a seznamu vypsaných termínů
* **Pokrytí:** US-09, AK-1, AK-2, AK-3, AK-4
* **Předpoklady:** V katalogu kurzů klikněte na libovolný kurz.
* **Kroky:**
  1. Zkontrolujte obsah stránky detailu kurzu.
  2. Zkontrolujte sekci vypsaných běhů (termínů).
* **Očekávaný výsledek:**
  - Zobrazí se plný název, podrobný popis, obrázek a cena.
  - Sekce termínů obsahuje seznam běhů s datem začátku, konce a poměrem obsazenosti (např. `3/12`).
  - Nepřihlášenému návštěvníkovi se zobrazí výzva k přihlášení/vytvoření účtu.

#### `TC-25-CRS`: Zobrazení tlačítka zápisu u termínu s volnou kapacitou
* **Pokrytí:** US-10, AK-1, AK-2
* **Předpoklady:** Přihlášen uživatel v roli Zákazník na detailu kurzu, který má vypsaný termín s volnou kapacitou (např. 2/10).
* **Kroky:**
  1. Zkontrolujte řádek daného termínu.
  2. Klikněte na tlačítko zápisu/registrace.
* **Očekávaný výsledek:**
  - U volného termínu je viditelné tlačítko „Zapsat se na kurz“.
  - Kliknutím je zákazník přesměrován do objednávkového formuláře daného běhu.

#### `TC-26-CRS`: Zamezení registrace a indikace plně obsazeného běhu
* **Pokrytí:** US-10, AK-3
* **Předpoklady:** Přihlášen zákazník na detailu kurzu, kde je termín s plnou kapacitou (např. 12/12).
* **Kroky:**
  1. Na detailu kurzu vyhledejte termín s plně obsazenou kapacitou (např. 12/12).
  2. Zkontrolujte vizuální indikaci termínu a stav tlačítka pro registraci.
* **Očekávaný výsledek:**
  - Tlačítko pro registraci se nezobrazuje.
  - Běh je vizuálně označen jako „Plně obsazeno“ / „Kapacita naplněna“.

---

### Modul 3: Zápis na kurz a Moje kurzy (Role: Zákazník) (ENR)

#### `TC-27-ENR`: Úspěšný zápis na kurz s platným telefonem a platným IČO
* **Pokrytí:** US-11, AK-1, AK-5, AK-7, AK-8
* **Předpoklady:** Přihlášený zákazník na objednávkovém formuláři volného běhu kurzu.
* **Testovací data:** Telefon: `+420 777 123 456` (nebo `777123456`), IČO: `25596641` (platné 8místné IČO splňující modulo 11).
* **Kroky:**
  1. Zadejte telefonní číslo.
  2. Zadejte platné IČO.
  3. Klikněte na tlačítko „Potvrdit nezávaznou registraci“.
* **Očekávaný výsledek:**
  - Formulář projde validací.
  - IČO a telefon se uloží do profilu uživatele.
  - Vytvoří se zápis zákazníka na daný běh kurzu.
  - Zákazník obdrží potvrzení o registraci a je přesměrován do sekce „Moje kurzy“.

#### `TC-28-ENR`: Úspěšný zápis na kurz bez vyplněného IČO
* **Pokrytí:** US-11, AK-1, AK-3
* **Předpoklady:** Přihlášený zákazník na formuláři zápisu.
* **Testovací data:** Telefon: `777123456`, pole IČO ponecháno prázdné.
* **Kroky:**
  1. Vyplňte pouze telefon.
  2. Klikněte na „Potvrdit nezávaznou registraci“.
* **Očekávaný výsledek:**
  - Protože IČO je nepovinné, registrace proběhne úspěšně a uživatel je zapsán.
* **Poznámka / Defekt:** V testovacím prostředí aplikace chybně vyžaduje IČO jako povinné a hlásí „Neplatné IČO“ (evidováno jako BR-04, test v kódu označen @pytest.mark.xfail).

#### `TC-29-ENR`: Zápis s neplatným IČO (chyba kontrolního součtu modulo 11)
* **Pokrytí:** US-11, AK-3, AK-4
* **Předpoklady:** Přihlášený zákazník na formuláři zápisu.
* **Testovací data:** Telefon: `777123456`, Neplatné IČO: `12345678` (nevyhovuje algoritmu kontrolního součtu) nebo text `ABCDEFGH`.
* **Kroky:**
  1. Zadejte platný telefon.
  2. Zadejte neplatné IČO `12345678`.
  3. Klikněte na „Potvrdit nezávaznou registraci“.
* **Očekávaný výsledek:**
  - Registrace se neprovede.
  - U pole IČO se zobrazí chybová hláška informující o neplatném formátu či neplatném kontrolním součtu IČO.

#### `TC-30-ENR`: Zápis s neplatným telefonem (méně než 9 číslic)
* **Pokrytí:** US-11, AK-2, AK-4
* **Předpoklady:** Přihlášený zákazník na formuláři zápisu.
* **Testovací data:** Telefon: `12345` (méně než 9 číslic).
* **Kroky:**
  1. Do pole telefon zadejte `12345`.
  2. Klikněte na „Potvrdit nezávaznou registraci“.
* **Očekávaný výsledek:**
  - Formulář se neodešle.
  - Zobrazí se validační chyba vyžadující platné telefonní číslo o délce minimálně 9 číslic.

#### `TC-52-ENR`: Odmítnutí duplicitního zápisu na tentýž běh kurzu
* **Pokrytí:** US-11, AK-6
* **Předpoklady:** Přihlášený zákazník je již zapsán na konkrétní běh kurzu, který má stále volnou kapacitu (např. `1/12`).
* **Testovací data:** Platný telefon `+420 777 123 456`, platné IČO `25596641`, ID běhu kurzu, na který je zákazník již zapsán.
* **Kroky:**
  1. Otevřete detail kurzu u běhu, na který je přihlášený zákazník již zapsán (nebo přejděte přímo na URL objednávkového formuláře tohoto běhu).
  2. Pokuste se znovu vyplnit a odeslat registrační formulář pro tentýž běh kurzu.
  3. Zkontrolujte zpětnou vazbu aplikace, obsazenost běhu na detailu kurzu a sekci „Moje kurzy“.
* **Očekávaný výsledek:**
  - Systém duplicitní zápis odmítne a zobrazí srozumitelnou informaci, že uživatel je na daný běh kurzu již přihlášen.
  - Nevytvoří se duplicitní záznam v sekci „Moje kurzy“ a obsazenost běhu na detailu kurzu se nezvýší.

#### `TC-31-ENR`: Zobrazení přehledu mých zapsaných kurzů
* **Pokrytí:** US-12, AK-1, AK-2, AK-5, AK-6, AK-7, AK-8, AK-9, AK-10
* **Předpoklady:** Přihlášen zákazník, který má alespoň jeden zapsaný běh kurzu.
* **Kroky:**
  1. V horní navigaci klikněte na položku „Moje kurzy“.
  2. Zkontrolujte přehled zapsaných kurzů a jejich organizační údaje.
  3. Klikněte na odkaz vybraného kurzu pro přechod na jeho detail.
* **Očekávaný výsledek:**
  - Zobrazí se seznam všech kurzů zapsaných přihlášeným uživatelem.
  - U každého kurzu jsou viditelné organizační údaje: název, popis a cena kurzu, datum 1. a poslední lekce, den v týdnu a čas konání lekcí, místo konání nebo forma výuky (prezenční adresa či online).
  - Z každé položky v přehledu lze přejít na detail daného kurzu.

#### `TC-48-ENR`: Zobrazení sekce Moje kurzy bez aktivních zápisů (Empty State)
* **Pokrytí:** US-12, AK-1, AK-3
* **Předpoklady:** V systému je přihlášen zákazník, který nemá zapsán žádný běh kurzu (např. čerstvě registrovaný účet).
* **Testovací data:** Nově vytvořený uživatelský účet bez provedeného zápisu na kurz.
* **Kroky:**
  1. V horní navigaci klikněte na položku „Moje kurzy“ (`/my-courses`).
  2. Zkontrolujte zobrazenou stránku, obsah sekce přehledu a informační text prázdného stavu.
* **Očekávaný výsledek:**
  - Uživatel je úspěšně přesměrován na URL `/my-courses`.
  - V horní navigaci je indikován přihlášený stav (tlačítko „Odhlásit se“).
  - Nadpis sekce „Mé zapsané kurzy“ je zobrazen.
  - V přehledu se nenachází žádná karta kurzu (`course_\d+`) a zobrazuje se srozumitelný informační text prázdného stavu (informace, že zákazník zatím nemá žádné zapsané kurzy).
  - Stránka nevykazuje žádné vizuální chyby ani rozpad layoutu.

#### `TC-53-ENR`: Zamezení přístupu lektora k sekci „Moje kurzy“
* **Pokrytí:** US-12, AK-1
* **Předpoklady:** Uživatel je přihlášen v roli Lektor.
* **Testovací data:** Přihlašovací údaje aktivního lektora.
* **Kroky:**
  1. Po přihlášení jako lektor zkontrolujte položky v horní navigační liště.
  2. Zkuste do adresního řádku prohlížeče přímo zadat URL zákaznické sekce `/my-courses` (případně `/moje-kurzy`).
  3. Ověřte reakci aplikace.
* **Očekávaný výsledek:**
  - V horní navigaci se lektorovi položka „Moje kurzy“ nezobrazuje (je určena výhradně přihlášeným zákazníkům).
  - Přímý přístup lektora na URL `/my-courses` je odmítnut (HTTP 403 Forbidden nebo přesměrování mimo zákaznický přehled).

#### `TC-54-ENR`: Zobrazení všech zapsaných běhů téhož kurzu v „Moje kurzy“
* **Pokrytí:** US-12, AK-4
* **Předpoklady:** Přihlášený zákazník má aktivní zápis na dva různé běhy (termíny) téhož kurzu (např. Běh A v termínu `01.10.2026–20.10.2026` a Běh B v termínu `01.11.2026–20.11.2026`).
* **Testovací data:** Zákaznický účet se dvěma platnými zápisy na odlišné iterace téhož kurzu.
* **Kroky:**
  1. V horní navigaci klikněte na položku „Moje kurzy“ (`/my-courses`).
  2. Prohlédněte seznam zapsaných položek v přehledu.
  3. Zkontrolujte zobrazené termíny a organizační informace u obou zapsaných běhů téhož kurzu.
* **Očekávaný výsledek:**
  - V přehledu „Moje kurzy“ jsou zobrazeny oba zapsané běhy téhož kurzu – žádný z běhů není skryt ani přepsán druhým.
  - Každý zapsaný běh zobrazuje svá vlastní data první a poslední lekce, den, čas i místo/formu výuky.

---

### Modul 4: Správa kurzů a výuky (Role: Lektor) (LEC)

#### `TC-32-LEC`: Úspěšné vytvoření kurzu lektorem s obrázkem 16:9
* **Pokrytí:** US-13, AK-1, AK-2, AK-4, AK-6
* **Předpoklady:** Přihlášen uživatel v roli Lektor na stránce tvorby kurzu `/lektor/novy-kurz`.
* **Testovací data:** Název: `Automatizované testování v Playwrightu`, Popis: `Kompletní kurz pro pokročilé testery`, Kapacita: `15`, Cena: `14900`, Obrázek: `preview_16_9.jpg` (rozlišení např. 1920x1080 = poměr 16:9).
* **Kroky:**
  1. Vyplňte název, popis, kapacitu a cenu.
  2. Nahrajte obrázek se správným poměrem stran 16:9.
  3. Klikněte na „Vytvořit kurz“.
* **Očekávaný výsledek:**
  - Kurz je vytvořen a uložen.
  - Lektor je přesměrován do přehledu kurzů a kurz je zařazen do katalogu.

#### `TC-33-LEC`: Odmítnutí náhledu kurzu s nevyhovujícím poměrem stran
* **Pokrytí:** US-13, AK-5
* **Předpoklady:** Přihlášen lektor na formuláři tvorby kurzu.
* **Testovací data:** Obrázek čtvercový `square_1_1.jpg` (poměr 1:1, odchylka od 16:9 je výrazně vyšší než 5 %).
* **Kroky:**
  1. Vyplňte povinná pole kurzu.
  2. Nahrajte čtvercový obrázek `1:1`.
  3. Klikněte na „Vytvořit kurz“.
* **Očekávaný výsledek:**
  - Systém nahrání odmítne.
  - Zobrazí se chybová hláška požadující širokoúhlý formát přibližně 16:9 s povolenou odchylkou do 5 %.

#### `TC-34-LEC`: Validace povinných polí a číselné kapacity/ceny
* **Pokrytí:** US-13, AK-2, AK-3
* **Předpoklady:** Přihlášen lektor na formuláři tvorby kurzu.
* **Testovací data:** Kapacita: `-5` nebo text `deset`, Cena: `zdarma`.
* **Kroky:**
  1. Zadejte zápornou nebo nečíselnou kapacitu a cenu.
  2. Klikněte na „Vytvořit kurz“.
* **Očekávaný výsledek:**
  - Formulář se neodešle.
  - Systém zobrazí validační chybu: kapacita musí být kladné celé číslo a cena číselná hodnota.

#### `TC-35-LEC`: Úspěšné vypsání nového termínu kurzu lektorem
* **Pokrytí:** US-14, AK-1, AK-2, AK-4, AK-5
* **Předpoklady:** Přihlášen lektor u existujícího kurzu.
* **Testovací data:** Datum začátku: `01.12.2026`, Datum konce: `20.12.2026`, Den: `Úterý`, Čas: `18:00`, Místo: `Online (Google Meet)`.
* **Kroky:**
  1. Otevřete formulář nového termínu kurzu (`/courses/:id/create-iteration`).
  2. Vyplňte všechna povinná pole rozvrhu (datum začátku, konce, den, čas, místo).
  3. Klikněte na tlačítko „Přidat iteraci“.
* **Očekávaný výsledek:**
  - Termín je uložen a přiřazen ke kurzu.
  - Lektor je přesměrován na detail kurzu, kde je nový termín zobrazen.

#### `TC-36-LEC`: Validace povinných polí při vypsání termínu
* **Pokrytí:** US-14, AK-3
* **Předpoklady:** Přihlášen lektor na formuláři nového termínu (`/courses/:id/create-iteration`).
* **Kroky:**
  1. Na formuláři nového termínu ponechte pole pro data nebo čas prázdná.
  2. Klikněte na tlačítko „Přidat iteraci“.
* **Očekávaný výsledek:**
  - Systém zobrazí validační chyby u nevyplněných povinných polí a formulář zůstane zobrazen.
* **Poznámka / Defekt:** Aplikace v testovacím prostředí odesílá formulář termínu bez klientské validace povinných polí (test v kódu označen @pytest.mark.xfail).

#### `TC-37-LEC`: Zobrazení tabulky přihlášených účastníků pro lektora
* **Pokrytí:** US-15, AK-1, AK-2, AK-3
* **Předpoklady:** Přihlášen lektor na detailu kurzu, kde jsou zapsaní studenti (student A s IČO, student B bez IČO).
* **Kroky:**
  1. U daného běhu klikněte na „Zobrazit účastníky“.
  2. Zkontrolujte zobrazenou tabulku.
* **Očekávaný výsledek:**
  - Tabulka přehledně zobrazuje jméno, příjmení, e-mail, telefon a IČO každého studenta.
  - U studenta B, který IČO nezadal, je v buňce IČO zobrazen text „Neuvedeno“.

#### `TC-38-LEC`: Zamezení přístupu k účastníkům pro zákazníka i nepřihlášeného návštěvníka
* **Pokrytí:** US-15, AK-5
* **Předpoklady:** Existuje běh kurzu se zapsanými studenty (např. `/lektor/beh/123/ucastnici`).
* **Testovací data:**
  - Scénář A: Přihlášený uživatel v roli Zákazník.
  - Scénář B: Nepřihlášený návštěvník (Guest).
* **Kroky:**
  1. Přihlaste se jako zákazník a do adresního řádku zadejte přímou URL seznamu účastníků `/lektor/beh/123/ucastnici`.
  2. Ověřte reakci systému na nepovolený přístup.
  3. Odhlaste se (nebo otevřete anonymní okno jako nepřihlášený návštěvník) a znovu přímo otevřete URL seznamu účastníků `/lektor/beh/123/ucastnici`.
  4. Ověřte reakci systému na neautentizovaný přístup.
* **Očekávaný výsledek:**
  - V obou scénářích (zákazník i nepřihlášený návštěvník) je přístup odmítnut (zobrazí se chybová stránka 403 Forbidden nebo přesměrování mimo seznam účastníků).
  - Citlivé osobní a fakturační údaje studentů nejsou zákazníkovi ani nepřihlášenému návštěvníkovi zobrazeny.

#### `TC-55-LEC`: Prázdný stav seznamu účastníků bez zapsaných studentů (Empty State)
* **Pokrytí:** US-15, AK-4
* **Předpoklady:** Přihlášený lektor na detailu kurzu, který má vypsaný běh s `0` zapsanými účastníky (např. čerstvě vypsaný termín s obsazeností `0/12`).
* **Testovací data:** Běh kurzu bez jakéhokoliv zapsaného studenta.
* **Kroky:**
  1. Na detailu kurzu vyhledejte běh bez zapsaných studentů (`0/12`).
  2. Klikněte u tohoto běhu na „Zobrazit účastníky“.
  3. Zkontrolujte zobrazený obsah stránky.
* **Očekávaný výsledek:**
  - Zobrazí se srozumitelný prázdný stav (informační zpráva, že na tento běh kurzu se zatím nepřihlásil žádný účastník).
  - Stránka neobsahuje prázdné/rozbité řádky tabulky, nezobrazuje technickou chybu serveru a zachovává korektní layout.

---

### Modul 5: Uživatelský profil a domovská nástěnka (PRF)

#### `TC-39-PRF`: Zobrazení personalizovaného uvítání na nástěnce
* **Pokrytí:** US-16, AK-1, AK-2
* **Předpoklady:** Uživatel se jménem `Andrea Wanková` se přihlásí do aplikace.
* **Kroky:**
  1. Zkontrolujte obsah po přesměrování na domovskou stránku.
  2. Klikněte v navigaci na odkaz „Domů“.
* **Očekávaný výsledek:**
  - Nástěnka zobrazuje personalizované uvítání obsahující jméno uživatele (např. `Vítejte zpět, Andrea Wanková!`).
  - Stránka je kdykoliv dostupná z horní navigace přes tlačítko „Domů“.

#### `TC-40-PRF`: Úspěšná aktualizace údajů profilu
* **Pokrytí:** US-17, AK-1, AK-3, AK-6
* **Předpoklady:** Přihlášený uživatel přejde do sekce „Můj profil“ `/profil`.
* **Kroky:**
  1. Zkontrolujte předvyplněná data (jméno, e-mail).
  2. Změňte telefon na `+420 777 999 888`.
  3. Zadejte platné IČO `25596641`.
  4. Klikněte na „Uložit profil“.
* **Očekávaný výsledek:**
  - Zobrazí se potvrzovací hláška o úspěšné aktualizaci profilu.
  - Uživatel je přesměrován na domovskou stránku a nová data zůstávají uložena.

#### `TC-41-PRF`: Validace formátu IČO a telefonu v profilu
* **Pokrytí:** US-17, AK-4, AK-5
* **Předpoklady:** Přihlášený uživatel v editaci profilu.
* **Kroky:**
  1. Zadejte neplatné IČO (např. `99999999`) a neplatný telefon `123`.
  2. Klikněte na „Uložit profil“.
* **Očekávaný výsledek:**
  - Profil se neuloží a systém zobrazí validační chyby u obou neplatných polí.

#### `TC-42-PRF`: Pokus o změnu e-mailu na již obsazenou adresu
* **Pokrytí:** US-17, AK-2
* **Předpoklady:** V systému existuje jiný uživatel s e-mailem `druhy@example.com`.
* **Kroky:**
  1. V profilu změňte svůj e-mail na `druhy@example.com`.
  2. Klikněte na „Uložit profil“.
* **Očekávaný výsledek:**
  - Změna je zamítnuta s chybovou zprávou, že e-mail je již používán jiným účtem.

#### `TC-56-PRF`: Validace povinnosti jména/e-mailu a neplatného formátu e-mailu v profilu
* **Pokrytí:** US-17, AK-2
* **Předpoklady:** Přihlášený uživatel je na stránce úpravy profilu `/profil` (`/profile`).
* **Testovací data:**
  - Scénář A: Jméno `""` (prázdné), platný e-mail.
  - Scénář B: Platné jméno, E-mail `""` (prázdný).
  - Scénář C: Platné jméno, neplatný formát e-mailu `neplatny-email-bez-zavinace`.
* **Kroky:**
  1. Vymažte hodnotu v poli „Jméno“ a klikněte na „Uložit profil“.
  2. Obnovte platné jméno, vymažte hodnotu v poli „E-mail“ a klikněte na „Uložit profil“.
  3. Do pole „E-mail“ zadejte `neplatny-email-bez-zavinace` a klikněte na „Uložit profil“.
* **Očekávaný výsledek:**
  - Ve všech třech scénářích se formulář neuloží a uživatel zůstává na stránce profilu.
  - U prázdného jména se zobrazí validační chyba povinnosti pole jména.
  - U prázdného e-mailu se zobrazí validační chyba povinnosti pole e-mailu.
  - U chybně formátovaného e-mailu se zobrazí validační chyba neplatného formátu e-mailové adresy a původní údaje uživatele zůstávají nezměněny.

---

### Modul 6: Bezpečnost a autorizace (Security & Architecture) (SEC)

#### `TC-43-SEC`: Přesměrování nepřihlášeného uživatele z privátních, zápisových a lektorských URL
* **Pokrytí:** US-18, AK-1, AK-2, AK-6
* **Předpoklady:** Uživatel není přihlášen (role Návštěvník / Guest).
* **Kroky:**
  1. Ověřte, že veřejné stránky (katalog kurzů, detail kurzu, přihlášení/registrace) jsou běžně přístupné.
  2. Zkuste v prohlížeči přímo otevřít privátní URL `/profil` (`/profile`) a `/moje-kurzy` (`/my-courses`).
  3. Zkuste přímo otevřít URL objednávkového formuláře zápisu na volný běh kurzu (např. `/courses/:id/iterations/:iter_id/enroll`) a odeslat zápisový požadavek.
  4. Zkuste přímo otevřít lektorské URL (např. `/lektor/novy-kurz`, `/courses/:id/create-iteration`, `/lektor/beh/123/ucastnici`).
* **Očekávaný výsledek:**
  - Veřejný katalog, detail kurzu a formuláře přihlášení/registrace jsou dostupné bez přihlášení.
  - Neautentizovaný přístup na `/profil` a `/moje-kurzy` je zablokován a uživatel je automaticky přesměrován na katalog kurzů (`/kurzy` / `/courses`).
  - Neautentizovaný přístup na URL zápisu na kurz i na lektorské URL je odmítnut (přesměrování nebo HTTP 401/403) a žádná privátní operace není provedena (tím je rovněž ověřeno `US-11 AK-5` pro nepřihlášeného hosta).

#### `TC-44-SEC`: Zákaz lektorských operací pro zákazníka
* **Pokrytí:** US-18, AK-3, AK-4
* **Předpoklady:** Přihlášen uživatel v roli Zákazník.
* **Kroky:**
  1. Zadejte do adresního řádku URL pro vytvoření kurzu `/lektor/novy-kurz`.
  2. Zkuste odeslat POST požadavek na lektorský API endpoint.
* **Očekávaný výsledek:**
  - Požadavek je odmítnut s chybou 403 Forbidden nebo přesměrováním s upozorněním na nedostatečná oprávnění.

#### `TC-45-SEC`: Zákaz zápisu na kurz pro lektora
* **Pokrytí:** US-18, AK-5
* **Předpoklady:** Přihlášen uživatel v roli Lektor.
* **Kroky:**
  1. Přihlaste se jako lektor a otevřete detail vybraného kurzu.
  2. Zkontrolujte vypsané termíny a pokuste se odeslat požadavek zápisu na běh kurzu.
* **Očekávaný výsledek:**
  - Možnost zápisu na běh kurzu se lektorovi nenabízí (zápis je vyhrazen zákazníkům).
  - Pokud lektor zkusí odeslat požadavek zápisu přímo, je systémem zamítnut.

#### `TC-57-SEC`: Přesměrování již přihlášeného uživatele z autentizačních stránek na `/home`
* **Pokrytí:** US-18, AK-7
* **Předpoklady:** Uživatel je již přihlášen v aplikaci (v roli Zákazník nebo Lektor).
* **Testovací data:** Autentizační URL: `/login`, `/register`, `/forgot-password`, `/password-reset/test-token`.
* **Kroky:**
  1. Jako přihlášený uživatel zadejte do adresního řádku prohlížeče postupně adresy `/login`, `/register`, `/forgot-password` a `/password-reset/test-token`.
  2. Po každém otevření URL zkontrolujte výslednou URL adresu, zobrazený obsah a stav přihlášení v navigaci.
* **Očekávaný výsledek:**
  - Při pokusu o otevření každé ze čtyř autentizačních stránek je již přihlášený uživatel automaticky přesměrován na domovskou stránku `/home`.
  - Autentizační formuláře (přihlášení, registrace, obnova ani reset hesla) se přihlášenému uživateli nezobrazí.
  - Uživatelské sezení zůstává aktivní (v navigaci je nadále viditelné tlačítko „Odhlásit se“).

#### `TC-58-SEC`: Zabezpečení servisních a údržbových funkcí před neautorizovaným přístupem
* **Pokrytí:** US-18, AK-8
* **Předpoklady:** Aplikace běží v produkčním/testovacím prostředí. Uživatel je nepřihlášen (Návštěvník) a následně přihlášen jako běžný Zákazník.
* **Testovací data:** Servisní a údržbové URL/endpointy systému pro spouštění databázových migrací a čištění cache (např. `/migrate`, `/clear-cache`, `/artisan/*`, `/optimize-clear`).
* **Kroky:**
  1. Jako nepřihlášený návštěvník odešlete požadavek (`GET`/`POST`) na servisní a údržbové endpointy aplikace (migrace, čištění cache).
  2. Ověřte HTTP stavový kód a obsah odpovědi serveru.
  3. Přihlaste se jako běžný uživatel v roli Zákazník a opakujte pokus o volání servisních a údržbových endpointů.
* **Očekávaný výsledek:**
  - Servisní a údržbové funkce nejsou vystaveny neautorizovaným návštěvníkům ani běžným zákazníkům – požadavky jsou serverem odmítnuty (HTTP 401/403 nebo 404).
  - Nedojde ke spuštění migrací ani k vyčištění cache a odpověď nevrací citlivé technické či diagnostické výstupy systému.

#### `TC-46-SEC`: Ochrana formulářů CSRF tokenem
* **Pokrytí:** US-19, AK-1, AK-2
* **Předpoklady:** Otevřen libovolný stavový formulář (přihlášení, registrace, profil, zápis na kurz).
* **Kroky:**
  1. Zkontrolujte přítomnost skrytého bezpečnostního CSRF tokenu v kódu formuláře.
  2. Zkuste odeslat formulář s odstraněným nebo pozměněným CSRF tokenem.
* **Očekávaný výsledek:**
  - Všechny formuláře obsahují platný CSRF token.
  - Požadavek s chybějícím nebo neplatným tokenem server striktně odmítne (HTTP 403 / CSRF Error).

#### `TC-47-SEC`: Regenerace session ID při přihlášení a odhlášení
* **Pokrytí:** US-19, AK-3
* **Předpoklady:** Otevřená session před přihlášením.
* **Kroky:**
  1. Zaznamenejte si hodnotu session cookie před přihlášením.
  2. Přihlaste se do aplikace a porovnejte hodnotu session cookie.
  3. Odhlaste se a porovnejte hodnotu session cookie.
* **Očekávaný výsledek:**
  - Při každé změně autentizačního stavu (login i logout) systém vygeneruje zcela nové session ID (ochrana proti Session Fixation).

---

### Modul 7: Navigace a uživatelský zážitek (Navigation & UX) (NAV)

#### `TC-59-NAV`: Zobrazení a přesměrování externího odkazu „Kitner“ v horní navigaci
* **Pokrytí:** US-20, AK-1, AK-2
* **Předpoklady:** Aplikace je dostupná; k dispozici jsou platné přihlašovací údaje pro roli Zákazník i roli Lektor.
* **Testovací data:** Cílová externí URL: `https://kitner.cz/`.
* **Kroky:**
  1. Otevřete katalog kurzů `/courses` jako nepřihlášený návštěvník a zkontrolujte levou část horní navigační lišty.
  2. Přejděte na přihlašovací stránku `/login` a ověřte přítomnost odkazu „Kitner“.
  3. Přihlaste se jako zákazník a zkontrolujte přítomnost odkazu „Kitner“ na domovské stránce `/home`, v katalogu `/courses` a na profilu `/profile`.
  4. Odhlaste se, přihlaste se jako lektor a ověřte viditelnost odkazu „Kitner“ v levé části horní navigace.
  5. Klikněte na odkaz „Kitner“ v horní navigační liště.
* **Očekávaný výsledek:**
  - V levé části horní navigační lišty je trvale viditelný brandový odkaz „Kitner“ pro nepřihlášeného návštěvníka, přihlášeného zákazníka i přihlášeného lektora.
  - Odkaz směřuje na externí adresu `https://kitner.cz/`.
  - Po kliknutí na odkaz je uživatel přesměrován na externí web `https://kitner.cz/`.

#### `TC-60-NAV`: Stabilita odkazu „Kitner“ v chybových a přechodových stavech sezení
* **Pokrytí:** US-20, AK-1, AK-2
* **Předpoklady:** Uživatel je nepřihlášen a nachází se na přihlašovací stránce `/login`.
* **Testovací data:** Neplatné přihlašovací údaje (`neplatny@example.com` / `spatneheslo`), neexistující cesta `/neexistujici-stranka-kitner`, cílová URL `https://kitner.cz/`.
* **Kroky:**
  1. Odešlete přihlašovací formulář s neplatnými údaji, aby se zobrazila chybová hláška, a zkontrolujte odkaz „Kitner“ v levé části horní navigace.
  2. Přihlaste se platným účtem, následně se odhlaste a ihned po odhlášení zkontrolujte přítomnost a cíl odkazu „Kitner“.
  3. Otevřete neexistující adresu `/neexistujici-stranka-kitner` (chybový stav 404) a ověřte, zda je odkaz „Kitner“ (pokud je na stránce zobrazena navigace) platný a nepřesměrovává na neplatnou interní cestu.
  4. Klikněte na odkaz „Kitner“ a ověřte cílovou adresu.
* **Očekávaný výsledek:**
  - I v hraničních a chybových stavech sezení zůstává brandový odkaz „Kitner“ v levé části horní navigace neporušený a viditelný.
  - Cílová adresa odkazu zůstává přesně `https://kitner.cz/` bez chybných relativních prefixů a kliknutí spolehlivě přesměruje na externí web.

#### `TC-61-NAV`: Přímé odkazy na obnovu hesla a registraci z přihlašovací stránky
* **Pokrytí:** US-21, AK-1, AK-2, AK-3
* **Předpoklady:** Uživatel je nepřihlášen a otevře přihlašovací stránku `/login`.
* **Testovací data:** Cílové trasy: `/forgot-password` (obnova hesla), `/register` (registrace).
* **Kroky:**
  1. Na přihlašovací stránce `/login` ověřte pod přihlašovacím formulářem přítomnost odkazu pro obnovu zapomenutého hesla a odkazu pro vytvoření nového účtu (registraci).
  2. Klikněte na odkaz pro obnovu zapomenutého hesla.
  3. Ověřte otevření formuláře obnovy hesla na `/forgot-password` a vraťte se zpět na `/login`.
  4. Klikněte na odkaz pro vytvoření nového účtu (registraci).
* **Očekávaný výsledek:**
  - Přihlašovací stránka obsahuje oba přímé odkazy pod přihlašovacím formulářem.
  - Kliknutí na odkaz obnovy hesla spolehlivě otevře formulář obnovy zapomenutého hesla (`/forgot-password`).
  - Kliknutí na odkaz registrace spolehlivě otevře registrační formulář (`/register`).

#### `TC-62-NAV`: Funkčnost odkazů na registraci a obnovu hesla po validační chybě přihlášení
* **Pokrytí:** US-21, AK-1, AK-2, AK-3
* **Předpoklady:** Uživatel je nepřihlášen na přihlašovací stránce `/login`.
* **Testovací data:** Neplatné údaje (`chybny@example.com` / `neplatneheslo`).
* **Kroky:**
  1. Odešlete prázdný přihlašovací formulář nebo formulář s neplatnými údaji, aby se zobrazila validační / autentizační chyba.
  2. Ověřte, že odkazy pro obnovu hesla i registraci zůstávají pod formulářem viditelné a aktivní.
  3. Klikněte na odkaz obnovy hesla a ověřte přesměrování na `/forgot-password`.
  4. Vraťte se na `/login`, vyvolejte chybu přihlášení znovu a klikněte na odkaz registrace.
* **Očekávaný výsledek:**
  - Zobrazení chybového hlášení na přihlašovací stránce neblokuje ani neskrývá přímé navigační odkazy.
  - Oba odkazy spolehlivě otevřou cílové formuláře (`/forgot-password`, `/register`) bez chybového stavu.

#### `TC-63-NAV`: Zobrazení indikátoru „Loading…“ a jeho nahrazení obsahem na datových stránkách
* **Pokrytí:** US-22, AK-1, AK-2
* **Předpoklady:** K dispozici je přihlášený zákazník se zapsaným kurzem, přihlášený lektor s vypsaným termínem a v prohlížeči je nastaveno zpomalení sítě (např. DevTools Slow 3G nebo umělé zpoždění `GET` odpovědí o 1–2 s), aby byl stav načítání pozorovatelný.
* **Testovací data:** Datové stránky: katalog kurzů (`/courses`), detail kurzu (`/courses/:id`), *Moje kurzy* (`/my-courses`), seznam účastníků běhu (lektor), uživatelský profil (`/profile`).
* **Kroky:**
  1. Otevřete katalog kurzů `/courses` a sledujte rozhraní během probíhajícího načítání dat a po jeho dokončení.
  2. Přejděte na detail vybraného kurzu `/courses/:id` a ověřte indikaci načítání a následné zobrazení detailu.
  3. Jako přihlášený zákazník otevřete sekci *Moje kurzy* (`/my-courses`) a následně uživatelský profil (`/profile`).
  4. Jako přihlášený lektor otevřete z detailu kurzu seznam účastníků vypsaného běhu.
* **Očekávaný výsledek:**
  - Na všech 5 datových stránkách (katalog, detail kurzu, *Moje kurzy*, seznam účastníků, profil) se během načítání dat ze serveru zobrazuje indikátor načítání „Loading…“.
  - Jakmile jsou data připravena, indikátor „Loading…“ zcela zmizí a je plně nahrazen samotným obsahem příslušné stránky.

#### `TC-64-NAV`: Chování indikátoru „Loading…“ při prázdných datech a při chybě načtení
* **Pokrytí:** US-22, AK-1, AK-2
* **Předpoklady:** K dispozici je nově registrovaný zákazník bez zapsaných kurzů (hraniční prázdný stav) a nástroj pro simulaci síťové chyby (např. DevTools / mock HTTP 500 na `GET` endpoint katalogu).
* **Testovací data:** Zákazník s 0 zápisy na `/my-courses`; simulovaná chyba serveru HTTP 500 na `GET` pro `/courses`.
* **Kroky:**
  1. Přihlaste se jako zákazník bez zapsaných kurzů a otevřete sekci *Moje kurzy* (`/my-courses`) se zpomaleným připojením.
  2. Vyčkejte na dokončení požadavku a ověřte zmizení indikátoru „Loading…“.
  3. Nasimulujte chybu serveru (HTTP 500) při načítání dat na stránce katalogu kurzů `/courses` a stránku obnovte.
* **Očekávaný výsledek:**
  - V hraničním případě prázdných dat indikátor „Loading…“ po dokončení načítání zmizí a nahradí jej obsah prázdného stavu (nezůstane viset).
  - Při chybě načtení ze serveru nezůstane stránka nekonečně zaseknutá na „Loading…“; indikátor zmizí a je nahrazen chybovým stavem.

#### `TC-65-NAV`: Ošetření neexistující adresy (404) a návrat zpět do aplikace
* **Pokrytí:** US-23, AK-1, AK-2
* **Předpoklady:** Aplikace běží; test se provádí nejprve pro nepřihlášeného návštěvníka a následně pro přihlášeného uživatele.
* **Testovací data:** Neplatné / neexistující URL cesty: `/neexistujici-stranka-404`, `/courses/999999/neexistuje`.
* **Kroky:**
  1. Jako nepřihlášený návštěvník zadejte do adresního řádku neplatnou, neexistující cestu `/neexistujici-stranka-404`.
  2. Ověřte zobrazený obsah chybové stránky 404 a přítomnost ovládacího prvku (odkazu/tlačítka) pro návrat zpět do aplikace.
  3. Klikněte na návratový odkaz a ověřte přesměrování zpět do katalogu kurzů nebo na hlavní rozcestník.
  4. Přihlaste se, zadejte neexistující cestu `/courses/999999/neexistuje` a zopakujte ověření zobrazení chybové stránky 404 a návratu zpět.
* **Očekávaný výsledek:**
  - Při otevření neexistující adresy se nezobrazí prázdná bílá obrazovka ani nekontrolovaný pád aplikace, nýbrž srozumitelná chybová stránka informující, že požadovaná stránka nebyla nalezena (404).
  - Stránka nabízí přehledný a funkční způsob návratu zpět do katalogu kurzů nebo na hlavní rozcestník pro nepřihlášeného i přihlášeného uživatele.

#### `TC-66-NAV`: Dostupnost navigace a přechod mezi sekcemi na mobilních zařízeních
* **Pokrytí:** US-24, AK-1, AK-2
* **Předpoklady:** Prohlížeč je přepnut do mobilního rozlišení (např. `375×667` px – standardní mobilní telefon); k dispozici jsou účty zákazníka a lektora.
* **Testovací data:** Viewport `375×667` px; role: Host, Zákazník, Lektor.
* **Kroky:**
  1. Jako nepřihlášený návštěvník otevřete katalog kurzů v rozlišení `375×667` px, otevřete mobilní navigaci (rozbalovací menu) a ověřte dostupnost položek (přehled kurzů, přihlášení, Kitner).
  2. Z mobilního menu přejděte na stránku přihlášení a přihlaste se jako zákazník.
  3. V rozlišení `375×667` px otevřete mobilní menu a postupně přejděte do všech sekcí pro zákazníka: přehled kurzů, *Moje kurzy*, domovská stránka, profil a odhlášení.
  4. Přihlaste se jako lektor v rozlišení `375×667` px a ověřte v mobilním menu dostupnost lektorských a uživatelských sekcí (přehled kurzů, domů, profil, odhlášení).
* **Očekávaný výsledek:**
  - Na mobilním displeji zůstávají všechny položky horní navigace dostupné a ovladatelné (např. přes rozbalovací mobilní menu).
  - Uživatel se z mobilního rozhraní spolehlivě dostane ke všem sekcím odpovídajícím své roli (přehled kurzů, přihlášení/odhlášení, *Moje kurzy*, profil).

#### `TC-67-NAV`: Hraniční šířky viewportu a zachování RBAC omezení v mobilní navigaci
* **Pokrytí:** US-24, AK-1, AK-2
* **Předpoklady:** Prohlížeč umožňuje nastavení libovolné šířky okna; k dispozici jsou role Host, Zákazník a Lektor.
* **Testovací data:** Hraniční šířky viewportu: úzký telefon `320×568` px a tabletový zlom `768×1024` px.
* **Kroky:**
  1. Nastavte viewport na hraniční úzkou šířku `320×568` px a otevřete aplikaci jako nepřihlášený návštěvník.
  2. Otevřete mobilní navigaci a zkontrolujte, že nedochází k překrývání prvků ani k oříznutí tlačítek mimo obrazovku a že se nezobrazují privátní položky (*Moje kurzy*, profil, odhlášení).
  3. Přihlaste se jako lektor, zkontrolujte mobilní navigaci na `320×568` px a následně změňte šířku na `768×1024` px.
  4. Ověřte, že ani při změně šířky nezmizí navigační položky a nezobrazí se položky neodpovídající roli.
* **Očekávaný výsledek:**
  - Na hraničně úzké obrazovce (`320×568`) i na zlomovém rozlišení (`768×1024`) zůstává navigace čitelná, bez vizuálních chyb překryvu a plně klikatelná.
  - Mobilní navigace striktně respektuje RBAC omezení rolí a nenabízí neoprávněné sekce.

#### `TC-68-NAV`: Zobrazení srozumitelné chybové zprávy při selhání načtení obsahu (GET)
* **Pokrytí:** US-25, AK-1
* **Předpoklady:** Uživatel může v prohlížeči nebo proxy simulovat selhání `GET` požadavků ze serveru (HTTP 500 Internal Server Error nebo síťový výpadek / offline).
* **Testovací data:** Simulované chyby `GET`: HTTP `500` na katalogu kurzů (`/courses`), výpadek připojení (network abort/offline) na detailu kurzu (`/courses/:id`) a HTTP `500` na profilu (`/profile`).
* **Kroky:**
  1. Nastavte zachycení `GET` požadavku pro seznam kurzů tak, aby vrátil HTTP `500`, a otevřete katalog kurzů `/courses`.
  2. Zkontrolujte zpětnou vazbu zobrazenou v uživatelském rozhraní.
  3. Simulujte výpadek připojení (abort/offline) při načítání detailu kurzu a ověřte chování stránky.
  4. Jako přihlášený uživatel simulujte HTTP `500` při načítání profilu `/profile` a ověřte zobrazení chyby.
* **Očekávaný výsledek:**
  - Při každém selhání načtení obsahu ze serveru (`GET`) aplikace zobrazí uživateli srozumitelnou chybovou zprávu přímo v rozhraní.
  - Stránka nezůstane v prázdném stavu bez vysvětlení ani neklame uživatele zobrazením prázdného katalogu jako běžného stavu bez upozornění na chybu.

#### `TC-69-NAV`: Ošetření chyby odeslání formuláře (POST) bez falešného úspěchu a přesměrování
* **Pokrytí:** US-25, AK-1, AK-2
* **Předpoklady:** Přihlášený uživatel je na formulářové stránce (např. úprava profilu `/profile`, registrace na běh kurzu nebo vytvoření kurzu lektorem); je připravena simulace chyby `POST` požadavku.
* **Testovací data:** Platně vyplněná data formuláře; simulované chyby `POST`: HTTP `500` (chyba serveru), HTTP `429` (překročení limitu požadavků), síťový výpadek.
* **Kroky:**
  1. Vyplňte formulář úpravy profilu platnými daty a nastavte pro odesílací `POST`/`PUT` požadavek návratovou chybu HTTP `500`.
  2. Odešlete formulář a sledujte URL, zprávy v rozhraní i nativní dialogy prohlížeče.
  3. Zopakujte scénář s chybou HTTP `429` (rate limit) a se simulovaným výpadkem připojení u formuláře zápisu na kurz nebo přihlášení/obnovy hesla.
* **Očekávaný výsledek:**
  - Při každé chybě odeslání formuláře (`POST`) zobrazí aplikace uživateli srozumitelnou chybovou zprávu.
  - Aplikace nikdy nezobrazí falešné potvrzení úspěchu (např. „Uloženo“ / „Zapsáno“).
  - Aplikace neprovede tiché přesměrování pryč z formuláře – uživatel zůstává na formuláři a má jasný přehled o tom, že akce selhala.

#### `TC-70-NAV`: Jednotná uživatelská zpětná vazba v rozhraní po úspěšném odeslání formulářů
* **Pokrytí:** US-25, AK-3
* **Předpoklady:** K dispozici je přihlášený zákazník (pro profil a zápis na kurz) a nepřihlášený uživatel (pro žádost o obnovu hesla).
* **Testovací data:** Platné údaje pro aktualizaci profilu, platný telefon pro zápis na volný běh kurzu, existující e-mail pro žádost o obnovu hesla.
* **Kroky:**
  1. Jako přihlášený zákazník upravte údaj v profilu `/profile` a formulář uložte; sledujte způsob zobrazení potvrzení.
  2. Zapište se na volný běh kurzu s platným telefonním číslem a sledujte zpětnou vazbu po odeslání.
  3. Jako nepřihlášený uživatel odešlete platnou žádost na `/forgot-password` a sledujte způsob potvrzení.
* **Očekávaný výsledek:**
  - Po úspěšném uložení či odeslání formulářů zobrazuje aplikace jednotnou a srozumitelnou potvrzovací zpětnou vazbu přímo v rozhraní aplikace (např. stavový banner / toast / informační zprávu v DOM).
  - Aplikace nepoužívá nekonzistentní kombinaci nativních blokujících dialogů prohlížeče (`window.alert()`) ani tiché přesměrování bez potvrzení výsledku akce.

#### `TC-71-NAV`: Jednotný a konzistentní titulek záložky „Testování“ napříč stránkami
* **Pokrytí:** US-26, AK-1, AK-2
* **Předpoklady:** Aplikace je dostupná; k dispozici jsou přihlašovací údaje pro zákazníka i lektora.
* **Testovací data:** Očekávaný titulek dokumentu (`<title>`): `Testování`.
* **Kroky:**
  1. Jako nepřihlášený návštěvník postupně otevřete stránky `/courses`, detail vybraného kurzu `/courses/:id`, `/login`, `/register` a `/forgot-password` a na každé ověřte hodnotu titulku záložky prohlížeče (`document.title`).
  2. Přihlaste se jako zákazník a ověřte titulek záložky na stránkách `/home`, `/courses`, `/my-courses` a `/profile`.
  3. Odhlaste se, přihlaste se jako lektor a ověřte titulek záložky na stránkách `/home`, `/courses` a `/profile`.
* **Očekávaný výsledek:**
  - Po načtení aplikace je v záložce prohlížeče (`<title>`) nastaven přesný titulek `Testování`.
  - Titulek `Testování` zůstává konzistentní napříč všemi ověřenými stránkami portálu pro nepřihlášeného návštěvníka, zákazníka i lektora.

#### `TC-72-NAV`: Konzistence titulku záložky „Testování“ po obnovení stránky a v chybových stavech
* **Pokrytí:** US-26, AK-1, AK-2
* **Předpoklady:** Uživatel má otevřenou aplikaci v prohlížeči.
* **Testovací data:** Očekávaný titulek `<title>`: `Testování`; neexistující URL `/neexistujici-titulek-404`; neplatné přihlašovací údaje.
* **Kroky:**
  1. Otevřete katalog kurzů `/courses`, proveďte tvrdé obnovení stránky (Reload / F5) a zkontrolujte titulek záložky (`document.title`).
  2. Přejděte na `/login`, vyvolejte validační chybu odesláním neplatných údajů a ověřte titulek záložky.
  3. Otevřete neexistující adresu `/neexistujici-titulek-404` (chybová stránka 404) a ověřte titulek záložky.
* **Očekávaný výsledek:**
  - Titulek záložky prohlížeče zůstává `Testování` i po obnovení stránky (F5), po validační chybě i v chybovém stavu 404.
  - Nikdy se nezobrazí prázdný titulek, neplatný řetězec ani výchozí šablonový titulek frameworku (např. `Vite + React` nebo `React App`).
