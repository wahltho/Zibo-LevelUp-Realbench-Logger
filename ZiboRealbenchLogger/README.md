# 737NG Realbench Logger

This package records local measurement data during a normal Zibo or LevelUp
737NG flight for the Realbench data-collection project. It is only a logger. It
does not replace any aircraft files and it does not install a modified aircraft
plugin.

## Purpose

The logger allows volunteer testers to provide flight data from their normal
Zibo or LevelUp 737NG installation. The data can later help evaluate selected
flight phases against real 737NG reference envelopes where a meaningful
variant-correct reference exists.

Important framing:

- this is a data-collection package, not a finished study result.
- it does not claim a global aircraft realism percentage.
- it does not rank Zibo against LevelUp or other aircraft add-ons.
- it does not certify aircraft performance.
- it does not contain the current results document.
- it does not upload anything automatically.
- participation is voluntary and logs are sent manually by the tester.

This package contains:

- the `DataRefMonitor` plugin
- the prepared Realbench profile `zibomod-realbench.cfg`
- the prepared configuration file `DataRefMonitor.prf`
- the participant logging guide `REALBENCH_PARTICIPANT_LOGGING_GUIDE.md`
- the study method document `REAL_737_REALISM_STUDY_METHOD.md`

The logger starts automatically once X-Plane and a supported Zibo or LevelUp
737NG aircraft are loaded. In normal use, nothing has to be clicked in the
plugin menu.

## Public Beta Scope

This package is intended as a cautious community logging candidate. Please do
not treat one log, one route, or one phase score as a conclusion about the
aircraft. Logs are first classified for completeness, weather, procedure
context, pilot technique and other confounders. Broad results should only be
published later from a classified dataset.

The Zibo 737-800 is the current baseline cohort. LevelUp logs and non-800
variants are collected as separate cohorts. Variant-specific reference coverage
is used where the analysis matrix marks it as complete; otherwise phase values
are kept as context, diagnostic evidence or `UNRATED` rather than forced into
the 737-800 score model.

Install this only if you are comfortable using an additional X-Plane plugin for
data logging. The package is removable by deleting the plugin folder and the
prepared preferences file listed below.

## Start Here

The practical approach and data-collection procedure are explained in:

```text
REALBENCH_PARTICIPANT_LOGGING_GUIDE.md
```

Read this document if you want to understand why the log is collected, what a
good log looks like, which notes should be sent with the log, and why scoring
is done later outside the simulator.

## Study Method Document

The background, scope, method, source base and benchmark approach of the
Realbench study are included in:

```text
REAL_737_REALISM_STUDY_METHOD.md
```

This document explains what the recorded data is used for, which 737 reference
sources are considered, what is and is not scored, and why multiple complete
flights are needed before publishing stable realism results.

The current results and interim analysis are not included in this logger
package. Results are maintained separately after logs have been collected,
classified and analyzed.

## Package Version

```text
Package state: 2026-10-04 public beta v0.1.5
DataRefMonitor: 0.9.3 stripped release build; mac.xpl is universal x86_64/arm64
Profile: zibomod-realbench.cfg
Profile channels: 385
Profile SHA-256: 6eeb7b5b8b7300583271b67d45b0f70b70bbf8ecc173224519ec3226f4d95c4e
Output format: text
Network mode: disabled / not required
Aircraft packages: upstream Zibo 737-800 and LevelUp 737NG
```

The public profile is selected from the larger internal master profile. Every
aircraft-owned DataRef in this package passed an exact-string check against the
original Zibo and LevelUp Lua sources or `zibomod.xpl` binaries. Port-only and
internal forensic channels are intentionally excluded from the public package.

The current profile also records AP/FMA and A/T context, MCP changes, active
route constraints, HOLD and EXEC state, flap/speedbrake configuration,
approach selection, simulator time acceleration, and raw payload-station,
EFB/FMC CG, gross-weight and takeoff-trim ownership values. These channels
allow the offline analyzer to separate stable aircraft behavior from
pilot-commanded, procedure-driven and recovery segments.

Version 0.1.5 adds both-seat BARO/STD/QNH, airdata and physical brake/contact
context while retaining every existing public analyzer dependency. Short
button presses can still fall between samples, and route constraint arrays
cover the first 64 legs. Missing pulses do not prove that no manual input or
route edit occurred; include those actions in the flight notes.

## Requirements

- X-Plane 12 is installed.
- The Zibo 737 or LevelUp 737NG aircraft is already installed.
- X-Plane is closed before installing this package.

## Installation

