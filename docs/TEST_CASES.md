# Testovací případy (Test Cases) – Demo-login

Tento dokument obsahuje ucelenou sadu testovacích případů navrženou na základě specifikace požadavků v [`docs/požadavky_ust_podle_src.md`](požadavky_ust_podle_src.md).  
Testovací případy používají průběžné číslování ve formátu **`TC-01-MODUL`** až **`TC-120-MODUL`** a pokrývají 100 % všech 26 User Stories (US-01 až US-26) včetně pozitivních, negativních, validačních, hraničních (BVA/EP), idempotentních, bezpečnostních i UX/navigačních scénářů.

> [!NOTE]
> **Stav testovací sady po rozšíření o BVA, duplicitní akce a neplatné formáty (01. 12. 2026):**
> * **Celkový počet testovacích případů v katalogu:** **120** (`TC-01` až `TC-120`)
> * **Pokrytí požadavků:** **26/26 User Stories (100 %)** – všechna akceptační kritéria a povinné kategorie vad plně pokryty
> * **Rozpad testů podle modulů:**
>   * Modul 1 (AUTH): 40 testů (`TC-01` až `TC-21`, `TC-49` až `TC-51`, `TC-73` až `TC-88`)
>   * Modul 2 (CRS): 8 testů (`TC-22` až `TC-26`, `TC-89` až `TC-91`)
>   * Modul 3 (ENR): 15 testů (`TC-27` až `TC-31`, `TC-48`, `TC-52` až `TC-54`, `TC-92` až `TC-97`)
>   * Modul 4 (LEC): 16 testů (`TC-32` až `TC-38`, `TC-55`, `TC-98` až `TC-105`)
>   * Modul 5 (PRF): 10 testů (`TC-39` až `TC-42`, `TC-56`, `TC-106` až `TC-110`)
>   * Modul 6 (SEC): 11 testů (`TC-43` až `TC-47`, `TC-57`, `TC-58`, `TC-111` až `TC-114`)
>   * Modul 7 (NAV): 20 testů (`TC-59` až `TC-72`, `TC-115` až `TC-120`)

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
| | | `TC-73-AUTH` | AK-2, AK-5, AK-6 | Hraniční délky vstupů a mezerníkové hodnoty při registraci | Hraniční (BVA) / P2 |
| | | `TC-74-AUTH` | AK-3, AK-6 | Neplatné formáty e-mailu a speciální/HTML znaky ve jménu při registraci | Negativní / P2 |
| | | `TC-75-AUTH` | AK-3, AK-7 | Idempotence registrace při rychlém dvojkliku na odesílací tlačítko | Negativní / P2 |
| | **US-02** (Přihlášení) | `TC-06-AUTH` | AK-1, AK-5, AK-6 | Úspěšné přihlášení uživatele s platnými údaji | Smoke / P1 |
| | | `TC-07-AUTH` | AK-4 | Přihlášení s neplatným heslem / neexistujícím e-mailem | Negativní / P1 |
| | | `TC-08-AUTH` | AK-2 | Odeslání prázdného přihlašovacího formuláře | Validační / P2 |
| | | `TC-09-AUTH` | AK-3 | Přihlášení s velkými písmeny a mezerami v e-mailu | Hraniční / P2 |
| | | `TC-10-AUTH` | AK-7 | Navigace klávesnicí (Tab + Enter) ve formuláři | Přístupnost / P3 |
| | | `TC-50-AUTH` | AK-8 | Přetrvání přihlášení po obnovení stránky (F5 / reload) | Funkční / P1 |
| | | `TC-51-AUTH` | AK-9 | Vymazání validačních chyb při přechodu z registrace na přihlášení | Validační / P3 |
| | | `TC-76-AUTH` | AK-2, AK-4 | Hraniční délky, mezery a neplatné formáty vstupů při přihlášení | Hraniční (BVA) / P2 |
| | | `TC-77-AUTH` | AK-5, AK-6 | Idempotence přihlášení při rychlém dvojkliku na odesílací tlačítko | Negativní / P3 |
| | **US-03** (Odhlášení) | `TC-11-AUTH` | AK-1, AK-2, AK-3, AK-4 | Bezpečné odhlášení z horní navigace | Smoke / P1 |
| | | `TC-78-AUTH` | AK-2, AK-3, AK-4 | Duplicitní odhlášení (rychlý dvojklik a opakované odhlášení ve dvou záložkách) | Negativní / P2 |
| | **US-04** (Žádost o reset) | `TC-12-AUTH` | AK-1, AK-4 | Odeslání platné žádosti o reset hesla | Funkční / P2 |
| | | `TC-13-AUTH` | AK-2, AK-3 | Žádost o reset s neplatným / prázdným e-mailem | Validační / P3 |
| | | `TC-79-AUTH` | AK-2, AK-3, AK-4 | Hraniční délky, neplatné formáty a normalizace e-mailu při žádosti o reset hesla | Hraniční (BVA) / P2 |
| | | `TC-80-AUTH` | AK-4 | Žádost o obnovu hesla pro formálně platný neexistující e-mail | Negativní / P2 |
| | | `TC-81-AUTH` | AK-4 | Duplicitní žádost o obnovu hesla (rychlý dvojklik a opakované odeslání) | Negativní / P3 |
| | **US-05** (Změna hesla) | `TC-14-AUTH` | AK-2, AK-4 | Úspěšná změna hesla pomocí platného tokenu | Funkční / P2 |
| | | `TC-15-AUTH` | AK-1, AK-5 | Pokus o změnu hesla s neplatným nebo expirovaným tokenem | Bezpečnostní / P2 |
| | | `TC-16-AUTH` | AK-3 | Změna hesla s neshodným potvrzením nebo krátkým heslem | Validační / P3 |
| | | `TC-82-AUTH` | AK-2, AK-3 | Hraniční délky, prázdné/mezerníkové vstupy a speciální znaky při změně hesla | Hraniční (BVA) / P2 |
| | | `TC-83-AUTH` | AK-1, AK-4, AK-5 | Opakované použití spotřebovaného resetovacího tokenu a dvojklik při uložení | Bezpečnostní / P1 |
| | | `TC-84-AUTH` | AK-1, AK-5 | Změna hesla s chybějícím nebo malformovaným tokenem v URL | Negativní / P2 |
| | **US-06** (Ověření e-mailu) | `TC-17-AUTH` | AK-1, AK-2 | Úspěšné ověření e-mailu přes platný odkaz | Funkční / P2 |
| | | `TC-18-AUTH` | AK-3 | Pokus o ověření e-mailu s neplatným odkazem | Negativní / P2 |
| | | `TC-19-AUTH` | AK-4, AK-5 | Znovuzaslání ověřovacího e-mailu a časový limit | Funkční / P3 |
| | | `TC-85-AUTH` | AK-2, AK-4 | Opakované otevření použitého ověřovacího odkazu a znovuzaslání pro ověřený účet | Negativní / P3 |
| | | `TC-86-AUTH` | AK-3, AK-5 | Malformované parametry ověřovacího URL a hraniční časový limit znovuzaslání | Hraniční (BVA) / P2 |
| | **US-07** (Rate Limiting) | `TC-20-AUTH` | AK-1, AK-2, AK-3 | Dočasná blokace po 5 neúspěšných pokusech o přihlášení | Bezpečnostní / P1 |
| | | `TC-21-AUTH` | AK-4 | Vynulování počítadla neúspěchů po úspěšném přihlášení | Funkční / P2 |
| | | `TC-87-AUTH` | AK-1, AK-2, AK-3 | Hraniční hodnoty rate limitingu (5. úspěšný pokus, blokace správného hesla a odblokování) | Hraniční (BVA) / P1 |
| | | `TC-88-AUTH` | AK-1, AK-2, AK-3 | Odolnost rate limitingu proti obcházení normalizací e-mailu, reloadem a izolace účtů | Bezpečnostní / P2 |
| **2. Katalog kurzů (CRS)**| **US-08** (Katalog) | `TC-22-CRS` | AK-1, AK-5 | Zobrazení katalogu kurzů pro nepřihlášeného návštěvníka | Smoke / P1 |
| | | `TC-23-CRS` | AK-2, AK-3, AK-4 | Ověření zobrazení atributů kurzu (cena, kapacita, náhled) | Funkční / P2 |
| | | `TC-89-CRS` | AK-1, AK-2, AK-5 | Skrytí výzvy k registraci pro přihlášeného uživatele a hraniční zobrazení ceny v katalogu | Negativní / P2 |
| | **US-09** (Detail kurzu) | `TC-24-CRS` | AK-1, AK-2, AK-3, AK-4 | Zobrazení detailu kurzu a seznamu vypsaných termínů | Funkční / P1 |
| | | `TC-90-CRS` | AK-1, AK-2, AK-4 | Hraniční a negativní stavy detailu kurzu (kurz bez termínů, skrytí CTA, neexistující ID) | Negativní / P2 |
| | **US-10** (Kapacita) | `TC-25-CRS` | AK-1, AK-2 | Zobrazení tlačítka zápisu u termínu s volnou kapacitou | Funkční / P1 |
| | | `TC-26-CRS` | AK-3 | Zamezení registrace a indikace plně obsazeného běhu | Hraniční / P2 |
| | | `TC-91-CRS` | AK-1, AK-2, AK-3 | Hraniční kapacita (poslední volné místo) a zamezení přímého zápisu na plný běh přes URL | Hraniční (BVA) / P2 |
| **3. Zápis na kurz (ENR)**| **US-11** (Zápis s IČO/tel) | `TC-27-ENR` | AK-1, AK-5, AK-7, AK-8 | Úspěšný zápis na kurz s platným telefonem a platným IČO | Smoke / P1 |
| | | `TC-28-ENR` | AK-1, AK-3 | Úspěšný zápis na kurz bez vyplněného IČO | Funkční / P2 |
| | | `TC-29-ENR` | AK-3, AK-4 | Zápis s neplatným IČO (chyba kontrolního součtu modulo 11) | Validační / P2 |
| | | `TC-30-ENR` | AK-2, AK-4 | Zápis s neplatným telefonem (méně než 9 číslic) | Validační / P2 |
| | | `TC-52-ENR` | AK-6 | Odmítnutí duplicitního zápisu na tentýž běh kurzu | Negativní / P2 |
| | | `TC-92-ENR` | AK-2, AK-4 | Hraniční délky telefonního čísla (prázdný vstup, mezery, min-1, min, nadměrná délka) | Hraniční (BVA) / P2 |
| | | `TC-93-ENR` | AK-3, AK-4 | Hraniční délky a okrajové případy validace IČO (7/9 číslic, mezery, úvodní nuly, modulo 11) | Hraniční (BVA) / P2 |
| | | `TC-94-ENR` | AK-2, AK-3, AK-4 | Neplatné formáty, trimming a XSS/speciální znaky v polích telefon a IČO | Negativní / P2 |
| | | `TC-95-ENR` | AK-6, AK-7, AK-8 | Idempotence odeslání registrace při rychlém dvojkliku a návratu tlačítkem Zpět | Negativní / P2 |
| | | `TC-96-ENR` | AK-6, AK-7 | Souběžný zápis dvou zákazníků na poslední volné místo běhu (Race Condition) | Hraniční / P2 |
| | **US-12** (Moje kurzy) | `TC-31-ENR` | AK-1, AK-2, AK-5 až AK-10 | Zobrazení přehledu mých zapsaných kurzů a detailu lekcí | Funkční / P1 |
| | | `TC-48-ENR` | AK-1, AK-3 | Zobrazení sekce Moje kurzy bez aktivních zápisů (Empty State) | Negativní / P2 |
| | | `TC-53-ENR` | AK-1 | Zamezení přístupu lektora k sekci „Moje kurzy“ | Bezpečnostní / P2 |
| | | `TC-54-ENR` | AK-4 | Zobrazení všech zapsaných běhů téhož kurzu v „Moje kurzy“ | Hraniční / P2 |
| | | `TC-97-ENR` | AK-1, AK-2 | Izolace dat zapsaných kurzů mezi různými zákazníky | Bezpečnostní / P2 |
| **4. Správa lektorem (LEC)**| **US-13** (Tvorba kurzu) | `TC-32-LEC` | AK-1, AK-2, AK-4, AK-6 | Vytvoření nového kurzu s náhledem s poměrem stran 16:9 | Funkční / P2 |
| | | `TC-33-LEC` | AK-5 | Odmítnutí náhledového obrázku s nevyhovujícím poměrem stran | Validační / P2 |
| | | `TC-34-LEC` | AK-2, AK-3 | Validace povinných polí a číselné kapacity/ceny kurzu | Validační / P2 |
| | | `TC-98-LEC` | AK-2, AK-3 | Hraniční délky, prázdné vstupy a limity kapacity/ceny kurzu | Hraniční (BVA) / P2 |
| | | `TC-99-LEC` | AK-4, AK-5 | Hraniční tolerance poměru stran 16:9 a neplatný formát/velikost obrázku | Hraniční (BVA) / P2 |
| | | `TC-100-LEC` | AK-2, AK-6 | Duplicitní odeslání formuláře kurzu při rychlém dvojkliku a návratu Zpět | Negativní / P2 |
| | | `TC-101-LEC` | AK-2, AK-6 | Sanitizace speciálních znaků, trimming mezer a XSS v názvu a popisu kurzu | Bezpečnostní / P2 |
| | **US-14** (Vypsání běhu) | `TC-35-LEC` | AK-1, AK-2, AK-4, AK-5 | Úspěšné vypsání nového termínu kurzu lektorem | Funkční / P2 |
| | | `TC-36-LEC` | AK-3 | Validace povinných polí při vypsání termínu | Validační / P3 |
| | | `TC-102-LEC` | AK-2, AK-3 | Neplatné formáty a logika dat a času při vypsání běhu kurzu | Validační / P2 |
| | | `TC-103-LEC` | AK-2, AK-3, AK-5 | Hraniční délky, mezery a XSS sanitizace pole místo/forma výuky | Hraniční (BVA) / P3 |
| | | `TC-104-LEC` | AK-4, AK-5 | Duplicitní vypsání běhu kurzu (dvojklik, reload, shodný termín) | Negativní / P2 |
| | **US-15** (Účastníci) | `TC-37-LEC` | AK-1, AK-2, AK-3 | Zobrazení tabulky přihlášených účastníků pro lektora | Funkční / P2 |
| | | `TC-38-LEC` | AK-5 | Zamezení přístupu k účastníkům pro zákazníka i nepřihlášeného návštěvníka | Bezpečnostní / P1 |
| | | `TC-55-LEC` | AK-4 | Prázdný stav seznamu účastníků bez zapsaných studentů (Empty State) | Hraniční / P3 |
| | | `TC-105-LEC` | AK-1, AK-2 | Neplatné/neexistující ID běhu a bezpečné zobrazení speciálních znaků v tabulce | Negativní / P3 |
| **5. Profil a nástěnka (PRF)**| **US-16** (Nástěnka) | `TC-39-PRF` | AK-1, AK-2 | Zobrazení personalizovaného uvítání na domovské nástěnce | Smoke / P2 |
| | | `TC-106-PRF` | AK-1, AK-2 | Hraniční dlouhé jméno a escapování speciálních/HTML znaků v uvítání na `/home` | Hraniční (BVA) / P2 |
| | **US-17** (Úprava profilu) | `TC-40-PRF` | AK-1, AK-3, AK-6 | Úspěšná aktualizace údajů profilu (jméno, IČO, telefon) | Funkční / P2 |
| | | `TC-41-PRF` | AK-4, AK-5 | Validace formátu IČO a telefonu v profilu | Validační / P2 |
| | | `TC-42-PRF` | AK-2 | Pokus o změnu e-mailu na již obsazenou adresu | Negativní / P2 |
| | | `TC-56-PRF` | AK-2 | Validace povinnosti jména/e-mailu a neplatného formátu e-mailu v profilu | Validační / P2 |
| | | `TC-107-PRF` | AK-2, AK-3, AK-6 | Vymazání nepovinných polí (IČO, telefon) a uložení beze změny vlastního e-mailu | Hraniční / P2 |
| | | `TC-108-PRF` | AK-2, AK-4, AK-5 | Hraniční délky a pouze mezery v polích uživatelského profilu | Hraniční (BVA) / P2 |
| | | `TC-109-PRF` | AK-2, AK-4, AK-5 | Neplatné formáty e-mailu/telefonu/IČO, trimming a XSS v poli jména | Validační / P2 |
| | | `TC-110-PRF` | AK-2, AK-6 | Duplicitní uložení profilu (dvojklik, Zpět) a obsazený e-mail v jiném case | Negativní / P2 |
| **6. Bezpečnost (SEC)** | **US-18** (RBAC) | `TC-43-SEC` | AK-1, AK-2, AK-6 | Přesměrování nepřihlášeného z privátních, zápisových a lektorských URL | Bezpečnostní / P1 |
| | | `TC-44-SEC` | AK-3, AK-4 | Zákaz lektorských operací pro uživatele v roli zákazníka | Bezpečnostní / P1 |
| | | `TC-45-SEC` | AK-5 | Zákaz zápisu na kurz pro uživatele v roli lektora | Bezpečnostní / P2 |
| | | `TC-57-SEC` | AK-7 | Přesměrování již přihlášeného uživatele z autentizačních stránek na `/home` | Bezpečnostní / P2 |
| | | `TC-58-SEC` | AK-8 | Zabezpečení servisních a údržbových funkcí před neautorizovaným přístupem | Bezpečnostní / P1 |
| | | `TC-111-SEC` | AK-2, AK-6 | Odmítnutí privátní operace po ukončení sezení v jiné záložce (souběh sezení) | Bezpečnostní / P1 |
| | | `TC-112-SEC` | AK-7, AK-8 | Odolnost RBAC guardů vůči neplatným/dlouhým URL parametrům a zákaz servisních endpointů pro lektora | Bezpečnostní / P1 |
| | **US-19** (CSRF/Sezení) | `TC-46-SEC` | AK-1, AK-2 | Ochrana formulářů CSRF tokenem a odmítnutí neplatného požadavku | Bezpečnostní / P1 |
| | | `TC-47-SEC` | AK-3 | Regenerace session ID při přihlášení a odhlášení | Bezpečnostní / P2 |
| | | `TC-113-SEC` | AK-1, AK-2, AK-3 | Odmítnutí znovupoužitého (zastaralého) CSRF tokenu po regeneraci sezení | Bezpečnostní / P1 |
| | | `TC-114-SEC` | AK-2 | Odmítnutí prázdného, extrémně dlouhého a malformovaného CSRF tokenu | Bezpečnostní / P2 |
| **7. Navigace a UX (NAV)** | **US-20** (Odkaz Kitner) | `TC-59-NAV` | AK-1, AK-2 | Zobrazení a přesměrování externího odkazu „Kitner“ v horní navigaci | Smoke / P2 |
| | | `TC-60-NAV` | AK-1, AK-2 | Stabilita odkazu „Kitner“ v chybových a přechodových stavech sezení | Hraniční / P3 |
| | **US-21** (Odkazy na přihlášení) | `TC-61-NAV` | AK-1, AK-2, AK-3 | Přímé odkazy na obnovu hesla a registraci z přihlašovací stránky | Smoke / P2 |
| | | `TC-62-NAV` | AK-1, AK-2, AK-3 | Funkčnost odkazů na registraci a obnovu hesla po validační chybě přihlášení | Negativní / P3 |
| | **US-22** (Indikátor načítání) | `TC-63-NAV` | AK-1, AK-2 | Zobrazení indikátoru „Loading…“ a jeho nahrazení obsahem na datových stránkách | Funkční / P2 |
| | | `TC-64-NAV` | AK-1, AK-2 | Chování indikátoru „Loading…“ při prázdných datech a při chybě načtení | Hraniční / P3 |
| | | `TC-115-NAV` | AK-1, AK-2 | Souběžná navigace mezi datovými stránkami během načítání (race condition u „Loading…“) | Hraniční / P2 |
| | **US-23** (Stránka 404) | `TC-65-NAV` | AK-1, AK-2 | Ošetření neexistující adresy (404) a návrat zpět do aplikace | Negativní / P2 |
| | | `TC-116-NAV` | AK-1, AK-2 | Ošetření extrémně dlouhé a mezerové neexistující URL cesty (404 – BVA) | Hraniční (BVA) / P3 |
| | | `TC-117-NAV` | AK-1, AK-2 | Neplatný formát ID v URL a speciální znaky / XSS payload v neexistující adrese | Negativní / P2 |
| | **US-24** (Mobilní navigace) | `TC-66-NAV` | AK-1, AK-2 | Dostupnost navigace a přechod mezi sekcemi na mobilních zařízeních | Funkční / P2 |
| | | `TC-67-NAV` | AK-1, AK-2 | Hraniční šířky viewportu a zachování RBAC omezení v mobilní navigaci | Hraniční / P3 |
| | | `TC-118-NAV` | AK-1, AK-2 | Opakované přepínání (dvojklik) mobilního menu a automatické zavření po navigaci | Hraniční / P3 |
| | **US-25** (Chyby a zpětná vazba) | `TC-68-NAV` | AK-1 | Zobrazení srozumitelné chybové zprávy při selhání načtení obsahu (GET) | Negativní / P2 |
| | | `TC-69-NAV` | AK-1, AK-2 | Ošetření chyby odeslání formuláře (POST) bez falešného úspěchu a přesměrování | Negativní / P1 |
| | | `TC-70-NAV` | AK-3 | Jednotná uživatelská zpětná vazba v rozhraní po úspěšném odeslání formulářů | Funkční / P2 |
| | | `TC-119-NAV` | AK-1, AK-2, AK-3 | Zotavení a opakované odeslání formuláře po chybě serveru (retry se zachováním dat) | Negativní / P1 |
| | | `TC-120-NAV` | AK-1, AK-2 | Ošetření nevalidní (non-JSON / prázdné) chybové odpovědi serveru | Negativní / P2 |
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

