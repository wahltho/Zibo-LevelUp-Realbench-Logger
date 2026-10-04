# Realbench Participant Logging Guide

This document explains how external testers can use the 737NG Realbench logging
package for Zibo or LevelUp and how to collect useful flight logs.

It is written for external testers and reviewers. You do not need to know the
internal Realbench tools to use the logger. The main task is to produce a clean
flight log and send enough context so the log can be classified correctly.

The short version:

1. Install the logger package into the X-Plane 12 main folder.
2. Start X-Plane 12 and load the Zibo 737 or a LevelUp 737NG aircraft.
3. Fly normally.
4. Keep logging active through landing and rollout.
5. Review and manually send the generated `zibomod-realbench_*.log` file after
   the flight if you are comfortable sharing it.
6. The analysis is done later, outside the simulator.

## Purpose Of This Document

This document is not the final study result. It explains the data-collection
approach and the practical procedure.

The detailed study method document is:

```text
REAL_737_REALISM_STUDY_METHOD.md
```

That method document describes the larger research question, source base, KPI
model, scoring concept and validity limits. This participant guide describes
how useful logs are created before any scoring happens.

## Core Principle

Realbench is a measurement workflow, not a single-flight verdict.

A single flight can be useful, but it is not enough to make a stable statement
about aircraft-wide realism. The useful result comes from many comparable
observations:

- multiple routes.
- multiple aircraft weights.
- different wind and temperature situations.
- repeated takeoffs, climbs, descents, approaches and landings.
- enough metadata to separate aircraft behavior from pilot technique,
  weather, ATC/vectoring and incomplete logs.

For this reason, the package focuses on collecting logs first. Scoring and
interpretation are intentionally downstream.

## What Realbench Tries To Measure

Realbench compares observed simulator 737NG runtime behavior with matching real
Boeing 737NG reference behavior where a meaningful variant-correct reference
exists.

The focus is practical engineering plausibility:

- Does the aircraft fly realistic speeds, pitch attitudes and thrust settings?
- Are cruise, descent and approach values within plausible variant-correct
  737NG ranges?
- Does the aircraft respond consistently across repeated conditions?
- Are deviations repeatable aircraft behavior, or are they caused by wind,
  configuration, pilot technique, ATC/vectoring or partial logs?

Realbench does not certify the aircraft. Public sources and simulator logs are
not a replacement for certified Boeing performance data, airline QAR/FDR data
or a full aerodynamic model. The workflow can still produce defensible
engineering evidence when the data is collected and classified carefully.

## What Realbench Is Not

Realbench is not:

- a certification program.
- a claim that one flight proves an aircraft-wide percentage.
- a comparison against one historical Zibo or LevelUp binary as the final
  truth.
- a tool that modifies aircraft behavior.
- an official Zibo Mod or LevelUp release.
- an official Laminar Research plugin.
- a replay viewer.
- a live score shown inside X-Plane.
- a replacement for pilot notes and context.

The logger produces raw measurement data. The analysis tools later turn that
data into phase observations, metrics, classifications and scores.

## Why Logs Are Needed

Screenshots, videos and flight replays are not enough for this type of work.
They show what happened visually, but they do not preserve enough synchronized
numerical state.

Realbench needs values such as:

- airspeed, true airspeed, Mach and groundspeed.
- pressure altitude, radio altitude and vertical speed.
- attitude, track, heading, drift and flight path.
- wind, temperature, QNH, density and other environmental context.
- gross weight, fuel, CG and FMC weight values where available.
- V-speeds, VREF, approach speed and flap selections.
- autopilot, autothrottle, VNAV/LNAV and MCP state.
- route, SID/STAR/approach selection, active constraints, HOLD and EXEC state.
- N1, fuel flow, throttle commands and thrust-related values.
- flaps, slats, speedbrakes, gear, brakes and reversers.
- touchdown and rollout state.
- simulator and aircraft context such as X-Plane version, replay mode, livery
  and aircraft description.

These values have to be correlated by time. That is what the logger provides.

The offline analyzer uses these values as a flight-configuration timeline. A
phase is not judged in isolation from the way it was flown. VNAV/AP/A-T mode,
MCP altitude and speed, route edits, constraints, HOLDs, EXEC state, flap and
speedbrake use, approach changes, pause, time acceleration and explicit pilot
interventions are considered before a sample can contribute to a hard score.
Confounded and recovery segments remain visible as diagnostic evidence.

