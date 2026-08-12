#!/usr/bin/env python3

from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("prepare_public_profile.py")


class PreparePublicProfileTests(unittest.TestCase):
    def test_keeps_native_and_common_aircraft_refs_only(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            master = root / "master.cfg"
            output = root / "public.cfg"
            report = root / "audit.md"
            zibo = root / "zibo"
            levelup = root / "levelup"
            for aircraft in (zibo, levelup):
                (aircraft / "plugins").mkdir(parents=True)
                (aircraft / "plugins" / "zibomod.xpl").write_text(
                    "laminar/B738/common_xpl\n",
                    encoding="utf-8",
                )
            (zibo / "profile.lua").write_text(
                '"laminar/B738/common_lua"\n"laminar/B738/zibo_only"\n',
                encoding="utf-8",
            )
            (levelup / "profile.lua").write_text(
                '"laminar/B738/common_lua"\n',
                encoding="utf-8",
            )
            master.write_text(
                "# profile\n"
                "sim/time/paused|int|%d|paused\n"
                "DataRefMonitor/logging_enabled|int|%d|logging\n"
                "laminar/B738/common_lua|float|%.0f|common_lua\n"
                "laminar/B738/common_xpl|float|%.0f|common_xpl\n"
                "laminar/B738/zibo_only|float|%.0f|zibo_only\n"
                "zibomod/forensics/internal|float|%.0f|internal\n",
                encoding="utf-8",
            )

            result = subprocess.run(
                [
                    "python3",
                    str(SCRIPT),
                    "--master",
                    str(master),
                    "--upstream-root",
                    str(zibo),
                    "--upstream-root",
                    str(levelup),
                    "--output",
                    str(output),
                    "--report",
                    str(report),
                ],
                check=True,
                capture_output=True,
                text=True,
            )

            public = output.read_text(encoding="utf-8")
            self.assertIn("master=6 public=4 excluded=2", result.stdout)
            self.assertIn("sim/time/paused", public)
            self.assertIn("DataRefMonitor/logging_enabled", public)
            self.assertIn("laminar/B738/common_lua", public)
            self.assertIn("laminar/B738/common_xpl", public)
            self.assertNotIn("laminar/B738/zibo_only", public)
            self.assertNotIn("zibomod/forensics/internal", public)
            self.assertIn("Excluded channels: 2", report.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
