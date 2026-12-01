# Analýza pokrytí zdrojového kódu (app_src/kitner) požadavky (US-01 až US-26)

Tento dokument představuje přehled shody, rozporů a mezer mezi zdrojovým kódem aplikace v `app_src/kitner/` a specifikací všech 26 User Stories v [docs/požadavky_ust_podle_src.md](po%C5%BEadavky_ust_podle_src.md). Každá sledovaná oblast kódu je rozdělena podle perspektivy (**Uživatelská perspektiva** vs. **Technické detaily / API / Unit**) a označena podle rozsahu testování portálu kurzů.

---

## 1. Manažerské shrnutí pokrytí

| Metrika | Hodnota | Poznámka |
| :--- | :---: | :--- |
| **Celkem sledovaných oblastí kódu** | **22** | Napříč backendem (`app_src/kitner/app`, `routes`, `config`, `database`) i frontendem (`resources/js`) |
| **Pokryto požadavkem (`má`)** | **12** | 54,5 % všech sledovaných oblastí *(část vykazuje rozpory mezi kódem a US)* |
| **Nepokryto požadavkem (`chybí`)** | **10** | 45,5 % všech sledovaných oblastí *(8 technických oblastí + 2 mimo rozsah)* |
| **Uživatelská perspektiva (`v rozsahu`)** | **9 `má` / 0 `chybí`** | 100 % pokryto v `US-01`–`US-26` |
| **Uživatelská perspektiva (`mimo rozsah`)** | **0 `má` / 2 `chybí`** | Úvodní rozcestník `Linktree.jsx` na `/` *(mimo rozsah portálu kurzů)* |
| **Technické detaily / API / Unit (`v rozsahu`)** | **3 `má` / 8 `chybí`** | Pokryty CSRF, `guest` middleware a BE validace dle US; zbytek tvoří nezdokumentované API, konfigurace a mrtvý kód |

### Klíčová zjištění z auditu
1. **100% pokrytí uživatelské perspektivy v rozsahu (`US-01`–`US-26`):** Všech **9** sledovaných uživatelských oblastí portálu kurzů má přiřazený požadavek ve specifikaci (`US-01` až `US-26`); jediné 2 nepokryté uživatelské oblasti patří k úvodnímu rozcestníku `Linktree.jsx` na `/` mimo rozsah.
2. **Hlavní rozpory mezi kódem a US (kandidáti na opravy / bugy):**
   - **Veřejné servisní endpointy:** `routes/web.php` bez autentizace vystavuje `GET /migrate` a `GET /clear-cache` (rozpor s `US-18`).
   - **Duplicitní routa `/courses/:id` pro hosta:** V `App.jsx` zastiňuje `<Courses/>` komponentu `<CourseDetail/>`, takže host nevidí detail kurzu (`US-09`, `US-18`).
   - **Chybějící FE implementace:** Chybí uživatelské rozhraní pro ověření e-mailu (`US-06`), dedikovaná 404 stránka (`US-23`) a mobilní hamburger menu (`US-24`).
   - **Chybné FE validace:** Formuláře `Profile.jsx` a `CourseRegistration.jsx` vyžadují povinné IČO/telefon v rozporu s `US-11` a `US-17`, používají `window.alert()` a potlačují serverové chyby (`US-25`).
   - **Chybějící BE ochrany při zápisu:** `CourseController::enroll` nekontroluje naplněnou kapacitu ani duplicitní zápis na stejný běh (`US-10`, `US-11`).
3. **Nepopsané technické/API části a mrtvý kód:**
   - **Upload modul:** Zakomentovaná routa `POST /api/files` s kompletní implementací (`UploadedFileController`, `UploadedFileService`, `StoreUploadedFileRequest`).
   - **Nechtěné API routy:** `Route::apiResource('courses', ...)` vystavuje bez autentizace `PUT/PATCH/DELETE /api/courses/{course}` (vrací HTTP `500`) a duplicitní `GET .../iterations`.
   - **Bezpečnostní a provozní konfigurace:** Globální API rate limit (`60 req/min`), CORS, Sanctum PAT bez expirace a user enumeration u resetu hesla.
   - **Seedování a nepoužívané soubory:** `DatabaseSeeder` neseeduje role `customer`/`lector`; v kódu zůstávají mrtvé či rozpracované soubory (`NotificationContext.jsx`, `GuestNavigation.jsx`, `backup.js`, `style.css`, `Course::course()`).

