# Specifikace požadavků podle zdrojového kódu (User Stories)

Tento dokument obsahuje ucelenou specifikaci požadavků aplikace **Demo-login** (vzdělávací portál a správa kurzů) sestavenou na základě **analýzy zdrojových kódů aplikace** v adresáři `tested_app_src`. Akceptační kritéria jsou formulována ve standardním agilním byznysovém formátu zaměřeném na uživatelské chování, byznys pravidla a podmínky převzetí.

---

## 1. Architektonický kontext aplikace

Aplikace Demo-login funguje jako webový portál pro vzdělávání a správu kurzů s rozdělením uživatelů do rolí (RBAC):
- **Návštěvník (Guest):** Nepřihlášený uživatel. Má přístup ke katalogu kurzů, detailu kurzu a formulářům pro registraci, přihlášení a obnovu hesla.
- **Zákazník (Customer):** Běžný uživatel se zákaznickým účtem. Může se nezávazně zapisovat na volné běhy kurzů, prohlížet přehled svých zapsaných kurzů a spravovat svůj profil.
- **Lektor (Lector):** Uživatel s lektorským oprávněním. Může vytvářet nové kurzy, vypisovat k nim nové termíny (běhy) a prohlížet seznam zapsaných studentů u jednotlivých běhů.

---

## 2. Přehledová mapa User Stories

```mermaid
mindmap
  root((Demo-login - Požadavky))
    Modul 1: Autentizace a sezení
      US-01 Registrace zákaznického účtu
      US-02 Přihlášení do aplikace
      US-03 Bezpečné odhlášení ze systému
      US-04 Žádost o obnovu hesla
      US-05 Nastavení nového hesla přes odkaz
      US-06 Ověření e-mailové adresy
      US-07 Ochrana proti útokům hrubou silou
    Modul 2: Katalog a detail kurzů
      US-08 Prohlížení katalogu kurzů
      US-09 Detail kurzu a vypsané termíny
      US-10 Indikace a zamezení zápisu při naplněné kapacitě
    Modul 3: Zápis a Moje kurzy (Zákazník)
      US-11 Nezávazná registrace na běh kurzu
      US-12 Přehled mých zapsaných kurzů
    Modul 4: Správa kurzů a běhů (Lektor)
      US-13 Vytvoření nového kurzu lektorem
      US-14 Vypsání nového termínu kurzu
      US-15 Zobrazení seznamu přihlášených účastníků
    Modul 5: Profil a domovská nástěnka
      US-16 Domovská uvítací nástěnka po přihlášení
      US-17 Správa a editace uživatelského profilu
    Modul 6: Bezpečnost a autorizace
      US-18 Řízení přístupu na základě rolí RBAC
      US-19 Ochrana proti podvržení požadavků CSRF
    Modul 7: Navigace a UX
      US-20 Externí odkaz Kitner v horní navigaci
      US-21 Navigační odkazy na přihlašovací stránce
      US-22 Indikace načítání obsahu stránek
      US-23 Ošetření neexistující adresy 404
      US-24 Dostupnost navigace na mobilních zařízeních
      US-25 Zpětná vazba a ošetření chyb při komunikaci se serverem
      US-26 Titulek záložky prohlížeče
```

---

## 3. Detailní specifikace User Stories

---

### Modul 1: Autentizace a správa uživatelského sezení (Authentication)

#### US-01: Registrace zákaznického účtu s automatickým přihlášením
- **Jako:** Nový zájemce o vzdělávání
- **Chci:** Zaregistrovat si nový uživatelský účet zadáním svého jména, e-mailu a hesla s potvrzením
- **Abych:** Získal zákaznický přístup a mohl se přihlašovat na vypsané kurzy
- **Akceptační kritéria:**
  - Registrační formulář obsahuje pole pro jméno, e-mail, heslo a potvrzení hesla.
  - Všechna formulářová pole jsou povinná.
  - E-mailová adresa musí být v platném formátu a v systému unikátní (nelze registrovat již existující e-mail).
  - Zadaný e-mail je před validací normalizován (odstranění mezer na začátku a konci) a systém je při ověřování unikátnosti necitlivý na velikost písmen.
  - Heslo musí splňovat definovaná bezpečnostní pravidla a musí se přesně shodovat s potvrzovacím polem.
  - V případě neplatně vyplněných údajů zůstává uživatel na formuláři a pod příslušnými poli se zobrazí srozumitelná chybová hlášení.
  - Po úspěšné registraci je uživateli automaticky přiřazena role zákazníka, je rovnou přihlášen do systému a přesměrován na domovskou stránku.
  - Na stránce registrace je k dispozici přímý odkaz pro přihlášení již existujících uživatelů a odkaz pro obnovu zapomenutého hesla.
  - Při přechodu na registrační formulář z přihlášení se automaticky vymažou předchozí validační chyby z přihlašovacího formuláře.

