# 🕵️ Komplexní QA Audit Report – testovani.kitner.cz
**Datum auditu:** 2026-12-06 | **Režim:** Read-Only (Maker vs. Checker) | **Celkový verdikt Quality Gate:** ❌ **FAILED**

---

## 1. Exekutivní shrnutí & Quality Gate Dashboard

Komplexní read-only audit celého projektu (`tests/`, `pages/`, `helpers/`, `config/`, `utils/`, `data/`, `docs/`, `.github/`, `.agents/`) provedl 5členný swarm ve dvou vlnách (Vlna 1: `coverage-analyst`, `locators-pom-auditor`, `assertions-tests-auditor`, `runtime-infra-auditor`; Vlna 2: `bug-triage-explorer`).

Ačkoliv projekt dosahuje **0 neshod v automatických statických skenerech** (`scan_locators.py` a `scan_assertions.py`) a **99,2 % katalogového pokrytí** (`119 / 120` TC v kódu napříč `26 / 26` US), celkový verdikt Quality Gate je **FAILED** kvůli kritickým nálezům (9× P0): falešnému pokrytí u 5 klíčových testů (včetně smoke testu `TC-32-LEC`, který neodesílá formulář), 18 padajícím testům bez vazby na `BR-XX` (včetně nově padajícího smoke testu `TC-40-PRF`), rozbitým auditním skenerům pro třímístná ID `TC-100..120` / modul `NAV` a konfliktu aktivního hooku `protect-test-cases`.

### Přehled 8 pilířů Quality Gate

| # | Pilíř auditu | Stav | P0 | P1 | P2 | Info | Klíčová metrika |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | **Pokrytí User Stories & AK** | ⚠️ | 2 | 4 | 4 | 1 | `26/26` US (120 TC), `119/120` v kódu; `2/26` US plně bez vad, kritické RBAC mezery |
| 2 | **Lokátory & Page Object Model (vč. dead code)** | ⚠️ | 0 | 3 | 12 | 2 | `scan_locators.py`: **0 neshod**; ale **34× dead code**, **5× duplicita**, skrytý index `.all()[0]` |
| 3 | **Aserce & Kvalita testů (chybějící vs. přemnožené)** | ❌ | 3 | 6 | 3 | 1 | `scan_assertions.py`: **0 neshod**; ale **5× P0 Spec vs. Kód drift**, **12 mělkých**, **9 god tests** |
| 4 | **Soulad se skilly & AGENTS.md** | ⚠️ | 0 | 2 | 5 | 2 | `140/140` funkcí má kanonické `TC-xx` + oba markery; 43 starších testů bez AAA komentářů |
| 5 | **Stabilita, výkon & `smoke` / `regression`** | ❌ | 1 | 1 | 2 | 0 | `pytest`: **96 passed / 82 failed / 0 skipped** (53,9 %, **15 min 14 s**); 51 smoke (18 failed) |
| 6 | **Registr bugů (`BR-XX`) & Nové defekty** | ❌ | 1 | 2 | 1 | 1 | `27/27` BR má padající test; **18 TC padá bez BR**; **6 nových kandidátů (`BR-28..33`)** |
| 7 | **Architektura, testovací data & CI/CD** | ⚠️ | 0 | 1 | 3 | 1 | 9 vrstev dodrženo; hardcoded hesla v `settings.py`/`.env.example`, CI bez secrets a timeoutu |
| 8 | **Agentická vrstva (skilly, hooky, dashboard)** | ❌ | 2 | 2 | 3 | 1 | `scan_traceability.py` a `generate_story_coverage.py` ignorují `TC-100..120` a `NAV`; hook blokuje zápis |

*(Pozn.: Součet unikátních deduplikovaných nálezů v konsolidované matici níže: **9× 🔴 P0**, **17× 🟠 P1**, **24× 🟡 P2**, **6× ℹ️ Info** — celkem **56 unikátních nálezů**.)*

### Top 5 nejrizikovějších zjištění (Executive Highlights)
1. **Falešně zelené kritické testy (Spec vs. Kód drift — `AUD-01`, `AUD-02`, `AUD-03`, `AUD-04`, `AUD-05`):** Smoke test `TC-32-LEC` vyplní formulář kurzu, ale **nikdy nezavolá `submit()`**; `TC-45-SEC` neověřuje zákaz zápisu lektora; `TC-38-LEC` je 100% duplicita `TC-44-SEC` a vůbec netestuje `/courses/:id/participants`; `TC-47-SEC` nikdy nevyhodnotí `logged_out_cookies`.
2. **18 padajících testů bez vazby na `BR-XX` včetně nové smoke regrese `TC-40-PRF` (`AUD-08`, `AUD-09`):** `TC-40-PRF` nově selhává kvůli race condition v `Profile.jsx:94-95` (`postData()` bez `await` před `navigate('/home')`); dalších 17 padajících testů (z toho 3 smoke) nemá trasovací odkaz v `docs/JIRA_BUG_REPORTS.md` (14× chybějící vazba na existující BR, 2× nové Product Bugy `BR-28`/`BR-30`, 1× Test Bug `TC-26-CRS`).
3. **Rozbité auditní a reportovací skripty pro `TC-100..120` a modul `NAV` (`AUD-06`):** `scan_traceability.py` i `generate_story_coverage.py` používají regex `\d{2}` a neznají modul `NAV`, takže zkreslují všechny QA metriky (`84,8 %` místo `99,2 %`, řadí `US-20..26` pod `SEC`).
4. **Neprověřené RBAC trasy a bezpečnostní mezery v AUT (`AUD-10`, `AUD-11`):** V `App.jsx` chybí SPA role guard pro `/courses/:id/participants` (pád Reactu na HTTP 403), `/courses/:id/create-iteration` (Zákazník) i `/courses/:id/register` (Lektor); `CourseController.php:67-71` ukládá nahrané soubory do `public/` bez validace MIME typu (kandidáti `BR-31`–`BR-33`).
5. **Výkon běhu a blokující konfigurace hooků (`AUD-07`, `AUD-23`, `AUD-24`):** Celá sada 178 testů běží sekvenčně **15 min 14 s** bez `pytest-xdist` a `storage_state`; současně aktivní `PreToolUse` hook `protect-test-cases` tvrdě blokuje (`deny`) zápis do `tests/` a `docs/TEST_CASES.md`, což brání standardnímu vývojovému workflow dle `AGENTS.md` §9.

---

## 2. Konsolidovaná matice nálezů podle priority

*(Definice priorit: 🔴 **P0 Blocker** = porušení závazných pravidel / falešně zelený test / neevidovaný pád / bezpečnostní mezera / nefunkční auditní nástroj; 🟠 **P1 High** = významná mezera v pokrytí, křehký lokátor, slabý/chybějící assert, flaky riziko; 🟡 **P2 Medium** = přemnožené asserty, dead code, optimalizace rychlosti, drobné odchylky od konvencí; ℹ️ **Info** = doporučení ke zlepšení.)*

