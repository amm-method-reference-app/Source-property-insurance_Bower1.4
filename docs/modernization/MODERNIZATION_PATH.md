# Modernization path (Bower 1.4 edition)

Target: **Vite, esbuild or Turbopack (npm for packages)**.

Vite, esbuild or Turbopack with npm: move `jquery` to `package.json`, replace script tags with `import $ from 'jquery'` (or drop jQuery for the DOM API), delete `bower.json`, `.bowerrc` and `bower_components`.

What carries over unchanged: the business rules in `rules.js` ([BUSINESS_RULES.md](BUSINESS_RULES.md)), the API contract ([API_CONTRACT.md](API_CONTRACT.md)) and the test oracle (the backend plus `tests/js/browser_test.py`, which can be pointed at the new build output).
What has to be replaced: the build configuration (`bower.json` (jQuery 1.11.1) and `.bowerrc` (`web/bower_components`)), the module system, and the dev loop.
Caution: the baseline for comparison is the **emulated** build, not the real Bower; run the real build first (see [BRING-UP](../BRING-UP.md)) before treating this edition as a baseline.