#### US-02: Přihlášení do aplikace
- **Jako:** Registrovaný uživatel (zákazník nebo lektor)
- **Chci:** Zadat svůj e-mail a heslo na přihlašovací stránce
- **Abych:** Získal přístup ke všem funkcím a oprávněním příslušejícím mé roli
- **Akceptační kritéria:**
  - Přihlašovací formulář obsahuje pole pro e-mail a heslo.
  - Obě pole jsou povinná – při odeslání prázdného formuláře je uživatel upozorněn na chybějící údaje.
  - Zadaný e-mail je tolerantní k velikosti písmen (case-insensitive) a systém automaticky ořezává mezery před a za adresou.
  - Při zadání neexistujícího e-mailu nebo chybného hesla systém přístup odmítne a zobrazí jednotnou chybovou zprávu o neplatných údajích (ochrana proti odhadování registrovaných e-mailů).
  - Po úspěšném ověření údajů je uživatel přihlášen a přesměrován do systému na domovskou stránku.
  - Horní navigace se okamžitě přizpůsobí přihlášenému stavu: skryje se volba pro přihlášení a zpřístupní se privátní sekce (přehled kurzů, moje kurzy, domovská stránka, profil, odhlášení).
  - Formulář plně podporuje přístupné ovládání z klávesnice: přechod mezi prvky klávesou `Tab` (Email ➔ Heslo ➔ Přihlásit) a odeslání stiskem klávesy `Enter`.
  - Přihlášení uživatele přetrvává i po obnovení stránky v prohlížeči (reload / F5) a navigace i dostupný obsah odpovídají jeho roli.
  - Při přechodu na přihlašovací formulář z registrace se automaticky vymažou předchozí validační chyby z registračního formuláře.

#### US-03: Bezpečné odhlášení ze systému
- **Jako:** Přihlášený uživatel
- **Chci:** Mít v horní navigaci trvale dostupnou možnost se odhlásit
- **Abych:** Bezpečně ukončil své sezení a zabránil neoprávněnému přístupu k mému účtu
- **Akceptační kritéria:**
  - Tlačítko pro odhlášení je pro přihlášeného uživatele trvale viditelné v horní navigační liště.
  - Kliknutím na odhlášení dojde k okamžitému zneplatnění uživatelského sezení a smazání přístupových cookies/tokenů.
  - Uživatel je přesměrován na výchozí veřejnou stránku a v navigaci se opět zobrazí volba pro přihlášení.
  - Po odhlášení již nelze přistupovat k privátním funkcím ani k profilu uživatele.

#### US-04: Žádost o obnovu zapomenutého hesla
- **Jako:** Uživatel, který zapomněl své heslo
- **Chci:** Zadat svůj e-mail na stránce obnovy hesla a požádat o resetovací odkaz
- **Abych:** Mohl bezpečně nastavit nové heslo ke svému účtu
- **Akceptační kritéria:**
  - Formulář obsahuje pole pro e-mail a odesílací tlačítko.
  - Pole je povinné a ověřuje se platný formát e-mailové adresy.
  - Pokud e-mail není zadán nebo má chybný formát, formulář zobrazí validační chybu.
  - Po odeslání platné žádosti systém vygeneruje bezpečný, časově omezený resetovací odkaz a v rozhraní zobrazí potvrzení o odeslání požadavku.