Older logs may not contain every route-constraint or EXEC channel. Such logs
are marked as partial configuration coverage; missing channels are not treated
as proof that no edit or intervention occurred.

The current public profile also records both-seat BARO settings, STD state and
aircraft QNH. The logger samples state rather than every command: short button
presses can be missed, and route constraint arrays cover the first 64 legs.
Please include manual FMC/EXEC edits, MCP interventions, BARO changes and
PAUSE AT T/D use in your flight notes, even when the log looks continuous.

## Package Design

The package is designed for external testers:

- it installs a normal X-Plane plugin: `DataRefMonitor`.
- it uses the prepared profile: `zibomod-realbench.cfg`.
- it includes a ready-to-use preferences file: `DataRefMonitor.prf`.
- it starts logging automatically once a supported Zibo or LevelUp 737NG
  aircraft is loaded.
- it writes plain text logs to reduce file size compared with JSON logs.
- it is configured for local file logging only; no network query service is
  enabled or required.
- it does not replace aircraft files.
- it does not install a modified aircraft plugin.

The target installation location is the X-Plane 12 main folder, not the Zibo or
LevelUp aircraft folder.

## What The Logger Does

When X-Plane loads a supported Zibo or LevelUp 737NG aircraft, DataRefMonitor
waits until the configured Realbench DataRefs are available. It then opens a
log session and writes sample rows to:

```text
<X-Plane 12>/Output/DataRefMonitor/
```

The expected filename pattern is:

```text
zibomod-realbench_yyyy_mm_dd_hh_mm_ss.log
```

Example:

```text
zibomod-realbench_2026_06_16_20_00_03.log
```

The logger is configured in logging-only mode. In normal use, the tester does
not need to open a plugin window or press a logging button.

## What The Logger Does Not Do

The logger does not:

- change aircraft performance.
- change flight controls.
- change autopilot logic.
- change aircraft files.
- upload logs automatically.
- transmit files over the network.
- read private documents, browser data or account data.
- open a remote network logging or upload service in the packaged
  configuration.
- decide whether the flight is realistic.
- produce a final score inside X-Plane.

If the aircraft behaves differently, the reason should be investigated
separately. The logger itself is intended to observe, not influence.

## Privacy And Consent

Participation is voluntary. The logger writes files locally under the X-Plane
`Output/DataRefMonitor` folder. Nothing is uploaded automatically.

Before sending a log, you may review it. The log contains simulator and
aircraft runtime values, including route-related state, aircraft state, weather
context and simulator metadata such as aircraft description, livery path or tail
number where X-Plane exposes those values. It should not contain private
documents, account data or browser data.

If you remove or redact something for privacy reasons, say what was removed so
the analysis can classify the log correctly.

## Public Beta Cautions

This package is a community logging candidate, not a final result release. It
is useful only if the limitations are respected:

- one flight is one observation, not a verdict.
- a diagnostic or excluded phase is still useful evidence, but not a clean
  score.
- weather, ATC, manual speedbrake use, replay, pause, vectoring and pilot
  technique can all change the classification.
- broad conclusions should wait until enough accepted observations exist.
- the method document explains the reference layers and validity limits.

The current fully scored baseline cohort is the Zibo 737-800. LevelUp and
non-800 737NG variants are collected as separate cohorts. Until matching
variant-specific reference tables exist, some values are retained as context,
diagnostic evidence or `UNRATED` instead of being forced into the 737-800 score
model.

## Data Collection Before Evaluation

For distributed testing, collection quality matters more than immediate
scoring. The Realbench process is:

1. Collect a log.
2. Preserve the log file and basic human notes.
3. Parse the log with offline tools.
4. Split the flight into relevant phases.
5. Classify each phase for data quality.
6. Score only the phase observations that are suitable for scoring.
7. Keep diagnostic and excluded logs for auditability.
8. Aggregate many accepted observations before making broad claims.

This avoids turning a single clean approach, a wind-contaminated descent or a
partial cruise log into an aircraft-wide conclusion.

## Roles

There are two separate roles.

Tester:

- installs the package.
- flies normally.
- sends the log.
- sends short notes about the flight.
- does not need to run analysis tools.

Analyst:

- parses the log.
- checks whether the log is complete.
- identifies flight phases.
- marks confounders.
- decides which observations are accepted, diagnostic or excluded.
- computes phase metrics and scores when appropriate.

