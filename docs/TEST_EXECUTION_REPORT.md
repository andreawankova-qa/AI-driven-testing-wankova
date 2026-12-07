# 📊 Report z exekuce automatizovaných testů (Test Execution Report)

* **Projekt:** Automatizované E2E testování – Vzdělávací portál Kitner.cz
* **Cílová aplikace:** [http://testovani.kitner.cz](http://testovani.kitner.cz)
* **Rozsah sady:** 7 doménových modulů v `tests/` (`auth`, `courses`, `enrollment`, `lecturer`, `navigation`, `profile`, `security`) – **12 testovacích souborů**, **140 testovacích funkcí** (**178** spustitelných Pytest položek po parametrizaci)
* **Pokrytí specifikace:** **26 User Stories** (`US-01`–`US-26`) / **120 Test Cases** (`TC-01-AUTH`–`TC-120-NAV`)
* **Datum a čas plného běhu auditu:** 6. prosince 2026
* **Použitý stack:** Python, Pytest, Playwright (Chromium), Page Object Model (POM)
* **Živý centrální QA dashboard:** [docs/test_assertions_dashboard.html](test_assertions_dashboard.html) *(automaticky synchronizovaný `PostToolUse` hookem po běhu `pytest` i úpravách v `tests/` a `pages/`)*
* **Komplexní QA Audit Report:** [docs/AUDIT_REPORT.md](AUDIT_REPORT.md)
* **Registr evidovaných defektů:** [docs/JIRA_BUG_REPORTS.md](JIRA_BUG_REPORTS.md) | [docs/bug_reports.html](bug_reports.html)

---

## 📈 Souhrnný výsledek plného běhu (Executive Summary)

Běh celé automatizované sady (`pytest --durations=15 --tb=short`):

| Metrika | Hodnota |
| :--- | :--- |
| **Celkem spuštěných testů (Pytest items)** | **178** (140 funkcí napříč 12 soubory) |
| **Úspěšné testy (PASSED)** | **96** (53,9 %) |
| **Selhání (FAILED)** | **82** (46,1 %) |
| **Přeskočené (SKIPPED)** | **0** (0,0 %) |
| **Celková doba běhu (sekvenčně)** | **914,48 s (15 min 14 s)** |
| **Smoke sada (`@pytest.mark.smoke`)** | **51 položek** (33 passed / 18 failed) |
| **Regresní sada (`@pytest.mark.regression`)** | **127 položek** (63 passed / 64 failed) |
| **Celkový verdikt Quality Gate** | ❌ **FAILED** *(viz [docs/AUDIT_REPORT.md](AUDIT_REPORT.md))* |

> [!NOTE]
> Testy na potvrzených chybách aplikace (*Product Bugs*) **poctivě padají asercí** bez maskování přes `@pytest.mark.xfail` (viz pravidlo `AGENTS.md` §10). Podrobná triáž pádů a mapování na `BR-01`–`BR-33` je vedena v [docs/JIRA_BUG_REPORTS.md](JIRA_BUG_REPORTS.md) a [docs/AUDIT_REPORT.md](AUDIT_REPORT.md).

---

## 🧩 Rozpad selhání podle doménových modulů

| Modul | Složka | Počet selhání (FAILED) | Hlavní příčiny / související defekty |
| :--- | :--- | :---: | :--- |
| **`NAV`** | `tests/navigation/` | **18** | Chybějící 404 a mizení navbaru (`BR-13`), nekonzistentní `<title>` (`BR-14`), chybějící chybový stav při HTTP 500 (`BR-15`, `BR-16`, `BR-17`), mobilní menu (`BR-27`). |
| **`AUTH`** | `tests/auth/` | **16** | Chybějící UI `/reset-password` (`BR-03`) a `/overeni-emailu` / `/email/verify` (`BR-05`), validace e-mailu bez TLD (`BR-18`), logout ve dvou záložkách (`BR-19`), enumerace & SMTP 500 (`BR-20`). |
| **`SEC`** | `tests/security/` | **15** | RBAC mezery na chráněných trasách (`BR-01`, `BR-07`, `BR-11`, `BR-31`, `BR-32`), veřejné servisní endpointy (`BR-12`), neošetřený HTTP 401/419 (`BR-19`). |
| **`LEC`** | `tests/lecturer/` | **11** | Chybějící klientská validace a tichý redirect při 422 (`BR-02`, `BR-28`), prázdný stav účastníků (`BR-09`), validace souborů/kapacity/termínů (`BR-24`, `BR-25`, `BR-30`, `BR-33`). |
| **`PRF`** | `tests/profile/` | **10** | Tichý redirect při 422 (`BR-10`), chybějící potvrzení uložení (`BR-17`), validace IČO/telefonu/e-mailu (`BR-26`), race condition `postData()` před `navigate('/home')` (`BR-29`). |
| **`ENR`** | `tests/enrollment/` | **9** | Nepovinné IČO blokuje zápis (`BR-04`), duplicitní zápis (`BR-06`), `Moje kurzy` a RBAC (`BR-07`, `BR-08`), překročení kapacity (`BR-22`), validace telefonu/IČO (`BR-23`). |
| **`CRS`** | `tests/courses/` | **3** | Pád Reactu na neexistujícím ID kurzu (`BR-21`), překročení kapacity (`BR-22`), data drift v `TC-26-CRS` (`AUD-15`). |
| **Celkem** | `tests/` | **82** | **96 passed / 82 failed / 0 skipped** |

---

## 🔍 Statická analýza a standardy kvality

* **Lokátory (`scan_locators.py pages/ tests/`):** 31 souborů, **0 neshod** (exit code `0`). Všechny lokátory jsou zapouzdřeny v Page Objectech (`pages/`, `pages/components/`) s prioritou #1 `get_by_test_id(...)` a řetězením kontejnerů.
* **Aserce (`scan_assertions.py tests/ pages/`):** **0 neshod** (exit code `0`) – celkem 968× web-first `expect(...)`, 0× `time.sleep()` / `wait_for_timeout()`, 0× `@pytest.mark.xfail`, 0× aserce v `pages/`.
* **Trasovatelnost & pokrytí:** **26 / 26 US** (100 % v katalogu `docs/TEST_CASES.md`), **120 TC**, **119 / 120 TC** (99,2 %) přímo mapováno v kódu testů.

---

## 🔗 Navázané živé reporty a dokumentace

* **Živý interaktivní dashboard testů a asercí:** [docs/test_assertions_dashboard.html](test_assertions_dashboard.html)
* **Komplexní QA Audit Report (detailní matice `AUD-01`–`AUD-50`):** [docs/AUDIT_REPORT.md](AUDIT_REPORT.md)
* **Registr bug reportů (Markdown & HTML):** [docs/JIRA_BUG_REPORTS.md](JIRA_BUG_REPORTS.md) | [docs/bug_reports.html](bug_reports.html)
* **Pokrytí User Stories & Matice trasovatelnosti:** [docs/story_coverage.html](story_coverage.html) | [docs/TRACEABILITY_MATRIX.md](TRACEABILITY_MATRIX.md)
* **Katalog testovacích případů & Specifikace požadavků:** [docs/TEST_CASES.md](TEST_CASES.md) | [docs/požadavky_ust_podle_src.md](po%C5%BEadavky_ust_podle_src.md)