| ID | Priorita | Oblast | Lokace (`soubor:řádek` / ID) | Popis nálezu | Porušené pravidlo / Skill | Doporučená náprava |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- |
| **AUD-01** | 🔴 P0 | Aserce / Pokrytí | `tests/lecturer/test_lecturer.py:61-82` (`TC-32-LEC`) | Smoke test vyplní formulář tvorby kurzu, ale **nikdy nezavolá `create_page.submit()`** ani neověřuje uložení kurzu a přesměrování do katalogu (`US-13 AK-6`, falešný smoke pass). | Spec vs. Kód drift, `assertions` (#2, #8), `AGENTS.md` §6 | Doplnit `create_page.submit()` s unikátním názvem přes `utils/data_generator.py` a 3úrovňovou validaci (URL `/courses`, session, výskyt kurzu). |
| **AUD-02** | 🔴 P0 | Aserce / RBAC | `tests/security/test_security.py:68-76` (`TC-45-SEC`) | Test zákazu zápisu lektora (`US-11 AK-5`, `US-18 AK-5`) kontroluje pouze tlačítko „Přidat kurz“ v katalogu; neotevírá detail kurzu, `/courses/:id/register` ani netestuje `POST /api/courses/enroll/:id`. | Spec vs. Kód drift, `assertions` (#8), `AGENTS.md` §6, §10 | Otevřít detail kurzu, ověřit absenci `registration_link`, přímý přístup na `/courses/:id/register` a zamítnutí `POST /api/courses/enroll/:id` (HTTP 403). |
| **AUD-03** | 🔴 P0 | Aserce / RBAC | `tests/lecturer/test_lecturer.py:211-220` (`TC-38-LEC`) & `tests/security/test_security.py:56-65` (`TC-44-SEC`) | 100% duplicitní implementace (oba testují jen `Customer -> /courses/create`) a oba končí jedinou negativní asercí `not_to_be_visible()` bez pozitivního ustálení URL. Skutečná specifikace `TC-38-LEC` (`/courses/:id/participants` pro Customer i Guest) je zcela nepokryta; `TC-44-SEC` netestuje přímý `POST`. | `assertions` (#5, #8), `traceability` (#4), `AGENTS.md` §4 | Přepsat `TC-38-LEC` na `/courses/:id/participants` + `GET /api/courses/iterations/:id/enrolled` (Customer i Guest); v `TC-44-SEC` doplnit `POST` test; u obou nejprve pozitivně ověřit redirect/403. |
| **AUD-04** | 🔴 P0 | Aserce / Security | `tests/security/test_security.py:95-118` (`TC-47-SEC`) | Proměnná `logged_out_cookies` (ř. 115) se nikdy nevyhodnocuje — chybí aserce, že se `laravel_session` po odhlášení změnilo/regenerovalo (`US-19 AK-3`). | Spec vs. Kód drift (`TC-47-SEC` krok 3), `AGENTS.md` §6 | Doplnit `assert logged_out_session != logged_in_session` (nebo ověření smazání cookie). |
| **AUD-05** | 🔴 P0 | Aserce / Security | `tests/security/test_security.py:80-91` (`TC-46-SEC`) | Ověřuje pouze přítomnost `XSRF`/`session` cookie (akceptuje i jen `session` bez `XSRF-TOKEN`) a neověřuje odmítnutí požadavku s neplatným/chybějícím CSRF tokenem (krok 2 specifikace). | Spec vs. Kód drift (`TC-46-SEC`), `assertions` | Vyžadovat explicitně `XSRF-TOKEN` a doplnit negativní `POST` bez/s neplatným CSRF tokenem (HTTP 419/403), příp. sjednotit s `TC-114-SEC`. |
| **AUD-06** | 🔴 P0 | Agentická vrstva | `.agents/skills/traceability/scripts/scan_traceability.py:35-112` & `.agents/skills/story_coverage/scripts/generate_story_coverage.py:28-35,86-98` | Regex `\d{2}` ignoruje 21 třímístných TC (`TC-100..120`) a chybí konfigurace modulu `NAV` (`US-20..26`). `scan_traceability.py` falešně hlásí 14 chybějících `NAV` testů a 19 neprovázaných `TC-100..114`; `generate_story_coverage.py` řadí `US-20..26` do modulu `SEC`. | `traceability` (#1, #4), `story_coverage` | Rozšířit regexy na `\d{2,3}`, doplnit `US-20..26` a modul `NAV` (`tests/navigation`) v obou skriptech a přegenerovat `docs/TRACEABILITY_MATRIX.md` i `docs/story_coverage.html`. |
| **AUD-07** | 🔴 P0 | Agentická vrstva | `.agents/hooks.json:17-31` (`protect-test-cases`) | Aktivní `PreToolUse` hook tvrdě blokuje (`deny`) zápis do `tests/` a `docs/TEST_CASES.md`, což přímo blokuje schválené workflow `story-to-testcases`, `testcase-to-automation` i opravu Test Bugů dle `AGENTS.md` §9. | Konzistence agentické vrstvy, `AGENTS.md` §9 | Dokumentovat záměrný lock v `AGENTS.md`, přepnout na `"ask"`, nebo pro vývojovou fázi nastavit `"enabled": false`. |
| **AUD-08** | 🔴 P0 | Stabilita / Bugy | `tests/profile/test_profile.py:50` (`TC-40-PRF`) & `app_src/kitner/resources/js/pages/Profile.jsx:94-95` | **Nově padající smoke test** (dříve `passed` 1. 12., nyní `FAILED`: expected IČO `'75909448'`, actual `'19429410'`). `Profile.jsx` volá `postData()` bez `await` před `navigate('/home')` (race condition + sdílený `test_user`). | `bug_reporting`, `AGENTS.md` §4, §10 | Živě ověřit v prohlížeči a založit **`BR-29`**; současně v testu přejít na izolovaného uživatele místo sdíleného `test_user`. |
| **AUD-09** | 🔴 P0 | Registr bugů | `docs/JIRA_BUG_REPORTS.md` vs. běh `pytest` (18 TC bez BR) | **18 unikátních padajících `TC-xx`** (včetně 4 smoke: `TC-40-PRF`, `TC-83-AUTH`, `TC-112-SEC`, `TC-119-NAV`) nemá vazbu na žádný `BR-XX` (14× chybějící trasovací odkaz k existujícím BR, 3× nové Product Bugy `BR-28..30`, 1× Test Bug `TC-26-CRS`). | `bug_reporting` (Trasovatelnost), `traceability` | Doplnit chybějící `TC-xx` k `BR-03, 05, 06, 07, 10, 11, 12, 13, 15, 16, 21, 24`; po živé verifikaci založit `BR-28..30` a opravit Test Bug `TC-26-CRS`. |
| **AUD-10** | 🟠 P1 | Pokrytí / RBAC | `tests/security/test_security.py:41-66` (`TC-43-SEC`, `TC-44-SEC`) | Neúplná RBAC matice přímých URL a API: `Guest` netestován na `/courses/create`, `/courses/1/create-iteration`, `/courses/1/participants`, `/courses/1/register`, `/home`; `Customer` netestován na `/courses/1/create-iteration` ani lektorské `POST` API; `TC-43-SEC` neověřuje `to_have_url(courses_page.URL)`. | `US-18 AK-2..6`, `AGENTS.md` §6 | Parametrizovat `TC-43-SEC` (všechny privátní/lektorské URL pro Guest + kontrola redirectu) a `TC-44-SEC` (všechny lektorské URL a API pro Customer). |
| **AUD-11** | 🟠 P1 | Registr bugů / Security | `app_src/kitner/resources/js/App.jsx:39-53` & `CourseController.php:67-71` | Nezaevidované RBAC & upload defekty v AUT: chybí SPA role guard pro `/courses/:id/participants` (pád Reactu `TypeError` po API 403), `/courses/:id/create-iteration` (Zákazník) a `/courses/:id/register` (Lektor); `CourseController::store()` ukládá libovolný soubor bez MIME validace. | `bug_verification`, `bug_reporting` (OWASP A01/A04) | Provést živou verifikaci v prohlížeči a založit kandidáty **`BR-31`**, **`BR-32`**, **`BR-33`** (příp. rozšířit `BR-01`/`BR-24`). |
| **AUD-12** | 🟠 P1 | Lokátory | `pages/course_detail_page.py:25-31` | `available_run_enroll_button` používá `.all()` a skrytý index `buttons[0]` (ztráta auto-waitingu, ekvivalent zakázaného `.first`) s fallbackem na generický `registration_link`. | `locators` (zákaz indexů), `AGENTS.md` §5 | Nahradit kontextovým filtrem konkrétní iterace přes `get_available_iterations()` + `get_iteration_enroll_button()`. |
| **AUD-13** | 🟠 P1 | Lokátory | `pages/courses_page.py:27` (`TC-22-CRS`) | `course_cards = page.get_by_test_id(re.compile(r"^course_"))` matchuje kromě karet i `course_name`, `course_price`, `course_image` apod. (falešně vysoký počet prvků). | `locators` (přesnost lokátorů) | Odstranit `course_cards` a v `tests/courses/test_courses.py:48` použít existující `course_card_items` (`^course_\d+$`). |
| **AUD-14** | 🟠 P1 | POM hranice | `tests/courses/test_courses.py:135` (`TC-26-CRS`) | Přímé volání lokátoru v testu: `course_detail.full_iteration.get_by_test_id("registration_link")`. | `AGENTS.md` §3, `locators` (POM-First) | Použít existující POM metodu `course_detail.get_iteration_enroll_button(course_detail.full_iteration)`. |
| **AUD-15** | 🟠 P1 | Stabilita / Test Bug | `tests/courses/test_courses.py:132` (`TC-26-CRS`) | Test padá bez BR kvůli hardcoded `Kapacita: 12/12` na sdíleném `course_id=1` (data drift / vedlejší efekt `BR-06`/`BR-22`). | `AGENTS.md` §4 (Idempotence), `bug_reporting` (Test Bug) | Nezapisovat do JIRA; upravit test tak, aby si plný běh vytvořil izolovaně (kapacita 1/1) nebo ověřoval obecný plný stav. |
| **AUD-16** | 🟠 P1 | Aserce | `tests/enrollment/test_enrollment.py:103-134` (`TC-29-ENR`, `TC-30-ENR`) | Oba negativní testy končí jedinou mělkou asercí `expect(enrollment_page.form).to_be_visible()` bez ověření URL, `ico_error`/`phone_error` a zachování dat. | `assertions` (#4, #8) | Doplnit `to_have_url`, viditelnost a text `ico_error`/`phone_error` a kontrolu zachování hodnot v polích. |
| **AUD-17** | 🟠 P1 | Aserce | `tests/lecturer/test_lecturer.py:85-120,150-162` (`TC-33-LEC`, `TC-34-LEC`, `TC-36-LEC`) | Všechny tři validační testy končí jen `expect(...form).to_be_visible()` bez ověření URL a `validation_message`. | `assertions` (#4, #8) | Doplnit `to_have_url` a `expect(...validation_message).to_be_visible()` s kontrolou textu. |
| **AUD-18** | 🟠 P1 | Aserce | `tests/profile/test_profile.py:77-100` (`TC-41-PRF`, `TC-42-PRF`) | `TC-41-PRF` má jen `expect(profile_page.form).to_be_visible()` (chybí izolace chyby IČO vs. telefon); `TC-42-PRF` po reloadu ověřuje jen původní e-mail bez `email_error`. | `assertions` (#4, #8) | Doplnit `to_have_url`, `ico_error`/`phone_error` v `TC-41-PRF` a `email_error` v `TC-42-PRF`. |
| **AUD-19** | 🟠 P1 | Aserce | `tests/auth/test_password_reset.py:26-53,80-89,120-147` (`TC-12..19-AUTH`) | `TC-12`/`TC-13` kontrolují jen URL + `submit_button`; `TC-15` má jen 2× `not_to_be_visible()` bez pozitivního ustálení (falešně zelený díky `BR-03`); `TC-19` nekliká na „Znovu odeslat“; `TC-14`/`TC-16..18` používají fiktivní hardcoded tokeny. | `assertions` (#4, #5, #8), Spec vs. Kód drift | Doplnit konkrétní `success_feedback`/`email_error` aserce, v `TC-15` pozitivní kontrolu 404/chyby, v `TC-19` klik na znovuzaslání. |
| **AUD-20** | 🟠 P1 | Aserce / Pokrytí | `tests/auth/test_logout.py:23-33` (`TC-11-AUTH`), `tests/auth/test_register.py:187-225` (`TC-05-AUTH`), `tests/courses/test_courses.py:40-52` (`TC-22-CRS`) | `TC-11-AUTH` neověřuje URL ani krok 2 (Zpět / přístup na `/profile` po logoutu); `TC-05-AUTH` netestuje duplicitní registraci v jiném case; `TC-22-CRS` neověřuje `guest_registration_prompt` a `guest_registration_link` (`US-08 AK-5`). | Spec vs. Kód drift, `assertions` (#2) | Doplnit `to_have_url` + `go_back()`/`/profile` v `TC-11-AUTH`, case-insensitive duplicitu v `TC-05-AUTH` a `guest_registration_prompt` v `TC-22-CRS`. |
| **AUD-21** | 🟠 P1 | Soulad / Spec | `tests/auth/test_login.py:148-154` (`TC-06-AUTH`) vs. `US-26` (`BR-14`) | `test_tc06_auth_title_and_password_masking` asertuje `to_have_title("Testování - přihlášení")`, což je v přímém rozporu s `US-26 AK-1` (`"Testování"`) a `TC-71-NAV`. | `AGENTS.md` §10, `traceability` | Sjednotit očekávaný titulek dle specifikace `US-26` po potvrzení s testerem, aby si testy neprotiřečily. |
| **AUD-22** | 🟠 P1 | Trasovatelnost | `tests/auth/test_login.py:68` vs. `tests/lecturer/test_lecturer.py:166` (`TC-37-LEC`) | Kolize ID `TC-37-LEC` u dvou odlišných testů (login lektora v `test_login.py` vs. tabulka účastníků v `test_lecturer.py`). Zkresluje mapování v `TRACEABILITY_MATRIX.md`. | `traceability` (#1 jednoznačné ID) | Přejmenovat test v `test_login.py:68` (po schválení testerem) pod `TC-06-AUTH` (varianta lektor) a ponechat `TC-37-LEC` jen v `test_lecturer.py`. |
| **AUD-23** | 🟠 P1 | Konfigurace / CI | `config/settings.py:29-36`, `.env.example:15-20`, `.github/workflows/tests.yml:33-35` | Hardcoded testovací hesla (`TajneHeslo123`, `lector@lector.com`) v repozitáři; CI workflow nemá GitHub Secrets (`env:`), `timeout-minutes` ani `upload-artifact` pro screenshoty/trace při selhání. | Bezpečnost konfigurace, `AGENTS.md` §3 | Přesunout hesla do GitHub Secrets + `.env` (v `.env.example` jen placeholdery); v CI doplnit `timeout-minutes: 20` a upload `test-results/`. |
| **AUD-24** | 🟠 P1 | Agentická vrstva | `.agents/hooks/sync_test_assertions_html.py:18,105-108` & `docs/test_runs_history.json:18-31` | Hook spouští sync i při `pytest --collect-only` (což díky `addopts` přepíše `report.html` prázdným reportem) a zapisuje do historie prázdné běhy `total: 0`; historie postrádá baseline celé sady. | Spolehlivost QA metrik, `hook-creator` | V `_PYTEST_CMD_RE` ignorovat `--collect-only`/`--co` a v generátoru neukládat běhy s `total == 0`. |
| **AUD-25** | 🟠 P1 | Dokumentace | `docs/TEST_EXECUTION_REPORT.md:1-285` | Zcela zastaralý report z 12. 10. 2026 (13 testů z neexistujícího `tests/test_demo_login.py`, odkaz na `původní test/` a zakázané přímé selektory). | Konzistence QA dokumentace | Aktualizovat z plného běhu (178 testů), nebo archivovat/odstranit ve prospěch `docs/test_assertions_dashboard.html`. |
| **AUD-26** | 🟠 P1 | Výkon / Smoke | `tests/**/*.py` (`@pytest.mark.smoke`, 51 items) & sekvenční běh (15 min 14 s) | Celá sada běží sekvenčně 914,48 s bez `pytest-xdist` a `storage_state`; `smoke` sada je nafouklá na 51 testů (včetně 8× `TC-58-SEC`, lockout smyček `TC-20`/`TC-87`), ale chybí lektorské vytvoření běhu a účastníci. | Efektivita CI/CD a smoke gate | Zavést `pytest-xdist` + session-scoped `storage_state` fixtures; zeštíhlit `smoke` na ~15–20 klíčových kritických cest. |
| **AUD-27** | 🟡 P2 | Aserce (Over-assertion) | `tests/navigation/test_mobile_navigation.py:71` (`TC-66-NAV`) + 8 BVA testů (`TC-70, 73, 76, 79, 92, 93, 94, 98`) | **9 reálných god tests:** `TC-66-NAV` má **60 asercí** (3 role + 2× logout v 1 testu); 8 BVA testů spojuje 3–5 nezávislých scénářů do 1 metody bez `@pytest.mark.parametrize`. | `AGENTS.md` §4 (parametrize), §8 (izolace) | Rozdělit `TC-66-NAV` dle rolí (Guest/Customer/Lecturer) a BVA multi-scénářové testy parametrizovat (vzor: `TC-108-PRF`). |
| **AUD-28** | 🟡 P2 | Lokátory | `pages/create_course_page.py:21`, `pages/enrollment_page.py:17`, `pages/profile_page.py:27` | `submit_button` / `save_button` hledá generické `page.get_by_test_id("registration_link")` globálně místo řetězení přes `self.form`. | `locators` (#6 Locator Chaining) | Změnit na `self.form.get_by_test_id("registration_link")`. |
| **AUD-29** | 🟡 P2 | Lokátory | `pages/participants_page.py:23` | `table_body_rows = self.table.locator("tbody tr")` používá strukturální CSS selektor, přestože o řádek výš existuje `self.rows` s `get_by_test_id("^participant_row_")`. | `locators` (#1 před #5/6) | V `TC-55-LEC` ověřovat přes `participants_page.rows` a odstranit `table_body_rows`. |
| **AUD-30** | 🟡 P2 | POM hranice | `tests/auth/test_register.py:138` (`TC-04-AUTH`) & `tests/auth/test_login.py:83-85` (`TC-37-LEC`) | Přímé `register_page.email_input.evaluate("el => el.checkValidity()")` místo `register_page.is_email_valid_html5()`; `test_login.py:83-85` používá atributy `CoursesPage` místo `CreateCoursePage`. | `AGENTS.md` §3–4 (DRY, Single Responsibility POM) | Použít `register_page.is_email_valid_html5()` a `CreateCoursePage(page)`. |
| **AUD-31** | 🟡 P2 | Dead Code | `helpers/course_helpers.py:9` | Celý modul / funkce `open_courses_page()` není nikde v projektu importována ani volána. | `AGENTS.md` §4 (DRY / Dead Code) | Smazat nepoužívaný soubor nebo jej reálně využít v testech. |
| **AUD-32** | 🟡 P2 | Dead Code | `pages/participants_page.py:17,30-33,52-74` (11 prvků) | 11 nepoužívaných atributů/metod (`table_header`, `*_cells`, `get_row*`, indexované `get_participant_*`). | Dead Code v POM | Odstranit nepoužívané atributy a metody (zejména indexované `get_participant_*`). |
| **AUD-33** | 🟡 P2 | Dead Code | `pages/courses_page.py:32-34,38,69` (5 prvků) & `pages/course_detail_page.py:39` (1 prvek) | Nepoužívané `course_prices`, `course_capacities`, `course_images`, `courses_link`, `get_course_card()` a `get_run_enroll_button(iteration_testid="iteration_24")` s hardcoded výchozím ID. | Dead Code v POM + hardcoded ID | Odstranit nepoužívané lokátory a metody. |
| **AUD-34** | 🟡 P2 | Dead Code | `pages/{base,my_courses,not_found,enrollment,forgot_password,register,reset_password}_page.py` & `mobile_navbar.py` (16 prvků) | 16 dalších nepoužívaných metod/atributů/konstant (`BasePage.{get_title,get_current_url}`, `MobileNavbarComponent.inner_container`, `MyCoursesPage.{course_info,course_buttons,detail_button}`, `NotFoundPage.{NOT_FOUND_URL,NESTED_NOT_FOUND_URL,page_container}`, `EnrollmentPage.title`, `ForgotPasswordPage.login_link`, `RegisterPage.{heading,forgot_password_link}`, `ResetPasswordPage.{section,email_error,status_message}`). | Dead Code v POM | Pročistit nepoužívané prvky nebo je zapojit do odpovídajících testů (např. `RegisterPage.forgot_password_link` do `TC-01-AUTH`). |
| **AUD-35** | 🟡 P2 | Duplicity POM | `pages/courses_page.py:12,24-25` vs `create_course_page.py:10,15-16`; `mobile_navbar.py:21` vs `navbar.py:16` | Duplicitní `CREATE_URL`/`course_form`/`course_name_input` v `CoursesPage` a re-definice zděděného `self.kitner_link` v `MobileNavbarComponent`. | `AGENTS.md` §4 (Single Source of Truth) | Odstranit duplicity z `CoursesPage` (po úpravě `test_login.py`) a z `MobileNavbarComponent`. |
| **AUD-36** | 🟡 P2 | Duplicity POM | `pages/home_page.py:21-27` vs `not_found_page.py:41-47`; `reset_password/email_verification/not_found_page.py` | Duplicitní `has_horizontal_overflow()` s nekonzistentní logikou (`clientWidth` vs `innerWidth + 1`); `page_container` definován 3× mimo `BasePage`. | `AGENTS.md` §4 (DRY) | Sjednotit `has_horizontal_overflow()` a `self.page_container` do `BasePage`. |
| **AUD-37** | 🟡 P2 | Trasovatelnost | `tests/auth/test_login.py:42` (`TC-09-AUTH`) & `tests/navigation/test_navigation.py:31,52` (`TC-01-NAV`, `TC-03-NAV`) | `TC-09-AUTH` nemá vlastní funkci (sloučen v `TC-06-AUTH`); `TC-01-NAV` a `TC-03-NAV` jsou osiřelé legacy ID neexistující v `TEST_CASES.md`. | `traceability` (#1, #4) | Vyčlenit `TC-09-AUTH` (nebo zapsat mapování); `TC-01-NAV` zrušit a `TC-03-NAV` přesunout pod `TC-01-AUTH` s doplněním odkazu na reset hesla. |
| **AUD-38** | 🟡 P2 | Duplicity testů | `tests/navigation/test_loading_and_errors.py:212` vs `:242` (`TC-64-NAV` vs `TC-68-NAV`) | Funkční překryv: oba testy mockují `GET **/api/courses` na HTTP 500 a ověřují `error_feedback`. | `AGENTS.md` §4 (DRY) | Zacílit `TC-64-NAV` přes `_DeferredRouteGate` na reálný přechod `Loading… -> HTTP 500` nebo testy sloučit. |
| **AUD-39** | 🟡 P2 | Soulad kódu | `tests/navigation/test_mobile_navigation.py:101`, `tests/security/test_security.py:78,93`, `tests/auth/test_login.py:11-12` | Hardcoded `"https://kitner.cz/"` místo `navbar.KITNER_URL`; duplicitní `@pytest.mark.security` na `TC-46`/`TC-47`; duplicitní `import re` v `test_login.py`. | `AGENTS.md` §3, §7, §8 | Použít konstantu `KITNER_URL`, smazat duplicitní dekorátory a `import re`. |
| **AUD-40** | 🟡 P2 | Dokumentace | `docs/TEST_ASSERTIONS_OVERVIEW.md`, `docs/TRACEABILITY_MATRIX.md`, `docs/pokryti_testy.md` | Zastaralé přehledy (39 TC, resp. 72 TC / 99 TC místo aktuálních 120 TC a 27 BR). | Konzistence QA dokumentace | Po opravě skenerů přegenerovat/synchronizovat přehledové dokumenty. |
| **AUD-41** | 🟡 P2 | Registr bugů | `docs/JIRA_BUG_REPORTS.md:266-412` (`BR-03`, `BR-04`) | Neúplná JIRA šablona: u `BR-03` chybí `Preconditions`, `Impact` a `Verification Log`; u `BR-04` chybí `Impact` a `Verification Log`. | `bug_reporting` (`jira_template.md`) | Doplnit chybějící šablonové sekce a přegenerovat `docs/bug_reports.html`. |
| **AUD-42** | 🟡 P2 | Agentická vrstva | `.agents/skills/{traceability,story_coverage,bug_reporting}/SKILL.md` | Zastaralý rozsah `US-01..US-19` a `TC-01..TC-47` (dnes 26 US / 120 TC), chybí modul/marker `navigation`/`NAV` a `traceability` odkazuje na neexistující skill `test_authoring`. | Konzistence agentické vrstvy | Aktualizovat počty US/TC, doplnit `NAV`/`navigation` a nahradit `test_authoring` za `testcase-to-automation`. |
| **AUD-43** | 🟡 P2 | Testovací data | `utils/data_generator.py:23-33` | `generate_random_email()` používá sekundový timestamp (riziko kolize při paralelizaci); `generate_random_password()` negarantuje všechny 3 třídy znaků (velká, malá, číslice), přestože to docstring tvrdí. | `AGENTS.md` §4 (Idempotence dat) | Použít `uuid.uuid4().hex[:8]` v e-mailu a vynutit min. 1 velké, 1 malé písmeno a 1 číslici v hesle. |
| **AUD-44** | 🟡 P2 | Konfigurace | `pyproject.toml:23,31` | V `exclude` je zastaralé `"Požadavky*"` a chybí `"app_src*"`; `addopts` natvrdo generuje HTML report i při `--collect-only`. | `AGENTS.md` §3 (Configuration) | Nahradit `"Požadavky*"` za `"app_src*"` a zvážit volitelnou závislost `pytest-xdist`. |
| **AUD-45** | 🟡 P2 | Stabilita helperů | `helpers/auth_helpers.py:52` | `if courses_page.is_logged_in():` používá okamžitý nečekající check před `logout()`. | `assertions` / stabilita helperů | Použít deterministický stav nebo `expect` před odhlášením; zavést `storage_state` fixtures. |
| **AUD-46** | ℹ️ Info | Lokátory | `pages/profile_page.py:21-24`, `pages/home_page.py:14`, `pages/{login,register,forgot_password}_page.py` | Fallback selektory `.locator("span")` / `.locator("b, script")` jsou přijatelné (Priorita #6); 3× identická `is_email_valid_html5()` a passthrough aliasy na `self.navbar.*`. | `locators`, `AGENTS.md` §4 | Výhledově doplnit `data-testid` v aplikaci pro `profile_*_error`; zvážit `BasePage.is_input_valid_html5(locator)`. |
| **AUD-47** | ℹ️ Info | Soulad kódu | 43 starších testů (`TC-01`–`TC-47`) & `tests/auth/test_login.py:107` (`TC-07-AUTH`) | Chybí explicitní `# Arrange / # Act / # Assert` komentáře ve 43 testech; v `TC-07-AUTH` chybí kontrola zachování e-mailu a textové identity hlášky (anti-enumeration). | `AGENTS.md` §8, `assertions` (#4) | Při refaktoringu doplnit AAA komentáře a v `TC-07-AUTH` doplnit `to_have_value` + kontrolu identity hlášky. |
| **AUD-48** | ℹ️ Info | Agentická vrstva | `AGENTS.md` §9 bod 5 vs. `.agents/hooks.json:47-61`; `.agents/skills/qa-auditor/SKILL.md:22` | `AGENTS.md` vyžaduje ruční volání `test-assertions-tracker`, přestože `PostToolUse` hook dashboard již generuje automaticky; `qa-auditor` uvádí starší názvy nástrojů (`write_to_file`). | Konzistence dokumentace a skillů | Sjednotit popis hook vs. sub-agent v `AGENTS.md` a doplnit aktuální názvy nástrojů (`write_file`, `edit_file`) do `qa-auditor/SKILL.md`. |
| **AUD-49** | ℹ️ Info | Architektura | Root projektu (`app_src/`, `docs/`) | Složka `app_src/` (read-only klon AUT) je správně v `.gitignore`, ale není zmíněna v 9vrstvé tabulce `AGENTS.md` §3; v rootu nejsou žádné volné skripty. | `AGENTS.md` §3 | Volitelně doplnit poznámku o ignorovaném `app_src/` a `docs/` do tabulky vrstev. |
| **AUD-50** | ℹ️ Info | Živá verifikace / Console & Network | Živá explorace `http://testovani.kitner.cz` (Host, Zákazník, Lektor) | Na všech nepřihlášených stránkách vyvolává `GET /api/user [401]` neošetřenou chybu `Uncaught (in promise) I`; katalog má **17× `404` rozbitých obrázků** (`/storage/app/public/*`) a SPA je načítá i na `/courses/create`, `/participants` a `/create-iteration`; odhlášení z `/profile` nemění URL v adresním řádku (zůstává `/profile`, bez úniku dat). | Kvalita FE / Network hygiene | Ošetřit 401 v promise pro `/api/user`, doplnit fallback pro chybějící obrázky a nevolat `/api/courses` na nesouvisejících routách; po logoutu přesměrovat URL na `/courses`. |

---

## 3. Pokrytí User Stories, RBAC & Návrh nových testů

### Souhrnné metriky pokrytí
- **User Stories (`docs/požadavky_ust_podle_src.md`):** **26 / 26** (`US-01`–`US-26`, 100 % pokryto v katalogu `docs/TEST_CASES.md`).
- **Katalog Test Cases (`docs/TEST_CASES.md`):** **120** (`TC-01-AUTH` až `TC-120-NAV`, včetně BVA/EP, idempotence a neplatných formátů `TC-73`–`TC-120`).
- **Implementace v kódu (`tests/**/*.py`):** **140** testovacích funkcí (`def test_*`) v 12 souborech (**178** spustitelných Pytest položek po rozbalení `@pytest.mark.parametrize`); **119 / 120 TC (99,2 %)** má přímé kanonické ID v kódu (chybí jen přímé ID `TC-09-AUTH`, sloučené do `TC-06-AUTH`) + 2 osiřelé legacy testy (`TC-01-NAV`, `TC-03-NAV`).
- **Reálný stav pokrytí US:** `0 / 26` zcela nepokrytých, **`2 / 26` plně pokrytých bez blokujících vad** (`US-07`, `US-21`), `24 / 26` částečně pokrytých nebo blokovaných evidovanými defekty (`BR-01`–`BR-27`).

### Přehled pokrytí `US-01` až `US-26`

| US | Modul | Katalog TC | V kódu | Stav AK | Hlavní mezery / navázané defekty |
| :---: | :---: | :--- | :---: | :---: | :--- |
| **US-01** | AUTH | 9 (`TC-01..05, 49, 73..75`) | 9/9 | Částečně / Defekt | Chybí odkaz resetu hesla z `/register` (AK-8), role Customer (AK-7), case duplicita v `TC-05`; `BR-18`. |
| **US-02** | AUTH | 9 (`TC-06..10, 50..51, 76..77`) | 8/9 (+`TC-09` v `06`) | Částečně | Chybí přímé ID `TC-09-AUTH`, textová identita hlášek (AK-4), rozpor `<title>` v `TC-06`. |
| **US-03** | AUTH | 2 (`TC-11, 78`) | 2/2 | Částečně / Defekt | `TC-11` bez URL aserce a testu návratu Zpět na `/profile` (AK-4); `BR-19`. |
| **US-04** | AUTH | 5 (`TC-12..13, 79..81`) | 5/5 | Částečně / Defekt | `TC-13` bez aserce na validační hlášku; `BR-17`, `BR-20`. |
| **US-05** | AUTH | 6 (`TC-14..16, 82..84`) | 6/6 | Defekt | Blokováno `BR-03`; `TC-15` falešně zelený bez chyby. |
| **US-06** | AUTH | 5 (`TC-17..19, 85..86`) | 5/5 | Defekt | Blokováno `BR-05`; AK-1 neověřeno E2E. |
| **US-07** | AUTH | 4 (`TC-20..21, 87..88`) | 4/4 | **✅ Plně pokryto** | Všechna AK i BVA/odolnost pokryty. |
| **US-08** | CRS | 3 (`TC-22..23, 89`) | 3/3 | Částečně | **AK-5 nepokryto pro hosta** (`TC-22` nekontroluje `guest_registration_prompt`); chybí fallback obrázek (AK-3). |
| **US-09** | CRS | 2 (`TC-24, 90`) | 2/2 | Částečně / Defekt | `TC-24` bez aserce na náhledový obrázek (AK-1); `BR-21`. |
| **US-10** | CRS | 3 (`TC-25..26, 91`) | 3/3 | Částečně / Defekt | Chybí textová indikace plného běhu (AK-3); `BR-22`, Test Bug v `TC-26`. |
| **US-11** | ENR | 10 (`TC-27..30, 52, 92..96`) | 10/10 | Částečně / Defekt | **AK-5 (zákaz pro lektora) nepokryto v `TC-45-SEC`**; `BR-04, 06, 16, 22, 23`. |
| **US-12** | ENR | 5 (`TC-31, 48, 53..54, 97`) | 5/5 | Částečně / Defekt | `TC-48` neověřuje informační text prázdného stavu (AK-3); `BR-07, 08`. |
| **US-13** | LEC | 7 (`TC-32..34, 98..101`) | 7/7 | Částečně / Defekt | **AK-6 nepokryto (`TC-32-LEC` nevolá `submit()`)**; chybí Guest RBAC na `/courses/create`; `BR-01, 02, 24`. |
| **US-14** | LEC | 5 (`TC-35..36, 102..104`) | 5/5 | Částečně / Defekt | **AK-1 (tlačítko u karty + RBAC) a AK-4 nepokryty**; `BR-25`. |
| **US-15** | LEC | 4 (`TC-37..38, 55, 105`) | 4/4 | Částečně / Defekt | **AK-3 („Neuvedeno“ bez IČO) a AK-5 (blokace `/participants`) nepokryty**; `BR-09, 21`. |
| **US-16** | PRF | 2 (`TC-39, 106`) | 2/2 | Částečně | `TC-39` bez přímého přechodu přes navigaci „Domů“ (AK-2 jen nepřímo). |
| **US-17** | PRF | 8 (`TC-40..42, 56, 107..110`) | 8/8 | Částečně / Defekt | `TC-41` bez izolace IČO/telefon a hlášek; nově padá `TC-40-PRF`; `BR-10, 17, 26`. |
| **US-18** | SEC | 7 (`TC-43..45, 57..58, 111..112`) | 7/7 | Částečně / Defekt | Chybí přímé URL/API testy RBAC matice; `BR-01, 07, 11, 12, 19`. |
| **US-19** | SEC | 4 (`TC-46..47, 113..114`) | 4/4 | Částečně | `TC-46` slabá cookie aserce; `TC-47` bez aserce rotace session; CSRF jen na `/api/users/edit`. |
| **US-20** | NAV | 2 (`TC-59..60`) | 2/2 | Částečně / Defekt | `BR-13` (mizení navbaru na 404). |
| **US-21** | NAV | 2 (`TC-61..62`) | 2/2 | **✅ Plně pokryto** | Všechna AK pokryta (`TC-61`, `TC-62`). |
| **US-22** | NAV | 3 (`TC-63..64, 115`) | 3/3 | Částečně / Defekt | `BR-15` (chybový stav po `Loading…`). |
| **US-23** | NAV | 3 (`TC-65, 116..117`) | 3/3 | Defekt | Blokováno `BR-13`. |
| **US-24** | NAV | 3 (`TC-66..67, 118`) | 3/3 | Částečně / Defekt | `BR-07`, `BR-27`. |
| **US-25** | NAV | 5 (`TC-68..70, 119..120`) | 5/5 | Defekt | Blokováno `BR-10, 15, 16, 17`. |
| **US-26** | NAV | 2 (`TC-71..72`) | 2/2 | Defekt | Blokováno `BR-14`. |

### Prioritizovaný návrh nových / doplněných testů
1. **[P0] RBAC matice – přímý přístup `Lecturer` na zápis kurzu (`US-18 AK-5`, `US-11 AK-5` | Bezpečnostní):** Rozšířit `TC-45-SEC` o detail kurzu (absence `registration_link`), přímou URL `/courses/:id/register` a `POST /api/courses/enroll/:id` (403).
2. **[P0] RBAC matice – přístup `Customer` a `Guest` na účastníky a tvorbu termínu (`US-15 AK-5`, `US-14 AK-1`, `US-18 AK-2..4` | Bezpečnostní):** Opravit `TC-38-LEC` na `/courses/:id/participants` + `GET /api/courses/iterations/:id/enrolled` a rozšířit `TC-43-SEC`/`TC-44-SEC` o `/courses/create`, `/courses/1/create-iteration`, `/courses/1/register`, `/home` a `POST /api/courses`, `POST /api/courses/1/iterations`.
3. **[P1] Kompletní E2E uložení kurzu lektorem (`US-13 AK-6` | Funkční / Smoke):** Doplnit `submit()`, redirect a kontrolu založeného kurzu v katalogu v `TC-32-LEC`.
4. **[P1] Zobrazení „Neuvedeno“ u studenta bez IČO v tabulce účastníků (`US-15 AK-3` | Funkční / BVA):** Doplnit do `TC-37-LEC` nebo samostatného scénáře kontrolu řádku bez IČO → `"Neuvedeno"`.
5. **[P1] Výzva k registraci pod katalogem pro hosta + odkaz resetu hesla na `/register` (`US-08 AK-5`, `US-01 AK-8` | Funkční):** Doplnit `guest_registration_prompt` + `guest_registration_link` v `TC-22-CRS` a `forgot_password_link` v `TC-01-AUTH`.
6. **[P2] Fallback výchozího obrázku u kurzu bez náhledu & tlačítko „Vypsat termín“ u karty (`US-08 AK-3`, `US-14 AK-1, AK-4` | Hraniční):** Ověřit `naturalWidth > 0` bez nahraného souboru a RBAC zobrazení akce pro vypsání běhu.
7. **[P2] CSRF ochrana na dalších stavových endpointech (`US-19 AK-1, AK-2` | Bezpečnostní):** Ověřit HTTP 419/403 bez CSRF také na `POST /api/courses/enroll/:id` a `POST /api/courses`.

### Identifikované duplicitní / nadbytečné / osiřelé testy
- **`TC-38-LEC` === `TC-44-SEC`** (`test_lecturer.py:211` vs `test_security.py:56`): 100% duplicitní implementace (řešit přepsáním `TC-38-LEC` dle jeho specifikace).
- **`TC-01-NAV`, `TC-03-NAV`** (`tests/navigation/test_navigation.py:31,52`): osiřelé legacy ID mimo `TEST_CASES.md` (`TC-01-NAV` duplikuje `TC-06-AUTH`/`TC-59-NAV`).
- **`TC-64-NAV` vs. `TC-68-NAV`** (`tests/navigation/test_loading_and_errors.py:212` vs `:242`): funkční překryv na mocku `GET **/api/courses` → HTTP 500.

---

## 4. Audit lokátorů & Page Objectů (vč. zbytečných prvků)

- **Výstup `scan_locators.py pages/ tests/` (bez `--fix`):** **31 souborů, 0 neshod (exit code 0)**.
- **Aserce v `pages/`:** **0** (plný soulad s POM hranicemi).
- **Ruční hloubkový audit odhalil** (nad rámec statického skeneru):
  - **Anti-patterny lokátorů & Chaining (5 nálezů):**
    - `pages/course_detail_page.py:25-31` (**P1**): `available_run_enroll_button` používá `.all()` a skrytý index `buttons[0]` (ztráta auto-waitingu).
    - `pages/courses_page.py:27` (**P1**): regex `^course_` v `course_cards` matchuje i `course_name`, `course_price`, `course_image` místo `^course_\d+$` (`course_card_items`).
    - `pages/create_course_page.py:21`, `pages/enrollment_page.py:17`, `pages/profile_page.py:27` (**P2**): globální `page.get_by_test_id("registration_link")` místo `self.form.get_by_test_id(...)`.
    - `pages/participants_page.py:23` (**P2**): CSS `tbody tr` místo existujícího `self.rows` (`^participant_row_`).
    - `pages/profile_page.py:21-24`, `pages/home_page.py:14` (**Info**): přijatelné kontextové fallbacky `.locator("span")` / `.locator("b, script")`.
  - **Porušení POM hranic (3 nálezy):**
    - `tests/courses/test_courses.py:135` (**P1**): přímé `.get_by_test_id("registration_link")` v testu `TC-26-CRS`.
    - `tests/auth/test_register.py:138` (**P2**): přímé `.evaluate("el => el.checkValidity()")` místo `register_page.is_email_valid_html5()`.
    - `tests/auth/test_login.py:83-85` (**P2**): použití `CoursesPage` místo dedikovaného `CreateCoursePage`.
  - **Zbytečné / nepoužívané lokátory a metody (Dead Code — celkem 34 prvků):**
    - `helpers/course_helpers.py:9` (celý soubor, `open_courses_page()`).
    - `pages/participants_page.py:17,30-33,52-74` (11 prvků: `table_header`, `*_cells`, `get_row*`, indexované `get_participant_*`).
    - `pages/courses_page.py:32-34,38,69` (5 prvků: `course_prices`, `course_capacities`, `course_images`, `courses_link`, `get_course_card()`).
    - `pages/course_detail_page.py:39` (`get_run_enroll_button(iteration_testid="iteration_24")`).
    - 16 dalších prvků napříč `BasePage`, `MobileNavbarComponent`, `MyCoursesPage`, `NotFoundPage`, `EnrollmentPage`, `ForgotPasswordPage`, `RegisterPage`, `ResetPasswordPage` (viz `AUD-34`).
  - **Duplicity lokátorů a metod (5 skupin):** `CREATE_URL`/`course_form`/`course_name_input` v `CoursesPage` vs `CreateCoursePage`, `self.kitner_link` v `MobileNavbarComponent` vs `NavbarComponent`, `has_horizontal_overflow()` v `HomePage` vs `NotFoundPage`, 3× `page_container` mimo `BasePage`, 3× `is_email_valid_html5()`.

---

## 5. Audit assertů & Soulad testů se skilly

- **Výstup `scan_assertions.py tests/ pages/` (bez `--fix`):** **0 neshod (exit code 0)** — 0× `time.sleep()`/`wait_for_timeout()`, 0× `@pytest.mark.xfail`, 0× podmíněné `if` aserce, 0× `assert`/`expect` v `pages/`. Celkem **968× `expect(...)`** a **108× ne-UI Python `assert`** (HTTP statusy, cookies, JS dialogy, `pageerror`, bounding boxy, `checkValidity()`).
- **Výstup `scan_traceability.py --verify-markers`:** Kanonická ID i oba povinné markery má **140 / 140** testů; samotný skener ale vykazuje P0 chybu (`AUD-06`) — kvůli regexu `\d{2}` a chybějícímu modulu `NAV` hlásí falešně jen `84 / 99 (84,8 %)`.

### Testy s chybějícími / mělkými asserty (12 problematických z 24 s ≤2 asercemi)
- **Kritické / rizikové negativní aserce bez ustálení stavu:** `TC-38-LEC` (1× `not_to_be_visible`), `TC-44-SEC` (1× `not_to_be_visible`), `TC-15-AUTH` (2× `not_to_be_visible` — falešně zelený díky `BR-03`).
- **Mělké validační testy (jen `expect(...form).to_be_visible()` bez URL a chybové hlášky):** `TC-29-ENR` (1), `TC-30-ENR` (1), `TC-33-LEC` (1), `TC-34-LEC` (2), `TC-36-LEC` (2), `TC-41-PRF` (1), `TC-42-PRF` (1), `TC-11-AUTH` (2), `TC-45-SEC` (2 — mimo specifikaci).

### Testy s příliš mnoha / redundantními asserty (>10 asercí: 33 testů)
- **9 reálných god tests (vhodné k rozdělení / parametrizaci):** `TC-66-NAV` (**60 asercí** — 3 role + 2× logout), `TC-76-AUTH` (23), `TC-93-ENR` (19), `TC-73-AUTH` (18), `TC-94-ENR` (17), `TC-70-NAV` (14), `TC-79-AUTH` (13), `TC-92-ENR` (13), `TC-98-LEC` (12).
- **24 legitimních komplexních E2E testů** (např. `TC-31-ENR` 20, `TC-37-LEC` 20, `TC-97-ENR` 20, `TC-67-NAV` 19/15, `TC-91-CRS` 17): rozsah asercí je věcně odůvodněný, místy lze redukovat dvojice `to_be_visible()` + `to_have_text()`.

### Namátková kontrola Spec vs. Kód driftu (16 TC napříč všemi 7 doménami)
- **Kritický drift (P0):** `TC-32-LEC` (neklikne na `submit()`), `TC-38-LEC` (testuje špatnou stránku), `TC-45-SEC` (netestuje zápis lektora), `TC-47-SEC` (nevyhodnotí `logged_out_cookies`), `TC-46-SEC` (chybí negativní CSRF `POST`).
- **Částečný drift (P1):** `TC-05-AUTH`, `TC-11-AUTH`, `TC-12`/`13`/`15`/`19-AUTH`, `TC-22-CRS`, `TC-29`/`30-ENR`, `TC-41`/`42-PRF`, `TC-43`/`44-SEC`.
- **Plný soulad:** `TC-24`/`25`/`91-CRS`, `TC-27`/`52`/`95-ENR`, `TC-35`/`55`/`100-LEC`, `TC-40`/`56`/`108`/`109-PRF`, `TC-57`/`58`/`111..114-SEC`, `TC-59`/`63`/`68`/`69`/`119`/`120-NAV`.

### Soulad s `AGENTS.md`
- **Anglické názvy kódu & české docstringy:** Dodrženo (140/140 má `TC-xx-MODUL:` v docstringu).
- **AAA struktura:** 43 starších testů (`TC-01`–`TC-47`) nemá explicitní `# Arrange / # Act / # Assert` komentáře.
- **Hardcoded hodnoty:** Hardcoded `"https://kitner.cz/"` v `tests/navigation/test_mobile_navigation.py:101`, fiktivní tokeny v `test_password_reset.py` a `Kapacita: 12/12` v `TC-26-CRS`.

---

## 6. Stabilita, výkon & Složení `smoke` vs. `regression`

### Výsledky kompletního běhu `pytest --durations=15 --tb=short`
- **Celkem:** **178** testovacích položek | **96 passed (53,9 %)** | **82 failed (46,1 %)** | **0 skipped** | **914,48 s (15 min 14 s)**.
- **Rozpad 82 pádů podle domén:** `NAVIGATION`: 18 | `AUTH`: 16 | `SECURITY`: 15 | `LECTURER`: 11 | `PROFILE`: 10 | `ENROLLMENT`: 9 | `COURSES`: 3.
- **Historie flakiness (`docs/test_runs_history.json`):** Obsahuje jen 3 neúplné běhy (1 / 0 / 1 test — chybí baseline celé sady). **Nově padá (regrese/race condition):** `test_tc40_prf_display_and_update_profile` (dříve `passed` 1. 12., nyní `FAILED`). **Nově procházející:** 0.

### Top 15 nejpomalejších testů & návrhy na zrychlení
1. `14.30s` `test_tc59_nav_kitner_external_link_display_and_redirect`
2. `14.08s` `test_tc107_prf_clear_optional_ico_and_phone_keep_own_email`
3. `13.95s` `test_tc104_lec_duplicate_iteration_double_click_and_resubmit`
4. `13.57s` `test_tc111_sec_private_operation_rejected_after_logout_in_other_tab`
5. `12.36s` `test_tc100_lec_duplicate_course_submit_double_click_and_back`
6. `12.00s` `test_tc109_prf_email_trimming_on_save`
7. `11.41s` `test_tc82_auth_password_reset_boundary_lengths_whitespace_and_special_chars`
8. `10.99s` `test_tc87_auth_rate_limiting_boundary_fifth_attempt_and_lockout_blocks_valid_password`
9. `10.94s` `test_tc83_auth_password_reset_consumed_token_reuse_and_double_click`
10. `10.48s` `test_tc91_crs_boundary_last_slot_and_direct_full_enrollment_block`
11. `10.10s` `test_tc60_nav_kitner_link_stability_in_error_and_session_transitions`
12. `9.91s` `test_tc101_lec_course_special_chars_trimming_and_xss_sanitization`
13. `9.70s` `test_tc66_nav_mobile_navigation_and_section_transitions`
14. `9.68s` `test_tc78_auth_duplicate_logout_double_click_and_two_tabs`
15. `9.32s` `test_tc119_nav_profile_form_retry_after_server_500_preserves_data`

**Doporučená optimalizace (odhad zrychlení z ~15 min na ~2–3 min):**
1. **Paralelizace (`pytest-xdist`, `-n 4`):** Vyžaduje nejprve odstranit kolize sdílených účtů (`TEST_USER`/`LECTURER_USER`) v profilových/zápisových testech.
2. **Session-scoped `storage_state` fixtures** v `tests/conftest.py` (místo opakovaného UI loginu v desítkách testů: úspora 2–4 s/test).
3. **Dvoufázový běh v CI:** rychlá `smoke` gate → paralelní `regression` (pozn.: 82 padajících testů spotřebuje ~410 s jen na 5s Playwright expect timeouty).

### Analýza `@pytest.mark.smoke` vs. `@pytest.mark.regression`
- **`smoke`:** **51 položek (28,7 %)** — **33 passed / 18 failed**, odhad ~4–5 min. Nafouklá o 8× parametrizovaný `TC-58-SEC`, 4× `TC-06`, 4× `TC-07`, lockout testy `TC-20`/`TC-87`; naopak chybí lektorské vytvoření běhu a seznam účastníků. Doporučeno zeštíhlit na ~15–20 klíčových scénářů.
- **`regression`:** **127 položek (71,3 %)**; **0 testů** bez prioritního markeru.

---

## 7. Audit registru chyb (`BR-01`–`BR-27`) & Kandidáti na nové bugy

### Křížová kontrola `BR-01`–`BR-27` vs. 82 padajících testů
- **Otevřené `BR-XX` bez padajícího testu:** **0 / 27** — všech **27 otevřených bugů** (`2× Critical`, `11× High`, `11× Medium`, `3× Low`) má v aktuálním běhu alespoň jeden padající test (žádný zjevně „tiše opravený“ bug).
- **Konzistence metadat:** `docs/bug_reports.html` (27/27), `docs/screenshots/` (28/28 PNG, 0 chybějících, 0 osiřelých) a `docs/production_bugs.json` (`bugs: []`, `last_updated: 2026-12-06`) jsou synchronní. Drobné šablonové mezery pouze u `BR-03` (chybí Preconditions/Impact/Verification Log) a `BR-04` (chybí Impact/Verification Log).
- **Padající testy bez `BR-XX` (18 unikátních `TC-xx`, z toho 4 smoke `[S]`):**
  - **14× chybějící trasovací odkaz na existující `BR-XX`:** `TC-33-LEC` → `BR-24`; `TC-67-NAV` → `BR-07`; `TC-82-AUTH`, `TC-83-AUTH [S]`, `TC-84-AUTH` → `BR-03`(/`BR-13`); `TC-85-AUTH`, `TC-86-AUTH` → `BR-05`; `TC-95-ENR` → `BR-06`; `TC-110-PRF` → `BR-10`; `TC-112-SEC [S]` → `BR-11`+`BR-12`; `TC-116-NAV` → `BR-13`; `TC-117-NAV` → `BR-13`/`BR-21`; `TC-119-NAV [S]` → `BR-16`/`BR-10`; `TC-120-NAV` → `BR-15`.
  - **3× nový Product Bug (kandidáti `BR-28`–`BR-30`):** `TC-36-LEC`, `TC-40-PRF [S]`, `TC-98-LEC`.
  - **1× Test Bug / Data Drift:** `TC-26-CRS` (hardcoded `Kapacita: 12/12` na sdíleném `course_id=1`).

### Auditní tabulka `BR-01`–`BR-27`

| ID | Sev / Pri | Vázané US | Provázané TC v registru | Výsledek v `pytest` | Aktuálnost & poznámka |
| :---: | :---: | :--- | :--- | :---: | :--- |
| **BR-01** | **Critical** / High | US-13, US-18 | `TC-38-LEC`, `TC-44-SEC` | FAIL (2×) | Aktuální (kandidát na živý re-test) |
| **BR-02** | Medium / Medium | US-13 | `TC-34-LEC` | FAIL (1×) | Aktuální |
| **BR-03** | High / High | US-04, US-05 | `TC-14-AUTH`, `TC-16-AUTH` | FAIL (3×) | Doplnit šablonu + `TC-82..84-AUTH` |
| **BR-04** | Medium / High | US-11 | `TC-28-ENR` | FAIL (1×) | Doplnit Impact/Verification Log |
| **BR-05** | High / Medium | US-06 | `TC-17..19-AUTH` | FAIL (3×) | Doplnit `TC-85..86-AUTH` |
| **BR-06** | High / High | US-11 | `TC-52-ENR` | FAIL (1×) | Doplnit `TC-95-ENR` |
| **BR-07** | High / Medium | US-12, US-18 | `TC-53-ENR` | FAIL (1×) | Doplnit `TC-67-NAV` |
| **BR-08** | High / High | US-12 | `TC-54-ENR` | FAIL (1×) | Aktuální |
| **BR-09** | Low / Low | US-15 | `TC-55-LEC` | FAIL (1×) | Aktuální |
| **BR-10** | Medium / Medium | US-17, US-25 | `TC-56-PRF` | FAIL (1×) | Doplnit `TC-110-PRF`, `TC-119-NAV` |
| **BR-11** | Medium / Medium | US-18 | `TC-57-SEC` | FAIL (4×) | Doplnit `TC-112-SEC` |
| **BR-12** | **Critical** / High | US-18 | `TC-58-SEC` | FAIL (8×) | Aktuální (re-test Critical + `TC-112-SEC`) |
| **BR-13** | Medium / Medium | US-20, US-23 | `TC-60-NAV`, `TC-65-NAV` | FAIL (2×) | Doplnit `TC-116..117-NAV` |
| **BR-14** | Low / Low | US-26 | `TC-71-NAV`, `TC-72-NAV` | FAIL (2×) | Aktuální |
| **BR-15** | High / Medium | US-22, US-25 | `TC-64-NAV`, `TC-68-NAV` | FAIL (4×) | Doplnit `TC-120-NAV` |
| **BR-16** | High / High | US-11, US-25 | `TC-69-NAV` | FAIL (3×) | Doplnit `TC-119-NAV` |
| **BR-17** | Medium / Low | US-17, US-25 | `TC-70-NAV` | FAIL (1×) | Aktuální |
| **BR-18** | Medium / Medium | US-01 | `TC-74-AUTH` | FAIL (1×) | Aktuální |
| **BR-19** | High / Medium | US-03, US-18 | `TC-78-AUTH`, `TC-111-SEC` | FAIL (2×) | Aktuální |
| **BR-20** | High / High | US-04 | `TC-79..81-AUTH` | FAIL (3×) | Aktuální |
| **BR-21** | Medium / Medium | US-09, US-15 | `TC-90-CRS`, `TC-105-LEC` | FAIL (2×) | Doplnit `TC-117-NAV` |
| **BR-22** | High / High | US-10, US-11 | `TC-91-CRS`, `TC-96-ENR` | FAIL (2×) | Aktuální |
| **BR-23** | High / High | US-11 | `TC-92..94-ENR` | FAIL (3×) | Aktuální |
| **BR-24** | Medium / Medium | US-13 | `TC-99-LEC` | FAIL (1×) | Doplnit `TC-33-LEC` |
| **BR-25** | Medium / Medium | US-14 | `TC-102..104-LEC` | FAIL (3×) | Aktuální |
| **BR-26** | Medium / Medium | US-17 | `TC-107..109-PRF` | FAIL (7×) | Aktuální |
| **BR-27** | Low / Low | US-24 | `TC-118-NAV` | FAIL (1×) | Aktuální |

### Výsledky živého re-testu a explorace v prohlížeči (Vlna 2 — dokončeno)
Živá striktně read-only verifikace proběhla přes `browser` subagenta přímo na `http://testovani.kitner.cz` (bez odeslání tvorby kurzu, běhu, zápisu či profilu):

| Ověřovaný bod / Charter | Výsledek | URL | Živé pozorování, HTTP statusy a JS konzole |
| :--- | :---: | :--- | :--- |
| **`BR-12` (Critical re-test)** | ✅ **Reprodukováno** | `/clear-cache`, `/migrate` | Host bez přihlášení: `GET /clear-cache` → **HTTP 200** (`Cache cleared successfully`); `GET /migrate` → **HTTP 500** s Laravel `dd("migrated!") // routes/web.php:19`. |
| **`BR-01` (Critical re-test)** | ✅ **Reprodukováno** | `/courses/create` | Zákazník (`tester@kitner.cz`) otevře kompletní formulář `<h1>Vytvořit kurz</h1>` (`GET /courses/create` → **200**). |
| **`BR-31` (Nový RBAC crash)** | ✅ **Reprodukováno** | `/courses/1/participants` | Zákazník: `GET /api/courses/iterations/1/enrolled` → **HTTP 403**, ale React spadne na bílou obrazovku (`TypeError: Cannot read properties of null (reading 'map')`). |
| **`BR-32` (Nová FE RBAC mezera)** | ✅ **Reprodukováno** | `/courses/1/create-iteration`, `/courses/1/register` | Obousměrně potvrzeno: Zákazník otevře formulář `Testování - nové školení` (**200**); Lektor (`lector@lector.com`) otevře zákaznický formulář `Registrace kurzu` (**200**). |
| **IDOR / neplatné ID (`BR-21`)** | ✅ **Reprodukováno (Crash)** | `/courses/99999`, `/courses/abc` | `GET /api/courses/*/iterations` → **HTTP 404**, React spadne na bílou stránku (`TypeError: Cannot read properties of null (reading 'uploaded_file')`). |
| **Stav prohlížeče (F5 & Zpět)** | ℹ️ **Pozorování (OK bez úniku)** | `/profile` | F5 zahodí neuloženou změnu a načte uložený profil. Po odhlášení a kliknutí na **Zpět** nedochází k úniku dat (zobrazí se nepřihlášený katalog), ale URL zůstává `/profile`. |
| **Konzole & Network audit** | ⚠️ **Nálezy** | Všechny hlavní routy | Na nepřihlášených stránkách `GET /api/user [401]` hází `Uncaught (in promise) I`; **17× `404`** rozbitých obrázků (`/storage/app/public/*.png\|.bmp`), které SPA načítá i na `/courses/create`, `/participants` a `/create-iteration`. |
| **Mezery z Vlny 1 (`#8`)** | ℹ️ **Potvrzeno v UI** | `/courses`, `/register`, `/courses/1/participants` | Pod katalogem pro hosta **existuje** `Máte zájem o naše kurzy?` + `Zaregistrujte se zde` (`US-08 AK-5`); na `/register` **existuje** `Zapomněli jste heslo?` (`US-01 AK-8`); v `/courses/1/participants` (Lektor) je **200+ záznamů** na iteraci s kapacitou 12 včetně mnohonásobných duplicit (dopad `BR-06`/`BR-22`). |

### Kandidáti na nově nalezené bugy (`BR-28`–`BR-33` — BEZ zápisu do JIRA před schválením)
*(Pozn.: `BR-31` a `BR-32` jsou **živě reprodukovány v prohlížeči**; `BR-28`, `BR-29`, `BR-30` a `BR-33` jsou doloženy z běhu `pytest` / zdrojového kódu AUT a před zápisem vyžadují živou reprodukci se zápisem dat.)*
1. **`BR-28` [LEC/Validace] Chybějící klientská validace vypsání běhu (`/courses/:id/create-iteration`) a tiché přesměrování při HTTP 422 (`TC-36-LEC`, `US-14`):** Odeslání prázdného formuláře odešle požadavek, backend vrátí 422 a SPA tiše přesměruje na `/courses/:id`. *Navržená Severity/Priority:* **Medium / Medium**.
2. **`BR-29` [PRF/Race Condition] Formulář profilu volá `postData()` bez `await` před `navigate('/home')` (`TC-40-PRF`, `US-17`):** `Profile.jsx:94-95` přesměruje okamžitě před dokončením `POST`, což při souběhu/latenci způsobuje ztrátu uložených změn (IČO zůstalo `'19429410'` místo `'75909448'`). *Navržená Severity/Priority:* **High / High**.
3. **`BR-30` [LEC/Validace] Backend `POST /api/courses` přijímá nulovou/zápornou kapacitu i cenu a neomezuje délku textů (`TC-98-LEC`, `US-13`):** `CourseController.php:52-57` postrádá pravidla `min:1`/`min:0`/`max:255`. *Navržená Severity/Priority:* **Medium / Medium**.
4. **`BR-31` [SEC/RBAC] Chybějící frontendová ochrana `/courses/:id/participants` pro Zákazníka → pád Reactu (`TypeError`) po API HTTP 403 (`US-15 AK-5`, `US-18`):** `App.jsx:47` nekontroluje `user.role_id`; backend PII chrání (403), ale `CourseParticipants.jsx:38` zavolá `data.map(...)` nad `null` → bílá stránka. *Navržená Severity/Priority:* **Medium / Medium**.
5. **`BR-32` [SEC/RBAC] Chybějící frontendová ochrana `/courses/:id/create-iteration` pro Zákazníka a `/courses/:id/register` pro Lektora (`US-14 AK-1`, `US-11 AK-5`, `US-18`):** `App.jsx:44,46` vykreslí oba formuláře neoprávněným rolím (rozšíření OWASP A01 z `BR-01`). *Navržená Severity/Priority:* **High / Medium**.
6. **`BR-33` [SEC/Upload] `POST /api/courses` ukládá `uploaded_file` do `public/` bez backendové validace MIME/typu (`US-13`, `BR-24`):** `CourseController.php:67-71` ukládá libovolný soubor bez omezení (OWASP A04/A03 – Unrestricted File Upload). *Navržená Severity/Priority:* **High / High**.

---

## 8. Architektura, CI/CD & Agentická vrstva

- **9 vrstev (`AGENTS.md` §3):** Architektura je dodržena bez volných skriptů v rootu. `app_src/` je správně ignorováno v `.gitignore`.
- **`pyproject.toml`:** Obsahuje zastaralé `"Požadavky*"` v `exclude` (chybí `"app_src*"`); `addopts` natvrdo generuje HTML report i při `--collect-only`.
- **`.github/workflows/tests.yml` & `config/settings.py` / `.env.example`:** Hardcoded hesla v repozitáři (`TajneHeslo123`, `lector@lector.com`), CI nemá `env:` se secrets, `timeout-minutes` ani upload `test-results/` při selhání.
- **`utils/data_generator.py` & `helpers/auth_helpers.py`:** Riziko kolize sekundového e-mailu při paralelizaci, heslo negarantuje všechny 3 třídy znaků, `auth_helpers.py:52` používá okamžitý check `is_logged_in()`.
- **Agentická vrstva (`.agents/`):**
  - `protect-test-cases` v `.agents/hooks.json:17-31` tvrdě blokuje zápis do `tests/` a `docs/TEST_CASES.md` (`AUD-07`).
  - `sync_test_assertions_html.py` spouští sync i pro `pytest --collect-only` a zapisuje prázdné běhy `total: 0` (`AUD-24`).
  - `scan_traceability.py` a `generate_story_coverage.py` nepodporují `TC-100..120` a modul `NAV` (`AUD-06`).
  - Skilly `traceability`, `story_coverage` a `bug_reporting` odkazují na zastaralý rozsah `US-01..US-19` / `TC-01..TC-47` / `test_authoring` a postrádají modul `NAV` (`AUD-42`).

---

## 9. Navrhovaný akční plán nápravy (po fázích)

### Fáze 1 — Rychlé opravy & odblokování P0 (priorita okamžitě)
1. **Opravit 5 falešně zelených P0 testů (`AUD-01`–`AUD-05`):** doplnit `submit()` v `TC-32-LEC`, přepsat `TC-38-LEC` na `/participants`, doplnit ověření zápisu lektora v `TC-45-SEC`, kontrolu `logged_out_cookies` v `TC-47-SEC` a negativní CSRF `POST` v `TC-46-SEC`.
2. **Opravit auditní skripty (`AUD-06`) a nastavit hooky (`AUD-07`, `AUD-24`):** přidat `\d{2,3}` + modul `NAV` do `scan_traceability.py` a `generate_story_coverage.py`; vyřešit režim `protect-test-cases` a ignorovat `--collect-only` v `sync_test_assertions_html.py`.
3. **Aktualizace registru chyb & zbývající verifikace (`AUD-08`, `AUD-09`, `AUD-11`):** zapsat živě reprodukované **`BR-31`** a **`BR-32`** (plus živě ověřit a zapsat `BR-28`, `BR-29`, `BR-30`, `BR-33`), doplnit 14 chybějících vazeb `TC-xx` k existujícím `BR-XX` a opravit Test Bug `TC-26-CRS` (`AUD-15`).

### Fáze 2 — Kvalita lokátorů, assertů a čištění dead code (P1–P2)
1. **Lokátory a POM (`AUD-12`–`AUD-14`, `AUD-28`–`AUD-36`):** odstranit skrytý index `.all()[0]` v `CourseDetailPage`, opravit regex `^course_` v `CoursesPage`, nahradit přímý lokátor v `TC-26-CRS`, sjednotit duplicity do `BasePage` a smazat 34 prvků dead code (vč. `helpers/course_helpers.py`).
2. **Zpřísnění mělkých assertů a rozdělení god tests (`AUD-16`–`AUD-22`, `AUD-27`, `AUD-37`–`AUD-39`):** doplnit konkrétní chybové hlášky v 12 mělkých testech, rozdělit 60asercový `TC-66-NAV` dle rolí, parametrizovat 8 BVA god tests a vyřešit kolizi `TC-37-LEC` i rozpor titulku `TC-06-AUTH`.
3. **Synchronizace dokumentace a skillů (`AUD-25`, `AUD-40`–`AUD-42`, `AUD-48`):** aktualizovat `traceability`/`story_coverage`/`bug_reporting` skilly na 26 US / 120 TC / `NAV` a přegenerovat `TRACEABILITY_MATRIX.md`, `story_coverage.html` a `TEST_ASSERTIONS_OVERVIEW.md`.

### Fáze 3 — Doplnění RBAC testů, optimalizace výkonu & CI/CD
1. **Doplnit chybějící RBAC a funkční testy (`AUD-10` + sekce 3):** parametrizovaná RBAC matice v `TC-43-SEC`/`TC-44-SEC`, kontrola „Neuvedeno“ v `TC-37-LEC`, `guest_registration_prompt` v `TC-22-CRS`, CSRF na dalších `POST` endpointech.
2. **Zrychlení běhu z 15 min na ~2–3 min (`AUD-26`, `AUD-43`, `AUD-45`):** opravit `utils/data_generator.py` (`uuid4`), izolovat sdílené účty, zavést `storage_state` fixtures + `pytest-xdist` a zeštíhlit `@pytest.mark.smoke` na ~15–20 klíčových scénářů.
3. **Zabezpečení konfigurace a CI/CD (`AUD-23`, `AUD-44`):** přesunout hesla do GitHub Secrets, doplnit `timeout-minutes` a `upload-artifact` v `.github/workflows/tests.yml` a vyčistit `pyproject.toml`.