#### `TC-73-AUTH`: Hraniční délky vstupů a mezerníkové hodnoty při registraci
* **Pokrytí:** US-01, AK-2, AK-5, AK-6
* **Typ testu:** Hraniční (BVA) / Validační
* **Priorita:** P2
* **Předpoklady:**
  - Uživatel je nepřihlášen a nachází se na registrační stránce `/register`.
* **Testovací data:**
  - Pouze mezery: Jméno `"   "`, E-mail `"   "`, Heslo `"        "` (8 mezer).
  - Přesné `min` hesla: `Heslo123` (8 znaků) + platné jméno a unikátní e-mail.
  - Překročení `max + 1`: Jméno 256 znaků (`A` × 256), E-mail 260 znaků, Heslo 256 znaků.
* **Kroky:**
  1. Vyplňte pole Jméno, E-mail, Heslo a Potvrzení hesla řetězci složenými pouze z mezer a klikněte na „Zaregistrovat se“.
  2. Vyplňte extrémně dlouhé hodnoty (`max + 1`, 256+ znaků) do polí Jméno, E-mail a Heslo/Potvrzení a odešlete formulář.
  3. Zadejte platné jméno, unikátní e-mail a heslo přesně na spodní hranici (`min` = 8 znaků, `Heslo123`) do obou polí hesla a odešlete formulář.