#### US-05: Dokončení změny hesla pomocí tokenu
- **Jako:** Uživatel s platným resetovacím odkazem
- **Chci:** Zadat nové heslo a jeho potvrzení
- **Abych:** Nahradil zapomenuté heslo novým a mohl se přihlásit
- **Akceptační kritéria:**
  - Stránka ověří platnost resetovacího tokenu předaného v odkazu.
  - Formulář vyžaduje zadání nového hesla a jeho kontrolní potvrzení.
  - Heslo musí splňovat bezpečnostní pravidla a obě zadaná pole se musí shodovat.
  - Po úspěšném uložení nového hesla systém zobrazí potvrzovací zprávu a nabídne přímý odkaz pro přihlášení novými údaji.
  - V případě neplatného nebo vypršeného odkazu je uživatel informován o neplatnosti požadavku.

#### US-06: Ověření e-mailové adresy (Email Verification)
- **Jako:** Registrovaný uživatel nebo provozovatel portálu
- **Chci:** Aby bylo vlastnictví zadané e-mailové adresy ověřováno potvrzovacím odkazem s možností vyžádat si odkaz znovu
- **Abych:** Měl jistotu, že uživatelský účet je svázán se skutečnou a ověřenou e-mailovou schránkou
- **Akceptační kritéria:**
  - Po registraci systém vygeneruje a odešle na uživatelův e-mail časově omezený, bezpečně podepsaný ověřovací odkaz.
  - Otevření platného odkazu označí e-mail uživatele za ověřený a uživatel je informován o úspěšném dokončení ověření.
  - Pokus o ověření s pozměněným nebo vypršeným odkazem je systémem zamítnut.
  - Uživatel má možnost z aplikace požádat o opětovné zaslání nového ověřovacího odkazu, pokud původní neobdržel nebo expiroval.
  - Znovuzaslání ověřovacího e-mailu je chráněno časovým limitem proti zahlcení.

#### US-07: Ochrana proti útokům hrubou silou na přihlášení (Rate Limiting)
- **Jako:** Správce systému
- **Chci:** Aby systém omezoval počet opakovaných neúspěšných pokusů o přihlášení
- **Abych:** Zabránil slovníkovým útokům a pokusům o neoprávněné prolomení hesel
- **Akceptační kritéria:**
  - Systém sleduje počet po sobě jdoucích neúspěšných pokusů o přihlášení pro daný e-mail a přístupové místo.
  - Uživatel má povolen limit maximálně 5 neúspěšných pokusů.
  - Při překročení tohoto limitu dojde k dočasné blokaci dalších pokusů a systém uživateli oznámí počet sekund, po které musí vyčkat.
  - Po úspěšném přihlášení se počítadlo neúspěšných pokusů automaticky vynuluje.

---

### Modul 2: Katalog a detail kurzů (Courses Catalog)

#### US-08: Prohlížení katalogu kurzů
- **Jako:** Návštěvník nebo registrovaný student
- **Chci:** Zobrazit přehledný katalog všech nabízených kurzů
- **Abych:** Měl přehled o dostupných vzdělávacích tématech, cenách a kapacitách
- **Akceptační kritéria:**
  - Stránka katalogu přehledně zobrazuje seznam všech aktuálně nabízených kurzů.
  - U každého kurzu je zobrazen název, stručný popis, maximální kapacita účastníků a cena zaokrouhlená na celé koruny.
  - Má-li kurz nahrán grafický náhled, zobrazí se u karty kurzu; v opačném případě se zobrazí neutrální výchozí obrázek.
  - Z každé karty kurzu je možné přejít na podrobný detail vybraného kurzu.
  - Pokud si katalog prohlíží nepřihlášený návštěvník, pod nabídkou kurzů se zobrazí výzva k registraci s přímým odkazem.

#### US-09: Zobrazení detailu kurzu a vypsaných termínů
- **Jako:** Zájemce o konkrétní kurz
- **Chci:** Zobrazit podrobné informace o vybraném kurzu a seznam všech jeho vypsaných termínů
- **Abych:** Zjistil přesná data konání a aktuální obsazenost jednotlivých běhů
- **Akceptační kritéria:**
  - Detail kurzu zobrazuje kompletní název kurzu, podrobný obsahový popis, náhledový obrázek a cenu kurzu.
  - Stránka obsahuje sekci se seznamem všech vypsaných termínů (běhů) daného kurzu.
  - U každého termínu je zobrazeno datum zahájení, datum ukončení a aktuální poměr obsazenosti vůči celkové kapacitě (např. *3/12*).
  - Nepřihlášeným návštěvníkům se na konci stránky zobrazí výzva k vytvoření účtu.

