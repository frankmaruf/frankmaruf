<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero-mobile-dark-v3.svg">
  <source media="(max-width: 600px)" srcset="assets/hero-mobile-light-v3.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark-v3.svg">
  <img src="assets/hero-light-v3.svg" width="100%" alt="Md. Abdullah Al Maruf. Backend developer who also ships Rust desktop apps. Currently building Anuvox.">
</picture>
</p>

<p align="center">
<a href="mailto:thefrankmaruf@gmail.com"><img src="assets/btn-email-v3.svg" height="36" alt="Email me"></a>
<a href="https://twitter.com/thefrankmaruf"><img src="assets/btn-x-v3.svg" height="36" alt="X / Twitter"></a>
<a href="https://codesandbox.io/u/frankmaruf"><img src="assets/btn-codesandbox-v3.svg" height="36" alt="CodeSandbox"></a>
<a href="https://github.com/frankmaruf?tab=repositories"><img src="assets/btn-repos-v3.svg" height="36" alt="All repositories"></a>
</p>

I work mainly with **Python, Django, Django REST Framework and PostgreSQL**, and with **PHP and Laravel**. For the desktop I use **Rust** with Slint and Tauri. Based in Bangladesh.

**Currently building:** [Anuvox](https://github.com/frankmaruf/anuvox), a video player that dubs films. The first Windows preview is out; dubbing works on Linux and is not on Windows yet.

## Shipped work

<p align="center">
<a href="https://github.com/frankmaruf/anuvox"><img src="assets/anuvox-v2.webp" width="32%" alt="Anuvox: choosing a Bengali, Hindi or English dub while a film plays"></a>
<a href="https://github.com/frankmaruf/assetdesk"><img src="assets/assetdesk-v2.webp" width="32%" alt="AssetDesk: dashboard in the dark theme"></a>
<a href="https://github.com/frankmaruf/EyeCare"><img src="assets/eyecare-v2.webp" width="32%" alt="EyeCare: floating countdown to the next break"></a>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/result-anuvox-mobile-dark-v3.svg">
  <source media="(max-width: 600px)" srcset="assets/result-anuvox-mobile-light-v3.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/result-anuvox-dark-v3.svg">
  <img src="assets/result-anuvox-light-v3.svg" width="32%" alt="Anuvox result: 7 to 11 ms from the film to the dubbed voice, with no drift over 10 minutes">
</picture>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/result-assetdesk-mobile-dark-v3.svg">
  <source media="(max-width: 600px)" srcset="assets/result-assetdesk-mobile-light-v3.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/result-assetdesk-dark-v3.svg">
  <img src="assets/result-assetdesk-light-v3.svg" width="32%" alt="AssetDesk result: 1 transaction, so stock, assignment and ticket change together or not at all">
</picture>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/result-eyecare-mobile-dark-v3.svg">
  <source media="(max-width: 600px)" srcset="assets/result-eyecare-mobile-light-v3.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/result-eyecare-dark-v3.svg">
  <img src="assets/result-eyecare-light-v3.svg" width="32%" alt="EyeCare result: 44 MB of memory as a native Rust app, down from about 600 in a webview">
</picture>
</p>

### [Anuvox](https://github.com/frankmaruf/anuvox): a video player that dubs films while you watch

It recognizes the speech, translates it and speaks it in Bengali, Hindi or English.

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/pipeline-mobile-dark-v3.svg">
  <source media="(max-width: 600px)" srcset="assets/pipeline-mobile-light-v3.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/pipeline-dark-v3.svg">
  <img src="assets/pipeline-light-v3.svg" width="100%" alt="How Anuvox dubs a line: recognize the speech (whisper.cpp), translate it (Claude or llama.cpp), speak it (omnivoice.cpp), then sync it to mpv's clock, 7 to 11 ms from the film.">
</picture>
</p>

- **Hard part:** keeping the new voice on the picture through seeks, pauses and speed changes.
- **Solution:** every line is scheduled against the player's own clock, never chained after the line before it.
- **Result:** dubbed lines land 7 to 11 ms from the film, with no drift over a 10 minute test.

`Rust` `Slint` `mpv` `llama.cpp` &nbsp; [Sync measurements](https://github.com/frankmaruf/anuvox/blob/HEAD/M2-progress.md#tests) · [Download](https://github.com/frankmaruf/anuvox/releases)

### [AssetDesk](https://github.com/frankmaruf/assetdesk): IT assets, service desk and procurement in one place

Employees raise requests, IT works the queue, procurement orders and hands over.

- **Hard part:** replacing one laptop changes the stock, the assignment and the ticket together.
- **Solution:** business rules live in a service layer, with database transactions and row locks.
- **Result:** a replacement completes fully or not at all, and every device keeps its whole history.

`Python` `Django` `DRF` `PostgreSQL` &nbsp; [Specification](https://github.com/frankmaruf/assetdesk/blob/HEAD/docs/SPECIFICATION.md) · [ER diagram](https://github.com/frankmaruf/assetdesk/blob/HEAD/docs/ERD.md)

### [EyeCare](https://github.com/frankmaruf/EyeCare): a break reminder for tired eyes

Every 20 minutes, look 20 feet away for 20 seconds. Runs on Linux, Windows and macOS.

- **Hard part:** the first version ran in a webview and used about 600 MB of memory, a lot for a timer.
- **Solution:** I rebuilt it as a native app in Rust and Slint.
- **Result:** about 44 MB.

`Rust` `Slint` `Tauri` `TypeScript` &nbsp; [Native source](https://github.com/frankmaruf/EyeCare/tree/HEAD/native) · [Download](https://github.com/frankmaruf/EyeCare/releases/latest)

<details>
<summary><b>Earlier work in Laravel, Django and FastAPI</b></summary>
<br>

- [Admin-Microservices](https://github.com/frankmaruf/Admin-Microservices): a Laravel monolith split into microservices, with React and Next.js frontends
- [permissions_based_history_tracking](https://github.com/frankmaruf/permissions_based_history_tracking): change history with permissions, in Laravel
- [course-learning-platform](https://github.com/frankmaruf/course-learning-platform): teachers publish courses and students enroll, in Django
- [FastAPIUserAuth](https://github.com/frankmaruf/FastAPIUserAuth): user authentication, in FastAPI

</details>

## How I work

- **Write it down first.** Projects start from written requirements, like [this one for Anuvox](https://github.com/frankmaruf/anuvox/blob/HEAD/anuvox-requirements.md).
- **Measure, then choose.** Anuvox's design came out of [early experiments](https://github.com/frankmaruf/anuvox/blob/HEAD/M0-results.md), not guesses.
- **Record the why.** AssetDesk keeps [a log of design decisions](https://github.com/frankmaruf/assetdesk/blob/HEAD/docs/DECISIONS.md) with a reason for each.
- **Test what users do.** Tests cover whole flows, such as replacing a device or seeking in a film.

## Toolbox

<p align="center">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=python%2Cdjango%2Cpostgres%2Cphp%2Claravel%2Crust%2Ctauri%2Cfastapi%2Cmysql%2Cmongodb%2Credis%2Cdocker%2Cnginx%2Cgithubactions%2Creact%2Cnextjs&theme=dark&perline=8">
  <source media="(max-width: 600px)" srcset="https://skillicons.dev/icons?i=python%2Cdjango%2Cpostgres%2Cphp%2Claravel%2Crust%2Ctauri%2Cfastapi%2Cmysql%2Cmongodb%2Credis%2Cdocker%2Cnginx%2Cgithubactions%2Creact%2Cnextjs&theme=light&perline=8">
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=python%2Cdjango%2Cpostgres%2Cphp%2Claravel%2Crust%2Ctauri%2Cfastapi%2Cmysql%2Cmongodb%2Credis%2Cdocker%2Cnginx%2Cgithubactions%2Creact%2Cnextjs&theme=dark&perline=16">
  <img src="https://skillicons.dev/icons?i=python%2Cdjango%2Cpostgres%2Cphp%2Claravel%2Crust%2Ctauri%2Cfastapi%2Cmysql%2Cmongodb%2Credis%2Cdocker%2Cnginx%2Cgithubactions%2Creact%2Cnextjs&theme=light&perline=16" width="100%" alt="Python, Django, PostgreSQL, PHP, Laravel, Rust, Tauri, FastAPI, MySQL, MongoDB, Redis, Docker, Nginx, GitHub Actions, React, Next.js">
</picture>
</p>

**Mainly:** Python, Django, Django REST Framework, PostgreSQL, PHP, Laravel, Rust, Slint, Tauri<br>
**Also:** FastAPI, MySQL, MongoDB, Redis, Docker, Nginx, GitHub Actions, React, Next.js

## Activity

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/frankmaruf/frankmaruf/output/activity-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/frankmaruf/frankmaruf/output/activity-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/frankmaruf/frankmaruf/output/activity-dark.svg">
  <img src="https://raw.githubusercontent.com/frankmaruf/frankmaruf/output/activity-light.svg" width="100%" alt="My contributions over the last 12 months, one bar per week. Redrawn every day.">
</picture>
</p>

## Contact

<p align="center">
Open to collaborations on Django, Laravel and API-driven projects.
</p>

<p align="center">
<a href="mailto:thefrankmaruf@gmail.com"><img src="assets/btn-email-v3.svg" height="36" alt="Email thefrankmaruf@gmail.com"></a>
<a href="https://twitter.com/thefrankmaruf"><img src="assets/btn-x-v3.svg" height="36" alt="X / Twitter"></a>
<a href="https://codesandbox.io/u/frankmaruf"><img src="assets/btn-codesandbox-v3.svg" height="36" alt="CodeSandbox"></a>
</p>

<p align="center">
<b><a href="mailto:thefrankmaruf@gmail.com">thefrankmaruf@gmail.com</a></b>
</p>

<sub>Film in the Anuvox picture: <i>Tears of Steel</i>, (CC) Blender Foundation | mango.blender.org, <a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>, cropped.</sub>