---

## 2. Přehledová matice pokrytí kódu požadavky

> **Legenda stavů a kategorií:**
> - **Stav (`má` / `chybí`):** `má` = oblast je zachycena v `US-01`–`US-26` (případné odchylky kódu jsou uvedeny v poznámce); `chybí` = oblast není ve specifikaci US popsána.
> - **Typ / úroveň:** `Uživatelská perspektiva` = funkcionalita a chování viditelné pro uživatele (E2E úroveň); `Technické detaily / API / Unit` = backendové validace, middleware, API routy, konfigurace a interní/mrtvý kód.
> - **Rozsah:** `v rozsahu` = součást testovaného portálu kurzů; `mimo rozsah` = úvodní rozcestník `/` mimo rozsah portálu.

### 2.1 Uživatelská perspektiva – v rozsahu (9 oblastí)

| Funkce / oblast | Kde v kódu (`app_src/kitner/`) | Požadavek | Stav (má / chybí) | Typ / úroveň | Rozsah |
| :--- | :--- | :--- | :---: | :--- | :---: |
| Registrace, přihlášení, odhlášení, reset hesla, rate limit loginu | `routes/auth.php`, `Auth/*Controller.php`, `Login.jsx`, `Register.jsx`, `Forgot/ResetPassword.jsx` | US-01 až US-05, US-07 | má | Uživatelská perspektiva | v rozsahu |
| Ověření e-mailu – uživatelský tok (odkaz v e-mailu, znovuzaslání, přesměrování na `/?verified=1`) | `VerifyEmailController.php`, `EmailVerificationNotificationController.php` | US-06 *(jen BE, FE chybí)* | má | Uživatelská perspektiva | v rozsahu |
| Katalog kurzů, detail kurzu, kapacita, zápis na běh, Moje kurzy | `CourseController.php`, `Courses.jsx`, `CourseDetail.jsx`, `CourseRegistration.jsx`, `MyCourses.jsx` | US-08 až US-12 | má | Uživatelská perspektiva | v rozsahu |
| Správa kurzů a běhů lektorem + seznam účastníků | `CourseController.php`, `CreateCourse.jsx`, `CreateCourseIteration .jsx`, `CourseParticipants.jsx` | US-13 až US-15 | má | Uživatelská perspektiva | v rozsahu |
| Domovská nástěnka, profil, navigace (Kitner, odkazy na Login), indikace načítání, 404, mobilní menu | `Home.jsx`, `Profile.jsx`, `Auth/GuestLayout.jsx`, `Login.jsx`, `App.jsx`, `useAxiosHook.js` | US-16 až US-18, US-20 až US-24 | má | Uživatelská perspektiva | v rozsahu |
| Zpětná vazba, ošetření chyb, `clearErrors` a rozpory FE validací (povinné IČO/telefon v profilu a zápisu, nativní `window.alert()`, tiché non-422/GET chyby, mazání chyb mezi Login/Register) | `Profile.jsx`, `CourseRegistration.jsx`, `CreateCourse.jsx`, `AuthContext.jsx`, `useAxiosHook.js` | US-01, US-02, US-11, US-17, US-25 *(rozpory FE)* | má | Uživatelská perspektiva | v rozsahu |
| Globální titulek stránky „Testování“ (`<Helmet><title>`) | `App.jsx` (L33–35) | US-26 | má | Uživatelská perspektiva | v rozsahu |
| Perzistence sezení po reloadu stránky (automatické obnovení přihlášení přes `GET /api/user`) | `AuthContext.jsx` (L13–18, L57–61) | US-02 | má | Uživatelská perspektiva | v rozsahu |
| Dostupnost auth stránek pro již přihlášeného v UI (`/login`, `/register`, `/forgot-password`, `/password-reset/:token` přístupné v `AuthLayout`) | `App.jsx` (L48–51) | US-18 *(rozpor: FE nepřesměrovává)* | má | Uživatelská perspektiva | v rozsahu |