Separating these roles keeps the tester workflow simple and keeps the analysis
consistent.

## Recommended Tester Workflow

Use this workflow for a normal contribution flight:

1. Install the package before starting X-Plane.
2. Start X-Plane 12.
3. Load the Zibo 737 or a LevelUp 737NG aircraft.
4. Confirm that the aircraft is loaded normally.
5. Plan and fly the route as you normally would.
6. Start from before takeoff whenever possible.
7. Avoid using replay, slew or time acceleration during the flight.
8. Continue logging through landing and rollout.
9. Prefer taxi-in or shutdown before closing X-Plane.
10. Close X-Plane normally.
11. Send the newest `zibomod-realbench_*.log` file from:

```text
<X-Plane 12>/Output/DataRefMonitor/
```

The best logs cover the whole flight from before takeoff to after landing.

## Before The Flight

Recommended preflight setup:

- install the package with X-Plane closed.
- start X-Plane normally.
- load the selected Zibo or LevelUp 737NG aircraft normally.
- use a normal livery and normal aircraft installation.
- avoid changing simulator time or weather after the flight has started unless
  the change is part of the intended test.
- avoid replay mode for benchmark flights.
- avoid slewing the aircraft.
- avoid simulator reloads after logging has started.

The logger captures simulator context such as X-Plane internal version, replay
mode, livery path, aircraft description, aircraft author and tail number where
available. Human notes are still useful because they explain intent and
conditions that raw DataRefs cannot fully capture.

## During The Flight

Fly normally. Do not try to "fly for the score".

Realbench is more useful when logs represent normal use:

- normal aircraft setup.
- normal takeoff, climb, cruise, descent, approach and landing.
- normal autopilot and autothrottle use.
- normal VNAV/LNAV use if that is how the route is flown.
- normal manual flying if the test is intentionally manual.

Manual interventions are not forbidden. They just need to be noted. Speedbrake
use, vectors, late descent clearance, go-around, manual thrust, unusual flap
timing and early runway exit can all be valid operational events, but they may
change how the observation is classified.

For VNAV descent or autopilot path-behavior reports, please also note the Cost
Index and any relevant EFB/FMC setting that may affect VNAV behavior, for
example VNAV Wakeup Speed. The logger records the relevant VNAV path,
cross-track, roll command, flight-director, servo and thrust state where those
values are available, but upstream Zibo does not expose Cost Index as a stable
public DataRef. A written note is therefore still needed.

## After The Flight

After the flight:

1. Let the aircraft finish landing and rollout.
2. If possible, continue until taxi-in or shutdown.
3. Close X-Plane normally.
4. Open:

```text
<X-Plane 12>/Output/DataRefMonitor/
```

5. Find the newest or largest file whose name starts with:

```text
zibomod-realbench_
```

6. Send that file manually if you are comfortable sharing it. ZIP compression
   is recommended.
7. Send short flight notes with the file.

Do not edit the log file before sending it unless you have a specific privacy
reason. If you edit it, say what was removed.

## Good Logs

A good Realbench log has:

- the same supported Zibo or LevelUp 737NG aircraft loaded for the whole
  flight.
- logging active before takeoff.
- takeoff, climb, cruise, descent, approach, landing and rollout where
  possible.
- no simulator reload during the flight.
- no replay-mode segment.
- no large pause or time jump.
- no plugin restart in the middle of the flight.
- no missing Realbench profile channels.
- enough route and setup context to understand the flight.
- rollout through 30 kt, or through a later normal transition from autobrake to
  manual braking.

A normal runway exit does not invalidate landing scoring. The analyzer scores
the automatic/reference rollout segment and treats later runway-exit, taxi and
full-stop movement as diagnostic context only.

## Logs That Are Still Useful

Not every log has to be perfect. The following logs can still be useful:

- cruise-only logs can validate cruise values.
- approach-only logs can help diagnose approach behavior.
- descent logs can help identify VNAV or idle-descent behavior.
- interrupted logs can reveal specific events.
- logs with strong wind can be useful if the wind is known and documented.
- logs with ATC/vectoring can help diagnose real operational scenarios.
- logs with pilot interventions can still show how the aircraft responds.

These logs may be marked as diagnostic instead of scored. They should still be
sent if they show behavior that is relevant or unusual.

## Logs That Are Usually Not Scoreable