#### US-10: Vizuální indikace a zamezení zápisu při naplněné kapacitě
- **Jako:** Zákazník vybírající si termín kurzu
- **Chci:** Mít možnost se přihlásit pouze na termíny, které mají volná místa
- **Abych:** Se nepokoušel registrovat na již plně obsazené běhy
- **Akceptační kritéria:**
  - Tlačítko pro nezávaznou registraci se přihlášenému zákazníkovi zobrazuje pouze u běhů, které mají volnou kapacitu.
  - Kliknutí na registraci přesměruje zákazníka do objednávkového formuláře daného běhu.
  - Pokud je kapacita běhu zcela naplněna, možnost registrace se nenabízí a termín je indikován jako plně obsazený.

---

### Modul 3: Zápis na kurz a Moje kurzy (Role: Zákazník)

#### US-11: Nezávazná registrace na běh kurzu s validací IČO a telefonu
- **Jako:** Přihlášený zákazník
- **Chci:** Dokončit nezávaznou registraci na zvolený termín kurzu zadáním svého IČO a telefonního čísla
- **Abych:** Si zarezervoval místo a předal organizátorovi kontaktní a fakturační údaje
- **Akceptační kritéria:**
  - Registrační formulář obsahuje pole pro IČO, telefonní číslo a potvrzovací tlačítko.
  - Telefonní číslo je povinné a musí obsahovat alespoň 9 číslic.
  - Pokud uživatel zadá IČO, systém prověří jeho platnost pomocí oficiálního algoritmu kontrolního součtu (8místné číslo s váženým součtem modulo 11).
  - V případě neplatného telefonu nebo IČO je uživatel upozorněn chybovou hláškou u daného pole a formulář se neodešle.
  - Zápis na kurz je povolen výhradně uživatelům v roli zákazníka.
  - Zákazník se nemůže opakovaně zapsat na stejný běh kurzu, na který je již přihlášen – systém duplicitní zápis odmítne a zobrazí srozumitelnou informaci.
  - Zadané IČO a telefon se automaticky uloží do profilu uživatele a vytvoří se vazba přihlášeného studenta na daný běh kurzu.
  - Po úspěšném zápisu obdrží zákazník potvrzení o registraci a je přesměrován do sekce svých zapsaných kurzů.

#### US-12: Přehled mých zapsaných kurzů
- **Jako:** Přihlášený zákazník
- **Chci:** Mít k dispozici přehled všech kurzů a termínů, na které jsem se zapsal
- **Abych:** Měl stálou kontrolu nad svými termíny a místem konání výuky
- **Akceptační kritéria:**
  - Sekce *„Moje kurzy“* je přístupná z navigace pouze pro přihlášené zákazníky.
  - Přehled zobrazuje všechny kurzy, ke kterým má uživatel aktivní zápis.
  - Pokud zákazník zatím není zapsán na žádný běh kurzu, zobrazí se srozumitelný prázdný stav (informace, že nemá žádné zapsané kurzy).
  - Pokud je zákazník zapsán na více různých běhů téhož kurzu, zobrazí se mu v přehledu všechny jeho zapsané běhy (žádný není skryt).
  - U každého zapsaného kurzu se zobrazují klíčové organizační informace:
    - Název, popis a cena kurzu
    - Datum první a poslední lekce
    - Den v týdnu a čas konání lekcí
    - Místo konání nebo forma výuky (např. prezenční adresa či online)
  - Z každého kurzu v přehledu je možné přejít na detail daného kurzu.

---

### Modul 4: Správa kurzů a výuky (Role: Lektor)