### 2.2 Technické detaily / API / Unit – v rozsahu (11 oblastí)

| Funkce / oblast | Kde v kódu (`app_src/kitner/`) | Požadavek | Stav (má / chybí) | Typ / úroveň | Rozsah |
| :--- | :--- | :--- | :---: | :--- | :---: |
| Ochrana proti CSRF (`VerifyCsrfToken`, `/sanctum/csrf-cookie`, `withCredentials`) | `VerifyCsrfToken.php`, `config/sanctum.php`, `api/axios.js` | US-19 | má | Technické detaily / API / Unit | v rozsahu |
| Ověření e-mailu – technická pravidla (limit `throttle:6,1`, middleware `EnsureEmailIsVerified` s HTTP `409`, zakomentované `MustVerifyEmail`) | `routes/auth.php`, `EnsureEmailIsVerified.php`, `Models/User.php` | US-06 *(chybí detail)* | chybí | Technické detaily / API / Unit | v rozsahu |
| Trvalé přihlášení (`remember`) (`remember_token` v DB a v `Auth::attempt`) | `LoginRequest.php` (L44), `create_users_table.php` | — | chybí | Technické detaily / API / Unit | v rozsahu |
| Ochrana auth endpointů middlewarem `guest` (serverový redirect na `/` pro již přihlášeného) | `routes/auth.php`, `RedirectIfAuthenticated.php` | US-18 *(rozpor: BE přesměrovává na `/` místo `/home`)* | má | Technické detaily / API / Unit | v rozsahu |
| Chybějící BE validace a byznysová pravidla dle US (kapacita/duplicita při zápisu, checksum IČO, telefon, `min:1` kapacita, role a všechny běhy v *Moje kurzy*, zákaz veřejných `/migrate` a `/clear-cache`) | `CourseController.php`, `UserController.php`, `routes/web.php` | US-10 až US-18 *(chybí BE implementace / rozpor)* | má | Technické detaily / API / Unit | v rozsahu |
| Doplňková BE pravidla nespecifikovaná v US (omezení lektora na vlastní běhy `lector_id`, formát času `H:i`, `timeTo >= timeFrom`, výčet dnů `dayOfWeek`, typ/velikost souboru) | `CourseController.php` | — | chybí | Technické detaily / API / Unit | v rozsahu |
| Modul pro upload souborů (`POST /api/files`, `jpeg/png/pdf` do 10 MB, zakomentovaná routa) | `UploadedFileController.php`, `UploadedFileService.php`, `StoreUploadedFileRequest.php` | — | chybí | Technické detaily / API / Unit | v rozsahu |
| Nezamýšlené / duplicitní API routy (`PUT/PATCH/DELETE /api/courses/{course}` bez auth -> 500, duplicitní `GET .../iterations`) | `routes/api.php` (L38–39) | — | chybí | Technické detaily / API / Unit | v rozsahu |
| Bezpečnostní limity a konfigurace (API rate limit `60/min`, expirace resetu `60 min / 60 s`, user enumeration, Sanctum PAT, CORS, údržbový režim 503, HTTP `200` na 404 URL) | `RouteServiceProvider.php`, `config/auth.php`, `config/sanctum.php`, `config/cors.php`, `routes/web.php` | — | chybí | Technické detaily / API / Unit | v rozsahu |
| Datové limity, middleware a seedování (`max:255`, `decimal(8,2)`, `file_link` 200, `TrimStrings`/`ConvertEmptyStringsToNull`, `DatabaseSeeder` bez rolí `customer`/`lector`) | `database/migrations/*`, `DatabaseSeeder.php`, `Http/Kernel.php` | — | chybí | Technické detaily / API / Unit | v rozsahu |
| Rozpracovaný a mrtvý kód (`NotificationContext`, `GuestNavigation`, `backup.js`, `style.css`, `CoursesButton` přepisuje `data-testid`, `Course::course()`, Laravel boilerplate) | `NotificationContext.jsx`, `GuestNavigation.jsx`, `courses/backup.js`, `CoursesButton.jsx`, `Models/Course.php` | — | chybí | Technické detaily / API / Unit | v rozsahu |

