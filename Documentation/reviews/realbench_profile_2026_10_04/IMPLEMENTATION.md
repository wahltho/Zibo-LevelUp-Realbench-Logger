# Public profile adoption — 2026-10-04

**Release stage:** the user subsequently approved commit, push and release.
This document records the completed local preparation; the publication is
tracked as [v0.1.5](https://github.com/wahltho/Zibo-LevelUp-Realbench-Logger/releases/tag/v0.1.5).

The user approved the 385-channel proposal. Public package **0.1.5 is prepared locally**, with the exact approved 385 channel rows. Only release-header comments differ from the review draft.

## Result

- Retained 361 previous rows, omitted 154 bounded-review candidates, added 24 native/common context rows. All 158 existing public analyzer aliases remain.
- Existing aliases, types, formats, string lengths and array bounds are unchanged. Route arrays remain 0..63 and gear/contact arrays 0..9.
- Both-seat BARO/STD/QNH, physical/AP Mach, second-seat airdata and ground/brake context are included. No BPB-owned or private forensic provider was added.
- Updated both READMEs, participant guidance, version, package manifest and upstream audit. The new immutable audit records the approved selection, public/master hashes, analyzer labels and original Lua/binary input hashes.
- Package validation now rejects capture hash/count drift, lost analyzer/context aliases, route/contact-bound changes, duplicate aliases, added private/BPB providers, changed minimum interval or extra profile slots.
- The documented double-read improvement and broader generator hardening remain separate from this unchanged-type proposal. Existing generic compatibility filtering is unchanged; regeneration must apply the approved channel selection, and the package validator blocks unaudited output drift.

## Local deliverables

- [Manual ZIP](../../../dist/737NGRealbenchLogger.zip)
- [Toolkit ZIP](../../../dist/737NGRealbenchLogger-0.1.5-toolkit.zip)
- [Toolkit manifest](../../../dist/737NGRealbenchLogger-0.1.5-manifest.json)
- [Detailed validation](implementation-validation.json)
- [Current upstream audit](../../../UPSTREAM_PROFILE_AUDIT.md)

Profile SHA-256: `6eeb7b5b8b7300583271b67d45b0f70b70bbf8ecc173224519ec3226f4d95c4e`.

## Verification and scope at preparation time

`tools/validate_package.py` passed: eight package hashes, 385 channels, 158 analyzer aliases, 24 context additions and network disabled. Both local ZIPs passed CRC, exact member-set and byte-for-byte payload comparison against package sources. Toolkit hashes/sizes and the manual ZIP checksum match.

All three DRM 0.9.3 binaries, packaged preferences and historical v0.1.4 Toolkit assets remain byte-identical. The installed internal/local 447-channel profile remains SHA-256 `7200a063fdd55cec3930c3a5dd0fbd9eae77ba0e9efd943493b7012d430139b8`.

At preparation time, no commit, push, tag, public release, installed-profile deploy, simulator command, reload/restart, plugin compilation, analyzer execution or dry tests had been performed. Runtime field availability, cadence and actual text-log size need a fresh public flight. The published baseline at that time was v0.1.4.

The original review inventory is a frozen v0.1.4 snapshot. Its exact public CFG is preserved as [baseline-public-515.cfg](baseline-public-515.cfg); do not regenerate the historical inventory against the adopted v0.1.5 package.