#### US-13: Vytvoření nového kurzu s kontrolou poměru stran obrázku
- **Jako:** Přihlášený lektor
- **Chci:** Zadat do systému nový kurz včetně parametrů a náhledového obrázku
- **Abych:** Zveřejnil novou vzdělávací nabídku v katalogu pro studenty
- **Akceptační kritéria:**
  - Možnost vytvořit nový kurz je dostupná výhradně uživatelům s rolí lektora.
  - Formulář vyžaduje vyplnění názvu kurzu, popisu, celkové kapacity a ceny.
  - Kapacita musí být kladné celé číslo a cena číselná hodnota.
  - Formulář umožňuje nahrát grafický soubor náhledu.
  - Systém kontroluje poměr stran nahrávaného obrázku (širokoúhlý formát přibližně 16:9 s povolenou odchylkou do 5 %): nevyhovující obrázek je odmítnut s výzvou k výběru správného formátu.
  - Po úspěšném uložení je nový kurz zařazen do katalogu a lektor je přesměrován do přehledu kurzů.

#### US-14: Vypsání nového běhu (termínu) kurzu
- **Jako:** Přihlášený lektor
- **Chci:** K existujícímu kurzu otevřít nový termín konání s přesným rozvrhem
- **Abych:** Umožnil zájemcům hlásit se na konkrétní termín
- **Akceptační kritéria:**
  - Volba pro vypsání nového termínu je dostupná pouze lektorům u jednotlivých karet kurzů.
  - Formulář vyžaduje zadání data zahájení, data ukončení, dne konání v týdnu, času lekce a místa či formy výuky.
  - Všechna pole termínu jsou povinná.
  - Nový termín se automaticky přiřadí k danému kurzu a propojí se s lektorem, který jej vypsal.
  - Po uložení je lektor přesměrován na detail kurzu, kde je nový termín ihned viditelný.

#### US-15: Zobrazení seznamu přihlášených účastníků pro lektora
- **Jako:** Přihlášený lektor
- **Chci:** Zobrazit přehled všech studentů přihlášených na konkrétní běh kurzu
- **Abych:** Měl k dispozici jejich kontaktní a fakturační údaje pro organizaci docházky a komunikaci
- **Akceptační kritéria:**
  - Možnost zobrazit účastníky běhu je dostupná pouze přihlášeným lektorům z detailu kurzu.
  - Seznam přehledně v tabulce zobrazuje: jméno a příjmení, e-mail, telefon a IČO každého zapsaného studenta.
  - Pokud student IČO nevyplnil, zobrazí se zástupná hodnota *„Neuvedeno“*.
  - Pokud se na daný běh kurzu zatím nepřihlásil žádný účastník, zobrazí se lektorovi srozumitelný prázdný stav.
  - Běžní zákazníci ani nepřihlášení návštěvníci nemají k seznamu účastníků přístup.

---

### Modul 5: Uživatelský profil a domovská nástěnka (User Profile & Dashboard)

#### US-16: Domovská uvítací nástěnka po přihlášení
- **Jako:** Přihlášený uživatel
- **Chci:** Být po úspěšném přihlášení přesměrován na domovskou nástěnku
- **Abych:** Obdržel personalizované uvítání potvrzující mou identitu v systému
- **Akceptační kritéria:**
  - Po přihlášení se uživateli zobrazí uvítací zpráva obsahující jeho jméno.
  - Domovská stránka je přihlášenému uživateli trvale dostupná z horní navigace pod volbou *„Domů“*.

#### US-17: Zobrazení a aktualizace uživatelského profilu
- **Jako:** Přihlášený uživatel
- **Chci:** Prohlížet a upravovat své osobní, kontaktní a fakturační údaje
- **Abych:** Udržoval své kontakty a firemní údaje aktuální
- **Akceptační kritéria:**
  - Formulář profilu předvyplní stávající data uživatele: jméno, e-mail, IČO a telefon.
  - Jméno a e-mail jsou povinná pole; e-mail musí mít platný formát a nesmí být obsazen jiným uživatelem.
  - IČO a telefon slouží jako doplňkové fakturační údaje.
  - Pokud je IČO vyplněno, systém kontroluje jeho formální platnost (kontrolní součet).
  - Pokud je telefon vyplněn, ověřuje se platný formát telefonního čísla.
  - Po úspěšném uložení formuláře je uživatel informován o provedené aktualizaci a přesměrován na domovskou stránku.

