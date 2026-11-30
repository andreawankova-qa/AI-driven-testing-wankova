# Analýza pokrytí User Stories (US-01 až US-26) katalogem Test Cases (výchozí stav před úpravou)

Tento dokument představuje výchozí analýzu pokrytí specifikace požadavků [docs/požadavky_ust_podle_src.md](po%C5%BEadavky_ust_podle_src.md) (`US-01` až `US-26`) manuálním katalogem testovacích případů [docs/TEST_CASES.md](TEST_CASES.md) (`TC-01-AUTH` až `TC-48-ENR`) **před doplněním chybějících test casů**.

---

## 1. Manažerské shrnutí pokrytí (Baseline před úpravou)

| Metrika | Hodnota | Poznámka |
| :--- | :---: | :--- |
| **Celkem User Stories** | **26** | `US-01` až `US-26` (7 funkčních modulů) |
| **Plně pokryté US v `TEST_CASES.md`** | **12** | `US-03`, `US-04`, `US-05`, `US-06`, `US-07`, `US-08`, `US-09`, `US-10`, `US-13`, `US-14`, `US-16`, `US-19` |
| **Částečně pokryté US v `TEST_CASES.md`** | **7** | `US-01`, `US-02`, `US-11`, `US-12`, `US-15`, `US-17`, `US-18` |
| **Zcela nepokryté US v `TEST_CASES.md`** | **7** | `US-20`, `US-21`, `US-22`, `US-23`, `US-24`, `US-25`, `US-26` *(celý Modul 7: Navigace a UX)* |
| **Celkem Test Cases v `TEST_CASES.md`** | **48** | `TC-01-AUTH` až `TC-48-ENR` |

### Hlavní zjištěné mezery v `docs/TEST_CASES.md`
1. **Celý Modul 7 (`US-20` až `US-26`) chybí v katalogu:** Neexistuje žádný TC pro externí odkaz Kitner, odkazy z přihlašovací stránky, indikátor načítání (*Loading…*), stránku 404, mobilní navigaci, zpětnou vazbu při chybách serveru ani titulek záložky prohlížeče.
2. **Nově přidaná AK u existujících US bez TC:**
   - `US-01 AK-9` – vymazání validačních chyb při přechodu z `/login` na `/register`
   - `US-02 AK-8` – přetrvání přihlášení po obnovení stránky (F5 / reload)
   - `US-02 AK-9` – vymazání validačních chyb při přechodu z `/register` na `/login`
   - `US-11 AK-6` – odmítnutí duplicitního zápisu na tentýž běh kurzu
   - `US-12 AK-4` – zobrazení všech zapsaných běhů téhož kurzu v *Moje kurzy*
   - `US-15 AK-4` – prázdný stav seznamu účastníků (0 zapsaných studentů)
   - `US-18 AK-7` – přesměrování již přihlášeného uživatele z auth stránek (`/login`, `/register`, `/forgot-password`, `/password-reset/:token`) na `/home`
   - `US-18 AK-8` – zabezpečení servisních/údržbových funkcí (migrace, cache) před neautorizovaným přístupem
3. **Neúplné kroky nebo posunuté číslování AK u existujících TC:**
   - `TC-01-AUTH` uvádí v hlavičce `AK-8`, ale v krocích neověřuje odkazy na přihlášení a obnovu hesla ze stránky registrace.
   - `TC-04-AUTH` uvádí v hlavičce `AK-5`, ale v krocích chybí scénář pro krátké heslo (< 8 znaků).
   - `TC-05-AUTH` neověřuje zamítnutí duplicitní registrace stejným e-mailem v jiném case.
   - `TC-42-PRF` pokrývá z `US-17 AK-2` jen duplicitu e-mailu (chybí povinnost jména/e-mailu a neplatný formát e-mailu v profilu).
   - U `US-11`, `US-12`, `US-15` a `US-18` je v `TEST_CASES.md` zastaralé číslování AK po rozšíření specifikace.

---

