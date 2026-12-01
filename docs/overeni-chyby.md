# Ověření chyby BR-01 (RBAC na `/courses/create`)

## 1. Verdikt

**POTVRZENO (Frontendový RBAC defekt – Product Bug).**

Chyba **BR-01** skutečně existuje ve zdrojovém kódu aplikace `app_src/kitner/`, avšak **výhradně na straně Frontendu (React SPA)**. Backendová autorizace je implementována správně:

| Vrstva | Skutečné chování v kódu | Stav vůči požadavkům (`US-13`, `US-18`) |
| :--- | :--- | :--- |
| **Frontend (React / React Router)** | Routa `/courses/create` je zpřístupněna všem přihlášeným uživatelům bez kontroly role. Přihlášený zákazník (`customer`) po přímém otevření URL plně vidí a může vyplnit formulář `CreateCourse` (`data-testid="course_form"`). Role (`user.role_id === 2`) se na frontendu hlídá pouze pro vykreslení tlačítka *„Přidat kurz“* v katalogu. | ❌ **Porušení RBAC** (`US-13` AK-1, `US-18` AK-3 & AK-4) |
| **Backend (Laravel API)** | Endpoint `POST /api/courses` v `CourseController::store()` explicitně ověřuje `$user->role->name != 'lector'` a pro roli `customer` vrací HTTP **`403 Forbidden`** (`{"error": "Only lecturers can create courses"}`). Zákazník tedy kurz do databáze uložit **nemůže**. | ✅ **Chráněno** (`403 Forbidden`) |

**Doprovodný defekt UX při odeslání:** Pokud zákazník formulář na `/courses/create` přesto odešle, `handleSubmit` zavolá `postData()` bez `await` a okamžitě provede `navigate('/courses/')`. Zákazník tak není upozorněn na chybu `403` (ta se uloží do stavu `error`, ale komponenta se ihned odmontuje) a je tiše přesměrován do katalogu.

---

## 2. Ověřené důkazy ze zdrojového kódu (`app_src/kitner/`)

### 2.1 Frontend – Routing a autentizační guardy
- **`app_src/kitner/resources/js/App.jsx` (ř. 36–55, 58–73):**
  - Routování používá `react-router-dom` (ř. 1).
  - Podmínka `{user ? ... : ...}` (ř. 37) rozlišuje pouze přihlášeného vs. nepřihlášeného uživatele, **nikoliv uživatelskou roli** (`role_id` / `role.name`).
  - Na **ř. 45** je pod `<Route element={<AuthLayout/>}>` (ř. 39–53) registrována routa:
    ```jsx
    <Route path="/courses/create" element={<CreateCourse/>}/>
    ```
    Každý přihlášený uživatel (včetně `customer`) tak vyrenderuje komponentu `CreateCourse`.
  - Pro nepřihlášeného hosta (`GuestLayout`, ř. 58–73) je na **ř. 64** routa `/courses/create` mapována na `<Courses/>`.
- **`app_src/kitner/resources/js/layouts/AuthLayout.jsx` (ř. 5–8, 94–98):**
  - Guard kontroluje pouze přítomnost objektu `user`: `return user ? (... <Outlet/>) : (<Navigate to=""/>);` – žádná kontrola role.
- **`app_src/kitner/resources/js/context/AuthContext.jsx` (ř. 8, 13–18):**
  - Pouze načítá přihlášeného uživatele z `GET /api/user` do stavu `user`, neobsahuje žádné role guardy.

### 2.2 Frontend – Formulář `CreateCourse` a odeslání požadavku
- **`app_src/kitner/resources/js/pages/courses/CreateCourse.jsx` (ř. 1–103):**
  - Komponenta `CourseForm` neimportuje `useAuthContext` a neobsahuje žádnou kontrolu role uživatele.
  - Přímo vykresluje kontejner `data-testid="course_form_container"` (ř. 56), nadpis `data-testid="create_course_title"` (*„Vytvořit kurz“*, ř. 57), formulář `<form onSubmit={handleSubmit} data-testid="course_form" data-test="course_form">` (ř. 58) se všemi vstupními poli (ř. 59–91) a odesílací tlačítko `data-testid="course_form_submit_button"` (ř. 96).
  - Funkce `handleSubmit` (ř. 47–53) volá `postData()` na `/api/courses` (ř. 42–45, 51) bez `await` a okamžitě provede `navigate('/courses/')` (ř. 52). Chyba `403` zachycená v **`app_src/kitner/resources/js/api/useAxiosPostHook.js` (ř. 25–26)** (`setError(error)`) se proto ani nestihne zobrazit v `data-testid="course_form_error"` (ř. 93).