### 2.3 Mimo rozsah – základní přehled `/` (2 oblasti)

| Funkce / oblast | Kde v kódu (`app_src/kitner/`) | Požadavek | Stav (má / chybí) | Typ / úroveň | Rozsah |
| :--- | :--- | :--- | :---: | :--- | :---: |
| Úvodní rozcestník testovacích aplikací (`/` – nadpis „Dostupné testy“ a odkazy) | `Linktree.jsx` (L11–14, L18–34) | — (odebráno z US) | chybí | Uživatelská perspektiva | mimo rozsah |
| Úvodní rozcestník – podnadpis a pozadí (`wall-e-1872683_1920b.jpg`) | `Linktree.jsx` (L3, L7–8, L15–17) | — | chybí | Uživatelská perspektiva | mimo rozsah |

---

## 3. Přehled detailů, rozporů a nepokrytých oblastí

### 3.1 Uživatelská perspektiva – detaily a rozpory (v rozsahu)

- **Reset hesla nezobrazí chybu tokenu (`US-05`):** `ResetPassword.jsx` (L98–108) vykresluje pouze `errors.password[0]`, chyby `errors.email`/`errors.token` při neplatném či vypršeném tokenu se uživateli nezobrazí.
- **Chybějící FE pro ověření e-mailu (`US-06`):** BE endpointy (`VerifyEmailController.php`, `EmailVerificationNotificationController.php`) existují, ale na FE chybí obrazovka pro potvrzení i znovuzaslání odkazu.
- **Duplicitní routa `/courses/:id` pro hosta (`US-09`, `US-18`):** V `App.jsx` (L62, L69) routa `<Courses/>` zastiňuje `<CourseDetail/>`, takže host nevidí detail kurzu; privátní routy pro hosta (L59–66, L72) nepřesměrovávají URL, jen vykreslí katalog na původní adrese.
- **Plná kapacita běhu (`US-10`):** `CourseDetail.jsx` (L14–22, L56–59) při `users_count >= capacity` pouze skryje tlačítko „Nezávazná registrace“, nezobrazí stav „obsazeno“.
- **Zápis na běh – rozpory FE (`US-11`, `US-25`):** `CourseRegistration.jsx` (L10–12, L55–57, L69–75) vyžaduje IČO (rozpor s `US-11`), spouští nativní `window.alert("proběhla úspěšná registrace")` i při selhání API (rozpor s `US-25`) a odesílá nevyužitý stav `email`; duplicitní zápis na stejný běh není blokován (rozpor s `US-11`).
- **Úprava profilu – rozpory FE (`US-17`, `US-25`):** `Profile.jsx` (L52–78, L80–97) vyžaduje IČO i telefon (rozpor s `US-17`), akceptuje telefon už od 3 číslic, nevaliduje povinnost Jména a přesměrovává bez `await`, bez potvrzovací hlášky a bez zobrazení serverových chyb (rozpor s `US-17`, `US-25`).
- **Formuláře lektora (`US-13`, `US-14`, `US-25`):** `CreateCourse.jsx` (L15–53, L93) a `CreateCourseIteration .jsx` (L17–37, L80; mezera v názvu souboru) postrádají FE validaci povinných polí/kapacity a přesměrovávají bez `await` (chybové bloky `{error && ...}` jsou nedosažitelné – rozpor s `US-25`); `CreateCourse.jsx` kontroluje poměr stran `600/338 ± 5 %` přes `window.alert()` (rozpor s `US-25`).
- **Navigace, prázdné stavy, RBAC a chybějící UI (`US-12`, `US-15`, `US-18`, `US-23`, `US-24`):** `AuthLayout.jsx` (L42–53, L96–98) zobrazuje „Moje kurzy“ i lektorům (rozpor s `US-12`) a při absenci `user` používá `<Navigate to=""/>`; FE neřeší RBAC dle `role_id` na úrovni rout (`App.jsx` L39–47); na úzkých obrazovkách menu zmizí bez hamburger přepínače (`hidden md:block` v `AuthLayout.jsx` L23, `GuestLayout.jsx` L20 – rozpor s `US-24`) a chybí dedikovaná 404 stránka (`US-23`). Prázdné stavy a zobrazení všech zapsaných běhů téhož kurzu pokrývají `US-12` (*Moje kurzy*) a `US-15` (seznam účastníků).
- **Zpětná vazba, tiché chyby, `clearErrors` a titulek (`US-01`, `US-02`, `US-25`, `US-26`):** Auth volání (`AuthContext.jsx`, `ForgotPassword.jsx`, `ResetPassword.jsx`) ošetřují jen HTTP `422` (chyby 500/429/síťové jsou tiché – rozpor s `US-25`); `useAxiosHook.js` vrací `error`, který UI nezobrazuje, a `useAxiosPostHook.js` nepropaguje chyby do `.catch()` (rozpor s `US-25`); `clearErrors` čistí chyby mezi Login/Register (`AuthContext.jsx` L63–65 – pokryto v `US-01`, `US-02`); globální titulek `<Helmet><title>Testování</title></Helmet>` (`App.jsx` L33–35) je pokryt v `US-26`.
- **Perzistence sezení a auth routy po přihlášení (`US-02`, `US-18`):** `AuthContext.jsx` (L13–18, L57–61) po reloadu automaticky obnovuje sezení voláním `GET /api/user` (pokryto v `US-02`); `App.jsx` (L48–51) ponechává `/login`, `/register`, `/forgot-password` a `/password-reset/:token` dostupné i v `AuthLayout` (rozpor s `US-18`, která požaduje přesměrování na `/home`).