## 2. Detailní matice pokrytí podle User Stories (US-01 až US-26)

> **Legenda stavů pokrytí:**
> - **Pokryto** – AK má v `docs/TEST_CASES.md` odpovídající test case včetně kroků a očekávaného výsledku.
> - **Částečně** – TC existuje, ale nepokrývá celé AK (např. chybí konkrétní krok, negativní varianta nebo role).
> - **Nepokryto** – pro dané AK / US v `docs/TEST_CASES.md` neexistuje žádný test case.

### Modul 1: Autentizace a správa uživatelského sezení (`US-01` až `US-07`)

| US / Akceptační kritérium | Test Case v `TEST_CASES.md` | Popis pokrytí / Zjištěná mezera | Stav |
| :--- | :--- | :--- | :--- |
| **US-01 / AK-1:** Pole formuláře (jméno, e-mail, heslo, potvrzení hesla) | `TC-01-AUTH` | Vyplnění všech 4 polí formuláře. | Pokryto |
| **US-01 / AK-2:** Všechna formulářová pole jsou povinná | `TC-04-AUTH` | Odeslání prázdného formuláře a kontrola hlášení povinnosti polí. | Pokryto |
| **US-01 / AK-3:** Platný formát e-mailu a unikátnost v systému | `TC-02-AUTH`, `TC-04-AUTH` | Duplicitní e-mail (`TC-02`) a neplatný formát (`TC-04`). | Pokryto |
| **US-01 / AK-4:** Normalizace e-mailu (mezery, case-insensitive unikátnost) | `TC-05-AUTH` | Pokrývá registraci s mezerami/velkými písmeny a následný login, ale neověřuje zamítnutí duplicitní registrace v jiném case. | Částečně |
| **US-01 / AK-5:** Bezpečnostní pravidla hesla (min. délka) a shoda s potvrzením | `TC-03-AUTH`, `TC-04-AUTH` | `TC-03` pokrývá neshodu hesel; `TC-04` má `AK-5` v hlavičce, ale v krocích chybí scénář krátkého hesla (< 8 znaků). | Částečně |
| **US-01 / AK-6:** Setrvání na formuláři + chybové hlášky pod poli | `TC-02-AUTH`, `TC-03-AUTH`, `TC-04-AUTH` | Ověřeno u všech validačních a negativních scénářů registrace. | Pokryto |
| **US-01 / AK-7:** Role zákazníka, automatické přihlášení a přesměrování na domovskou stránku | `TC-01-AUTH` | Očekávaný výsledek pokrývá roli, auto-login, přesměrování i navigaci. | Pokryto |
| **US-01 / AK-8:** Odkaz na přihlášení a obnovu hesla na stránce registrace | `TC-01-AUTH` | Uvedeno pouze v hlavičce `TC-01`, v krocích ani očekávaném výsledku se odkazy vůbec neověřují. | Částečně |
| **US-01 / AK-9:** Vymazání předchozích validačních chyb při přechodu z `/login` na `/register` | — | V `TEST_CASES.md` zcela chybí. | Nepokryto |
| **US-02 / AK-1:** Pole pro e-mail a heslo | `TC-06-AUTH` | Přihlašovací formulář s poli e-mail a heslo. | Pokryto |
| **US-02 / AK-2:** Povinnost obou polí při prázdném formuláři | `TC-08-AUTH` | Odeslání prázdného přihlašovacího formuláře. | Pokryto |
| **US-02 / AK-3:** Case-insensitive e-mail a ořezání mezer | `TC-09-AUTH` | Přihlášení s `"  STUDENT@KITNER.CZ  "`. | Pokryto |
| **US-02 / AK-4:** Odmítnutí neexistujícího e-mailu / chybného hesla s jednotnou zprávou | `TC-07-AUTH` | Pokrývá oba scénáře (A: neexistující e-mail, B: chybné heslo) a jednotnou zprávu. | Pokryto |
| **US-02 / AK-5:** Přihlášení a přesměrování na domovskou stránku | `TC-06-AUTH` | Úspěšná autentizace a přesměrování. | Pokryto |
| **US-02 / AK-6:** Přizpůsobení horní navigace po přihlášení | `TC-06-AUTH` | Skrytí „Přihlásit se“, zobrazení privátních položek a „Odhlásit se“. | Pokryto |
| **US-02 / AK-7:** Přístupné ovládání klávesnicí (`Tab` + `Enter`) | `TC-10-AUTH` | Přechod fokusu `Tab` a odeslání přes `Enter`. | Pokryto |
| **US-02 / AK-8:** Přetrvání přihlášení po obnovení stránky (reload / F5) | — | V `TEST_CASES.md` zcela chybí. | Nepokryto |
| **US-02 / AK-9:** Vymazání předchozích validačních chyb při přechodu z `/register` na `/login` | — | V `TEST_CASES.md` zcela chybí. | Nepokryto |
| **US-03 / AK-1 až AK-4:** Trvalé tlačítko odhlášení, zneplatnění sezení, přesměrování a blokace privátních sekcí | `TC-11-AUTH` | Kompletně pokrývá všechny 4 AK odhlášení. | Pokryto |
| **US-04 / AK-1, AK-4:** Formulář obnovy hesla + odeslání platné žádosti s potvrzením | `TC-12-AUTH` | Vyplnění platného e-mailu a ověření potvrzení. | Pokryto |
| **US-04 / AK-2, AK-3:** Povinnost pole a validace formátu e-mailu | `TC-13-AUTH` | Prázdný i chybně formátovaný e-mail. | Pokryto |
| **US-05 / AK-1, AK-5:** Ověření platnosti tokenu a hlášení při neplatném/expirovaném tokenu | `TC-15-AUTH` | Pokus o reset s neplatným/vypršeným tokenem. | Pokryto |
| **US-05 / AK-2, AK-4:** Zadání nového hesla s potvrzením, uložení, potvrzení a přihlášení | `TC-14-AUTH` | Kompletní pozitivní tok změny hesla. | Pokryto |
| **US-05 / AK-3:** Bezpečnostní pravidla hesla a shoda obou polí | `TC-16-AUTH` | Pokrývá neshodu hesel *(vhodné doplnit i krátké heslo)*. | Pokryto |
| **US-06 / AK-1, AK-2:** Generování podepsaného odkazu a úspěšné ověření e-mailu | `TC-17-AUTH` | Otevření platného verifikačního odkazu a potvrzení. | Pokryto |
| **US-06 / AK-3:** Zamítnutí pozměněného nebo expirovaného odkazu | `TC-18-AUTH` | Otevření neplatného verifikačního odkazu. | Pokryto |
| **US-06 / AK-4, AK-5:** Znovuzaslání ověřovacího e-mailu + rate limit | `TC-19-AUTH` | Opakované odeslání a časové omezení. | Pokryto |
| **US-07 / AK-1, AK-2, AK-3:** Sledování pokusů, limit 5 pokusů, dočasná blokace s počtem sekund | `TC-20-AUTH` | 5 neúspěšných pokusů + ověření blokace při 6. pokusu. | Pokryto |
| **US-07 / AK-4:** Vynulování počítadla po úspěšném přihlášení | `TC-21-AUTH` | 3 neúspěchy → úspěšný login → logout → další 3 neúspěchy bez blokace. | Pokryto |