### 2.3 Frontend – Viditelnost tlačítka v katalogu kurzů
- **`app_src/kitner/resources/js/pages/courses/Courses.jsx` (ř. 21–26):**
  ```jsx
  user && user.role_id === 2 ?
      <CoursesButton text="Přidat kurz" color="blue" onClick={() => navigate('/courses/create')} data-testid="add_course_button" data-test="add_course_button" />
      :
      <></>
  ```
  Role lektora (`role_id === 2`) je hlídána pouze pro viditelnost tlačítka v UI, nikoliv pro samotnou routu `/courses/create`.

### 2.4 Backend – API routa a autorizace v controlleru
- **`app_src/kitner/routes/api.php` (ř. 23–24):**
  - Middleware `auth:sanctum` chrání skupinu API tras včetně `Route::post('/courses', [CourseController::class, 'store']);` (ověřuje autentizaci).
- **`app_src/kitner/app/Http/Controllers/API/CourseController.php` (ř. 42–49):**
  - Metoda `store(Request $request)` explicitně ověřuje roli uživatele:
    ```php
    if ($user->role->name != 'lector') {
        return response()->json(['error' => 'Only lecturers can create courses'], 403);
    }
    ```
  - Backend tedy požadavek zákazníka korektně zamítne s HTTP **`403 Forbidden`**.

---

## 3. Ověřené důkazy z testů a Page Objectů (`tests/`, `pages/`)

- **`tests/lecturer/test_lecturer.py` (`TC-38-LEC`, ř. 30–31, 196–210):**
  - Třída `TestLecturerCourseManagement` (`@pytest.mark.lecturer`, ř. 30–31).
  - Test `test_tc38_lec_customer_cannot_access_lecturer_create_course` je označen `@pytest.mark.smoke` (ř. 196) a `@pytest.mark.xfail(reason="BR-01: Aplikace v rozporu s US-18 nezabezpečuje /courses/create před rolí Zákazník", strict=True)` (ř. 197–200).
  - Přihlásí zákazníka `test_user` přes `login_user(...)` (ř. 203), otevře `CreateCoursePage(page).open()` (ř. 205–206), počká na `networkidle` (ř. 207) a ověří `expect(create_page.form).not_to_be_visible()` (ř. 210).
- **`tests/security/test_security.py` (`TC-44-SEC`, ř. 24–25, 43–57):**
  - Třída `TestSecurityAndAuthorization` (`@pytest.mark.security`, ř. 24–25).
  - Test `test_tc44_sec_customer_cannot_access_lecturer_operations` má shodné markery `@pytest.mark.smoke` (ř. 43) a `@pytest.mark.xfail(..., strict=True)` (ř. 44–47) i shodné kroky a aserci `expect(create_course_page.form).not_to_be_visible()` (ř. 50–57).
- **`pages/create_course_page.py` (ř. 6–40) & `pages/base_page.py` (ř. 12–14):**
  - `URL = f"{settings.BASE_URL}/courses/create"` (ř. 9), `self.form = page.get_by_test_id("course_form")` (ř. 14), `open()` (ř. 22–25) volá `self.navigate_to(self.URL)` (`page.goto(url, wait_until="networkidle")`, `base_page.py` ř. 12–14).
- **`tests/conftest.py` (ř. 16–19), `config/settings.py` (ř. 27–31), `helpers/auth_helpers.py` (ř. 13–27):**
  - Fixture `test_user` odpovídá výchozímu zákaznickému účtu `tester@kitner.cz` / `TajneHeslo123`, který je uveden i v `docs/JIRA_BUG_REPORTS.md` (ř. 59–61).
- *Poznámka k rozsahu testů:* Ani `TC-38-LEC`, ani `TC-44-SEC` v současnosti neověřují samotné odeslání `POST /api/courses` na backendu ani výslednou URL přesměrování.

---

## 4. Ověřené důkazy z požadavků (`docs/`)