Some logs can still be archived but usually should not become scored benchmark
observations:

- log starts after takeoff when takeoff/climb are being evaluated.
- log starts in cruise but is treated as a full-flight log.
- simulator was reloaded mid-flight.
- aircraft was moved by map, slew or repositioning.
- replay mode was used during the measured segment.
- large simulator pause or time jump occurred.
- weather was changed manually during a measured phase.
- flight ended before the relevant phase completed.
- the automatic/reference rollout segment ends before sufficient deceleration
  is observed.
- aircraft was not a supported Zibo or LevelUp 737NG aircraft.

These cases can still be useful as diagnostic evidence, but they should not be
mixed into clean scoring denominators.

## Observation Classes

After parsing, each flight phase is classified before scoring.

Accepted:

- required data is present.
- phase is complete enough.
- no major invalidating confounder is present.
- suitable for phase scoring.

Accepted with caution:

- enough data is present.
- the phase is usable.
- one or more known conditions weaken confidence, for example wind, vectoring,
  mild pilot intervention or non-standard setup.
- may be scored with a lower confidence note.

Diagnostic:

- useful for understanding behavior.
- not clean enough for scoring.
- can help identify regressions, outliers or scenarios worth retesting.

Excluded:

- required data is missing.
- setup is invalid for the intended question.
- simulator state was discontinuous.
- phase cannot be interpreted reliably.
- not used for scoring.

The dataset should keep all classes. Excluded and diagnostic logs are still
important for auditability and for understanding why a flight was not scored.

## Common Confounders

A confounder is a condition that changes how a measured value should be
interpreted. Common examples:

- strong headwind, tailwind or crosswind.
- wind shear or turbulence.
- wet, contaminated or icy runway friction state.
- manual speedbrake use.
- late descent clearance or ATC vectoring.
- go-around or missed approach.
- non-standard flap or gear timing.
- manual thrust during a phase normally expected to use autothrottle.
- unusually early manual braking takeover before sufficient automatic
  deceleration.
- simulator pause, reload, replay or time jump.
- incomplete log.
- uncertain aircraft weight or configuration.

Confounders do not automatically make a log worthless. They make the
classification more specific.

## Phase Guidance

The following sections describe what makes each phase useful.

### Before Takeoff

Useful context:

- departure airport and runway.
- takeoff flap setting.
- V1, VR and V2 if entered.
- gross weight or approximate payload/fuel.
- wind and temperature.
- whether assumed temperature or derate was used.
- whether packs/anti-ice state was unusual.

The log should ideally start before taxi or at least before lining up for
takeoff.

### Takeoff

Useful takeoff evidence includes:

- N1 target and actual N1.
- acceleration.
- V1/VR/V2 context.
- liftoff speed.
- rotation rate and pitch attitude.
- flap setting.
- stabilizer trim.
- runway distance to liftoff where available.
- wind and runway condition.

Takeoff is hard to score cleanly without good setup notes. Pilot technique,
weight, flap setting, temperature, derate, runway slope and wind all matter.

### Climb

Useful climb evidence includes:

- speed schedule.
- Mach transition behavior.
- vertical speed and climb gradient.
- N1 and fuel flow.
- pitch attitude.
- gross weight and temperature.
- autopilot and autothrottle modes.

Climb can be affected by level-offs, ATC restrictions, acceleration altitude,
thrust reduction setup and manual speed changes.

### Cruise

Useful cruise evidence includes:

- stabilized altitude.
- Mach, IAS, TAS and groundspeed.
- pitch and trim.
- N1 and fuel flow.
- weight and fuel state.
- OAT/TAT, pressure and wind.
- autopilot and autothrottle state.

Cruise logs are often useful even if the full flight is incomplete. They should
not be treated as full-flight observations.

### Descent

Useful descent evidence includes:

- descent mode.
- VNAV/LVL CHG/manual mode state.
- target speed and actual speed.
- Cost Index and VNAV Wakeup Speed if known.
- vertical speed.
- altitude path behavior.
- cross-track/path behavior immediately after descent initiation.
- thrust retard state and actual thrust/N1 response.
- MCP speed, altitude and intervention context.
- speedbrake use.
- wind component.
- flap and gear state.
- whether ATC caused vectors or late descent.

Descent is sensitive to wind, speed restrictions, pilot speedbrake use and ATC
clearance timing. Notes are especially important.

### Approach

