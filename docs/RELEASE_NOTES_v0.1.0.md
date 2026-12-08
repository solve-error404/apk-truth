# APK Truth v0.1.0 — Initial MVP

## Overview

APK Truth 0.1.0 is the first documented MVP of a local-first, offline Android APK static inventory tool. It inspects APK archive contents as untrusted data and does not install or execute the application.

## Included

- APK/ZIP archive validation.
- Expanded archive-size guard to reduce resource-exhaustion risk.
- DEX and native-library entry inventory.
- Heuristic candidate-URL extraction from selected text-like resources.
- Best-effort permission extraction only when the manifest is readable as plaintext XML.
- JSON report output and command-line interface.
- Automated tests and GitHub Actions CI.

## Important limitations

- Binary Android XML (AXML) is not decoded in this MVP; permission results may be empty or incomplete.
- URL extraction is heuristic. A listed URL does not prove that the app contacts it or that it is malicious.
- This release does not produce a malware verdict.
- No APK is installed or executed.
- Certificate/signature analysis, component and intent-filter analysis, tracker identification, richer privacy indicators, comparison, and graphical interfaces remain roadmap items.

## Install and run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
pytest -q
apktruth ./sample.apk
apktruth ./sample.apk --output apk-report.json
```

Analyze only APKs you are legally permitted to inspect.

## Ownership

Copyright (c) 2026 Error_404 (solve-error404). All Rights Reserved. No license is granted. See the repository LICENSE file.
