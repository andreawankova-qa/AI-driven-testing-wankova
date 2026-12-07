# 🕵️ Plán komplexního QA auditu projektu (`testovani.kitner.cz`)

## 1. Cíl auditu a závazná pravidla

Cílem je provést **nezávislý, hloubkový a striktně read-only audit** celého projektu automatizovaného testování (`tests/`, `pages/`, `helpers/`, `config/`, `utils/`, `data/`, `docs/`, `.github/`, `.agents/`) pomocí **swarmu specializovaných pracovníků** a vystavit jeden konsolidovaný, prioritizovaný **Audit Report** uložený přímo do `docs/AUDIT_REPORT.md` jako podklad pro následné cílené opravy.

### Zásady provedení (Maker vs. Checker dle `qa-auditor`)
1. **Absolutní zákaz úprav kódu a katalogů během auditu:** Žádný worker ani koordinátor během auditu nemění testy, Page Objecty, konfiguraci, `docs/TEST_CASES.md` ani `docs/JIRA_BUG_REPORTS.md`. Všechny skenery se spouštějí **výhradně bez `--fix`**. Jediným nově vytvořeným souborem v repozitáři je samotný výstupní report `docs/AUDIT_REPORT.md`.
2. **Respektování projektových hooků (`.agents/hooks.json`):**
   - `protect-agents-skills-hooks` zakazuje shellové operace nad `.agents/agents/`, `.agents/skills/`, `.agents/hooks/` a `.agents/hooks.json` (povoleno je jen spouštění skriptů v `skills/*/scripts/` a `agents/scripts/`). Soubory v `.agents/` budou workery čteny výhradně přes `read_file`.
   - `protect-test-cases` chrání `docs/TEST_CASES.md` (čtení přes `read_file`, bez modifikací).
   - `check-bug-dod` hlídá nepopsané pády v Pytest `lastfailed` — pokud během auditu narazíme na dosud neevidovaný pád testu, koordinátor jej jasně zdokumentuje v reportu jako **P0 nález** k rozhodnutí (založení `BR-XX` vs. oprava *Test Bugu* v navazujícím kroku).
3. **Důkazní standard:** Každý nález musí obsahovat přesnou lokaci (`soubor:řádek`, ID testu/US/BR nebo výstup skeneru/screenshot), citaci porušeného pravidla/skillu a konkrétní návrh nápravy.

---

## 2. Schválené parametry auditu

> [!NOTE]
> Následující 3 rozhodnutí jsou závazně zapracována do tohoto plánu:
>
> 1. **Živý běh `pytest`:** Spustit **1× kompletní `pytest --durations=15 --tb=short`** pro získání aktuálních výsledků pádů (křížová kontrola vůči `BR-01`–`BR-27`), reálných časů běhu a podkladů k optimalizaci + analýza flakiness z `docs/test_runs_history.json`.
> 2. **Vlna 2 – Time-boxed živá verifikace a explorace v prohlížeči:** Oddělená druhá vlna přes `browser` subagenta (nikoli `pytest`) s pevným stropem:
>    - **Re-test vybraných starších `BR-XX`:** všechny `Critical` bugy + ty otevřené `BR-XX`, u kterých automatický test ve Vlně 1 nově prošel (podezření na již opravenou chybu).
>    - **Cílená explorace nových bugů (Explorativní Test Charter):** strukturovaná explorace rizikových míst odhalených Vlnou 1 + 3 pevné heuristiky (IDOR/manipulace URL, stav prohlížeče F5/Zpět/dvojklik, Konzole & Network audit tichých chyb).
> 3. **Uložení výsledného reportu:** Finální konsolidovaný report uložit přímo do projektu jako **`docs/AUDIT_REPORT.md`** (jediný nový sledovaný soubor v repozitáři).

---

## 3. Architektura Swarmu a oddělení fází (Vlna 1 vs. Vlna 2)

Statický/běhový audit kódu je **striktně oddělený** od živé explorace bugů v prohlížeči do **dvou navazujících vln**:
- **Vlna 1** běží paralelně (4 workeři) nad kódem, dokumentací, skenery a 1× `pytest` během — bez jakýchkoliv zásahů do prohlížečové explorace.
- **Vlna 2** běží až po dokončení Vlny 1 (1 dedikovaný worker `bug-triage-explorer`) s pevným time-boxem a využívá konkrétní vstupy z Vlny 1 (nově procházející/padající testy a identifikované mezery v pokrytí).

