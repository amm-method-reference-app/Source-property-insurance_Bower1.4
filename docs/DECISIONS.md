# Decisions and sources (Bower 1.4 edition)

Web **search was unavailable** in the build session. Facts come from pages fetched directly on 2026-12-21 (Wikipedia, and the official download sites for the vendored files): secondary sources only, nothing was checked against project documentation.

## Era and version facts used
* The npm registry lists bower@1.4.1 (checked 2026-12-21; engines node >=0.10.0) and a later 1.8.14 as latest.
* Bower was a front-end package manager (`bower.json`, `.bowerrc`, `bower_components`). **No Wikipedia article for it was found by the fetch tool (404), so every Bower fact here is UNVERIFIED and written from memory.**
* jQuery 1.11.1 was downloaded from the official code.jquery.com into an empty folder, hashed (SHA-256 `540BC6DEC1DD4B92EA4D3FB903F69EABF6D919AFD48F4E312B163C28CFF0F441`) and stored unmodified as `tools/qa/fixtures/jquery-1.11.1.min.js`.

## Choices
* Bower manages the one runtime dependency (jQuery); the app's own scripts are loaded in order by `index.html`, the era-typical shape.
* The package directory is `web/bower_components` so the backend can serve it.
* The DOM module uses jQuery; the other editions use the plain DOM API.

## Deviations
* No Node.js or npm was installed (the owner chose source-complete only), so **the real Bower was never run**; the tests use a Python emulation of the build step.
* The requested era is 2010-2018; only the profile in the title is implemented.
* Backend reused unchanged from the other PINS editions. The client is deliberately small (9 operations).