### 3.2 Technické detaily, API a unit testy – detaily a mezery (v rozsahu)

- **Veřejné servisní endpointy (`US-18` rozpor):** `routes/web.php` (L17–28) bez autentizace vystavuje `GET /migrate` (spustí `Artisan::call('migrate')` + `dd`) a `GET /clear-cache`, což `US-18` výslovně zakazuje.
- **Chybějící BE validace při zápisu (`US-10`, `US-11`):** `CourseController::enroll` (L134–150) nekontroluje naplněnou kapacitu ani duplicitní zápis (chybí unique klíč v `course_iteration_user`), nevaliduje checksum IČO ani min. 9 číslic telefonu (`ico` jen `integer`, chybějící `ico` způsobí PHP chybu) a ukládá uživatele před kontrolou existence iterace.
- **Chybějící BE pravidla u kurzů a profilu (`US-12`–`US-18`):**
  - `CourseController::indexMyCourses` (L180–199) nekontroluje roli `customer` (rozpor s `US-12`, `US-18`) a přes `->unique('id')` + `$iterationsForCourse->first()` skrývá další zapsané běhy téhož kurzu (rozpor s `US-12`).
  - `CourseController::store` (L52–57, L67–81) nevaliduje `min:1` u kapacity (rozpor s `US-13`), rozsah ceny (`decimal(8,2)`), typ/velikost souboru ani poměr 16:9 (rozpor s `US-13`).
  - `CourseController::storeIteration` (L96–102) vyžaduje čas `H:i`, ale nekontroluje `timeTo >= timeFrom` ani výčet dnů `dayOfWeek`.
  - `CourseController::getEnrolledUsers` (L158–177) neomezuje lektora na jeho vlastní běhy (`lector_id`).
  - `UserController::updateProfile` (L12–17) přijímá pro IČO a telefon libovolný `nullable|string|max:255` bez kontroly formátu či checksumu (rozpor s `US-17`).
