#!/usr/bin/env python3
"""Validate the tracked Realbench package before creating a release ZIP."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "ZiboRealbenchLogger"
EXPECTED_PUBLIC_CHANNELS = 385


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
    rows = [
        line.split("|")
        for line in profile.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith(("#", ";", "//"))
    ]
    if any(len(row) not in (4, 6) for row in rows):
        raise RuntimeError("invalid profile row")
    channels = len(rows)
    if channels != EXPECTED_PUBLIC_CHANNELS:
        raise RuntimeError(
            f"expected {EXPECTED_PUBLIC_CHANNELS} public channels, found {channels}"
        )

    by_label = {row[3]: row for row in rows}
    if len(by_label) != channels:
        raise RuntimeError("duplicate public profile alias")
    audit = json.loads((ROOT / "UPSTREAM_PROFILE_AUDIT.json").read_text(encoding="utf-8"))
    if audit["profile_sha256"] != sha256(profile):
        raise RuntimeError("profile differs from its audited capture contract")
    version = (ROOT / "PACKAGE_VERSION").read_text(encoding="utf-8").strip()
    if audit["package_version"] != version or audit["public_channels"] != channels:
        raise RuntimeError("profile audit version/count mismatch")
    dependencies = set(audit["preserved_analyzer_aliases"])
    if len(dependencies) != 158 or not dependencies <= by_label.keys():
        raise RuntimeError("public analyzer alias coverage mismatch")
    additions = set(audit["added_context_aliases"])
    if len(additions) != 24 or not additions <= by_label.keys():
        raise RuntimeError("approved public context alias coverage mismatch")
    for label in ("legs_spd_2", "legs_alt_rest1_2", "legs_alt_rest2_2", "legs_alt_rest_type_2"):
        if by_label[label][4:] != ["0", "64"]:
            raise RuntimeError(f"route capture bounds changed: {label}")
    if by_label["gear_on_ground"][4:] != ["0", "10"]:
        raise RuntimeError("gear contact capture bounds changed")
    if any(row[0].startswith(("bp/", "zibomod/forensics/")) for row in rows):
        raise RuntimeError("third-party or private forensic provider in public profile")

    prefs: dict[str, str] = {}
    pref_path = PACKAGE / "Output/preferences/DataRefMonitor.prf"
    for line in pref_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        key, _, value = line.partition(" ")
        prefs[key] = value.strip()
    expected_prefs = {
        "DataRefMonitor/default_interval_sec": "0.250",
        "DataRefMonitor/auto_start": "1",
        "DataRefMonitor/logging_only": "1",
        "DataRefMonitor/profile": "zibomod-realbench.cfg",
        "DataRefMonitor/profile_1": "",
        "DataRefMonitor/profile_2": "",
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
        f"profile_channels={channels} analyzer_aliases={len(dependencies)} "
        f"context_additions={len(additions)} network_enabled=0"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
