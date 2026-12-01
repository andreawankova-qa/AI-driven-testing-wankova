# Analýza pokrytí User Stories (US-01 až US-26) katalogem Test Cases (stav po doplnění)

Tento dokument představuje aktuální analýzu pokrytí specifikace požadavků [docs/požadavky_ust_podle_src.md](po%C5%BEadavky_ust_podle_src.md) (`US-01` až `US-26`) manuálním katalogem testovacích případů [docs/TEST_CASES.md](TEST_CASES.md) (`TC-01-AUTH` až `TC-72-NAV`) **po kompletním doplnění chybějících test casů a sjednocení číslování AK**.

---

## 1. Manažerské shrnutí pokrytí (stav po doplnění)

| Metrika | Hodnota | Poznámka |
| :--- | :---: | :--- |
| **Celkem User Stories** | **26** | `US-01` až `US-26` (7 funkčních modulů) |
| **Plně pokryté US v `TEST_CASES.md`** | **26 (100 %)** | Všechny `US-01` až `US-26` plně pokryty |
| **Částečně pokryté US v `TEST_CASES.md`** | **0** | Všechny dříve částečné US doplněny a opraveny |
| **Zcela nepokryté US v `TEST_CASES.md`** | **0** | Doplněn kompletní Modul 7 (`US-20` až `US-26`) |
| **Celkem Test Cases v `TEST_CASES.md`** | **72** | `TC-01-AUTH` až `TC-72-NAV` (původně 48 TC, +24 nových TC, 9 upravených TC) |

### Shrnutí provedených doplnění a oprav v `docs/TEST_CASES.md`
1. **Doplněn kompletní Modul 7 (`US-20` až `US-26`):** Přidáno 14 nových test casů (`TC-59-NAV` až `TC-72-NAV`) pokrývajících externí odkaz Kitner, odkazy z přihlašovací stránky, indikátor načítání (*Loading…*), stránku 404, mobilní navigaci, zpětnou vazbu při chybách serveru i titulek záložky prohlížeče.
2. **Doplněno 10 nových TC pro chybějící AK v Modulech 1–6 (`TC-49-AUTH` až `TC-58-SEC`):**
   - `TC-49-AUTH` (`US-01 AK-9`) – vymazání validačních chyb při přechodu z `/login` na `/register`
   - `TC-50-AUTH` (`US-02 AK-8`) – přetrvání přihlášení po obnovení stránky (F5 / reload)
   - `TC-51-AUTH` (`US-02 AK-9`) – vymazání validačních chyb při přechodu z `/register` na `/login`
   - `TC-52-ENR` (`US-11 AK-6`) – odmítnutí duplicitního zápisu na tentýž běh kurzu
   - `TC-53-ENR` (`US-12 AK-1`) – zamezení přístupu lektora k sekci *Moje kurzy*
   - `TC-54-ENR` (`US-12 AK-4`) – zobrazení všech zapsaných běhů téhož kurzu v *Moje kurzy*
   - `TC-55-LEC` (`US-15 AK-4`) – prázdný stav seznamu účastníků (0 zapsaných studentů)
   - `TC-56-PRF` (`US-17 AK-2`) – validace povinnosti jména/e-mailu a neplatného formátu e-mailu v profilu
   - `TC-57-SEC` (`US-18 AK-7`) – přesměrování již přihlášeného uživatele z auth stránek (`/login`, `/register`, `/forgot-password`, `/password-reset/:token`) na `/home`
   - `TC-58-SEC` (`US-18 AK-8`) – zabezpečení servisních/údržbových funkcí (migrace, cache) před neautorizovaným přístupem
3. **Opraveno a rozšířeno 9 existujících TC:** `TC-01-AUTH` (odkazy na přihlášení/obnovu hesla), `TC-04-AUTH` (krátké heslo < 8 znaků), `TC-05-AUTH` (zamítnutí duplicitní registrace v jiném case), `TC-16-AUTH` (krátké heslo při resetu), `TC-27-ENR` (oprava AK na `AK-1, AK-5, AK-7, AK-8`), `TC-31-ENR` (oprava AK na `AK-1, AK-2, AK-5..AK-10` + kontrola názvu, popisu a ceny), `TC-48-ENR` (oprava AK na `AK-1, AK-3` + ověření informačního textu prázdného stavu), `TC-38-LEC` (oprava AK na `AK-5` + rozšíření o nepřihlášeného návštěvníka), `TC-43-SEC` (oprava AK na `AK-1, AK-2, AK-6` + přidání zápisových a lektorských URL).