Useful approach evidence includes:

- approach type.
- runway.
- approach name and transition if selected in the FMC.
- published final path angle if known.
- flap setting.
- VREF and additive.
- final approach speed.
- pitch attitude.
- N1 and fuel flow.
- vertical speed.
- wind component.
- autopilot/autothrottle state.
- whether the approach was stabilized below 1000 ft RA.

An approach can still be useful if it is not perfect, but unstable approaches
should be marked with caution or diagnostic status.

### Landing And Touchdown

Useful touchdown evidence includes:

- touchdown IAS.
- pitch attitude.
- vertical speed.
- flare behavior.
- autothrottle/manual thrust state.
- speedbrake deployment.
- reverse deployment.
- ground contact continuity.
- wind.

Touchdown should not be judged only by one number. Vertical speed, pitch,
airspeed, wind and flare technique all matter.

### Rollout

Useful rollout evidence includes:

- touchdown point if available.
- speedbrake deployment.
- reverse use.
- braking or autobrake state.
- deceleration through 80 kt and 30 kt.
- runway friction state.
- later full-stop distance as optional diagnostic context.

The canonical rollout segment ends when groundspeed first falls below 30 kt or
at an earlier normal pilot/manual braking takeover at no more than 60 kt. A
normal runway exit after that endpoint does not affect the landing score.

## Standard Benchmark Flights

Normal contribution flights are useful, but standardized flights are better for
comparison. A standard benchmark flight should define:

- route.
- departure and arrival runway.
- SID, STAR and approach if selected.
- X-Plane navdata cycle if known.
- weather policy: real weather or fixed weather.
- payload and fuel target, or gross-weight target.
- takeoff flap setting.
- cruise altitude.
- Cost Index if used.
- descent and approach policy.
- whether VNAV/LNAV/autopilot/autothrottle should be used.
- speedbrake policy.
- landing flap setting.
- whether a non-standard braking or runway-exit technique should be used.

The purpose is not to force every tester into the same style of flying. The
purpose is to create repeatable datasets where differences are easier to
interpret.

## Minimal Notes To Send With A Log

Please send a short note together with the log. A minimal useful note is:

```text
Aircraft package (Zibo or LevelUp):
Aircraft variant (for example 737-800 or 737-900ER):
Aircraft/package version:
X-Plane version:
Route:
Departure runway:
Arrival runway:
SID:
STAR:
Approach:
Approach transition:
X-Plane navdata cycle:
Cruise altitude:
Cost Index:
VNAV Wakeup Speed setting:
Weather:
Approx. payload or gross weight:
Takeoff flaps:
Landing flaps:
VNAV/LNAV/autopilot used:
Speedbrake used in descent:
Manual speed / altitude / heading intervention:
Observed VNAV/LNAV/AP anomaly time or waypoint:
Full stop on runway:
Anything unusual:
```

Use "unknown" if you do not know a value. Unknown is better than a guessed
value.

## Better Notes For Benchmark Flights

For more controlled benchmark flights, add:

```text
Cost Index:
VNAV Wakeup Speed setting:
Fuel at departure:
Fuel at landing:
Assumed temperature / derate:
Anti-ice:
Packs:
QNH:
Surface wind:
ATC/vectoring:
Procedure changes after takeoff:
Localizer/SID/STAR path overshoot or unusual AP behavior:
Go-around or missed approach:
Manual flying segments:
Simulator pause/replay/slew:
```

These notes make later classification much more reliable.

## Privacy And File Handling

The logger records simulator DataRefs. It does not read documents, browser
data, personal files or account information.

The log may include:

- simulator location.
- route and aircraft position.
- aircraft state.
- local session timing.
- X-Plane version-like information.
- aircraft description and livery path.
- plugin/profile paths from the X-Plane installation.

Review the file before sending if that matters to you. If you remove any
content, state what was removed so the analyst can interpret the log correctly.

The log can be compressed as a ZIP file before sending. Compression is
recommended because text logs compress well.

## File Size

Realbench logs can be large. Size depends on:

- flight duration.
- number of changing DataRefs.
- simulator frame and data-change behavior.
- route length.
- weather and aircraft-state changes.

The package writes text logs rather than JSON logs to reduce size. A rough
expectation is about 100 MB per flight hour, but real flights may differ.

## Troubleshooting

If no log file appears:

1. Confirm that the package was copied into the X-Plane 12 main folder.
2. Confirm that this folder exists:

```text
<X-Plane 12>/Resources/plugins/DataRefMonitor/
```

3. Confirm that this file exists:

```text
<X-Plane 12>/Output/preferences/DataRefMonitor.prf
```

4. Confirm that this profile exists:

```text
<X-Plane 12>/Resources/plugins/DataRefMonitor/profiles/zibomod-realbench.cfg
```

5. Restart X-Plane.
6. Load the Zibo or LevelUp 737NG aircraft again.
7. Check:

```text
<X-Plane 12>/Output/DataRefMonitor/
```

If the log starts only after the aircraft is loaded, that is normal. The plugin
waits for the configured Realbench DataRefs.

## If Multiple Logs Exist

If several files exist in `Output/DataRefMonitor`, send the newest or largest
file whose name starts with:

```text
zibomod-realbench_
```

If you are unsure, send all `zibomod-realbench_*.log` files from the same
session as a ZIP file.

## What Happens After Sending The Log

After receiving a log, the analysis workflow normally does this:

1. Check whether the file can be parsed.
2. Identify the session header and sample count.
3. Verify that the expected Realbench channels are present.
4. Detect whether the log is complete or partial.
5. Split the data into phases.
6. Extract phase metrics.
7. Mark confounders and missing context.
8. Classify each phase.
9. Score accepted phase observations where a reference and tolerance exist.
10. Store summary metrics in the study dataset.

The raw log remains an external artifact. The study dataset stores summaries,
phase observations, metrics and classification notes.

## Why Human Notes Still Matter

Many important conditions cannot be reconstructed perfectly from DataRefs.
Examples:

- the reason for a late descent.
- whether ATC gave vectors.
- whether the pilot intentionally used speedbrakes.
- whether a manual speed intervention was deliberate.
- whether the weather was real, preset or changed manually.
- whether an unusually early manual braking takeover was intentional.
- whether a pause or reload happened for a known reason.

The log shows what happened. The notes explain why it happened.

## Scoring Philosophy

Scores are phase-level engineering indicators, not certification statements.

A score should only be produced when:

- the relevant phase is identifiable.
- required data is present.
- a reference value or reference band exists.
- tolerances are defined.
- confounders are known.
- the phase is classified as accepted or accepted with caution.

The aircraft-level interpretation should be aggregated from many phase-level
observations. It should not be a simple average of every raw metric from every
log.

## Public And Private Reference Layers

Some Realbench references are public, such as Boeing airport planning data,
EASA data, EUROCONTROL/APDB/BADA-style public information or other published
technical sources.

Other references may be operator-private. Those can be analytically useful but
cannot always be redistributed publicly.

For that reason, later reporting should separate:

- public plausibility evidence.
- operator-reference evidence.
- unrated diagnostic evidence.

The logging package does not need these references. It only collects the
simulator data needed for later comparison.

## Versioning

Logs should be interpreted together with version context:

- X-Plane version.
- aircraft package and version.
- DataRefMonitor version.
- Realbench profile version or hash.
- analyzer version.
- study/scoring version.

The logger profile records some simulator and aircraft context automatically.
Human version notes are still useful, especially for the aircraft package,
variant and package version.

## Relationship To The Study Documents

This package also includes:

```text
REAL_737_REALISM_STUDY_METHOD.md
```

That document describes the broader study method, source base, KPI model,
scoring concept and validity limits.

The current results and interim interpretation are maintained separately in:

```text
REAL_737_REALISM_STUDY_RESULTS.md
```

The results document is not part of the logger package because the package is
for data collection. Results are updated later after logs have been parsed,
classified and analyzed.

This participant guide is the practical collection layer. If there is a
conflict, treat this document as the tester workflow and the method document as
the analysis framework.

## Summary

The logger package is a measurement tool. It makes external Zibo and LevelUp
737NG flights observable in a repeatable way.

The main job for testers is:

- install the package correctly.
- fly normally.
- avoid replay, slew, reload and unnecessary time jumps during benchmark
  flights.
- keep the log running through landing and rollout.
- send the log file.
- send short notes about the flight.

The main job for the analysis side is:

- parse the log.
- classify the data honestly.
- separate clean observations from diagnostic evidence.
- account for confounders.
- score only what is scoreable.
- aggregate many observations before making broad claims.

Good collection discipline is what makes later realism analysis credible.