Všichni workeři běží v režimu `workspace: "inherit"` (read-only nad zdrojovým kódem, zápis finálního reportu provádí výhradně koordinátor).

```mermaid
flowchart TD
    COORD["Koordinátor (Orchestrace, Deduplikace, Zápis docs/AUDIT_REPORT.md)"]

    subgraph W1["Vlna 1: Paralelní statický, architektonický a běhový audit (Read-Only)"]
        W_COV["1. coverage-analyst\n(US/AK, RBAC, nové testy)"]
        W_LOC["2. locators-pom-auditor\n(Lokátory, POM, dead code)"]
        W_ASR["3. assertions-tests-auditor\n(Asserty, skilly, AAA, data)"]
        W_INF["4. runtime-infra-auditor\n(Kompletní pytest, výkon, smoke/reg, CI, hooks)"]
    end

    subgraph W2["Vlna 2: Time-Boxed živá kontrola bugů a explorace v prohlížeči"]
        W_BUG["5. bug-triage-explorer\n(Registr BR-XX, re-test Critical + procházejících BR, 3-5 explorací)"]
    end

    OUT["docs/AUDIT_REPORT.md\n(Quality Gate + P0/P1/P2 + Akční plán)"]

    COORD --> W1
    W_COV --> W_BUG
    W_INF --> W_BUG
    W_COV --> COORD
    W_LOC --> COORD
    W_ASR --> COORD
    W_INF --> COORD
    W_BUG --> COORD
    COORD --> OUT
```

---

## 4. Přesná definice rolí ve Swarmu

> [!TIP]
> **Jednotný výstupní kontrakt pro všechny workery (1–5):**  
> Aby se koordinátor nezahltil nekonzistentním textem, každý worker odevzdá výstup výhradně jako:
> 1. **Stručné shrnutí** (max. 5 odrážek + klíčové metriky),
> 2. **Kompaktní tabulku nálezů:** `| Priorita | Lokace (soubor:řádek / ID) | Nález | Porušené pravidlo / Skill | Doporučená náprava |`.

### 🎯 Koordinátor (`coordinator`)
- **Odpovědnost:** Spouští Vlnu 1 a po jejím vyhodnocení předá přesné cíle pro Vlnu 2. Hlídá dodržení read-only pravidel, slučuje výstupy workerů, odstraňuje duplicity, sjednocuje priority (`P0` / `P1` / `P2` / `Info`) a zapisuje finální report do `docs/AUDIT_REPORT.md`.
- **Hotovo (DoD):** Všichni workeři odevzdali strukturovaný výstup, `git status` obsahuje z nových/upravených sledovaných souborů pouze `docs/AUDIT_REPORT.md` (příp. tento plán v `docs/`), report má vyplněné všechny povinné sekce.

---

### 1️⃣ `coverage-analyst` — Pokrytí US/AK, RBAC & Návrh chybějících testů *(Vlna 1)*
- **Vstupy:**
  - `docs/požadavky_ust_podle_src.md`
  - `docs/TEST_CASES.md`, `docs/TRACEABILITY_MATRIX.md`, `docs/pokryti_*.md`
  - `tests/**/*.py`
- **Nástroje / příkazy (read-only):**
  - `python3 .agents/skills/traceability/scripts/scan_traceability.py --verify-markers`
  - Kontrola aktuálního pokrytí přes `docs/story_coverage.html` (nebo běh `generate_story_coverage.py --output reports/story_coverage_audit.html`, aby se neměnil sledovaný soubor v `docs/`).
