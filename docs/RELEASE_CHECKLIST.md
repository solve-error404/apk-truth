# Release checklist

## Before publishing
- [ ] Confirm README, CHANGELOG, and `pyproject.toml` all identify version 0.1.0.
- [ ] Run `python -m pip install -e .` in a clean virtual environment.
- [ ] Run `pytest -q` and review the output.
- [ ] Confirm every supported Python CI matrix job is green.
- [ ] Review archive handling and size limits; do not describe heuristic indicators as a malware verdict.
- [ ] Confirm no sample APKs, personal data, tokens, or other secrets are committed.
- [ ] Confirm All Rights Reserved notices remain intact.

## Publish
- [ ] Create tag `v0.1.0`.
- [ ] Create GitHub Release titled `APK Truth v0.1.0 — Initial MVP`.
- [ ] Use `RELEASE_NOTES_v0.1.0.md` as the release description.
- [ ] Attach no binaries unless they have been built and independently verified.

## After publishing
- [ ] Verify the release page and tag.
- [ ] Verify README release links and CI badge.
- [ ] Record any follow-up fixes in CHANGELOG.

Do not publish a package to a public registry without a separate licensing and distribution decision. The project is marked All Rights Reserved; no public reuse license is granted.
