#!/usr/bin/env python3
"""Build the manifest-driven runtime package consumed by the Maintenance Toolkit."""

from __future__ import annotations

import hashlib
import json
import stat
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "ZiboRealbenchLogger"
DIST = ROOT / "dist"
PACKAGE_ID = "wahltho.737ng-realbench-logger"
REPOSITORY = "https://github.com/wahltho/Zibo-LevelUp-Realbench-Logger"
RUNTIME_FILES = (
    "Output/preferences/DataRefMonitor.prf",
    "Resources/plugins/DataRefMonitor/64/lin.xpl",
    "Resources/plugins/DataRefMonitor/64/mac.xpl",
    "Resources/plugins/DataRefMonitor/64/win.xpl",
    "Resources/plugins/DataRefMonitor/profiles/zibomod-realbench.cfg",
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_deterministic_zip(archive_path: Path) -> None:
    with zipfile.ZipFile(
        archive_path,
        mode="w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=9,
    ) as archive:
        for relative in RUNTIME_FILES:
            source = PACKAGE / relative
            if not source.is_file():
                raise RuntimeError(f"missing runtime package file: {relative}")

            info = zipfile.ZipInfo(relative, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (stat.S_IMODE(source.stat().st_mode) & 0xFFFF) << 16
            archive.writestr(info, source.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)


def main() -> int:
    version = (ROOT / "PACKAGE_VERSION").read_text(encoding="utf-8").strip()
    if not version or any(character not in "0123456789.-abcdefghijklmnopqrstuvwxyz" for character in version):
        raise RuntimeError(f"invalid package version: {version!r}")

    DIST.mkdir(parents=True, exist_ok=True)
    archive_name = f"737NGRealbenchLogger-{version}-toolkit.zip"
    manifest_name = f"737NGRealbenchLogger-{version}-manifest.json"
    archive_path = DIST / archive_name
    manifest_path = DIST / manifest_name
    write_deterministic_zip(archive_path)

    files = []
    for relative in RUNTIME_FILES:
        source = PACKAGE / relative
        files.append(
            {
                "path": relative,
                "size": source.stat().st_size,
                "sha256": sha256(source),
            }
        )

    manifest = {
        "schemaVersion": 2,
        "packageId": PACKAGE_ID,
        "packageVersion": version,
        "releaseTag": f"v{version}",
        "channel": "stable",
        "repository": REPOSITORY,
        "installScope": "xPlaneInstallation",
        "layout": "xPlaneOverlay",
        "targetPath": "",
        "supportedProducts": ["zibo-737ng", "levelup-737ng"],
        "restartRequired": True,
        "archive": {
            "fileName": archive_name,
            "rootPath": "",
            "size": archive_path.stat().st_size,
            "sha256": sha256(archive_path),
        },
        "protectedPaths": ["Output/DataRefMonitor/**"],
        "files": files,
    }
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=True) + "\n",
        encoding="utf-8",
    )

    with zipfile.ZipFile(archive_path) as archive:
        names = sorted(entry.filename for entry in archive.infolist() if not entry.is_dir())
    if names != sorted(RUNTIME_FILES):
        raise RuntimeError("toolkit ZIP entries do not match the declared runtime files")

    print(f"built {archive_path.relative_to(ROOT)} ({archive_path.stat().st_size} bytes)")
    print(f"built {manifest_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
