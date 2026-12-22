# PINS Quote Desk - Bower 1.4 edition

A synthetic **quote desk** (sign in, find customers, estimate and create a quote, bind and activate policies) for the PINS property-insurance training backend, written as a legacy front-end-tooling sample for Method as Code modernization. Target: Vite, esbuild or Turbopack (npm for packages). Era profile: 2010-2018 requested; Bower 1.4 (2015) profile.

> **Status: source-complete; the real Bower was NOT run.** No Node.js or npm is installed and nothing was installed.
> 
> | State | What |
> | --- | --- |
> | **Verified by execution** | the app, built by a **Python emulation** of the Bower step, driven in headless Edge against the live backend: 27 of 27 checks pass; `contract-check.py` PASS with 21/21 mutations caught; backend 78 tests OK |
> | **Statically checked** | routes, argument names, constants, status machine, permissions, call arity, `data-act` handlers, DOM ids, module-system wiring (script order and `.bowerrc`), pinned tool versions, ES5-only rules |
> | **Not run** | `bower install`: registry lookups, the package layout inside `bower_components/jquery`, semver resolution |
> 
> Details: [docs/STATUS.md](docs/STATUS.md).

## What it does
9 backend operations: sign in/out, customer search and detail, quote with a client-side premium estimate (display only; the server premium is authoritative), policy search and detail, bind, activate. Permissions come from `auth/whoami` and gate the buttons; the server still enforces them. Online only.

## How it is built
Source: web/js/*.js (browser globals, jQuery 1.11.1 from `web/bower_components`). Build configuration: `bower.json` (jQuery 1.11.1) and `.bowerrc` (`web/bower_components`). Build output: `web/bower_components/jquery/dist/jquery.min.js` (created by `bower install`).
**The build step in the tests is a Python emulation** (`tools/qa/emulate_build.py`) that checks that `bower.json` asks for jQuery 1.11.1 and `.bowerrc` points at `web/bower_components`, then copies the **hashed jQuery 1.11.1 fixture** to where `bower install` would put it. It is not the real tool and proves nothing about it.

## Layout
```
backend/ db/ config/    the shared PINS backend (Python, SQLite), copied unchanged from the other PINS editions
tests/py                the backend's 78 Python tests
tests/js                browser_test.py + cdp.py: drives the UI in headless Edge/Chrome
tools/qa                contract-check.py (+ mutations), emulate_build.py, live_scenario.py
scripts/                setup / run / test / count-loc / publish-check (PowerShell)
docs/                   status, bring-up, decisions, access routes, modernization notes, two HTML pages
```

## Quick start (PC with Python 3; no Node needed for the checks)
```powershell
$env:PINS_DEMO_PASSWORD = '<choose a 10+ character password with letters and digits>'   # never stored
./scripts/setup.ps1
./scripts/test.ps1 -Mutate -Browser "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
```
Running the real Bower build: [docs/BRING-UP.md](docs/BRING-UP.md).

## Documents
[STATUS](docs/STATUS.md) - [BRING-UP](docs/BRING-UP.md) - [DECISIONS](docs/DECISIONS.md) - [ACCESS_ROUTES](docs/ACCESS_ROUTES.md) - [Unverified](docs/modernization/UNVERIFIED_APIS.md) - [Architecture](docs/modernization/CURRENT_STATE_ARCHITECTURE.md) - [Functional inventory](docs/modernization/FUNCTIONAL_INVENTORY.md) - [Dependencies](docs/modernization/DEPENDENCY_INVENTORY.md) - [Modernization path](docs/modernization/MODERNIZATION_PATH.md) - [Known limitations](docs/modernization/KNOWN_LIMITATIONS.md) - [Static validation](docs/modernization/STATIC_VALIDATION.md) - [API contract](docs/modernization/API_CONTRACT.md) - [CLIENT_SPEC](docs/CLIENT_SPEC.md) - [Project summary (HTML)](docs/project-summary.html) - [Token usage and time (HTML)](docs/token-usage-and-time.html)

## Size (`scripts/count-loc.ps1`)
Application + tests code lines **3123** = client 485 + shared Python backend 1701 + tests 937. QA tooling 614; SQL 99; PowerShell 115; project files 12. The client is 485 lines, far below the ~10,000 default: it is a compact quote desk (9 backend operations) built to show the build tool, nothing was padded.

## Licence
No `LICENSE` file is included, by the owner's choice (all rights reserved by default). All data is synthetic. A hashed copy of jQuery 1.11.1 (MIT) is kept as a test fixture.
 See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