---

### Modul 6: Bezpečnost a autorizace (Security & Architecture)

#### US-18: Řízení přístupu na základě rolí (RBAC a autorizace API)
- **Jako:** Systémový administrátor a uživatel dbající na bezpečnost
- **Chci:** Aby veškeré privátní operace a data byly striktně chráněny podle role přihlášeného uživatele
- **Abych:** Zabránil neoprávněné manipulaci s daty a přístupu k citlivým funkcím
- **Akceptační kritéria:**
  - Veřejně přístupný bez přihlášení je pouze katalog kurzů, základní detail kurzu a formuláře přihlášení/registrace.
  - Veškeré privátní operace (zápis na termín, zobrazení mých kurzů, úprava profilu, správa kurzů) vyžadují aktivní přihlášení uživatele; neautentizovaný přístup je odmítnut.
  - Lektorské akce (tvorba kurzu, vypisování termínů, zobrazení účastníků) jsou povoleny výhradně uživatelům s rolí lektora.
  - Běžný zákazník se nemůže dostat k lektorským operacím (požadavek je odmítnut s chybou oprávnění).
  - Lektor se nemůže zapisovat na běhy kurzů (zápis je vyhrazen zákazníkům).
  - Nepřihlášený uživatel pokoušející se přistoupit na privátní stránky (profil, moje kurzy) je automaticky přesměrován na katalog kurzů.
  - Již přihlášený uživatel nemá mít přístup k autentizačním stránkám (`/login`, `/register`, `/forgot-password`, `/password-reset/:token`) – při pokusu o jejich otevření je automaticky přesměrován na domovskou stránku (`/home`).
  - Servisní a údržbové funkce systému (migrace, čištění cache) nesmí být volně vystaveny neautorizovaným návštěvníkům v produkčním prostředí.

#### US-19: Ochrana proti podvržení požadavků (CSRF) a integrita sezení
- **Jako:** Uživatel aplikace
- **Chci:** Aby veškeré formulářové a stavové požadavky byly zabezpečeny proti bezpečnostním hrozbám zneužívajícím otevřené sezení
- **Abych:** Byl chráněn před útoky typu Cross-Site Request Forgery (CSRF) ze škodlivých stránek třetích stran
- **Akceptační kritéria:**
  - Veškeré formulářové požadavky odesílané z klientského rozhraní jsou chráněny platným bezpečnostním CSRF tokenem.
  - Požadavky s neplatným nebo chybějícím tokenem jsou serverem neprodleně odmítnuty.
  - Při každém přihlášení a odhlášení je sezení regenerováno, což zabraňuje únosu sezení (Session Fixation).

---

### Modul 7: Navigace a uživatelský zážitek (Navigation & UX)

#### US-20: Externí odkaz na web „Kitner“ v horní navigaci
- **Jako:** Návštěvník nebo přihlášený uživatel portálu
- **Chci:** Mít v horní navigační liště odkaz na hlavní web provozovatele Kitner
- **Abych:** Mohl kdykoliv přejít na hlavní informační stránky provozovatele mimo testovací portál
- **Akceptační kritéria:**
  - V levé části horní navigační lišty je trvale viditelný brandový odkaz **„Kitner“** pro nepřihlášené i přihlášené uživatele.
  - Kliknutí na tento odkaz přesměruje uživatele na externí web `https://kitner.cz/`.

#### US-21: Přímé odkazy na registraci a obnovu hesla z přihlašovací stránky
- **Jako:** Nepřihlášený uživatel na přihlašovací stránce
- **Chci:** Mít přímo pod přihlašovacím formulářem odkazy pro obnovu zapomenutého hesla a vytvoření nového účtu
- **Abych:** Nemusel tyto možnosti složitě hledat, pokud ještě nemám účet nebo jsem zapomněl heslo
- **Akceptační kritéria:**
  - Přihlašovací stránka obsahuje přímý odkaz na stránku obnovy zapomenutého hesla.
  - Přihlašovací stránka obsahuje přímý odkaz na registrační formulář pro vytvoření nového uživatelského účtu.
  - Kliknutí na příslušný odkaz spolehlivě otevře cílový formulář (obnova hesla / registrace).

