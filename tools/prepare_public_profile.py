#!/usr/bin/env python3
"""Build the public Realbench profile from the internal master profile.

Aircraft-owned DataRefs are retained only when their complete names occur in
the Lua sources or zibomod.xpl strings of every supplied upstream aircraft.
Simulator and DataRefMonitor DataRefs are provided by X-Plane/DRM directly.
"""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path


NATIVE_PREFIXES = ("sim/", "DataRefMonitor/")


def profile_dataref(line: str) -> str | None:
    stripped = line.strip()
    if not stripped or stripped.startswith(("#", ";", "//")):
        return None
    return stripped.split("|", 1)[0]


def upstream_string_inventory(root: Path) -> str:
    chunks: list[str] = []
    xpl_count = 0
    lua_count = 0
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() == ".lua":
            chunks.append(path.read_text(encoding="utf-8", errors="ignore"))
            lua_count += 1
        elif path.name == "zibomod.xpl":
            result = subprocess.run(
                ["strings", "-a", str(path)],
                check=True,
                capture_output=True,
                text=True,
                errors="ignore",
            )
            chunks.append(result.stdout)
            xpl_count += 1
    if lua_count == 0 or xpl_count == 0:
        raise RuntimeError(
            f"{root}: expected both original Lua files and zibomod.xpl binaries "
            f"(found Lua={lua_count}, XPL={xpl_count})"
        )
    return "\n".join(chunks)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--master", type=Path, required=True)
    parser.add_argument(
        "--upstream-root",
        type=Path,
        action="append",
        required=True,
        help="Original aircraft root; repeat for every supported package.",
    )
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()

    inventories = {
        root.name: upstream_string_inventory(root) for root in args.upstream_root
    }
    source_lines = args.master.read_text(encoding="utf-8").splitlines()
    output_lines = [
        "# GENERATED PUBLIC PROFILE - DO NOT ADD PORT-ONLY DATAREFS HERE.",
        "# Aircraft-owned DataRefs below passed exact-string checks against",
        "# original Zibo and LevelUp Lua sources and zibomod.xpl binaries.",
        "# The internal master profile remains outside this repository.",
        "",
    ]
    excluded: list[tuple[str, list[str]]] = []
    retained = 0
    for line in source_lines:
        dataref = profile_dataref(line)
        if dataref is None:
            output_lines.append(line)
            continue
        missing_from = [
            name for name, inventory in inventories.items() if dataref not in inventory
        ]
        if dataref.startswith(NATIVE_PREFIXES) or not missing_from:
            output_lines.append(line)
            retained += 1
        else:
            excluded.append((dataref, missing_from))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(output_lines).rstrip() + "\n", encoding="utf-8")

    report_lines = [
        "# Public Realbench Profile Audit",
        "",
        f"Master channels: {retained + len(excluded)}",
        f"Public channels: {retained}",
        f"Excluded channels: {len(excluded)}",
        "",
        "Aircraft-owned channels are retained only when their complete DataRef",
        "string occurs in the original Lua or zibomod.xpl inventory of every",
        "supported upstream aircraft package.",
        "",
        "## Excluded Channels",
        "",
    ]
    report_lines.extend(
        f"- `{dataref}`: absent from {', '.join(missing_from)}"
        for dataref, missing_from in excluded
    )
    report_text = "\n".join(report_lines).rstrip() + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(report_text, encoding="utf-8")
    print(
        f"master={retained + len(excluded)} public={retained} "
        f"excluded={len(excluded)} output={args.output}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