- **Ověření e-mailu, `remember` a middleware `guest`:** `routes/auth.php` (L28, L32) aplikuje `throttle:6,1`, `EnsureEmailIsVerified.php` vrací HTTP `409`, ale `MustVerifyEmail` je v `Models/User.php` (L5, L11) zakomentované a middleware `verified` není nikde použit; `LoginRequest.php` (L44) podporuje `remember` (`remember_token`); middleware `guest` (`RedirectIfAuthenticated.php`) přesměrovává přihlášeného na `/` místo `/home` (rozpor s `US-18`).
- **Upload modul a nezamýšlené/duplicitní API routy:** Zakomentovaná routa `POST /api/files` (`routes/api.php` L32–36) s kompletním modulem `UploadedFileController` / `UploadedFileService` / `StoreUploadedFileRequest` (`jpeg/png/pdf`, max 10 MB); `Route::apiResource('courses', ...)` (`routes/api.php` L38) nechtěně vystavuje veřejné `PUT/PATCH/DELETE /api/courses/{course}` bez `auth:sanctum` (vrací 500); `GET /api/courses/{id}/iterations` (L39) je duplicitní k `CourseController::show`.
- **Bezpečnostní limity a provozní konfigurace:** Globální API limit `60 req/min` (`RouteServiceProvider.php` L44–49); reset hesla má expiraci `60 min`, throttle `60 s` (`config/auth.php` L93–99) a `PasswordResetLinkController::store` (L31–35) umožňuje user enumeration (`ValidationException` pro neznámý e-mail); Sanctum PAT mají neomezenou platnost (`config/sanctum.php`); CORS povoluje `FRONTEND_URL` se `supports_credentials: true` (`config/cors.php`); aktivní jsou `PreventRequestsDuringMaintenance` (503), `ValidatePostSize` a `Authenticate` redirect; SPA catch-all (`routes/web.php` L32–34) vrací HTTP `200 OK` i pro neexistující URL.
- **Datové limity, normalizace a seedování:** Limity `max:255`, `courses.price` `decimal(8,2)`, `uploaded_files.file_link` max 200, nullable `users.role_id` (`onDelete('set null')`) a `course_iterations.lector_id`; globální `TrimStrings` a `ConvertEmptyStringsToNull` (`Http/Kernel.php` L22–23); `DatabaseSeeder.php` vytváří pouze `test@example.com` bez `role_id` a neseeduje role `customer`/`lector`.
- **Rozpracovaný a mrtvý kód:** `NotificationContext.jsx` (`// FOR FUTURE`), neimportované `GuestNavigation.jsx`, `courses/backup.js`, `pages/style.css`, sdílená komponenta `CoursesButton.jsx` (natvrdo přepisuje `data-testid` na `registration_link`), chybná self-relace `Course::course()` (`Models/Course.php` L19–22) a nevyužitý Laravel boilerplate (`failed_jobs`, `channels.php`, `console.php`, `home.blade.php` s `<title>Document</title>`).

### 3.3 Mimo rozsah (základní přehled `/`)

- **Rozcestník testovacích aplikací (mimo US):** `Linktree.jsx` (L11–14, L18–34) na `/` zobrazuje nadpis „Dostupné testy“ a odkazy na testovací moduly (Kalkulacka, Testovací login, NextDate, Registrace na kurz + výpis, Demo-login `/courses`); rozcestník není součástí požadavků, protože je mimo rozsah portálu kurzů.
- **Nepopsané vizuální prvky:** `Linktree.jsx` (L3, L7–8, L15–17) vykresluje podnadpis „Chyby, bugy, aneb dáme to dopořádku!“ a pozadí `wall-e-1872683_1920b.jpg` bez zmínky v požadavcích; celý rozcestník je mimo rozsah testování portálu kurzů.