---

### Modul 2: Katalog a detail kurzů (`US-08` až `US-10`)

| US / Akceptační kritérium | Test Case v `TEST_CASES.md` | Popis pokrytí / Zjištěná mezera | Stav |
| :--- | :--- | :--- | :--- |
| **US-08 / AK-1, AK-5:** Seznam všech nabízených kurzů + výzva k registraci pro hosta | `TC-22-CRS` | Pokrývá seznam kurzů i výzvu k registraci pod katalogem. | Pokryto |
| **US-08 / AK-2, AK-3, AK-4:** Atributy karty (název, popis, kapacita, zaokrouhlená cena), obrázek/placeholder, proklik na detail | `TC-23-CRS` | Kompletně pokrývá všechna 3 AK. | Pokryto |
| **US-09 / AK-1 až AK-4:** Detail kurzu, seznam termínů, obsazenost (`3/12`) a výzva k vytvoření účtu pro hosta | `TC-24-CRS` | Kompletně pokrývá všechna 4 AK. | Pokryto |
| **US-10 / AK-1, AK-2:** Tlačítko registrace u volného termínu + přesměrování do formuláře | `TC-25-CRS` | Ověření tlačítka a přesměrování na objednávkový formulář. | Pokryto |
| **US-10 / AK-3:** Absence registrace a indikace u plně obsazeného běhu | `TC-26-CRS` | Ověření skrytí tlačítka a indikace „Plně obsazeno“. | Pokryto |