---

## 2. Detailní matice pokrytí podle User Stories (US-01 až US-26)

> **Legenda stavů pokrytí:**
> - **Pokryto** – AK má v `docs/TEST_CASES.md` odpovídající test case včetně kroků a očekávaného výsledku.
> - **Částečně** – TC existuje, ale nepokrývá celé AK (např. chybí konkrétní krok, negativní varianta nebo role).
> - **Nepokryto** – pro dané AK / US v `docs/TEST_CASES.md` neexistuje žádný test case.

### Modul 1: Autentizace a správa uživatelského sezení (`US-01` až `US-07`)

| US / Akceptační kritérium | Test Case v `TEST_CASES.md` | Popis pokrytí | Stav |
| :--- | :--- | :--- | :--- |
| **US-01 / AK-1:** Pole formuláře (jméno, e-mail, heslo, potvrzení hesla) | `TC-01-AUTH` | Vyplnění všech 4 polí formuláře. | Pokryto |
| **US-01 / AK-2:** Všechna formulářová pole jsou povinná | `TC-04-AUTH` | Odeslání prázdného formuláře a kontrola hlášení povinnosti polí. | Pokryto |
| **US-01 / AK-3:** Platný formát e-mailu a unikátnost v systému | `TC-02-AUTH`, `TC-04-AUTH` | Duplicitní e-mail (`TC-02-AUTH`) a neplatný formát (`TC-04-AUTH`). | Pokryto |
| **US-01 / AK-4:** Normalizace e-mailu (mezery, case-insensitive unikátnost) | `TC-05-AUTH` | Registrace s mezerami/velkými písmeny, následný login i zamítnutí duplicitní registrace v jiném case. | Pokryto |
| **US-01 / AK-5:** Bezpečnostní pravidla hesla (min. délka) a shoda s potvrzením | `TC-03-AUTH`, `TC-04-AUTH` | Neshoda hesel (`TC-03-AUTH`) i krátké heslo pod 8 znaků (`TC-04-AUTH`). | Pokryto |
| **US-01 / AK-6:** Setrvání na formuláři + chybové hlášky pod poli | `TC-02-AUTH`, `TC-03-AUTH`, `TC-04-AUTH` | Ověřeno u všech validačních a negativních scénářů registrace. | Pokryto |
| **US-01 / AK-7:** Role zákazníka, automatické přihlášení a přesměrování na domovskou stránku | `TC-01-AUTH` | Očekávaný výsledek pokrývá roli, auto-login, přesměrování i navigaci. | Pokryto |
| **US-01 / AK-8:** Odkaz na přihlášení a obnovu hesla na stránce registrace | `TC-01-AUTH` | V krocích i očekávaném výsledku ověřeny přímé odkazy na přihlášení a obnovu hesla. | Pokryto |
| **US-01 / AK-9:** Vymazání předchozích validačních chyb při přechodu z `/login` na `/register` | `TC-49-AUTH` | Vyvolání chyb na `/login`, přechod na `/register` a ověření vymazání chyb. | Pokryto |
| **US-02 / AK-1:** Pole pro e-mail a heslo | `TC-06-AUTH` | Přihlašovací formulář s poli e-mail a heslo. | Pokryto |
| **US-02 / AK-2:** Povinnost obou polí při prázdném formuláři | `TC-08-AUTH` | Odeslání prázdného přihlašovacího formuláře. | Pokryto |
| **US-02 / AK-3:** Case-insensitive e-mail a ořezání mezer | `TC-09-AUTH` | Přihlášení s `"  STUDENT@KITNER.CZ  "`. | Pokryto |
| **US-02 / AK-4:** Odmítnutí neexistujícího e-mailu / chybného hesla s jednotnou zprávou | `TC-07-AUTH` | Pokrývá oba scénáře (A: neexistující e-mail, B: chybné heslo) a jednotnou zprávu. | Pokryto |
| **US-02 / AK-5:** Přihlášení a přesměrování na domovskou stránku | `TC-06-AUTH` | Úspěšná autentizace a přesměrování. | Pokryto |
| **US-02 / AK-6:** Přizpůsobení horní navigace po přihlášení | `TC-06-AUTH` | Skrytí „Přihlásit se“, zobrazení privátních položek a „Odhlásit se“. | Pokryto |
| **US-02 / AK-7:** Přístupné ovládání klávesnicí (`Tab` + `Enter`) | `TC-10-AUTH` | Přechod fokusu `Tab` a odeslání přes `Enter`. | Pokryto |
| **US-02 / AK-8:** Přetrvání přihlášení po obnovení stránky (reload / F5) | `TC-50-AUTH` | Obnovení stránky na `/home` i v privátních sekcích se zachováním sezení a navigace. | Pokryto |
| **US-02 / AK-9:** Vymazání předchozích validačních chyb při přechodu z `/register` na `/login` | `TC-51-AUTH` | Vyvolání validačních chyb na `/register`, přechod na `/login` a ověření vymazání chyb. | Pokryto |
| **US-03 / AK-1 až AK-4:** Trvalé tlačítko odhlášení, zneplatnění sezení, přesměrování a blokace privátních sekcí | `TC-11-AUTH` | Kompletně pokrývá všechny 4 AK odhlášení. | Pokryto |
| **US-04 / AK-1, AK-4:** Formulář obnovy hesla + odeslání platné žádosti s potvrzením | `TC-12-AUTH` | Vyplnění platného e-mailu a ověření potvrzení. | Pokryto |
| **US-04 / AK-2, AK-3:** Povinnost pole a validace formátu e-mailu | `TC-13-AUTH` | Prázdný i chybně formátovaný e-mail. | Pokryto |
| **US-05 / AK-1, AK-5:** Ověření platnosti tokenu a hlášení při neplatném/expirovaném tokenu | `TC-15-AUTH` | Pokus o reset s neplatným/vypršeným tokenem. | Pokryto |
| **US-05 / AK-2, AK-4:** Zadání nového hesla s potvrzením, uložení, potvrzení a přihlášení | `TC-14-AUTH` | Kompletní pozitivní tok změny hesla. | Pokryto |
| **US-05 / AK-3:** Bezpečnostní pravidla hesla a shoda obou polí | `TC-16-AUTH` | Pokrývá neshodu hesel i krátké heslo (< 8 znaků). | Pokryto |
| **US-06 / AK-1, AK-2:** Generování podepsaného odkazu a úspěšné ověření e-mailu | `TC-17-AUTH` | Otevření platného verifikačního odkazu a potvrzení. | Pokryto |
| **US-06 / AK-3:** Zamítnutí pozměněného nebo expirovaného odkazu | `TC-18-AUTH` | Otevření neplatného verifikačního odkazu. | Pokryto |
| **US-06 / AK-4, AK-5:** Znovuzaslání ověřovacího e-mailu + rate limit | `TC-19-AUTH` | Opakované odeslání a časové omezení. | Pokryto |
| **US-07 / AK-1, AK-2, AK-3:** Sledování pokusů, limit 5 pokusů, dočasná blokace s počtem sekund | `TC-20-AUTH` | 5 neúspěšných pokusů + ověření blokace při 6. pokusu. | Pokryto |
| **US-07 / AK-4:** Vynulování počítadla po úspěšném přihlášení | `TC-21-AUTH` | 3 neúspěchy → úspěšný login → logout → další 3 neúspěchy bez blokace. | Pokryto |

