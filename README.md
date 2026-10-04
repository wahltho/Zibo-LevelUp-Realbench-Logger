# Zibo and LevelUp Realbench Logger

## Purpose

This repository packages a DataRefMonitor-based real benchmark logger for the
Zibo 737-800X and the LevelUp 737NG series in X-Plane 12.

The goal is objective, repeatable flight-test evidence. The logger records VNAV,
autopilot, flight-director, pitch-servo, throttle, pitch, control, weather, and
aircraft-state signals so that observations can be reviewed from data instead
of subjective descriptions alone.

## What This Package Does

- Installs DataRefMonitor 0.9.3 into `Resources/plugins/DataRefMonitor`.
- Installs the `zibomod-realbench.cfg` profile.
- Installs DataRefMonitor preferences that load the profile.
- Provides participant instructions and the study method notes.
- Does not modify the aircraft, flight model, avionics logic, or simulator
  settings outside the DataRefMonitor logging setup.

## Package Layout

- `ZiboRealbenchLogger/`: unpacked logger package.
- `ZiboRealbenchLogger/Resources/plugins/DataRefMonitor/`: DataRefMonitor
  plugin binaries and the Realbench profile.
- `ZiboRealbenchLogger/Output/preferences/DataRefMonitor.prf`: preferences for
  loading the logging profile.
- `ZiboRealbenchLogger/README.md`: package-local installation notes.
- `ZiboRealbenchLogger/REALBENCH_PARTICIPANT_LOGGING_GUIDE.md`: participant
  logging guide.
- `ZiboRealbenchLogger/REAL_737_REALISM_STUDY_METHOD.md`: study method notes.
- `ZiboRealbenchLogger/MANIFEST.txt`: package manifest.
- `dist/737NGRealbenchLogger.zip`: ready-to-distribute package ZIP.
- `dist/737NGRealbenchLogger.zip.sha256`: checksum for the ZIP.
- `dist/737NGRealbenchLogger-<version>-toolkit.zip`: runtime-only package for
  the X-Plane 737NG Maintenance Toolkit.
- `dist/737NGRealbenchLogger-<version>-manifest.json`: machine-readable
  package identity, target paths, file sizes and SHA-256 hashes.

## Logged Signal Areas

The current profile includes core VNAV/FMS state, route/altitude/speed targets,
autopilot and flight-director state, pitch-servo/control channels,
autothrottle/throttle state, aircraft pitch and attitude, controls, position,
wind, simulator timing, and raw Weight-and-Balance/FMC trim ownership values.

The distributed profile is selected from the larger internal master profile.
Its 385 channels contain native simulator/DataRefMonitor values and
aircraft-owned DataRefs whose complete names occur in the original Zibo and
LevelUp Lua or `zibomod.xpl` inventories. Port-only and internal forensic
channels are not distributed.

Version 0.1.5 retains 361 previous channels, removes 154 reviewed candidates,
and adds 24 context channels, including both-seat BARO/STD/QNH, airdata and
physical brake/contact context. Every one of the 158 existing public analyzer
dependencies remains. The 25.2% channel reduction is not a measured file-size
or simulator-performance improvement.

The profile uses text output and a 0.250-second minimum sampling interval.
Short button presses may occur between samples; an absent pulse does not prove
there was no manual intervention. Route constraint arrays cover the first 64
legs. Provider notes remain necessary for procedure selection and route edits.

## Installation

1. Download `dist/737NGRealbenchLogger.zip` from this repository or from a
   GitHub release.

2. Unzip it into the X-Plane 12 root folder so that the package contributes:

   ```text
   Resources/plugins/DataRefMonitor/
   Output/preferences/DataRefMonitor.prf
   ```

3. Start X-Plane 12 and load the Zibo 737-800X or a LevelUp 737NG aircraft.

4. Follow the participant guide in:

   ```text
   ZiboRealbenchLogger/REALBENCH_PARTICIPANT_LOGGING_GUIDE.md
   ```

## Data Ownership And Privacy

The logger records simulator DataRefs, not personal account credentials. Review
the generated logs before sharing if a flight route, location, simulator path,
or aircraft setup should remain private.

## Compatibility Notes

- Target simulator: X-Plane 12.
- Target aircraft: Zibo 737-800X and LevelUp 737NG series.
- DataRefMonitor package version: 0.9.3.
- Realbench package version: 0.1.5.
- Public profile channels: 385.
- Network query service: disabled in the packaged preferences.
- The macOS plugin binary is universal `x86_64`/`arm64`.

## Maintenance Toolkit Integration

The release workflow publishes a separate runtime-only ZIP and schema-version
2 manifest for the X-Plane 737NG Maintenance Toolkit. The manifest installs
only the DataRefMonitor binaries, Realbench profile and required preferences.
Participant documentation remains in the normal manual package.

Toolkit installation, update, repair and restore operations must treat the
package as an X-Plane-root overlay. Files are managed individually; unrelated
DataRefMonitor profiles and generated logs under `Output/DataRefMonitor/` are
not package-owned and must be preserved.

## Credits

Realbench profile and package preparation by Thomas W. (wahltho). DataRefMonitor
is packaged here as the logging runtime used by the Realbench package.