---

### Modul 3: Zápis na kurz a Moje kurzy – Zákazník (`US-11` až `US-12`)

| US / Akceptační kritérium | Test Case v `TEST_CASES.md` | Popis pokrytí / Zjištěná mezera | Stav |
| :--- | :--- | :--- | :--- |
| **US-11 / AK-1:** Pole pro IČO, telefon a potvrzovací tlačítko | `TC-27-ENR`, `TC-28-ENR` | Ověřeno při zápisu s IČO i bez IČO. | Pokryto |
| **US-11 / AK-2:** Povinný telefon o délce min. 9 číslic | `TC-30-ENR` | Negativní test s krátkým telefonem `12345`. | Pokryto |
| **US-11 / AK-3:** Nepovinné IČO + kontrolní součet modulo 11 | `TC-28-ENR`, `TC-29-ENR` | Zápis bez IČO (`TC-28`) a s neplatným IČO (`TC-29`). | Pokryto |
| **US-11 / AK-4:** Chybová hláška u pole a neodeslání formuláře | `TC-29-ENR`, `TC-30-ENR` | Ověřeno pro neplatné IČO i telefon. | Pokryto |
| **US-11 / AK-5:** Zápis povolen výhradně roli zákazníka | `TC-27-ENR`, `TC-45-SEC` | Pokryto pro zákazníka a blokaci lektora *(chybí přímý pokus nepřihlášeného hosta na URL zápisu)*. | Částečně |
| **US-11 / AK-6:** Odmítnutí duplicitního zápisu na stejný běh kurzu + srozumitelná informace | — | V `TEST_CASES.md` zcela chybí *(přidáno později do specifikace)*. | Nepokryto |
| **US-11 / AK-7:** Uložení IČO a telefonu do profilu + vazba studenta na běh | `TC-27-ENR` | Pokryto v očekávaném výsledku `TC-27` *(v katalogu pod starým číslem AK-6)*. | Pokryto |
| **US-11 / AK-8:** Potvrzení o registraci a přesměrování do „Moje kurzy“ | `TC-27-ENR` | Pokryto v očekávaném výsledku `TC-27` *(v katalogu pod starým číslem AK-7)*. | Pokryto |
| **US-12 / AK-1:** Sekce „Moje kurzy“ přístupná z navigace jen přihlášeným zákazníkům | `TC-31-ENR`, `TC-48-ENR`, `TC-43-SEC` | Pokrývá zákazníka a hosta; chybí TC, že lektor nemá přístup k „Moje kurzy“. | Částečně |
| **US-12 / AK-2:** Přehled všech kurzů s aktivním zápisem | `TC-31-ENR` | Ověření seznamu zapsaných kurzů. | Pokryto |
| **US-12 / AK-3:** Srozumitelný prázdný stav, pokud zákazník nemá žádný zápis | `TC-48-ENR` | Existuje TC pro Empty State *(ale neověřuje informační text prázdného stavu, jen 0 karet; v hlavičce má AK-1, AK-2)*. | Částečně |
| **US-12 / AK-4:** Zobrazení všech zapsaných běhů téhož kurzu (žádný není skryt) | — | V `TEST_CASES.md` zcela chybí. | Nepokryto |
| **US-12 / AK-5:** Organizační informace (název, popis, cena, 1. a poslední lekce, den, čas, místo/forma) | `TC-31-ENR` | Pokryto v `TC-31-ENR`. | Pokryto |
| **US-12 / AK-6:** Přechod z každého kurzu v přehledu na detail | `TC-31-ENR` | Pokryto v `TC-31-ENR`. | Pokryto |