* **Očekávaný výsledek:**
  - Řetězce složené pouze z mezer jsou odmítnuty validační hláškou povinného pole (formulář se neodešle).
  - Při překročení maximální délky (`max + 1`) systém zobrazí srozumitelnou validační chybu, data potichu neořízne, nedojde k chybě serveru (HTTP 500) ani k rozbití layoutu UI.
  - Heslo přesně o délce `min` (8 znaků) projde validací a registrace se úspěšně dokončí.

#### `TC-74-AUTH`: Neplatné formáty e-mailu a speciální/HTML znaky ve jménu při registraci
* **Pokrytí:** US-01, AK-3, AK-6
* **Typ testu:** Negativní / Bezpečnostní
* **Priorita:** P2
* **Předpoklady:**
  - Uživatel je nepřihlášen a nachází se na registrační stránce `/register`.
* **Testovací data:**
  - Neplatné e-maily: `jan@`, `jan novak@example.com`, `jan@@example.com`, `jan@example`.
  - Jméno s diakritikou a HTML/XSS payloadem: `Jan <script>alert(1)</script> Dvořák`.
* **Kroky:**
  1. Postupně zadejte každý z neplatných formátů e-mailu spolu s platným jménem a hesly a odešlete formulář.
  2. Zadejte platný unikátní e-mail, platná hesla a do pole Jméno vložte `Jan <script>alert(1)</script> Dvořák`, poté klikněte na „Zaregistrovat se“.
  3. Pokud registrace proběhne, zkontrolujte zobrazení jména na domovské stránce a v navigaci.
* **Očekávaný výsledek:**
  - Všechny neplatné formáty e-mailu jsou odmítnuty s jasnou validační chybou u pole E-mail a uživatel zůstává na `/register`.
  - U HTML/XSS vstupu v poli Jméno nedojde ke spuštění vloženého JavaScriptu (`alert` se nevyvolá); systém vstup buď odmítne validační chybou, nebo jej bezpečně escapuje jako prostý text.

#### `TC-75-AUTH`: Idempotence registrace při rychlém dvojkliku na odesílací tlačítko
* **Pokrytí:** US-01, AK-3, AK-7
* **Typ testu:** Negativní / Idempotence
* **Priorita:** P2
* **Předpoklady:**
  - Uživatel je nepřihlášen na `/register` a má připravený dosud neexistující e-mail.
* **Testovací data:**
  - Jméno: `Karel Dvojklik`, E-mail: `karel.dvojklik@example.com` (unikátní), Heslo/Potvrzení: `BezpecneHeslo123`.
* **Kroky:**
  1. Vyplňte registrační formulář platnými unikátními údaji.
  2. Proveďte rychlý dvojklik (2× kliknutí bezprostředně za sebou) na tlačítko „Zaregistrovat se“.
  3. Ověřte přesměrování, stav sezení a následně přihlášení s novým účtem.
* **Očekávaný výsledek:**
  - V systému vznikne přesně jeden uživatelský účet pro daný e-mail (nevznikne duplicita ani chyba HTTP 500).
  - Uživatel je korektně přihlášen a přesměrován na domovskou stránku `/home` bez chybového rozpadu UI.

#### `TC-76-AUTH`: Hraniční délky, mezery a neplatné formáty vstupů při přihlášení
* **Pokrytí:** US-02, AK-2, AK-4
* **Typ testu:** Hraniční (BVA) / Negativní
* **Priorita:** P2
* **Předpoklady:**
  - Uživatel je nepřihlášen na přihlašovací stránce `/login`.
* **Testovací data:**
  - Pouze mezery: E-mail `"   "`, Heslo `"   "`.
  - Neplatný formát e-mailu: `neplatny-email`, `user @example.com`, `<script>@example.com`.
  - Extrémně dlouhé vstupy: E-mail `a` × 300 + `@example.com`, Heslo `x` × 300.
  - Platný e-mail `student@kitner.cz` s heslem obaleným mezerami `" heslo123 "`.
* **Kroky:**
  1. Zadejte do obou polí pouze mezery (`"   "`) a odešlete formulář.
  2. Vyplňte pouze pole E-mail (heslo nechte prázdné) a odešlete; následně naopak.
  3. Postupně zadejte neplatné formáty e-mailu a extrémně dlouhé řetězce (300+ znaků) do e-mailu i hesla a odešlete.
  4. Zadejte platný e-mail a platné heslo s přidanou mezerou na začátku a konci a odešlete.
* **Očekávaný výsledek:**
  - Vstupy tvořené pouze mezerami či částečně prázdný formulář zobrazí validační chybu povinných polí.
  - Neplatné formáty e-mailu a extrémně dlouhé vstupy jsou korektně odmítnuty bez chyby serveru (HTTP 500) a bez spuštění XSS.
  - Heslo s přidanými mezerami je odmítnuto jednotnou chybou o neplatných údajích (heslo se neořezává).

#### `TC-77-AUTH`: Idempotence přihlášení při rychlém dvojkliku na odesílací tlačítko
* **Pokrytí:** US-02, AK-5, AK-6
* **Typ testu:** Negativní / Idempotence
* **Priorita:** P3
* **Předpoklady:**
  - Uživatel je nepřihlášen na `/login` a existuje aktivní účet zákazníka.
* **Testovací data:**
  - Platné údaje: `student@kitner.cz` / platné heslo.
* **Kroky:**
  1. Vyplňte platný e-mail a heslo na `/login`.
  2. Proveďte rychlý dvojklik na tlačítko „Přihlásit se“.
  3. Vyčkejte na dokončení požadavků a zkontrolujte URL, navigaci a stav sezení.
* **Očekávaný výsledek:**
  - Rychlý dvojklik nezpůsobí chybu CSRF/500 ani nekonzistentní stav přihlášení.
  - Uživatel je řádně přihlášen, přesměrován na `/home` a horní navigace zobrazuje privátní sekce a tlačítko „Odhlásit se“.

#### `TC-78-AUTH`: Duplicitní odhlášení (rychlý dvojklik a opakované odhlášení ve dvou záložkách)
* **Pokrytí:** US-03, AK-2, AK-3, AK-4
* **Typ testu:** Negativní / Idempotence
* **Priorita:** P2
* **Předpoklady:**
  - Uživatel je přihlášen a má aplikaci otevřenou ve dvou záložkách prohlížeče (Záložka A na `/home`, Záložka B na `/courses`).
* **Testovací data:**
  - Aktivní přihlášené sezení zákazníka.
* **Kroky:**
  1. V Záložce A klikněte rychle dvakrát na tlačítko „Odhlásit se“.
  2. Přepněte se do Záložky B (kde je stále vykreslené staré UI s tlačítkem „Odhlásit se“) a klikněte na „Odhlásit se“.
  3. Ověřte zobrazenou stránku a navigaci v obou záložkách.
* **Očekávaný výsledek:**
  - V Záložce A dojde k čistému odhlášení a přesměrování na veřejnou stránku bez chyby serveru (HTTP 500).
  - V Záložce B aplikace korektně ošetří již ukončené sezení bez neošetřené chyby 500/419, přesměruje na veřejnou stránku a zobrazí volbu „Přihlásit se“.

#### `TC-79-AUTH`: Hraniční délky, neplatné formáty a normalizace e-mailu při žádosti o reset hesla
* **Pokrytí:** US-04, AK-2, AK-3, AK-4
* **Typ testu:** Hraniční (BVA) / Validační
* **Priorita:** P2
* **Předpoklady:**
  - Uživatel je na stránce obnovy hesla `/forgot-password` (`/obnova-hesla`). V systému existuje účet `student@kitner.cz`.
* **Testovací data:**
  - Pouze mezery: `"   "`.
  - Neplatné formáty: `student@`, `student kitner@example.com`, `<script>@example.com`.
  - Extrémně dlouhý e-mail (`max + 1`): `a` × 250 + `@example.com`.
  - Normalizovatelný platný e-mail: `"  STUDENT@KITNER.CZ  "`.
* **Kroky:**
  1. Postupně zadejte řetězec mezer, neplatné formáty e-mailu a extrémně dlouhý e-mail (> 255 znaků) a odešlete formulář.
  2. Následně zadejte `"  STUDENT@KITNER.CZ  "` a klikněte na odesílací tlačítko.
* **Očekávaný výsledek:**
  - Mezery, neplatné formáty i extrémně dlouhý e-mail jsou odmítnuty validační chybou u pole E-mail bez chyby serveru (HTTP 500) a bez XSS.
  - E-mail `"  STUDENT@KITNER.CZ  "` je normalizován (trim + case-insensitive) a žádost o reset hesla je úspěšně přijata se zobrazením potvrzení.

#### `TC-80-AUTH`: Žádost o obnovu hesla pro formálně platný neexistující e-mail
* **Pokrytí:** US-04, AK-4
* **Typ testu:** Negativní / Bezpečnostní
* **Priorita:** P2
* **Předpoklady:**
  - Uživatel je na stránce `/forgot-password`. E-mail `neexistujici.ucet@example.com` není v systému registrován.
* **Testovací data:**
  - Neexistující e-mail v platném formátu: `neexistujici.ucet@example.com`.
* **Kroky:**
  1. Do pole E-mail zadejte `neexistujici.ucet@example.com`.
  2. Klikněte na odesílací tlačítko a zkontrolujte zobrazenou zprávu i odchozí e-maily (pokud jsou v testovacím prostředí dostupné).
* **Očekávaný výsledek:**
  - Aplikace nespadne do chyby 500 a zobrazí jednotnou (neutrální) zprávu nerozlišující existující a neexistující účty (OWASP ochrana proti enumeraci účtů).
  - Pro neexistující účet není vygenerován žádný platný resetovací token.

#### `TC-81-AUTH`: Duplicitní žádost o obnovu hesla (rychlý dvojklik a opakované odeslání)
* **Pokrytí:** US-04, AK-4
* **Typ testu:** Negativní / Idempotence
* **Priorita:** P3
* **Předpoklady:**
  - Uživatel je na stránce `/forgot-password`. V systému existuje účet `student@kitner.cz`.