---

### Modul 2: Katalog a detail kurzů (`US-08` až `US-10`)

| US / Akceptační kritérium | Test Case v `TEST_CASES.md` | Popis pokrytí | Stav |
| :--- | :--- | :--- | :--- |
| **US-08 / AK-1, AK-5:** Seznam všech nabízených kurzů + výzva k registraci pro hosta | `TC-22-CRS` | Pokrývá seznam kurzů i výzvu k registraci pod katalogem. | Pokryto |
| **US-08 / AK-2, AK-3, AK-4:** Atributy karty (název, popis, kapacita, zaokrouhlená cena), obrázek/placeholder, proklik na detail | `TC-23-CRS` | Kompletně pokrývá všechna 3 AK. | Pokryto |
| **US-09 / AK-1 až AK-4:** Detail kurzu, seznam termínů, obsazenost (`3/12`) a výzva k vytvoření účtu pro hosta | `TC-24-CRS` | Kompletně pokrývá všechna 4 AK. | Pokryto |
| **US-10 / AK-1, AK-2:** Tlačítko registrace u volného termínu + přesměrování do formuláře | `TC-25-CRS` | Ověření tlačítka a přesměrování na objednávkový formulář. | Pokryto |
| **US-10 / AK-3:** Absence registrace a indikace u plně obsazeného běhu | `TC-26-CRS` | Ověření skrytí tlačítka a indikace „Plně obsazeno“. | Pokryto |

