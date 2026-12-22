# Current-state architecture (Bower 1.4 edition)

```
Browser: index.html -> `web/bower_components/jquery/dist/jquery.min.js` (created by `bower install`)
  modules: rules | api (XMLHttpRequest) | session | dom | ui (screens, handlers)   [web/js/*.js (browser globals, jQuery 1.11.1 from `web/bower_components`)]
        |  same-origin HTTP POST /api/<group>/<method>, JSON, X-Pins-Token
        v
PINS backend (Python 3 stdlib, 127.0.0.1:8085, also serves web/) -> SQLite
```

Build: `bower.json` (jQuery 1.11.1) and `.bowerrc` (`web/bower_components`). Output goes to `web/`, which the backend serves. The token lives in memory only; no cookies, no storage.