* **Testovací data:**
  - E-mail: `student@kitner.cz`.
* **Kroky:**
  1. Zadejte `student@kitner.cz` a proveďte rychlý dvojklik na tlačítko pro odeslání žádosti.
  2. Ihned po dokončení prvního požadavku (v rámci 60s cooldownu) odešlete žádost pro tentýž e-mail podruhé.
* **Očekávaný výsledek:**
  - Rychlý dvojklik nezpůsobí chybu 500 ani odeslání nekonzistentních dat.
  - Při opakovaném odeslání v rámci 60s časového limitu systém uplatní ochranu proti zahlcení (informuje uživatele o nutnosti vyčkat) a nevygeneruje nekonzistentní duplicitní požadavek.

#### `TC-82-AUTH`: Hraniční délky, prázdné/mezerníkové vstupy a speciální znaky při změně hesla
* **Pokrytí:** US-05, AK-2, AK-3
* **Typ testu:** Hraniční (BVA) / Validační
* **Priorita:** P2
* **Předpoklady:**
  - Uživatel otevřel stránku pro změnu hesla s platným resetovacím tokenem.
* **Testovací data:**
  - Prázdná pole a pouze mezery (`"        "`).
  - Překročení `max + 1`: heslo o délce 256 znaků (`A` × 256).
  - Přesné `min` (8 znaků se speciálními znaky a diakritikou): `Hěslo!12`.
* **Kroky:**
  1. Odešlete formulář s prázdnými poli nového hesla a potvrzení.
  2. Zadejte do obou polí pouze 8 mezer (`"        "`) a odešlete.
  3. Zadejte do obou polí extrémně dlouhé heslo (`max + 1`, 256 znaků) a odešlete.
  4. Zadejte do obou polí platné heslo přesně na spodní hranici `Hěslo!12` (8 znaků), uložte a ověřte přihlášení tímto heslem.
* **Očekávaný výsledek:**
  - Prázdná pole, mezerníkové heslo i heslo nad `max + 1` jsou odmítnuta srozumitelnou validační chybou bez HTTP 500.
  - Heslo přesně o délce `min` (8 znaků) se speciálními znaky projde validací, uloží se a uživatel se jím úspěšně přihlásí.

#### `TC-83-AUTH`: Opakované použití spotřebovaného resetovacího tokenu a dvojklik při uložení
* **Pokrytí:** US-05, AK-1, AK-4, AK-5
* **Typ testu:** Bezpečnostní / Idempotence
* **Priorita:** P1
* **Předpoklady:**
  - Uživatel má platný, dosud nepoužitý jednorázový resetovací odkaz s tokenem a zná původní heslo účtu.
* **Testovací data:**
  - Nové heslo: `NoveHeslo123!`, následný druhý pokus: `DalsiHeslo456!`.
* **Kroky:**
  1. Otevřete platný resetovací odkaz, vyplňte `NoveHeslo123!` do obou polí a proveďte rychlý dvojklik na „Uložit nové heslo“.
  2. Ověřte, že přihlášení původním (starým) heslem je zamítnuto.
  3. Znovu otevřete tentýž resetovací odkaz (nebo použijte tlačítko „Zpět“) a pokuste se změnit heslo na `DalsiHeslo456!`.
* **Očekávaný výsledek:**
  - Rychlý dvojklik uloží heslo bez chyby 500 a původní heslo přestane fungovat.
  - Opakované použití již spotřebovaného tokenu je zamítnuto s chybovým hlášením o neplatnosti/expiraci odkazu a heslo zůstává `NoveHeslo123!`.

#### `TC-84-AUTH`: Změna hesla s chybějícím nebo malformovaným tokenem v URL
* **Pokrytí:** US-05, AK-1, AK-5
* **Typ testu:** Negativní / Bezpečnostní
* **Priorita:** P2
* **Předpoklady:**
  - Uživatel je nepřihlášen.
* **Testovací data:**
  - URL bez tokenu (`/password-reset/`), prázdný token, extrémně dlouhý token (500 znaků) a token se speciálními/XSS znaky (`<script>alert(1)</script>`).
* **Kroky:**
  1. Postupně otevřete každou z malformovaných URL pro reset hesla.
  2. Pokud se formulář zobrazí, pokuste se jej odeslat s platným novým heslem.
* **Očekávaný výsledek:**
  - Systém bezpečně odmítne všechny malformované požadavky (chybová hláška o neplatném odkazu nebo stránka 404), nedojde k HTTP 500 ani ke spuštění XSS.

#### `TC-85-AUTH`: Opakované otevření použitého ověřovacího odkazu a znovuzaslání pro ověřený účet
* **Pokrytí:** US-06, AK-2, AK-4
* **Typ testu:** Negativní / Idempotence
* **Priorita:** P3
* **Předpoklady:**
  - Uživatel právě úspěšně ověřil svůj e-mail pomocí platného verifikačního odkazu.
* **Testovací data:**
  - Již použitý platný verifikační odkaz.
* **Kroky:**
  1. Znovu otevřete stejný verifikační odkaz v prohlížeči.
  2. Zkontrolujte dostupnost akce pro znovuzaslání ověřovacího e-mailu (případně se pokuste o její vyvolání) pro již ověřený účet.
* **Očekávaný výsledek:**
  - Opakované otevření odkazu nezpůsobí chybu 500 ani nezneplatní ověřený stav účtu; uživatel je informován, že e-mail je již ověřen (nebo přesměrován na domovskou stránku).
  - Pro již ověřený účet není zbytečně odesílán další ověřovací e-mail.

#### `TC-86-AUTH`: Malformované parametry ověřovacího URL a hraniční časový limit znovuzaslání
* **Pokrytí:** US-06, AK-3, AK-5
* **Typ testu:** Hraniční (BVA) / Bezpečnostní
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený uživatel s neověřeným e-mailem; časový limit (cooldown) pro znovuzaslání je 60 sekund.
* **Testovací data:**
  - Ověřovací URL s chybějícím podpisem (`signature`), poškozeným hashem nebo XSS řetězcem `<script>alert(1)</script>` v parametru.
* **Kroky:**
  1. Otevřete ověřovací URL s odstraněným parametrem podpisu a následně s vloženým řetězcem `<script>alert(1)</script>`.
  2. Vyžádejte si znovuzaslání ověřovacího e-mailu, vyčkejte po uplynutí 60s časového limitu (cooldown) a vyžádejte si znovuzaslání znovu.
* **Očekávaný výsledek:**
  - Malformované ověřovací odkazy jsou zamítnuty bez chyby HTTP 500 a bez spuštění XSS; účet zůstává neověřený.
  - Po uplynutí 60s časového limitu systém znovuzaslání opět povolí a odešle nový ověřovací e-mail.

#### `TC-87-AUTH`: Hraniční hodnoty rate limitingu (5. úspěšný pokus, blokace správného hesla a odblokování)
* **Pokrytí:** US-07, AK-1, AK-2, AK-3
* **Typ testu:** Hraniční (BVA) / Bezpečnostní
* **Priorita:** P1
* **Předpoklady:**
  - Uživatel je nepřihlášen na `/login`. Existuje účet `student@kitner.cz` s čistým počítadlem pokusů.
* **Testovací data:**
  - Existující účet `student@kitner.cz`, chybné heslo `Spatne123`, správné heslo účtu.
* **Kroky:**
  1. Proveďte přesně 4 neúspěšné pokusy o přihlášení se špatným heslem a na 5. pokus zadejte správné heslo (ověření hranice `max`).
  2. Odhlaste se a proveďte 5 neúspěšných pokusů o přihlášení se špatným heslem, čímž spustíte dočasnou blokaci.
  3. Během aktivní blokace se pokuste přihlásit se **správným** heslem.
  4. Vyčkejte po dobu uvedeného počtu sekund blokace a poté se znovu přihlaste se správným heslem.
* **Očekávaný výsledek:**
  - 5. pokus se správným heslem (po 4 neúspěších) projde úspěšně bez blokace.
  - Po 5 neúspěších je během aktivní blokace zamítnut i pokus se správným heslem a zobrazí se zbývající počet sekund.
  - Po uplynutí blokace je přihlášení se správným heslem opět povoleno a úspěšné.

#### `TC-88-AUTH`: Odolnost rate limitingu proti obcházení normalizací e-mailu, reloadem a izolace účtů
* **Pokrytí:** US-07, AK-1, AK-2, AK-3
* **Typ testu:** Bezpečnostní / Negativní
* **Priorita:** P2
* **Předpoklady:**
  - Uživatel je nepřihlášen na `/login`. V systému existují dva účty: `student@kitner.cz` a `druhy@kitner.cz`.
* **Testovací data:**
  - Varianty e-mailu: `student@kitner.cz`, `STUDENT@KITNER.CZ`, `"  Student@Kitner.cz  "`.
  - Druhý účet: `druhy@kitner.cz` + platné heslo.
* **Kroky:**
  1. Proveďte 3 neúspěšné pokusy pro `student@kitner.cz`, obnovte stránku (`F5`), proveďte 2 neúspěšné pokusy pro `STUDENT@KITNER.CZ` a 6. pokus pro `"  Student@Kitner.cz  "`.
  2. Zatímco je `student@kitner.cz` zablokován, pokuste se ze stejného prohlížeče přihlásit jako `druhy@kitner.cz` se správným heslem.
* **Očekávaný výsledek:**
  - Změna velikosti písmen, přidání mezer ani obnovení stránky (`F5`) neobchází rate limit – 6. pokus je zablokován s uvedením počtu sekund (klíč = `normalizovaný e-mail + IP`).
  - Účet `druhy@kitner.cz` není blokací prvního účtu dotčen a přihlášení proběhne úspěšně.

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

#### `TC-89-CRS`: Skrytí výzvy k registraci pro přihlášeného uživatele a hraniční zobrazení ceny v katalogu
* **Pokrytí:** US-08, AK-1, AK-2, AK-5
* **Typ testu:** Negativní / Hraniční (BVA)
* **Priorita:** P2
* **Předpoklady:**
  - Uživatel je přihlášen v roli Zákazník (případně Lektor).
  - V katalogu existuje kurz s cenou s desetinnou částí (např. `12500.60`) nebo `0 Kč`.
* **Testovací data:**
  - Přihlášený účet: `student@kitner.cz`.
  - Kurz s cenou `12500.60` (očekávané matematické zaokrouhlení `12 501 Kč`) a kurz s cenou `0 Kč`.
* **Kroky:**
  1. Otevřete stránku katalogu kurzů `/kurzy` (`/courses`) jako přihlášený zákazník.
  2. Zkontrolujte spodní část stránky pod nabídkou kurzů.
  3. Zkontrolujte formát zobrazení ceny u karty kurzu s desetinnou cenou i u kurzu zdarma (`0 Kč`).
* **Očekávaný výsledek:**
  - Všechny aktivní kurzy jsou přehledně zobrazeny.
  - Výzva k registraci s odkazem na registrační formulář se přihlášenému uživateli nezobrazuje.
  - Cena kurzu je korektně matematicky zaokrouhlena na celé koruny bez desetinných míst a cena `0 Kč` se zobrazí bez chyby.