- **Co kontroluje:**
  1. Které **User Stories a akceptační kritéria (AK)** jsou plně pokryté, částečně pokryté nebo zcela nepokryté (v `TEST_CASES.md` i v reálném kódu `tests/`).
  2. Obousměrnou trasovatelnost (`US` ↔ `TC-xx-MODUL` ↔ `tests/` ↔ `BR-xx`) dle skillu `traceability`.
  3. **RBAC matici** (`Guest` / `Customer` / `Lecturer`) — zda nechybí přímé URL testy oprávnění u citlivých tras.
  4. **Chybějící testy:** Chybějící negativní toky, BVA/EP scénáře (hraniční délky, duplicitní akce, neplatné formáty polí) dle `story-to-testcases`.
  5. **Nadbytečné/duplicitní testy:** Zda některé testy netestují identickou věc dvakrát bez přidané hodnoty.
- **Výstup:** Tabulka pokrytí US/AK + prioritizovaný seznam konkrétních doporučených nových testů (s vazbou na US/AK) + seznam rizikových nepokrytých oblastí pro Vlnu 2.

---

### 2️⃣ `locators-pom-auditor` — Kvalita lokátorů, POM & Zbytečný kód *(Vlna 1)*
- **Vstupy:**
  - `pages/**/*.py` (včetně `pages/components/navbar.py`, `mobile_navbar.py`)
  - `tests/**/*.py`, `helpers/**/*.py`
  - Pravidla ze skillu `.agents/skills/locators/SKILL.md` a `AGENTS.md` (sekce 3 a 5)
- **Nástroje / příkazy (read-only):**
  - `python3 .agents/skills/locators/scripts/scan_locators.py pages/ tests/`