#### US-22: Indikace načítání obsahu stránek
- **Jako:** Uživatel prohlížející datové stránky portálu
- **Chci:** Vidět srozumitelnou informaci o tom, že se obsah právě načítá
- **Abych:** Věděl, že aplikace pracuje a stránka nezůstala prázdná ani zamrzlá
- **Akceptační kritéria:**
  - Během načítání dat na stránkách katalogu kurzů, detailu kurzu, *Mých kurzů*, seznamu účastníků a uživatelského profilu se uživateli zobrazuje indikátor načítání (*„Loading…“*).
  - Jakmile jsou data připravena, indikátor načítání zmizí a nahradí jej samotný obsah stránky.

#### US-23: Ošetření neexistující adresy (stránka nenalezena – 404)
- **Jako:** Uživatel, který zadal chybnou nebo neexistující adresu v portálu
- **Chci:** Vidět srozumitelnou informaci, že požadovaná stránka neexistuje, s možností návratu do aplikace
- **Abych:** Nezůstal na prázdné obrazovce a mohl se snadno vrátit zpět k nabídce kurzů
- **Akceptační kritéria:**
  - Při otevření neexistující adresy v rámci portálu se uživateli zobrazí srozumitelná stránka s informací, že požadovaná stránka nebyla nalezena (namísto prázdné bílé obrazovky).
  - Stránka nabízí přehledný způsob návratu zpět do katalogu kurzů nebo na hlavní rozcestník.

#### US-24: Dostupnost navigace na mobilních zařízeních
- **Jako:** Uživatel přistupující na portál z mobilního telefonu nebo úzké obrazovky
- **Chci:** Mít dostupnou horní navigaci i na malých displejích
- **Abych:** Mohl plnohodnotně přecházet mezi katalogem, přihlášením, profilem a dalšími sekcemi i z mobilu
- **Akceptační kritéria:**
  - Na mobilních zařízeních a úzkých oknech prohlížeče zůstávají položky navigace uživateli dostupné (např. prostřednictvím rozbalovacího mobilního menu).
  - Uživatel se z mobilního rozhraní dostane ke všem sekcím odpovídajícím své roli (přehled kurzů, přihlášení/odhlášení, moje kurzy, profil).

#### US-25: Zpětná vazba a ošetření chyb při komunikaci se serverem
- **Jako:** Uživatel pracující s aplikací
- **Chci:** Být srozumitelně informován o výsledku svých akcí i o případných chybách při komunikaci se serverem
- **Abych:** Vždy věděl, zda byla moje akce úspěšně provedena, nebo selhala, a neměl zkreslený přehled o stavu svých dat
- **Akceptační kritéria:**
  - Při selhání načtení obsahu ze serveru (`GET`) nebo při chybě odeslání formuláře (`POST`, např. chyba serveru, překročení limitu požadavků nebo výpadek připojení) zobrazí aplikace uživateli srozumitelnou chybovou zprávu.
  - Při chybě odeslání formuláře aplikace nikdy nezobrazí falešné potvrzení úspěchu a neprovede tiché přesměrování pryč z formuláře (uživatel neztratí přehled o tom, že akce selhala).
  - Po úspěšném uložení či odeslání formulářů poskytuje aplikace jednotnou a srozumitelnou uživatelskou zpětnou vazbu přímo v rozhraní aplikace (nikoli nekonzistentní směs nativních dialogů prohlížeče a tichého přesměrování bez potvrzení).

#### US-26: Titulek záložky prohlížeče
- **Jako:** Uživatel webové aplikace (návštěvník, zákazník i lektor)
- **Chci:** Vidět v záložce prohlížeče jasný a konzistentní titulek aplikace („Testování“)
- **Abych:** Snadno rozpoznal otevřenou aplikaci mezi ostatními záložkami prohlížeče
- **Akceptační kritéria:**
  - Po načtení aplikace je v záložce prohlížeče (`<title>`) nastaven jednotný titulek „Testování“.
  - Titulek záložky zůstává konzistentní napříč stránkami portálu pro nepřihlášeného i přihlášeného uživatele.