#### `TC-90-CRS`: Hraniční a negativní stavy detailu kurzu (kurz bez termínů, skrytí CTA, neexistující ID)
* **Pokrytí:** US-09, AK-1, AK-2, AK-4
* **Typ testu:** Negativní / Hraniční
* **Priorita:** P2
* **Předpoklady:**
  - V systému existuje kurz bez vypsaného termínu (0 běhů).
* **Testovací data:**
  - Platné ID kurzu bez vypsaných termínů.
  - Neexistující ID kurzu: `/courses/999999`.
* **Kroky:**
  1. Jako přihlášený zákazník otevřete detail kurzu, který nemá vypsaný žádný termín.
  2. Zkontrolujte sekci vypsaných termínů a spodní část stránky.
  3. Do adresního řádku zadejte URL s neexistujícím číselným ID `/courses/999999`.
* **Očekávaný výsledek:**
  - U kurzu bez termínů se korektně zobrazí detail kurzu a prázdný stav sekce termínů (bez rozpadu UI); přihlášenému uživateli se nezobrazuje výzva k vytvoření účtu.
  - Při neexistujícím ID kurzu aplikace nespadne na HTTP 500 a zobrazí srozumitelnou stránku 404 nebo chybové hlášení s návratem do katalogu.

#### `TC-91-CRS`: Hraniční kapacita (poslední volné místo) a zamezení přímého zápisu na plný běh přes URL
* **Pokrytí:** US-10, AK-1, AK-2, AK-3
* **Typ testu:** Hraniční (BVA) / Negativní
* **Priorita:** P2
* **Předpoklady:**
  - Uživatel je přihlášen v roli Zákazník.
  - Kurz má běh A s posledním volným místem `(N-1)/N` (např. `11/12`) a běh B s plnou kapacitou `N/N` (`12/12`).
* **Testovací data:**
  - Běh A: obsazenost `11/12` (poslední volné místo).
  - Běh B: obsazenost `12/12` (plně obsazeno), přímá URL objednávkového formuláře běhu B.
* **Kroky:**
  1. Na detailu kurzu zkontrolujte řádek běhu A (`11/12`) a ověřte dostupnost tlačítka registrace a přesměrování do formuláře.
  2. Zadejte přímo do adresního řádku URL objednávkového formuláře plně obsazeného běhu B (`12/12`) a pokuste se formulář otevřít či odeslat.
* **Očekávaný výsledek:**
  - U běhu A (`11/12`) je tlačítko pro registraci stále zobrazeno a přesměruje do objednávkového formuláře.
  - Přímý pokus o zápis na plně obsazený běh B (`12/12`) je backendem zamítnut, nevytvoří se zápis nad kapacitu (`13/12`) a uživatel je informován o naplněné kapacitě.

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
* **Poznámka / Defekt:** V testovacím prostředí aplikace chybně vyžaduje IČO jako povinné a hlásí „Neplatné IČO“ (evidováno jako BR-04; automatizovaný test na defektu padá asercí).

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

#### `TC-92-ENR`: Hraniční délky telefonního čísla (prázdný vstup, mezery, min-1, min, nadměrná délka)
* **Pokrytí:** US-11, AK-2, AK-4
* **Typ testu:** Hraniční (BVA) / Validační
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený zákazník se nachází na objednávkovém formuláři volného běhu kurzu.
* **Testovací data:**
  - Prázdný telefon: `""`; pouze bílé znaky: `"         "` (9 mezer).
  - `min - 1` (8 číslic): `12345678`; `min` (9 číslic): `777123456`.
  - Nadměrná délka (`max + 1`): řetězec 256 číslic (`"7"` × 256).
  - Platné IČO: `25596641`.
* **Kroky:**
  1. Vyplňte platné IČO, pole Telefon ponechte prázdné (`""`) a odešlete formulář.
  2. Postupně do pole Telefon zadejte `"         "` (9 mezer), `12345678` (8 číslic) a 256 číslic a po každé hodnotě odešlete formulář.
  3. Nakonec zadejte přesně 9 číslic `777123456` a odešlete formulář.
* **Očekávaný výsledek:**
  - Pro prázdný vstup, pouze mezery, 8 číslic (`min - 1`) i nadměrně dlouhý řetězec se formulář neodešle, zobrazí se srozumitelná validační hláška u pole Telefon a nevznikne chyba serveru (HTTP 500) ani tiché oříznutí.
  - Pro hodnotu přesně 9 číslic (`777123456`) validace projde a zápis se úspěšně dokončí.

#### `TC-93-ENR`: Hraniční délky a okrajové případy validace IČO (7/9 číslic, mezery, úvodní nuly, modulo 11)
* **Pokrytí:** US-11, AK-3, AK-4
* **Typ testu:** Hraniční (BVA) / Validační
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený zákazník se nachází na objednávkovém formuláři volného běhu kurzu.
* **Testovací data:**
  - Platný telefon: `777123456`.
  - `min - 1` (7 číslic): `2559664`; `max + 1` (9 číslic): `255966410`; extrémní délka: 256 číslic.
  - Pouze mezery: `"        "` (ořezáno na prázdnou nepovinnou hodnotu).
  - Platné IČO s úvodními nulami: `00216208`; platné IČO s okrajovým zbytkem modulo 11 = 1 (kontrolní číslice `0`): `27082440`.
* **Kroky:**
  1. Vyplňte platný telefon a do pole IČO postupně zadejte `2559664` (7 číslic), `255966410` (9 číslic) a 256 číslic; po každé hodnotě odešlete formulář.
  2. Zadejte do pole IČO pouze mezery (`"        "`) a odešlete formulář.
  3. Zadejte platné IČO s úvodními nulami `00216208` (a v dalším zápisu `27082440`) a odešlete formulář.
* **Očekávaný výsledek:**
  - Pro 7 číslic, 9 číslic i 256 znaků systém zobrazí validační chybu u pole IČO a formulář neodešle (žádné HTTP 500 ani tiché oříznutí).
  - IČO složené jen z mezer se po oříznutí (`trim`) chová jako nevyplněné nepovinné pole.
  - Platné IČO s úvodními nulami (`00216208`) i s okrajovým zbytkem modulo 11 (`27082440`) projde validací a uloží se do profilu včetně úvodních nul.

#### `TC-94-ENR`: Neplatné formáty, trimming a XSS/speciální znaky v polích telefon a IČO
* **Pokrytí:** US-11, AK-2, AK-3, AK-4
* **Typ testu:** Negativní / Validační
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený zákazník se nachází na objednávkovém formuláři volného běhu kurzu.
* **Testovací data:**
  - Neplatné telefony: `777abcdef`, `++420777123456`, `<script>alert(1)</script>`.
  - Neplatná IČO: `ABCDEFGH`, `255 966 41`, `<script>12345678</script>`.
  - Hodnoty s úvodními/koncovými mezerami: Telefon `"  +420777123456  "`, IČO `"  25596641  "`.
* **Kroky:**
  1. Vyplňte platné IČO a do pole Telefon postupně zadejte `777abcdef`, `++420777123456` a `<script>alert(1)</script>`; vždy odešlete formulář.
  2. Vyplňte platný telefon a do pole IČO postupně zadejte `ABCDEFGH`, `255 966 41` a `<script>12345678</script>`; vždy odešlete formulář.
  3. Zadejte hodnoty s úvodními a koncovými mezerami (`"  +420777123456  "` a `"  25596641  "`) a odešlete formulář.
* **Očekávaný výsledek:**
  - Všechny neplatné formáty a XSS řetězce jsou odmítnuty validační chybou u konkrétního chybného pole; skript se nespustí a formulář se neodešle.
  - Úvodní a koncové mezery u platných hodnot jsou oříznuty (`trim`), registrace proběhne úspěšně a do profilu se uloží čisté hodnoty.

#### `TC-95-ENR`: Idempotence odeslání registrace při rychlém dvojkliku a návratu tlačítkem Zpět
* **Pokrytí:** US-11, AK-6, AK-7, AK-8
* **Typ testu:** Negativní / Hraniční
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený zákazník se nachází na objednávkovém formuláři volného běhu kurzu, na který ještě není zapsán.
* **Testovací data:**
  - Platný telefon: `777123456`, platné IČO: `25596641`.
* **Kroky:**
  1. Vyplňte platný telefon a platné IČO.
  2. Proveďte rychlý dvojklik (double-click) na tlačítko „Potvrdit nezávaznou registraci“.
  3. Po dokončení přesměrování do „Moje kurzy“ stiskněte v prohlížeči tlačítko „Zpět“ (případně obnovte stránku `F5`) a pokuste se formulář odeslat znovu.
* **Očekávaný výsledek:**
  - Vznikne právě jeden zápis zákazníka na daný běh kurzu (obsazenost vzroste pouze o 1, v „Moje kurzy“ není duplicita) a nedojde k chybě serveru (HTTP 500).
  - Opakované odeslání po návratu tlačítkem Zpět je systémem korektně odmítnuto s informací o již existujícím zápisu.

#### `TC-96-ENR`: Souběžný zápis dvou zákazníků na poslední volné místo běhu (Race Condition)
* **Pokrytí:** US-11, AK-6, AK-7
* **Typ testu:** Hraniční / Souběh
* **Priorita:** P2
* **Předpoklady:**
  - Existuje běh kurzu s přesně jedním posledním volným místem `(N-1)/N` (např. `11/12`).
  - Dva různí přihlášení zákazníci (Zákazník A a Zákazník B) mají současně otevřený objednávkový formulář tohoto běhu.
* **Testovací data:**
  - Zákazník A: platný telefon `777111222`, IČO `25596641`.
  - Zákazník B: platný telefon `777333444`, IČO `27082440`.
* **Kroky:**
  1. V obou sezeních vyplňte platné údaje pro zápis na stejný běh kurzu s obsazeností `11/12`.
  2. Odešlete oba registrační formuláře současně.
  3. Zkontrolujte výslednou zprávu u obou zákazníků a výslednou obsazenost běhu na detailu kurzu.
* **Očekávaný výsledek:**
  - Úspěšně je zapsán právě jeden ze zákazníků a obsazenost běhu dosáhne přesně `12/12` (backend atomicky hlídá kapacitu a nikdy ji nepřekročí).
  - Druhý zákazník obdrží srozumitelnou chybovou hlášku, že kapacita běhu byla již naplněna, a není zapsán.

#### `TC-97-ENR`: Izolace dat zapsaných kurzů mezi různými zákazníky
* **Pokrytí:** US-12, AK-1, AK-2
* **Typ testu:** Bezpečnostní / Negativní
* **Priorita:** P2
* **Předpoklady:**
  - Zákazník A je zapsán pouze na Kurz 1; Zákazník B je zapsán pouze na Kurz 2.
* **Testovací data:**
  - Účet Zákazníka A (zapsán Kurz 1) a účet Zákazníka B (zapsán Kurz 2).
* **Kroky:**
  1. Přihlaste se jako Zákazník A a otevřete sekci „Moje kurzy“ (`/my-courses`).
  2. Ověřte seznam zobrazených kurzů a porovnejte jej se zápisy Zákazníka B.