- **Co kontroluje:**
  1. Dodržení 6stupňové priority lokátorů (`get_by_test_id` jako priorita #1, zákaz `page.locator('[data-testid=...]')`, zákaz křehkých XPathů, CSS tříd a indexů `.first`/`.last`/`.nth`).
  2. Striktní **POM-First** pravidlo (žádné přímé lokátory v `tests/`, žádné aserce v `pages/`).
  3. **Zbytečné a nepoužívané lokátory/metody (Dead Code):** Které lokátory, properties nebo metody v `pages/` a `helpers/` nejsou nikde v `tests/` ani v jiných POM volány.
  4. **Duplicity lokátorů:** Zda se společné prvky (navbar, chyby, tlačítka) nedefinují duplicitně mimo `pages/components/` nebo `pages/base_page.py`.
  5. Správnost **Locator Chainingu** (kontextové vyhledávání v kontejneru) a čitelnost rozhraní Page Objectů.
- **Výstup:** Seznam nálezů s `soubor:řádek` rozdělený na: anti-patterny lokátorů, porušení POM hranic, nepoužívané/zbytečné lokátory a metody, duplicity.

---

### 3️⃣ `assertions-tests-auditor` — Kvalita assertů, přemnožené/chybějící asserty & soulad se skilly *(Vlna 1)*
- **Vstupy:**
  - `tests/**/*.py`, `tests/conftest.py`, `pages/**/*.py`
  - Pravidla ze skillů `assertions`, `traceability`, `testcase-to-automation` a `AGENTS.md` (sekce 4, 6, 7, 8, 10)
  - Aktuální data v `docs/TEST_ASSERTIONS_OVERVIEW.md` / `docs/test_assertions_dashboard.html`
- **Nástroje / příkazy (read-only):**
  - `python3 .agents/skills/assertions/scripts/scan_assertions.py tests/ pages/`
- **Co kontroluje:**
  1. **Tvrdé zákazy:** Nativní Python `assert` nad UI, `time.sleep()`, `wait_for_timeout()`, podmíněné `if` aserce, `@pytest.mark.xfail` maskující chyby aplikace, aserce uvnitř `pages/`.
  2. **Chybějící asserty (mělké testy):**
     - Zda klíčové toky dodržují **3úrovňové ověření stavu** (*Routing* + *Session* + *Data State / UI Feedback*).
     - Nebezpečné negativní aserce (`not_to_be_visible` bez předchozího ustálení stavu).
     - Testy, které končí jen kontrolou URL nebo obecného kontejneru.
  3. **Příliš mnoho / redundantních assertů (Over-assertion):**
     - *Kritérium:* Samotný počet assertů není automaticky chyba (např. **>10 assertů** v jednom testu je pouze signál k prověření; 3–5 smysluplných assertů pro 3úrovňové ověření je zdravý standard).
     - Označit pouze reálné **god tests** (sloučení 2+ nesouvisejících scénářů do jednoho testu), redundantní opakování téže kontroly na každém kroku nebo kontrolu křehkých implementačních detailů místo byznys chování.
  4. **Kontrola falešného pokrytí (Spec vs. Kód drift):**
     - Namátková kontrola vybraných testů (min. 1–2 z každé domény), zda test reálně provádí kroky a aserce popsané u odpovídajícího `TC-xx` v `docs/TEST_CASES.md` (prevence situace, kdy má test v docstringu `TC-xx`, ale klíčovou část scénáře vynechává).
  5. **Soulad existujících testů s `AGENTS.md` a skilly:**
     - AAA struktura (*Arrange / Act / Assert*), docstring začínající `TCxx:`, anglické názvy v kódu a české docstringy/komentáře.
     - Absenci hardcoded URL, credentials a statických dat (použití `config/settings.py`, `data/*.json`, `utils/data_generator.py`).
     - Správné použití `@pytest.mark.parametrize` a obou typů markerů (doménový + `smoke`/`regression`).
- **Výstup:** Seznam nálezů s `soubor:řádek` + přehled testů s **chybějícími asserty** vs. **přemnoženými asserty** + celkové hodnocení souladu se skilly.

---

### 4️⃣ `runtime-infra-auditor` — Kompletní `pytest` běh, stabilita, výkon, CI/CD & Agentická vrstva *(Vlna 1)*
- **Vstupy:**
  - `pyproject.toml`, `.github/workflows/tests.yml`, `config/settings.py`, `.env.example`, `utils/data_generator.py`, `data/`
  - `docs/test_runs_history.json`, `docs/TEST_EXECUTION_REPORT.md`, `docs/run.log`
  - `.agents/hooks.json`, `.agents/skills/*/SKILL.md`, `.agents/agents/test-assertions-tracker.md` (čteno přes `read_file`)
- **Nástroje / příkazy (read-only nad kódem):**
  - `pytest --durations=15 --tb=short` (1× kompletní běh celé sady; HTML výstup jde do ignorované složky `reports/html/report.html`).
- **Co kontroluje:**
  1. **Aktuální výsledky běhu a flakiness:** Kompletní seznam `passed / failed / skipped`, identifikace nově padajících nebo nově procházejících testů a analýza historie v `docs/test_runs_history.json` (nestabilní testy, závislost na pořadí, kolize dat).
  2. **Výkon a optimalizace:** Top 15 nejpomalejších testů a příčiny (zbytečné opakované UI přihlašování, dlouhé sekvence, které lze zefektivnit).
  3. **Složení `smoke` vs. `regression`:** Kolik testů má `@pytest.mark.smoke`, jak dlouho trvá smoke běh a zda pokrývá všechny klíčové kritické cesty (ani málo, ani přebujelé).
  4. **Architektura, konfigurace a CI/CD:** Soulad `pyproject.toml`, `.github/workflows/tests.yml` (např. `.env` / secrets, reportování, prohlížeče), bezpečnost `.env.example` a `config/settings.py`, idempotence `utils/data_generator.py`.
  5. **Agentická vrstva:** Soulad `.agents/hooks.json`, skillů a `test-assertions-tracker` — zda si některá pravidla neprotiřečí nebo neodkazují na zastaralé cesty/počty US.
- **Výstup:** Metriky běhu a výkonu, seznam pádů pro Vlnu 2, seznam flaky/rizikových testů, hodnocení `smoke` sady, nálezy z CI/CD a agentické vrstvy.

---

### 5️⃣ `bug-triage-explorer` — Registr chyb (`BR-XX`), Time-Boxed Re-test & Explorace nových bugů *(Vlna 2)*
- **Vstupy:**
  - `docs/JIRA_BUG_REPORTS.md` (`BR-01` až `BR-27`), `docs/production_bugs.json`
  - Výsledky běhu z `runtime-infra-auditor` a riziková nepokrytá místa z `coverage-analyst`
  - Pravidla ze skillů `bug_reporting` a `bug_verification`
- **Nástroje / postup (time-boxed):**
  - Křížová kontrola `JIRA_BUG_REPORTS.md` ↔ padající testy z Vlny 1 ↔ `TEST_CASES.md`.
  - Delegace živé kontroly v prohlížeči na vestavěného `browser` subagenta (nikoli `pytest`):
    1. **Re-test vybraných otevřených `BR-XX`:**
       - Všechny `Critical` bugy (`BR-01`, `BR-12`).
       - Všechny otevřené `BR-XX`, u kterých odpovídající automatický test ve Vlně 1 nově prošel (ověření, zda chyba nebyla opravena nebo zda test nebyl oslaben).
    2. **Cílená explorace nových bugů (Explorativní Test Charter — max. 4 zaměřené oblasti):**
       - **IDOR / manipulace URL:** přímé zadání cizího/neexistujícího/nečíselného ID kurzu či běhu, obcházení RBAC tras.
       - **Stav prohlížeče a souběh:** F5/refresh uprostřed vyplněného formuláře, tlačítko *Zpět* po odhlášení, rychlý dvojklik na odesílací tlačítko.
       - **Konzole & Network audit:** kontrola JS chyb v konzoli prohlížeče a tichých HTTP `4xx`/`5xx` odpovědí na pozadí při běžném průchodu hlavními stránkami.
       - **Mezery z Vlny 1 & prvky mimo specifikaci:** cílená prověrka nepokrytých oblastí z `coverage-analyst` a případných formulářových polí/stavů v živém UI, které nejsou popsány v `docs/požadavky_ust_podle_src.md`.
- **Co kontroluje:**
  1. Zda **všechny** padající testy mají odpovídající `BR-XX` záznam a správné provázání na `US-xx` a `TC-xx`.
  2. Zda v registru nejsou **zastaralé** bugy (již opravené v aplikaci) nebo nekonzistence metadat (chybějící screenshot, neaktuální stav).
  3. **Kandidáti na nové bugy** (kroky reprodukce, očekávané vs. skutečné chování, doporučená Severity/Priority — bez automatického zápisu do `JIRA_BUG_REPORTS.md` před schválením).
- **Výstup:** Auditní tabulka `BR-01`–`BR-27` (aktuálnost + vazba na testy) + výsledky re-testů + seznam případných nově nalezených kandidátů na `BR-28+`.

---

## 5. Pevná struktura výsledného Audit Reportu (`docs/AUDIT_REPORT.md`)

Koordinátor sestaví jeden konsolidovaný dokument uložený do **`docs/AUDIT_REPORT.md`** s touto pevnou strukturou:

```markdown
# 🕵️ Komplexní QA Audit Report – testovani.kitner.cz
**Datum auditu:** YYYY-MM-DD | **Režim:** Read-Only | **Celkový verdikt Quality Gate:** [PASSED | PASSED WITH WARNINGS | FAILED]

## 1. Exekutivní shrnutí & Quality Gate Dashboard
- Přehledová tabulka 8 pilířů (Stav ✅/⚠️/❌, počet P0 / P1 / P2 nálezů, klíčová metrika):
  1. Pokrytí User Stories & AK
  2. Lokátory & Page Object Model (vč. dead code)
  3. Aserce & Kvalita testů (chybějící vs. přemnožené)
  4. Soulad se skilly & AGENTS.md
  5. Stabilita, výkon & smoke/regression
  6. Registr bugů (BR-XX) & Nové defekty
  7. Architektura, testovací data & CI/CD
  8. Agentická vrstva (skilly, hooky, dashboard)
- Top 5 nejrizikovějších zjištění (Executive Highlights).

## 2. Konsolidovaná matice nálezů podle priority
| ID | Priorita | Oblast | Lokace (`soubor:řádek` / ID) | Popis nálezu | Porušené pravidlo / Skill | Doporučená náprava |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| AUD-01 | 🔴 P0 | ... | ... | ... | ... | ... |

*(Definice priorit: 🔴 P0 Blocker = porušení závazných pravidel / falešně zelený test / neevidovaný pád / bezpečnostní mezera; 🟠 P1 High = významná mezera v pokrytí, křehký lokátor, slabý/chybějící assert, flaky riziko; 🟡 P2 Medium = přemnožené asserty, dead code, optimalizace rychlosti, drobné odchylky od konvencí; ℹ️ Info = doporučení ke zlepšení.)*

## 3. Pokrytí User Stories, RBAC & Návrh nových testů
- Souhrnná čísla pokrytí US / AK / TC.
- Seznam nepokrytých nebo částečně pokrytých US/AK a RBAC mezer.
- Prioritizovaný návrh **nových testů k doplnění** (US, AK, typ testu, odůvodnění).
- Identifikované duplicitní/nadbytečné testy (pokud existují).

## 4. Audit lokátorů & Page Objectů (vč. zbytečných prvků)
- Výstup ze `scan_locators.py`.
- Anti-patterny lokátorů a porušení POM hranic (`soubor:řádek`).
- **Zbytečné / nepoužívané lokátory a metody (Dead Code)** v `pages/` a `helpers/`.
- Duplicitní lokátory vhodné ke sloučení do `pages/components/`.

## 5. Audit assertů & Soulad testů se skilly
- Výstup ze `scan_assertions.py` a `scan_traceability.py --verify-markers`.
- **Testy s chybějícími / mělkými asserty** (porušení 3úrovňového ověření, nebezpečné `not_to_be_visible`).
- **Testy s příliš mnoha / redundantními asserty** (over-assertion, god tests).
- Soulad s `AGENTS.md` (AAA, docstringy, jazyk kódu, parametrizace, žádné hardcoded hodnoty).

## 6. Stabilita, výkon & Složení `smoke` vs. `regression`
- Výsledky kompletního běhu `pytest` (`passed / failed / skipped`) a historie flakiness.
- Top 15 nejpomalejších testů a návrhy na zrychlení.
- Analýza `@pytest.mark.smoke` vs. `@pytest.mark.regression`.

## 7. Audit registru chyb (`BR-01`–`BR-27`) & Kandidáti na nové bugy
- Křížová kontrola: padající testy bez `BR-XX` vs. `BR-XX` bez padajícího testu.
- Výsledky živého re-testu vybraných `BR-XX` (stále platné vs. potenciálně opravené).
- **Kandidáti na nově nalezené bugy** (kroky, očekávané vs. skutečné chování, navržená Severity/Priority).

## 8. Architektura, CI/CD & Agentická vrstva
- Kontrola 9 vrstev, `pyproject.toml`, `.github/workflows/tests.yml`, `config/settings.py`, `.env.example`, `utils/data_generator.py`.
- Kontrola souladu `.agents/hooks.json`, skillů a dashboardu.

## 9. Navrhovaný akční plán nápravy (po fázích)
- **Fáze 1 (Rychlé opravy / P0):** ...
- **Fáze 2 (Kvalita lokátorů, assertů a čištění dead code / P1–P2):** ...
- **Fáze 3 (Doplnění chybějících testů a aktualizace bug registru):** ...
```

---

## 6. Verification Plan (Ověření kvality samotného auditu)

Po dokončení práce swarmu koordinátor před odevzdáním ověří:
1. **Read-Only integrita:** Spuštění `git status --short` potvrdí, že všechny zdrojové a katalogové soubory (`tests/`, `pages/`, `helpers/`, `config/`, `utils/`, `docs/TEST_CASES.md`, `docs/JIRA_BUG_REPORTS.md`) zůstaly **100 % netknuté**. Jediným souborem zapsaným koordinátorem je `docs/AUDIT_REPORT.md` *(případná automatická aktualizace `docs/test_assertions_dashboard.html` a `docs/run.log` vyvolaná PostToolUse hookem `sync-test-assertions-html` po běhu `pytest` je očekávaným vedlejším efektem)*.
2. **Úplnost skenerů a běhu:** Proběhly všechny 3 statické skenery (`scan_assertions.py`, `scan_locators.py`, `scan_traceability.py --verify-markers`) bez `--fix` i 1× kompletní `pytest --durations=15 --tb=short`.
3. **Ověřitelnost nálezů:** Každý P0 a P1 nález má konkrétní `soubor:řádek` nebo odkaz na `US-xx` / `TC-xx` / `BR-xx`.
4. **Deduplikace:** Nálezy hlášené více workery jsou v konsolidované matici uvedeny pouze jednou s jednoznačným ID `AUD-XX`.
