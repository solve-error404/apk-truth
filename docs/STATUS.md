# APK Truth — implementation status

## Implemented in 0.1.0
- Offline ZIP/APK validation; never installs or executes the package.
- Archive entry count and expanded-size guard (512 MiB).
- DEX and native library inventory.
- Heuristic URL extraction from DEX and selected text-like resources.
- Best-effort permission extraction only when manifest bytes are readable plaintext.
- JSON output, CLI, unit test, and CI workflow.

## Limitations
Binary Android XML is not decoded. The MVP does not parse full DEX semantics, resolve trackers/SDKs, validate signatures, inspect runtime behavior, or produce a malware verdict. Extracted strings are leads for human review, not proof of behavior.

## Next milestones
1. Add a tested binary AXML parser and complete manifest/component inventory.
2. Add signing certificate and APK signature verification.
3. Add SDK/tracker fingerprints with source provenance and confidence.
4. Add privacy analysis, version diffs, and explainable risk scoring.
5. Add HTML/PDF reports and React/TypeScript + Tauri interfaces.

## Safety
Analyze only APKs you are authorized to inspect. Keep analysis offline and do not execute untrusted packages on a normal workstation.