* **Očekávaný výsledek:**
  - Zákazník A vidí v sekci „Moje kurzy“ výhradně svůj zapsaný Kurz 1.
  - Kurz 2 (patřící Zákazníkovi B) se v přehledu Zákazníka A nezobrazuje.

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
* **Poznámka / Defekt:** Aplikace v testovacím prostředí odesílá formulář termínu bez klientské validace povinných polí (evidovaný defekt aplikace; automatizovaný test na defektu padá asercí).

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

#### `TC-98-LEC`: Hraniční délky, prázdné vstupy a limity kapacity/ceny kurzu
* **Pokrytí:** US-13, AK-2, AK-3
* **Typ testu:** Hraniční (BVA) / Validační
* **Priorita:** P2
* **Předpoklady:**
  - Uživatel je přihlášen v roli Lektor a nachází se na formuláři vytvoření kurzu (`/lektor/novy-kurz`).
* **Testovací data:**
  - Scénář A (prázdné a mezery): Název `""` a `"   "`, Popis `""` a `"   "`, Kapacita `""`, Cena `""`.
  - Scénář B (BVA kapacity): `0` (neplatné), `1` (platné minimum), `10.5` (desetinné – neplatné).
  - Scénář C (BVA ceny): `-1` (záporná – neplatné), `0` (kurz zdarma – platné), `1499.50` (desetinná).
  - Scénář D (extrémní délka): Název s `max + 1` (256+ znaků), Popis s `max + 1` (10 000 znaků).
* **Kroky:**
  1. Odešlete prázdný formulář a poté formulář s názvem a popisem tvořeným pouze mezerami (`"   "`).
  2. Vyplňte platný název a popis, do kapacity zadejte postupně `0` a `10.5`, do ceny `-1` a odešlete formulář.
  3. Zadejte extrémně dlouhý název a popis (`max + 1`) s platnou kapacitou `1` a cenou `0` a odešlete formulář.
* **Očekávaný výsledek:**
  - Prázdná pole i řetězce složené pouze z mezer jsou odmítnuty se srozumitelnou validační hláškou u příslušných polí.
  - Kapacita `0`, desetinná kapacita `10.5` a záporná cena `-1` jsou odmítnuty validační chybou.
  - Extrémně dlouhé texty (`max + 1`) nezpůsobí chybu serveru (`500`), tiché oříznutí ani rozbití layoutu UI; systém zobrazí validační chybu délky.

#### `TC-99-LEC`: Hraniční tolerance poměru stran 16:9 a neplatný formát/velikost obrázku
* **Pokrytí:** US-13, AK-4, AK-5
* **Typ testu:** Hraniční (BVA) / Negativní
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený lektor je na formuláři vytvoření kurzu (`/lektor/novy-kurz`); povolené formáty jsou JPG/PNG/WebP a obrázek je volitelný.
* **Testovací data:**
  - Neobrazový soubor: `dokument.pdf` / `test.txt` / `xss.svg`.
  - Obrázek těsně mimo 5 % toleranci 16:9: např. `1920x1150` (poměr ~1,67, odchylka > 5 %).
  - Obrázek těsně uvnitř 5 % tolerance 16:9: např. `1920x1120` (poměr ~1,71, odchylka < 5 %).
  - Nadměrný soubor: platný 16:9 obrázek překračující maximální povolenou velikost.
* **Kroky:**
  1. Vyplňte všechna povinná textová a číselná pole kurzu.
  2. Pokuste se nahrát neobrazový soubor (`dokument.pdf` / `xss.svg`) a následně nadměrný soubor a odešlete formulář.
  3. Nahrajte obrázek těsně mimo 5 % toleranci (`1920x1150`) a odešlete formulář.
  4. Nahrajte obrázek těsně uvnitř 5 % tolerance (`1920x1120`) a odešlete formulář.
* **Očekávaný výsledek:**
  - Neobrazové a nadměrné soubory jsou odmítnuty s jasnou validační hláškou (bez chyby `500`).
  - Obrázek těsně mimo 5 % toleranci je odmítnut s výzvou k výběru formátu přibližně 16:9.
  - Obrázek v rámci povolené 5 % tolerance je přijat a kurz je úspěšně uložen.

#### `TC-100-LEC`: Duplicitní odeslání formuláře kurzu při rychlém dvojkliku a návratu Zpět
* **Pokrytí:** US-13, AK-2, AK-6
* **Typ testu:** Negativní / Idempotence
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený lektor je na formuláři vytvoření kurzu (`/lektor/novy-kurz`).
* **Testovací data:**
  - Unikátní název kurzu: `Playwright Idempotence Test`, Popis: `Popis kurzu`, Kapacita: `10`, Cena: `5000`, Obrázek: `preview_16_9.jpg`.
* **Kroky:**
  1. Vyplňte formulář testovacími daty a proveďte rychlý dvojklik na tlačítko „Vytvořit kurz“.
  2. Po přesměrování do katalogu spočítejte výskyty kurzu `Playwright Idempotence Test`.
  3. Klikněte na tlačítko prohlížeče „Zpět“ a zkontrolujte stav formuláře a ochranu proti nechtěnému znovuposlání.
* **Očekávaný výsledek:**
  - Rychlý dvojklik nevytvoří duplicitní záznamy téhož kurzu v katalogu a nezpůsobí chybu serveru (`500`).
  - V katalogu je zobrazen právě jeden nově založený kurz `Playwright Idempotence Test`.

#### `TC-101-LEC`: Sanitizace speciálních znaků, trimming mezer a XSS v názvu a popisu kurzu
* **Pokrytí:** US-13, AK-2, AK-6
* **Typ testu:** Bezpečnostní / Validační
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený lektor je na formuláři vytvoření kurzu (`/lektor/novy-kurz`).
* **Testovací data:**
  - Název: `  Kurz "QA & AI" <script>alert(1)</script>  `.
  - Popis: `  Popis s diakritikou ěščřžýáíé a <b>tagem</b>  `.
  - Kapacita: `12`, Cena: `9900`, Obrázek: `preview_16_9.jpg`.
* **Kroky:**
  1. Vyplňte formulář testovacími daty obsahujícími úvodní/koncové mezery, diakritiku, uvozovky a HTML/script tagy.
  2. Odešlete formulář a přejděte na katalog kurzů i na detail nově vytvořeného kurzu.
* **Očekávaný výsledek:**
  - Pokud systém vstup uloží, nesmí dojít ke spuštění vloženého JavaScriptu (`alert(1)`) ani k rozbití HTML struktury (znaky jsou buď odmítnuty validací, nebo bezpečně escapovány).
  - Úvodní a koncové mezery jsou oříznuty (`trim`) a česká diakritika se zobrazuje korektně.

#### `TC-102-LEC`: Neplatné formáty a logika dat a času při vypsání běhu kurzu
* **Pokrytí:** US-14, AK-2, AK-3
* **Typ testu:** Validační / Hraniční (BVA)
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený lektor otevřel formulář vypsání nového termínu existujícího kurzu (`/courses/:id/create-iteration`).
* **Testovací data:**
  - Scénář A (konec před začátkem): Začátek `20.12.2026`, Konec `01.12.2026`, Den `Úterý`, Čas `18:00`, Místo `Online`.
  - Scénář B (neplatný formát data/času): Začátek `31.02.2026` / `abc`, Čas `25:99`.
  - Scénář C (hraniční – jednodenní běh): Začátek `15.12.2026`, Konec `15.12.2026`, Den `Úterý`, Čas `09:00`, Místo `Praha`.
* **Kroky:**
  1. Vyplňte formulář daty ze Scénáře A (`datum_konec < datum_zacatek`) a klikněte na „Přidat iteraci“.
  2. Vyplňte neplatné datum/čas ze Scénáře B a klikněte na „Přidat iteraci“.
  3. Vyplňte hraniční jednodenní běh ze Scénáře C (`datum_konec == datum_zacatek`) a klikněte na „Přidat iteraci“.
* **Očekávaný výsledek:**
  - Ve Scénáři A a B formulář nepovolí uložení a zobrazí srozumitelnou validační chybu u chybného pole data/času.
  - Ve Scénáři C (jednodenní běh) se termín korektně uloží a zobrazí na detailu kurzu.

#### `TC-103-LEC`: Hraniční délky, mezery a XSS sanitizace pole místo/forma výuky
* **Pokrytí:** US-14, AK-2, AK-3, AK-5
* **Typ testu:** Hraniční (BVA) / Validační
* **Priorita:** P3
* **Předpoklady:**
  - Přihlášený lektor je na formuláři vypsání nového termínu (`/courses/:id/create-iteration`).
* **Testovací data:**
  - Scénář A (mezery): Místo `"   "` (ostatní pole platná).
  - Scénář B (extrémní délka): Místo o délce `max + 1` (256+ znaků).
  - Scénář C (speciální znaky/XSS): Místo `  Učebna "A" <script>alert(1)</script>  `.
* **Kroky:**
  1. Zadejte do pole Místo pouze mezery (`"   "`) a odešlete formulář.
  2. Zadejte text o délce `max + 1` (256+ znaků) a odešlete formulář.
  3. Zadejte text se speciálními znaky a HTML tagem ze Scénáře C, odešlete formulář a zkontrolujte zobrazení na detailu kurzu.
* **Očekávaný výsledek:**
  - Hodnota složená pouze z mezer je odmítnuta jako prázdné povinné pole.
  - Nadměrně dlouhý text nezpůsobí chybu `500` ani rozbití layoutu detailu kurzu (zobrazí se validační chyba délky).
  - Speciální znaky a HTML tagy se na detailu kurzu nevykonají jako skript (odmítnutí nebo bezpečné escapování) a okrajové mezery jsou oříznuty.

#### `TC-104-LEC`: Duplicitní vypsání běhu kurzu (dvojklik, reload, shodný termín)
* **Pokrytí:** US-14, AK-4, AK-5
* **Typ testu:** Negativní / Idempotence
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený lektor je na formuláři vypsání nového termínu existujícího kurzu (`/courses/:id/create-iteration`).
* **Testovací data:**
  - Datum začátku: `10.01.2027`, Datum konce: `31.01.2027`, Den: `Pondělí`, Čas: `17:00`, Místo: `Online (Meet)`.
* **Kroky:**
  1. Vyplňte všechna pole testovacími daty a proveďte rychlý dvojklik na tlačítko „Přidat iteraci“.
  2. Na detailu kurzu ověřte počet nově přidaných běhů pro termín `10.01.2027–31.01.2027`.
  3. Přejděte zpět tlačítkem prohlížeče (nebo znovu otevřete formulář) a pokuste se odeslat formulář se zcela totožnými údaji.
* **Očekávaný výsledek:**
  - Rychlý dvojklik nevytvoří dva duplicitní běhy (na detailu kurzu přibude právě jeden běh) a nezpůsobí chybu serveru (`500`).
  - Opakované odeslání shodného termínu je ošetřeno bez vzniku nechtěné duplicity a s jasnou zpětnou vazbou.

#### `TC-105-LEC`: Neplatné/neexistující ID běhu a bezpečné zobrazení speciálních znaků v tabulce
* **Pokrytí:** US-15, AK-1, AK-2
* **Typ testu:** Negativní / Bezpečnostní
* **Priorita:** P3
* **Předpoklady:**
  - Uživatel je přihlášen v roli Lektor.
  - Existuje běh kurzu se zapsaným studentem, jehož jméno obsahuje diakritiku a speciální znaky (např. `Jan "Tester" <img src=x>`).
