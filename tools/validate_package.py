#!/usr/bin/env python3
"""Validate the tracked Realbench package before creating a release ZIP."""

from __future__ import annotations

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "ZiboRealbenchLogger"
EXPECTED_PUBLIC_CHANNELS = 515


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    manifest_checks = 0
    for line in (PACKAGE / "MANIFEST.txt").read_text(encoding="utf-8").splitlines():
        expected, separator, relative = line.partition("  ")
        if not separator or len(expected) != 64:
            continue
        if any(character not in "0123456789abcdef" for character in expected):
            continue
        actual = sha256(PACKAGE / relative)
        if actual != expected:
            raise RuntimeError(
                f"manifest mismatch for {relative}: expected {expected}, got {actual}"
            )
        manifest_checks += 1
    if manifest_checks != 8:
        raise RuntimeError(f"expected 8 manifest hashes, found {manifest_checks}")

    profile = PACKAGE / "Resources/plugins/DataRefMonitor/profiles/zibomod-realbench.cfg"
    channels = sum(
        1
        for line in profile.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith(("#", ";", "//"))
    )
    if channels != EXPECTED_PUBLIC_CHANNELS:
        raise RuntimeError(
            f"expected {EXPECTED_PUBLIC_CHANNELS} public channels, found {channels}"
        )

    prefs: dict[str, str] = {}
    pref_path = PACKAGE / "Output/preferences/DataRefMonitor.prf"
    for line in pref_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        key, _, value = line.partition(" ")
        prefs[key] = value.strip()
    expected_prefs = {
        "DataRefMonitor/auto_start": "1",
        "DataRefMonitor/logging_only": "1",
        "DataRefMonitor/profile": "zibomod-realbench.cfg",
        "DataRefMonitor/output_format": "text",
        "DataRefMonitor/network_enabled": "0",
        "DataRefMonitor/profile_sample_budget_us": "2000",
    }
    for key, expected in expected_prefs.items():
        if prefs.get(key) != expected:
            raise RuntimeError(
                f"preference mismatch for {key}: expected {expected!r}, got {prefs.get(key)!r}"
            )

    print(
        f"package validation OK: manifest={manifest_checks} "
        f"profile_channels={channels} network_enabled=0"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
