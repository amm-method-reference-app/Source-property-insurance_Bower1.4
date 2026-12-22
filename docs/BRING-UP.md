# Bring-up guide (Bower 1.4 edition)

The real Bower was never run. **Send the first real error back** so fixes use real output.

## 1. Start the backend (verified)
```powershell
$env:PINS_DEMO_PASSWORD = '<choose a 10+ character password with letters and digits>'
./scripts/setup.ps1
./scripts/run.ps1
```
Loopback only (127.0.0.1:8085). The backend serves `web/`.

## 2. Build with the real tool (not done here)
```
npm install -g bower         # Node of the 2015 era (UNVERIFIED which); Bower is deprecated
bower install                # fills web/bower_components
./scripts/run.ps1            # then browse http://127.0.0.1:8085/
```

## 3. Likely failure points
the package layout (`dist/jquery.min.js`) in the Bower registry copy of jQuery; Bower's deprecation and registry availability.