* **Testovací data:**
  - Neexistující ID: `/lektor/beh/999999/ucastnici`, nečíselné ID: `/lektor/beh/abc/ucastnici`.
* **Kroky:**
  1. Jako přihlášený lektor otevřete přímo URL s neexistujícím ID (`999999`) a následně s nečíselným ID (`abc`).
  2. Otevřete seznam účastníků platného běhu se studentem obsahujícím speciální znaky ve jméně.
* **Očekávaný výsledek:**
  - Při neexistujícím ani nečíselném ID běhu aplikace nespadne do technické chyby `500` a zobrazí srozumitelnou stránku 404 / chybový stav.
  - V tabulce účastníků jsou speciální znaky a HTML tagy bezpečně escapovány jako prostý text (nedojde k XSS ani k rozpadu tabulky).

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

#### `TC-106-PRF`: Hraniční dlouhé jméno a escapování speciálních/HTML znaků v uvítání na `/home`
* **Pokrytí:** US-16, AK-1, AK-2
* **Typ testu:** Hraniční (BVA) / Bezpečnostní
* **Priorita:** P2
* **Předpoklady:**
  - Existuje uživatelský účet s dlouhým jménem obsahujícím českou diakritiku, uvozovky a HTML tagy.
* **Testovací data:**
  - Uživatelské jméno: `Řehoř "Tester" <b>VelmiDlouhéPříjmeníProOvěřeníLayoutuNástěnky</b>` (příp. jméno na horní hranici povolené délky).
* **Kroky:**
  1. Přihlaste se účtem s dlouhým jménem a speciálními/HTML znaky a vyčkejte na přesměrování na `/home`.
  2. Zkontrolujte vykreslení uvítací zprávy, rozložení stránky a navigaci „Domů“.
* **Očekávaný výsledek:**
  - Dlouhé jméno s diakritikou se v uvítání zobrazí čitelně bez horizontálního přetečení nebo rozpadu layoutu.
  - HTML tagy a speciální znaky ve jménu jsou bezpečně escapovány jako prostý text (nedojde k XSS ani k nechtěnému formátování DOM).

#### `TC-107-PRF`: Vymazání nepovinných polí (IČO, telefon) a uložení beze změny vlastního e-mailu
* **Pokrytí:** US-17, AK-2, AK-3, AK-6
* **Typ testu:** Hraniční / Pozitivní
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený uživatel má v profilu dříve uložené platné IČO i telefon a nachází se na `/profil` (`/profile`).
* **Testovací data:**
  - Jméno: `Jan Novák`, E-mail: stávající vlastní e-mail uživatele (beze změny), IČO: `""`, Telefon: `""`.
* **Kroky:**
  1. Na stránce profilu ponechte stávající vlastní e-mail beze změny a vymažte obsah polí „IČO“ a „Telefon“.
  2. Klikněte na „Uložit profil“.
  3. Po přesměrování na `/home` se vraťte do `/profil` a zkontrolujte uložené hodnoty.
* **Očekávaný výsledek:**
  - Systém nevyhodnotí uživatelův vlastní nezměněný e-mail jako „již obsazený“.
  - Profil se úspěšně uloží s prázdným IČO i telefonem, zobrazí se potvrzení a po návratu do profilu jsou obě pole prázdná.

#### `TC-108-PRF`: Hraniční délky a pouze mezery v polích uživatelského profilu
* **Pokrytí:** US-17, AK-2, AK-4, AK-5
* **Typ testu:** Hraniční (BVA) / Validační
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený uživatel je na stránce úpravy profilu `/profil` (`/profile`).
* **Testovací data:**
  - Scénář A (pouze mezery): Jméno `"   "`, E-mail `"   "`, IČO `"   "`, Telefon `"   "`.
  - Scénář B (BVA IČO): 7 číslic (`2559664`), 9 číslic (`255966410`), platné 8místné s úvodní nulou (`00216208`).
  - Scénář C (BVA telefon): 8 číslic (`77712345` – `min - 1`), 9 číslic (`777123456` – `min`), extrémně dlouhé číslo (`max + 1`, 30 číslic).
  - Scénář D (BVA jméno/e-mail): extrémně dlouhé jméno (`max + 1`, 256+ znaků).
* **Kroky:**
  1. Zadejte do polí Jméno a E-mail pouze mezery (`"   "`) a klikněte na „Uložit profil“.
  2. Obnovte platné jméno a e-mail; otestujte hraniční délky IČO (7 a 9 číslic) a telefonu (8 číslic a 30 číslic) a odešlete formulář.
  3. Zadejte extrémně dlouhé jméno (`max + 1`, 256+ znaků) a odešlete formulář.
* **Očekávaný výsledek:**
  - Pole Jméno a E-mail obsahující pouze mezery jsou odmítnuta jako prázdná povinná pole.
  - Neplatné délky IČO (7/9 číslic) a telefonu (8 číslic, nadměrná délka) jsou odmítnuty validační chybou u konkrétního pole.
  - Extrémně dlouhé jméno nezpůsobí chybu `500`, tiché oříznutí ani rozbití layoutu; platný 9místný telefon a IČO `00216208` projdou validací.

#### `TC-109-PRF`: Neplatné formáty e-mailu/telefonu/IČO, trimming a XSS v poli jména
* **Pokrytí:** US-17, AK-2, AK-4, AK-5
* **Typ testu:** Validační / Bezpečnostní
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený uživatel je na stránce úpravy profilu `/profil` (`/profile`).
* **Testovací data:**
  - Neplatné e-maily: `jan@`, `jan novak@example.com`, `@example.com`.
  - Neplatný telefon: `+420 ABC 123 456` (obsahuje písmena); nečíselné IČO: `ABCDEFGH`.
  - Sanitizace/trimming: Jméno `  Jan "Novák" <script>alert(1)</script>  `, E-mail `  platny.novy@example.com  `.
* **Kroky:**
  1. Postupně zadejte neplatné formáty e-mailu, telefon s písmeny a nečíselné IČO a pokuste se profil uložit.
  2. Zadejte jméno s okrajovými mezerami a HTML/script tagem a e-mail s okrajovými mezerami; uložte profil a zkontrolujte zobrazení na `/home` i po návratu do `/profil`.
* **Očekávaný výsledek:**
  - Neplatné formáty e-mailu, telefonu s písmeny a nečíselného IČO formulář odmítne a jasně označí chybná pole.
  - Okrajové mezery jsou oříznuty (`trim`) a HTML/script tag ve jménu se nikdy nespustí (odmítnutí validací nebo bezpečné escapování).

#### `TC-110-PRF`: Duplicitní uložení profilu (dvojklik, Zpět) a obsazený e-mail v jiném case
* **Pokrytí:** US-17, AK-2, AK-6
* **Typ testu:** Negativní / Idempotence
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený uživatel je na `/profil` (`/profile`).
  - V systému existuje jiný uživatel s e-mailem `druhy@example.com`.
* **Testovací data:**
  - Obsazený e-mail v jiném case: `DRUHY@EXAMPLE.COM`.
  - Platná změna jména: `Jan Novák Updated`.
* **Kroky:**
  1. Změňte e-mail v profilu na `DRUHY@EXAMPLE.COM` a klikněte na „Uložit profil“.
  2. Obnovte vlastní platný e-mail, změňte jméno na `Jan Novák Updated` a proveďte rychlý dvojklik na tlačítko „Uložit profil“.
  3. Po přesměrování na `/home` klikněte na „Zpět“ v prohlížeči a odešlete formulář znovu.
* **Očekávaný výsledek:**
  - Změna e-mailu na `DRUHY@EXAMPLE.COM` je zamítnuta s chybovou zprávou o obsazeném e-mailu (case-insensitive unikátnost).
  - Rychlý dvojklik ani opakované odeslání po návratu „Zpět“ nezpůsobí chybu serveru (`500`) ani nekonzistenci dat v profilu.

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

#### `TC-111-SEC`: Odmítnutí privátní operace po ukončení sezení v jiné záložce (souběh sezení)
* **Pokrytí:** US-18, AK-2, AK-6
* **Typ testu:** Bezpečnostní / Negativní
* **Priorita:** P1
* **Předpoklady:**
  - Uživatel v roli Zákazník je přihlášen a má otevřenou aplikaci ve dvou záložkách prohlížeče (Záložka A: `/profile`, Záložka B: `/home`).
* **Testovací data:**
  - Účet zákazníka s platným sezením; nový telefon v profilu: `+420 777 555 444`.
* **Kroky:**
  1. V Záložce A otevřete stránku úpravy profilu (`/profile`) a upravte pole telefonu na `+420 777 555 444` (formulář zatím neodesílejte).
  2. V Záložce B klikněte v horní navigaci na tlačítko „Odhlásit se“ a vyčkejte na dokončení odhlášení.
  3. Přepněte zpět do Záložky A a klikněte na tlačítko „Uložit profil“.
  4. Ověřte odpověď serveru, chování UI a následně po novém přihlášení ověřte, zda se telefon v profilu nezměnil.
* **Očekávaný výsledek:**
  - Neautentizovaný požadavek ze Záložky A je serverem odmítnut (HTTP 401/403 nebo přesměrování na katalog kurzů).
  - Privátní operace aktualizace profilu se neprovede a data účtu zůstanou nezměněna.
  - Aplikace nezobrazí falešné potvrzení úspěšného uložení.

#### `TC-112-SEC`: Odolnost RBAC guardů vůči neplatným/dlouhým URL parametrům a zákaz servisních endpointů pro lektora
* **Pokrytí:** US-18, AK-7, AK-8
* **Typ testu:** Bezpečnostní / Hraniční (BVA)
* **Priorita:** P1
* **Předpoklady:**
  - Uživatel je přihlášen v roli Lektor.
* **Testovací data:**
  - Extrémně dlouhý resetovací token v URL: `/password-reset/` + řetězec o délce 512 znaků.
  - Token se speciálními znaky: `/password-reset/..%2F..%2Fadmin` a `/password-reset/<script>alert(1)</script>`.
  - Servisní endpointy: `/migrate`, `/clear-cache`, `/optimize-clear`.
* **Kroky:**
  1. Jako přihlášený uživatel otevřete URL `/password-reset/` s 512znakým tokenem a následně se speciálními znaky.
  2. Ověřte přesměrování a stav přihlášení v navigaci.
  3. Jako přihlášený Lektor odešlete `GET` i `POST` požadavky na servisní a údržbové endpointy aplikace.
* **Očekávaný výsledek:**
  - Přihlášený uživatel je i u extrémně dlouhého nebo speciálními znaky naplněného parametru `:token` bezpečně přesměrován na `/home` bez chyby serveru (HTTP 500).
  - Požadavky Lektora na servisní/údržbové endpointy jsou odmítnuty (HTTP 401/403 nebo 404, nikdy 200/500) bez provedení údržbové akce a bez výpisu technické diagnostiky.

