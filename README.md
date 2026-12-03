# APK Truth

[![Tests](https://github.com/solve-error404/apk-truth/actions/workflows/tests.yml/badge.svg)](https://github.com/solve-error404/apk-truth/actions/workflows/tests.yml)

**Android App Transparency Platform**  
Building security. Solving problems.  
Created by **Error_404** — GitHub: **solve-error404**.

APK Truth is a local-first, offline static inventory tool for Android APK archives. It inspects archive contents without installing or executing the application, inventories DEX/native library entries, and extracts candidate URLs from selected text-like files.

## Current release: 0.1.0 MVP

Implemented: APK/ZIP validation, archive expansion-size guard, DEX and native library inventory, candidate URL extraction, limited plaintext-manifest permission extraction, JSON report, CLI, tests, and CI workflow.

Important limitation: Android manifests are commonly binary XML. This MVP does not decode binary AXML, so permission extraction may be empty or incomplete. URL extraction is heuristic and does not establish that a URL is contacted or malicious. No malware verdict is produced.

## Kali Linux / Linux setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
pytest -q
```

## Run

```bash
apktruth ./sample.apk
apktruth ./sample.apk --output apk-report.json
```

The APK is treated as untrusted data and is never executed. Inspect only files you are legally permitted to analyze.

## Roadmap

Binary Android XML decoding, manifest components and intent filters, certificate/signature metadata, SDK/tracker identification, privacy indicators, risk explanations, APK version comparison, HTML/PDF reports, and React/TypeScript + Tauri interfaces are planned—not represented as completed features.

## Ownership

Copyright (c) 2026 Error_404 (solve-error404). **All Rights Reserved.** No license is granted to use, copy, modify, distribute, sublicense, or create derivative works from this software without prior written permission. See `LICENSE`.

**Building security. Solving problems.**
