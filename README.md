<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero-mobile-dark-v2.svg">
  <source media="(max-width: 600px)" srcset="assets/hero-mobile-light-v2.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark-v2.svg">
  <img src="assets/hero-light-v2.svg" width="100%" alt="Md. Abdullah Al Maruf. Backend developer who also ships Rust desktop apps.">
</picture>

I work mainly with **Python, Django, Django REST Framework and PostgreSQL**, and with **PHP and Laravel**. For the desktop I use **Rust** with Slint and Tauri. Based in Bangladesh.

**Currently building:** [Anuvox](https://github.com/frankmaruf/anuvox), a video player that dubs films. The first Windows preview is out; dubbing works on Linux and is not on Windows yet.

<p>
<a href="https://github.com/frankmaruf/anuvox"><img src="assets/anuvox-v2.webp" width="32.5%" alt="Anuvox: choosing a Bengali, Hindi or English dub while a film plays"></a>
<a href="https://github.com/frankmaruf/assetdesk"><img src="assets/assetdesk-v2.webp" width="32.5%" alt="AssetDesk: dashboard in the dark theme"></a>
<a href="https://github.com/frankmaruf/EyeCare"><img src="assets/eyecare-v2.webp" width="32.5%" alt="EyeCare: floating countdown to the next break"></a>
</p>

### [Anuvox](https://github.com/frankmaruf/anuvox): a video player that dubs films while you watch

It recognizes the speech, translates it and speaks it in Bengali, Hindi or English.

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

### How I work

- **Write it down first.** Projects start from written requirements, like [this one for Anuvox](https://github.com/frankmaruf/anuvox/blob/HEAD/anuvox-requirements.md).
- **Measure, then choose.** Anuvox's design came out of [early experiments](https://github.com/frankmaruf/anuvox/blob/HEAD/M0-results.md), not guesses.
- **Record the why.** AssetDesk keeps [a log of design decisions](https://github.com/frankmaruf/assetdesk/blob/HEAD/docs/DECISIONS.md) with a reason for each.
- **Test what users do.** Tests cover whole flows, such as replacing a device or seeking in a film.

### Also in my toolbox

FastAPI, MySQL, MongoDB, Redis, Docker, Nginx, GitHub Actions, React, Next.js

### Contact

Open to collaborations on Django, Laravel and API-driven projects: **[thefrankmaruf@gmail.com](mailto:thefrankmaruf@gmail.com)** · [X / Twitter](https://twitter.com/thefrankmaruf) · [CodeSandbox](https://codesandbox.io/u/frankmaruf)

<sub>Film in the Anuvox picture: <i>Tears of Steel</i>, (CC) Blender Foundation | mango.blender.org, <a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>, cropped.</sub>