#### `TC-113-SEC`: Odmítnutí znovupoužitého (zastaralého) CSRF tokenu po regeneraci sezení
* **Pokrytí:** US-19, AK-1, AK-2, AK-3
* **Typ testu:** Bezpečnostní / Negativní
* **Priorita:** P1
* **Předpoklady:**
  - Přihlášený uživatel v roli Zákazník má otevřený formulář úpravy profilu (`/profile`).
* **Testovací data:**
  - Zachycený CSRF token `TOKEN_OLD` z předchozího sezení.
* **Kroky:**
  1. Zaznamenejte si platný CSRF token (`TOKEN_OLD`) z aktuálního sezení na stránce `/profile`.
  2. Odhlaste se z aplikace a znovu se přihlaste (čímž dojde k regeneraci sezení).
  3. Odešlete stavový požadavek aktualizace profilu (nebo odhlášení) s podvrženým zastaralým tokenem `TOKEN_OLD` z předchozího sezení.
* **Očekávaný výsledek:**
  - Po přihlášení a odhlášení bylo sezení regenerováno a starý CSRF token `TOKEN_OLD` je neplatný.
  - Server požadavek se zastaralým tokenem neprodleně odmítne (HTTP 419 nebo 403, nikoli 500) a změnu neuloží.

#### `TC-114-SEC`: Odmítnutí prázdného, extrémně dlouhého a malformovaného CSRF tokenu
* **Pokrytí:** US-19, AK-2
* **Typ testu:** Bezpečnostní / Hraniční (BVA)
* **Priorita:** P2
* **Předpoklady:**
  - Uživatel je přihlášen a má připravený stavový formulářový požadavek (např. uložení profilu).
* **Testovací data:**
  - Prázdný token: `""` a pouze mezery: `"   "`.
  - Extrémně dlouhý token: 4096 znaků (`"A"` × 4096).
  - Malformovaný token se speciálními znaky / HTML: `<script>alert(1)</script>"';--`.
* **Kroky:**
  1. Odešlete stavový formulářový požadavek s prázdným CSRF tokenem `""` a poté s tokenem složeným pouze z mezer `"   "`.
  2. Odešlete tentýž požadavek s CSRF tokenem o délce 4096 znaků.
  3. Odešlete tentýž požadavek s malformovaným tokenem `<script>alert(1)</script>"';--`.
* **Očekávaný výsledek:**
  - Všechny čtyři požadavky jsou serverem neprodleně odmítnuty stavovým kódem HTTP 419 nebo 403.
  - Server nespadne do chyby HTTP 500, nezapíše data a nezrcadlí obsah podvrženého tokenu v odpovědi.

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

#### `TC-115-NAV`: Souběžná navigace mezi datovými stránkami během načítání (race condition u „Loading…“)
* **Pokrytí:** US-22, AK-1, AK-2
* **Typ testu:** Hraniční / Negativní
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený zákazník; v prohlížeči je nastaveno zpomalení `GET` požadavků (např. 1,5 s pro `/courses` a 0,5 s pro `/profile`).
* **Testovací data:**
  - Datové stránky: `/courses`, `/my-courses`, `/profile`.
* **Kroky:**
  1. Klikněte v navigaci na „Kurzy“ (`/courses`) a ověřte zobrazení indikátoru „Loading…“.
  2. Ještě před dokončením načítání katalogu klikněte rychle v navigaci na „Moje kurzy“ (`/my-courses`) a vzápětí na „Profil“ (`/profile`).
  3. Vyčkejte na dokončení všech síťových požadavků a zkontrolujte zobrazený obsah i přítomnost indikátoru „Loading…“.
* **Očekávaný výsledek:**
  - Po dokončení načítání cílové stránky `/profile` indikátor „Loading…“ zcela zmizí a nezůstane zaseknutý.
  - Stránka zobrazuje výhradně obsah profilu (nedojde k přepsání obsahu opožděnou odpovědí z `/courses`).

#### `TC-116-NAV`: Ošetření extrémně dlouhé a mezerové neexistující URL cesty (404 – BVA)
* **Pokrytí:** US-23, AK-1, AK-2
* **Typ testu:** Hraniční (BVA) / Negativní
* **Priorita:** P3
* **Předpoklady:**
  - Aplikace běží; test se provádí jako nepřihlášený návštěvník.
* **Testovací data:**
  - Extrémně dlouhá cesta: `/` + 1000 znaků (`a` opakováno 1000×).
  - Cesta ze samých enkódovaných mezer: `/%20%20%20`.
* **Kroky:**
  1. Zadejte do adresního řádku URL složenou z enkódovaných mezer `/%20%20%20` a vyčkejte na načtení.
  2. Zadejte do adresního řádku extrémně dlouhou neexistující URL cestu o délce 1000 znaků.
  3. Zkontrolujte zobrazení stránky 404, celistvost layoutu (bez horizontálního přetečení) a klikněte na odkaz pro návrat do katalogu.
* **Očekávaný výsledek:**
  - V obou případech aplikace nezobrazí prázdnou obrazovku ani chybu serveru HTTP 500, ale korektní stránku 404.
  - Layout stránky není rozbitý a návratový odkaz spolehlivě přesměruje zpět do katalogu kurzů / na hlavní rozcestník.

#### `TC-117-NAV`: Neplatný formát ID v URL a speciální znaky / XSS payload v neexistující adrese
* **Pokrytí:** US-23, AK-1, AK-2
* **Typ testu:** Negativní / Bezpečnostní
* **Priorita:** P2
* **Předpoklady:**
  - Aplikace běží; test se provádí pro nepřihlášeného návštěvníka.
* **Testovací data:**
  - Neplatné formáty ID: `/courses/abc`, `/courses/-1`, `/courses/0`.
  - Speciální znaky a XSS pokus v URL: `/%3Cscript%3Ealert(1)%3C/script%3E`, `/kurzy/%22%3E%3Cimg%20src=x%20onerror=alert(1)%3E`.
* **Kroky:**
  1. Otevřete postupně adresy `/courses/abc`, `/courses/-1` a `/courses/0` a ověřte reakci aplikace.
  2. Otevřete adresy s enkódovaným XSS payloadem `/%3Cscript%3Ealert(1)%3C/script%3E` a `/kurzy/%22%3E%3Cimg%20src=x%20onerror=alert(1)%3E`.
  3. Ověřte, že nedošlo ke spuštění skriptu, zkontrolujte zobrazení stránky 404 a klikněte na návratový odkaz.
* **Očekávaný výsledek:**
  - Aplikace zobrazí srozumitelnou stránku 404 (nikoli prázdnou stránku ani HTTP 500) s funkčním návratovým odkazem.
  - Žádný vložený JavaScript ani HTML tag z URL se nevykoná ani nevykreslí jako aktivní DOM prvek (ochrana proti reflected XSS).

#### `TC-118-NAV`: Opakované přepínání (dvojklik) mobilního menu a automatické zavření po navigaci
* **Pokrytí:** US-24, AK-1, AK-2
* **Typ testu:** Hraniční / Funkční
* **Priorita:** P3
* **Předpoklady:**
  - Přihlášený zákazník v mobilním rozlišení `375×667` px (pod breakpointem `768px`).
* **Testovací data:**
  - Viewport `375×667` px; cílové sekce: `/my-courses`, `/profile`.
* **Kroky:**
  1. V mobilním zobrazení rychle dvakrát po sobě klikněte na tlačítko pro otevření mobilního menu (dvojklik) a ověřte konzistentní stav menu (otevřeno/zavřeno bez zablokování).
  2. Otevřete mobilní menu a klikněte na položku „Moje kurzy“.
  3. Ověřte přechod na `/my-courses` a zkontrolujte, zda se mobilní menu automaticky zavřelo a nepřekrývá obsah stránky.
* **Očekávaný výsledek:**
  - Rychlý dvojklik na ovládací prvek mobilního menu nezasekne rozhraní ani nerozbije přepínání.
  - Po kliknutí na položku navigace přejde uživatel na cílovou stránku a rozbalovací menu se automaticky zavře, aby neblokovalo obsah.

#### `TC-119-NAV`: Zotavení a opakované odeslání formuláře po chybě serveru (retry se zachováním dat)
* **Pokrytí:** US-25, AK-1, AK-2, AK-3
* **Typ testu:** Negativní / Funkční
* **Priorita:** P1
* **Předpoklady:**
  - Přihlášený zákazník na formuláři úpravy profilu (`/profile`); k dispozici simulace selhání a následného úspěchu `POST`/`PUT` požadavku.
* **Testovací data:**
  - Nové jméno: `Jan Novák Upravený`, telefon: `+420 777 111 222`.
  - 1. pokus: simulovaná chyba HTTP `500`; 2. pokus: standardní úspěšná odpověď serveru (`200`).
* **Kroky:**
  1. Vyplňte upravená data v profilu, nastavte pro 1. odeslání chybu HTTP `500` a klikněte na „Uložit profil“.
  2. Ověřte zobrazení srozumitelné chybové zprávy, setrvání na `/profile`, zachování vyplněných hodnot ve formuláři a aktivní stav odesílacího tlačítka.
  3. Zrušte simulaci chyby a odešlete formulář podruhé (retry).
  4. Vyčkejte na dokončení a zkontrolujte zobrazenou zpětnou vazbu a uložený stav profilu.
* **Očekávaný výsledek:**
  - Po 1. neúspěšném odeslání se zobrazí chybová zpráva, data zůstanou ve formuláři zachována a tlačítko odeslání nezůstane trvale zablokované.
  - Po 2. pokusu (retry) se formulář úspěšně uloží, původní chybová zpráva zmizí a zobrazí se jednotné potvrzení úspěchu přímo v rozhraní (bez nativního `window.alert()`).

#### `TC-120-NAV`: Ošetření nevalidní (non-JSON / prázdné) chybové odpovědi serveru
* **Pokrytí:** US-25, AK-1, AK-2
* **Typ testu:** Negativní / Hraniční
* **Priorita:** P2
* **Předpoklady:**
  - Přihlášený uživatel na formuláři `/profile` a na datové stránce `/courses`; nástroj pro zachycení a úpravu síťové odpovědi.
* **Testovací data:**
  - Simulovaná odpověď `502 Bad Gateway` s tělem `<html><body><h1>502 Bad Gateway</h1></body></html>` (`Content-Type: text/html`).
  - Simulovaná odpověď `500 Internal Server Error` s prázdným tělem `""`.
* **Kroky:**
  1. Nastavte pro `GET` požadavek na `/courses` návratovou odpověď HTTP `502` s HTML tělem (`text/html`) a otevřete katalog kurzů.
  2. Zkontrolujte chování rozhraní a konzoli prohlížeče (zda nedošlo k neošetřenému pádu parsování JSON).
  3. Na stránce `/profile` vyplňte platné změny, nastavte pro odeslání odpověď HTTP `500` s prázdným tělem `""` a formulář odešlete.
* **Očekávaný výsledek:**
  - Aplikace v obou případech zobrazí srozumitelnou obecnou chybovou zprávu v rozhraní (bez výpisu surového HTML či technického stack trace).
  - U formuláře `/profile` nedojde k falešnému potvrzení úspěchu ani tichému přesměrování a aplikace nespadne na neošetřené výjimce.