If DataRefMonitor is already installed, save a copy of its plugin folder and
`Output/preferences/DataRefMonitor.prf` before installing. This package replaces
the prepared profile and global logging preferences. Keep unrelated profiles
and existing logs when merging folders.

1. Open the extracted logger folder.
2. Copy the contents of this folder directly into your X-Plane 12 main folder.

The X-Plane 12 main folder is the folder that contains `X-Plane.exe`,
`X-Plane.app` or `X-Plane-x86_64`.

Important: Do not copy this package into the Aircraft folder and do not copy it
into the Zibo or LevelUp aircraft folder. The target is the X-Plane 12 main
folder.

After copying, these files should exist:

```text
<X-Plane 12>/Resources/plugins/DataRefMonitor/64/mac.xpl
<X-Plane 12>/Resources/plugins/DataRefMonitor/64/win.xpl
<X-Plane 12>/Resources/plugins/DataRefMonitor/64/lin.xpl
<X-Plane 12>/Resources/plugins/DataRefMonitor/profiles/zibomod-realbench.cfg
<X-Plane 12>/Output/preferences/DataRefMonitor.prf
<X-Plane 12>/REALBENCH_PARTICIPANT_LOGGING_GUIDE.md
<X-Plane 12>/REAL_737_REALISM_STUDY_METHOD.md
```

If your system asks whether folders should be merged, choose merge. If it asks
whether files from this package should be replaced or copied, use the files from
this package.

Depending on your operating system and security settings, X-Plane or the OS may
warn that a new third-party plugin is being loaded. This package is not an
official Zibo Mod, LevelUp or Laminar Research release.
Only continue if you are comfortable running the included DataRefMonitor plugin.

## Recording A Flight

1. Start X-Plane 12.
2. Load the Zibo 737 or a LevelUp 737NG aircraft.
3. Fly normally.
4. End the flight after landing, taxi-in, or shutdown.
5. Close X-Plane normally after the flight.

The logger starts automatically. No manual operation is required.

## Output

The log file is written here:

```text
<X-Plane 12>/Output/DataRefMonitor/
```

The filename looks similar to this:

```text
zibomod-realbench_yyyy_mm_dd_hh_mm_ss.log
```

The `zibomod-realbench` filename is the legacy profile name. It is also used
for LevelUp collection so the analysis side can keep one profile and one parser
path.

Example:

```text
zibomod-realbench_2026_06_16_20_00_03.log
```

After the flight, please send the newest or largest file from this folder. The
file may be compressed as a ZIP file before sending.

Please also send short flight notes if possible:

```text
Route:
Departure runway:
Arrival runway:
SID:
STAR:
Approach:
Approach transition:
X-Plane navdata cycle:
Weather:
Anything unusual:
```

Use `unknown` for fields you do not know. This is better than guessing.
Procedure names are especially useful because the analysis scores departure,
arrival and approach behavior against the actual navdata procedure rather than
against a generic 3 deg final path.

## Log Size

This package writes text logs. Size depends on flight duration, simulator
runtime and recorded values. The 385-channel profile has fewer channels than
version 0.1.4, but its file size per flight hour has not yet been measured.

## What Is Recorded

The logger records X-Plane and aircraft DataRefs, which are simulator values
such as position, speed, altitude, autopilot modes, engine values, lateral and
vertical path context, roll/flight-director/autopilot servo context, thrust
state and relevant 737NG system states. The distributed profile contains no
port-only or internal forensic DataRefs.

The logger does not read private files, does not modify the aircraft and does
not transmit files over the network. The packaged preferences explicitly keep
network query features disabled if a newer DataRefMonitor build is used later.
Logs remain on your computer until you choose to send them.

## Checking The Installation

After starting the Zibo or LevelUp 737NG aircraft, a new file with
`zibomod-realbench_` in the name should appear during the flight in:

```text
<X-Plane 12>/Output/DataRefMonitor/
```

If no file appears:

1. Check that `DataRefMonitor` exists under
   `<X-Plane 12>/Resources/plugins/`.
2. Check that `DataRefMonitor.prf` exists under
   `<X-Plane 12>/Output/preferences/`.
3. Restart X-Plane.
4. Load the Zibo or LevelUp 737NG aircraft again.

## Removing The Package

If DataRefMonitor was installed before this package, restore the plugin folder
and preferences saved before installation instead of deleting the whole
plugin. Preserve unrelated profiles and any recorded logs you still need.

To remove the package, delete these folders or files:

```text
<X-Plane 12>/Resources/plugins/DataRefMonitor/
<X-Plane 12>/Output/preferences/DataRefMonitor.prf
<X-Plane 12>/Output/DataRefMonitor/
```

The last folder contains the recorded logs. Save any logs you still need before
deleting it.