---

### Modul 3: Zápis na kurz a Moje kurzy – Zákazník (`US-11` až `US-12`)

| US / Akceptační kritérium | Test Case v `TEST_CASES.md` | Popis pokrytí | Stav |
| :--- | :--- | :--- | :--- |
| **US-11 / AK-1:** Pole pro IČO, telefon a potvrzovací tlačítko | `TC-27-ENR`, `TC-28-ENR` | Ověřeno při zápisu s IČO i bez IČO. | Pokryto |
| **US-11 / AK-2:** Povinný telefon o délce min. 9 číslic | `TC-30-ENR` | Negativní test s krátkým telefonem `12345`. | Pokryto |
| **US-11 / AK-3:** Nepovinné IČO + kontrolní součet modulo 11 | `TC-28-ENR`, `TC-29-ENR` | Zápis bez IČO (`TC-28-ENR`) a s neplatným IČO (`TC-29-ENR`). | Pokryto |
| **US-11 / AK-4:** Chybová hláška u pole a neodeslání formuláře | `TC-29-ENR`, `TC-30-ENR` | Ověřeno pro neplatné IČO i telefon. | Pokryto |
| **US-11 / AK-5:** Zápis povolen výhradně roli zákazníka | `TC-27-ENR`, `TC-45-SEC`, `TC-43-SEC` | Zákazník (`TC-27-ENR`), blokace lektora (`TC-45-SEC`) i blokace nepřihlášeného hosta (`TC-43-SEC`). | Pokryto |
| **US-11 / AK-6:** Odmítnutí duplicitního zápisu na stejný běh kurzu + srozumitelná informace | `TC-52-ENR` | Pokus o opakovaný zápis na tentýž běh, ověření odmítnutí a zachování obsazenosti. | Pokryto |
| **US-11 / AK-7:** Uložení IČO a telefonu do profilu + vazba studenta na běh | `TC-27-ENR` | Pokryto v očekávaném výsledku `TC-27-ENR` (opravené číslování AK). | Pokryto |
| **US-11 / AK-8:** Potvrzení o registraci a přesměrování do „Moje kurzy“ | `TC-27-ENR` | Pokryto v očekávaném výsledku `TC-27-ENR` (opravené číslování AK). | Pokryto |
| **US-12 / AK-1:** Sekce „Moje kurzy“ přístupná z navigace jen přihlášeným zákazníkům | `TC-31-ENR`, `TC-48-ENR`, `TC-53-ENR`, `TC-43-SEC` | Přístup zákazníka (`TC-31-ENR`, `TC-48-ENR`), blokace lektora (`TC-53-ENR`) i nepřihlášeného hosta (`TC-43-SEC`). | Pokryto |
| **US-12 / AK-2:** Přehled všech kurzů s aktivním zápisem | `TC-31-ENR` | Ověření seznamu zapsaných kurzů. | Pokryto |
| **US-12 / AK-3:** Srozumitelný prázdný stav, pokud zákazník nemá žádný zápis | `TC-48-ENR` | Ověřuje 0 karet kurzu i srozumitelný informační text prázdného stavu. | Pokryto |
| **US-12 / AK-4:** Zobrazení všech zapsaných běhů téhož kurzu (žádný není skryt) | `TC-54-ENR` | Ověření zobrazení dvou různých běhů téhož kurzu se všemi údaji. | Pokryto |
| **US-12 / AK-5 (AK-5 až AK-9):** Organizační informace (název, popis, cena, 1. a poslední lekce, den, čas, místo/forma) | `TC-31-ENR` | Kompletně pokrývá všechny organizační údaje včetně 4 pododrážek. | Pokryto |
| **US-12 / AK-6 (AK-10):** Přechod z každého kurzu v přehledu na detail | `TC-31-ENR` | Ověření prokliku na detail daného kurzu. | Pokryto |