---

### Modul 4: Správa kurzů a výuky – Lektor (`US-13` až `US-15`)

| US / Akceptační kritérium | Test Case v `TEST_CASES.md` | Popis pokrytí / Zjištěná mezera | Stav |
| :--- | :--- | :--- | :--- |
| **US-13 / AK-1, AK-2, AK-4, AK-6:** Vytvoření kurzu lektorem, povinná pole, obrázek 16:9, uložení a zařazení do katalogu | `TC-32-LEC` | Kompletně pokrývá pozitivní scénář. | Pokryto |
| **US-13 / AK-3:** Kapacita kladné celé číslo a cena číselná | `TC-34-LEC` | Negativní test se zápornou/nečíselnou kapacitou a cenou. | Pokryto |
| **US-13 / AK-5:** Kontrola poměru stran obrázku (~16:9 ±5 %) | `TC-33-LEC` | Odmítnutí čtvercového obrázku 1:1. | Pokryto |
| **US-14 / AK-1, AK-2, AK-4, AK-5:** Vypsání nového běhu lektorem, pole rozvrhu, přiřazení ke kurzu a zobrazení na detailu | `TC-35-LEC` | Kompletně pokrývá pozitivní scénář. | Pokryto |
| **US-14 / AK-3:** Všechna pole termínu povinná | `TC-36-LEC` | Validační test prázdných polí termínu. | Pokryto |
| **US-15 / AK-1, AK-2, AK-3:** Zobrazení účastníků lektorem, tabulka (jméno, e-mail, telefon, IČO) a „Neuvedeno“ | `TC-37-LEC` | Kompletně pokrývá zobrazení seznamu účastníků. | Pokryto |
| **US-15 / AK-4:** Prázdný stav seznamu účastníků (pokud se nikdo nepřihlásil) | — | V `TEST_CASES.md` zcela chybí *(přidáno později do specifikace)*. | Nepokryto |
| **US-15 / AK-5:** Zákazníci ani nepřihlášení návštěvníci nemají přístup k seznamu účastníků | `TC-38-LEC` | Pokrývá zákazníka *(v katalogu pod starým číslem AK-4)*; chybí nepřihlášený návštěvník. | Částečně |

---

### Modul 5: Uživatelský profil a domovská nástěnka (`US-16` až `US-17`)

| US / Akceptační kritérium | Test Case v `TEST_CASES.md` | Popis pokrytí / Zjištěná mezera | Stav |
| :--- | :--- | :--- | :--- |
| **US-16 / AK-1, AK-2:** Uvítací zpráva se jménem po přihlášení + dostupnost přes „Domů“ | `TC-39-PRF` | Kompletně pokrývá obě AK. | Pokryto |
| **US-17 / AK-1, AK-3, AK-6:** Předvyplnění dat, doplňkové IČO/telefon, uložení, potvrzení a přesměrování | `TC-40-PRF` | Kompletně pokrývá pozitivní scénář úpravy profilu. | Pokryto |
| **US-17 / AK-2:** Jméno a e-mail povinné, platný formát a unikátnost e-mailu | `TC-42-PRF` | Pokrývá jen unikátnost e-mailu; chybí TC pro prázdné jméno/e-mail a neplatný formát e-mailu. | Částečně |
| **US-17 / AK-4, AK-5:** Validace kontrolního součtu IČO a formátu telefonu | `TC-41-PRF` | Negativní test validace IČO a telefonu v profilu. | Pokryto |