- **`docs/požadavky_ust_podle_src.md`:**
  - **Definice rolí RBAC (ř. 9–12):** Zákazník (ř. 11) se zapisuje na běhy, prohlíží *Moje kurzy* a spravuje profil; Lektor (ř. 12) vytváří kurzy, vypisuje běhy a prohlíží seznam studentů.
  - **US-13: Vytvoření nového kurzu s kontrolou poměru stran obrázku (ř. 204–214):**
    - AK-1 (**ř. 209**): *„Možnost vytvořit nový kurz je dostupná výhradně uživatelům s rolí lektora.“*
  - **US-15: Zobrazení seznamu přihlášených účastníků pro lektora (ř. 227–235):**
    - AK-1 (**ř. 232**): dostupné pouze přihlášeným lektorům; AK-4 (**ř. 235**): běžní zákazníci ani návštěvníci nemají přístup.
  - **US-18: Řízení přístupu na základě rolí (RBAC a autorizace API) (ř. 265–276):**
    - AK-2 (**ř. 271**): privátní operace vyžadují aktivní přihlášení.
    - AK-3 (**ř. 272**): *„Lektorské akce (tvorba kurzu, vypisování termínů, zobrazení účastníků) jsou povoleny výhradně uživatelům s rolí lektora.“*
    - AK-4 (**ř. 273**): *„Běžný zákazník se nemůže dostat k lektorským operacím (požadavek je odmítnut s chybou oprávnění).“*
- **`docs/TEST_CASES.md`:**
  - **`TC-44-SEC`: Zákaz lektorských operací pro zákazníka** (matice ř. 69, detail ř. 590–597): pokrývá `US-18, AK-3, AK-4`; očekává odmítnutí s chybou `403 Forbidden` nebo přesměrování s upozorněním na nedostatečná oprávnění (ř. 597).
  - **`TC-38-LEC`: Zamezení přístupu k účastníkům pro zákazníka** (matice ř. 63, detail ř. 522–530): pokrývá `US-15, AK-4`; v katalogu se týká seznamu účastníků (`/lektor/beh/123/ucastnici`), zatímco automatizovaný test v `tests/lecturer/test_lecturer.py` pod ID `TC-38-LEC` testuje přístup na `/courses/create`.

---

## 5. Drobné nepřesnosti nalezené v reportu BR-01 (`docs/JIRA_BUG_REPORTS.md`)

1. **Chybný frontendový framework v doporučeném řešení (ř. 115–116):**
   - Report uvádí `Frontend (Vue / SPA router)` a doporučuje Vue `Navigation Guard` / `beforeEnter` s kontrolou `user.role === 'lector'`.
   - **Skutečnost:** Frontend aplikace je napsán v **Reactu** (`react-router-dom` v `App.jsx`) a v komponentách kontroluje roli přes `user.role_id === 2` (viz `Courses.jsx` ř. 22). Oprava tedy spočívá v React route guardu (např. wrapper komponenta / podmínka v `App.jsx` nebo kontrola v `CreateCourse.jsx`).
2. **Nadsazený popis backendového dopadu a doporučení pro API (ř. 92, 117–118):**
   - Report v sekci dopadu uvádí, že *„zákazníci mohou potenciálně zanést do veřejného katalogu neautorizované či podvodné kurzy“* (ř. 92), a doporučuje doplnit `403 Forbidden` na `POST /api/courses` (ř. 117–118).
   - **Skutečnost:** Backend (`CourseController.php` ř. 47–49) již roli `lector` striktně kontroluje a vrací `403 Forbidden`, takže k zanesení podvodného kurzu do databáze nedojde. Jde o **frontendovou chybu RBAC a UX** (zákazník se dostane na chráněnou stránku a vidí formulář, po odeslání je tiše přesměrován bez zobrazení chyby), nikoliv o plné obejití backendové autorizace.
3. **Nesoulad názvu/účelu `TC-38-LEC` (ř. 42, `tests/lecturer/test_lecturer.py` ř. 11 vs. ř. 201–210):**
   - V `docs/TEST_CASES.md` (ř. 63, 522–530) i v hlavičkovém komentáři `tests/lecturer/test_lecturer.py` (ř. 11) je `TC-38-LEC` definován pro seznam účastníků (`US-15, AK-4`), ale implementace testu na ř. 201–210 testuje `/courses/create` (duplikuje tak `TC-44-SEC`).