---

### Modul 4: Správa kurzů a výuky – Lektor (`US-13` až `US-15`)

| US / Akceptační kritérium | Test Case v `TEST_CASES.md` | Popis pokrytí | Stav |
| :--- | :--- | :--- | :--- |
| **US-13 / AK-1, AK-2, AK-4, AK-6:** Vytvoření kurzu lektorem, povinná pole, obrázek 16:9, uložení a zařazení do katalogu | `TC-32-LEC` | Kompletně pokrývá pozitivní scénář. | Pokryto |
| **US-13 / AK-3:** Kapacita kladné celé číslo a cena číselná | `TC-34-LEC` | Negativní test se zápornou/nečíselnou kapacitou a cenou. | Pokryto |
| **US-13 / AK-5:** Kontrola poměru stran obrázku (~16:9 ±5 %) | `TC-33-LEC` | Odmítnutí čtvercového obrázku 1:1. | Pokryto |
| **US-14 / AK-1, AK-2, AK-4, AK-5:** Vypsání nového běhu lektorem, pole rozvrhu, přiřazení ke kurzu a zobrazení na detailu | `TC-35-LEC` | Kompletně pokrývá pozitivní scénář. | Pokryto |
| **US-14 / AK-3:** Všechna pole termínu povinná | `TC-36-LEC` | Validační test prázdných polí termínu. | Pokryto |
| **US-15 / AK-1, AK-2, AK-3:** Zobrazení účastníků lektorem, tabulka (jméno, e-mail, telefon, IČO) a „Neuvedeno“ | `TC-37-LEC` | Kompletně pokrývá zobrazení seznamu účastníků. | Pokryto |
| **US-15 / AK-4:** Prázdný stav seznamu účastníků (pokud se nikdo nepřihlásil) | `TC-55-LEC` | Ověření srozumitelného prázdného stavu pro běh s 0 zapsanými studenty. | Pokryto |
| **US-15 / AK-5:** Zákazníci ani nepřihlášení návštěvníci nemají přístup k seznamu účastníků | `TC-38-LEC` | Pokrývá blokaci zákazníka i nepřihlášeného návštěvníka (opravené číslování AK). | Pokryto |

---

### Modul 5: Uživatelský profil a domovská nástěnka (`US-16` až `US-17`)

| US / Akceptační kritérium | Test Case v `TEST_CASES.md` | Popis pokrytí | Stav |
| :--- | :--- | :--- | :--- |
| **US-16 / AK-1, AK-2:** Uvítací zpráva se jménem po přihlášení + dostupnost přes „Domů“ | `TC-39-PRF` | Kompletně pokrývá obě AK. | Pokryto |
| **US-17 / AK-1, AK-3, AK-6:** Předvyplnění dat, doplňkové IČO/telefon, uložení, potvrzení a přesměrování | `TC-40-PRF` | Kompletně pokrývá pozitivní scénář úpravy profilu. | Pokryto |
| **US-17 / AK-2:** Jméno a e-mail povinné, platný formát a unikátnost e-mailu | `TC-42-PRF`, `TC-56-PRF` | Duplicitní e-mail (`TC-42-PRF`) i prázdné jméno/e-mail a neplatný formát e-mailu (`TC-56-PRF`). | Pokryto |
| **US-17 / AK-4, AK-5:** Validace kontrolního součtu IČO a formátu telefonu | `TC-41-PRF` | Negativní test validace IČO a telefonu v profilu. | Pokryto |

---

### Modul 6: Bezpečnost a autorizace (`US-18` až `US-19`)