---

### Modul 6: Bezpečnost a autorizace (`US-18` až `US-19`)

| US / Akceptační kritérium | Test Case v `TEST_CASES.md` | Popis pokrytí / Zjištěná mezera | Stav |
| :--- | :--- | :--- | :--- |
| **US-18 / AK-1, AK-2, AK-6:** Veřejné vs. privátní stránky a přesměrování nepřihlášeného z `/profile` a `/my-courses` | `TC-43-SEC` | Pokrývá `/profil` a `/moje-kurzy` *(chybí neautentizovaný přístup na zápis a lektorské URL)*. | Částečně |
| **US-18 / AK-3, AK-4:** Lektorské akce jen lektorovi; blokace zákazníka | `TC-44-SEC` | Pokus zákazníka o tvorbu kurzu a lektorské API. | Pokryto |
| **US-18 / AK-5:** Lektor se nemůže zapisovat na běhy kurzů | `TC-45-SEC` | Kontrola detailu kurzu a pokus o zápis lektorem. | Pokryto |
| **US-18 / AK-7:** Přihlášený uživatel nemá přístup k `/login`, `/register`, `/forgot-password`, `/password-reset/:token` → přesměrování na `/home` | — | V `TC-43-SEC` je v hlavičce staré `AK-7`, ale v krocích se tento scénář vůbec netestuje. | Nepokryto |
| **US-18 / AK-8:** Servisní a údržbové funkce (migrace, cache) nesmí být vystaveny neautorizovaným návštěvníkům | — | V `TEST_CASES.md` zcela chybí. | Nepokryto |
| **US-19 / AK-1, AK-2:** Ochrana formulářů CSRF tokenem a odmítnutí neplatného/chybějícího tokenu | `TC-46-SEC` | Kompletně pokrývá obě AK. | Pokryto |
| **US-19 / AK-3:** Regenerace session ID při přihlášení a odhlášení | `TC-47-SEC` | Kompletně pokrývá ochranu proti Session Fixation. | Pokryto |

---

### Modul 7: Navigace a uživatelský zážitek (`US-20` až `US-26`)

| US / Akceptační kritérium | Test Case v `TEST_CASES.md` | Popis pokrytí / Zjištěná mezera | Stav |
| :--- | :--- | :--- | :--- |
| **US-20 / AK-1, AK-2:** Externí odkaz „Kitner“ v horní navigaci (`https://kitner.cz/`) pro hosta i přihlášeného | — | V `TEST_CASES.md` zcela chybí. | Nepokryto |
| **US-21 / AK-1, AK-2, AK-3:** Přímé odkazy na registraci a obnovu hesla z přihlašovací stránky | — | V `TEST_CASES.md` zcela chybí *(přestože v `tests/navigation/` už existují `TC-02-NAV` a `TC-03-NAV`)*. | Nepokryto |
| **US-22 / AK-1, AK-2:** Indikátor načítání (*„Loading…“*) a jeho nahrazení obsahem na datových stránkách | — | V `TEST_CASES.md` zcela chybí. | Nepokryto |
| **US-23 / AK-1, AK-2:** Ošetření neexistující adresy (404) a návrat zpět do aplikace | — | V `TEST_CASES.md` zcela chybí. | Nepokryto |
| **US-24 / AK-1, AK-2:** Dostupnost navigace a sekcí na mobilních zařízeních / úzkých oknech | — | V `TEST_CASES.md` zcela chybí. | Nepokryto |
| **US-25 / AK-1, AK-2, AK-3:** Zpětná vazba a ošetření chyb při komunikaci se serverem (`GET`/`POST`, zákaz falešného úspěchu) | — | V `TEST_CASES.md` zcela chybí. | Nepokryto |
| **US-26 / AK-1, AK-2:** Jednotný a konzistentní titulek záložky prohlížeče („Testování“) napříč stránkami | — | V `TEST_CASES.md` zcela chybí. | Nepokryto |