| US / Akceptační kritérium | Test Case v `TEST_CASES.md` | Popis pokrytí | Stav |
| :--- | :--- | :--- | :--- |
| **US-18 / AK-1, AK-2, AK-6:** Veřejné vs. privátní stránky a přesměrování nepřihlášeného z `/profile`, `/my-courses`, zápisových i lektorských URL | `TC-43-SEC` | Ověřuje dostupnost veřejných stránek a blokaci/přesměrování z privátních, zápisových i lektorských URL. | Pokryto |
| **US-18 / AK-3, AK-4:** Lektorské akce jen lektorovi; blokace zákazníka | `TC-44-SEC` | Pokus zákazníka o tvorbu kurzu a lektorské API. | Pokryto |
| **US-18 / AK-5:** Lektor se nemůže zapisovat na běhy kurzů | `TC-45-SEC` | Kontrola detailu kurzu a pokus o zápis lektorem. | Pokryto |
| **US-18 / AK-7:** Přihlášený uživatel nemá přístup k `/login`, `/register`, `/forgot-password`, `/password-reset/:token` → přesměrování na `/home` | `TC-57-SEC` | Ověřuje automatické přesměrování přihlášeného uživatele ze všech 4 autentizačních URL na `/home`. | Pokryto |
| **US-18 / AK-8:** Servisní a údržbové funkce (migrace, cache) nesmí být vystaveny neautorizovaným návštěvníkům | `TC-58-SEC` | Ověřuje odmítnutí přístupu na servisní a údržbové endpointy pro hosta i zákazníka. | Pokryto |
| **US-19 / AK-1, AK-2:** Ochrana formulářů CSRF tokenem a odmítnutí neplatného/chybějícího tokenu | `TC-46-SEC` | Kompletně pokrývá obě AK. | Pokryto |
| **US-19 / AK-3:** Regenerace session ID při přihlášení a odhlášení | `TC-47-SEC` | Kompletně pokrývá ochranu proti Session Fixation. | Pokryto |

---

### Modul 7: Navigace a uživatelský zážitek (`US-20` až `US-26`)

| US / Akceptační kritérium | Test Case v `TEST_CASES.md` | Popis pokrytí | Stav |
| :--- | :--- | :--- | :--- |
| **US-20 / AK-1, AK-2:** Externí odkaz „Kitner“ v horní navigaci (`https://kitner.cz/`) pro hosta i přihlášeného | `TC-59-NAV`, `TC-60-NAV` | Trvalé zobrazení a přesměrování pro všechny role (`TC-59-NAV`) i stabilita v chybových/přechodových stavech (`TC-60-NAV`). | Pokryto |
| **US-21 / AK-1, AK-2, AK-3:** Přímé odkazy na registraci a obnovu hesla z přihlašovací stránky | `TC-61-NAV`, `TC-62-NAV` | Odkazy pod přihlašovacím formulářem (`TC-61-NAV`) i jejich funkčnost po validační chybě (`TC-62-NAV`). | Pokryto |
| **US-22 / AK-1, AK-2:** Indikátor načítání (*„Loading…“*) a jeho nahrazení obsahem na datových stránkách | `TC-63-NAV`, `TC-64-NAV` | Zobrazení a zmizení „Loading…“ na 5 datových stránkách (`TC-63-NAV`) i při prázdných datech a chybě načtení (`TC-64-NAV`). | Pokryto |
| **US-23 / AK-1, AK-2:** Ošetření neexistující adresy (404) a návrat zpět do aplikace | `TC-65-NAV` | Srozumitelná stránka 404 a funkční návrat do aplikace pro hosta i přihlášeného uživatele. | Pokryto |
| **US-24 / AK-1, AK-2:** Dostupnost navigace a sekcí na mobilních zařízeních / úzkých oknech | `TC-66-NAV`, `TC-67-NAV` | Mobilní menu na `375×667` (`TC-66-NAV`) i hraniční šířky `320×568` / `768×1024` se zachováním RBAC (`TC-67-NAV`). | Pokryto |
| **US-25 / AK-1, AK-2, AK-3:** Zpětná vazba a ošetření chyb při komunikaci se serverem (`GET`/`POST`, zákaz falešného úspěchu) | `TC-68-NAV`, `TC-69-NAV`, `TC-70-NAV` | Chyby načtení `GET` (`TC-68-NAV`), chyby odeslání `POST` bez falešného úspěchu (`TC-69-NAV`) i jednotná úspěšná zpětná vazba (`TC-70-NAV`). | Pokryto |
| **US-26 / AK-1, AK-2:** Jednotný a konzistentní titulek záložky prohlížeče („Testování“) napříč stránkami | `TC-71-NAV`, `TC-72-NAV` | Konzistentní titulek „Testování“ napříč stránkami a rolemi (`TC-71-NAV`) i po reloadu a v chybových stavech (`TC-72-NAV`). | Pokryto |
