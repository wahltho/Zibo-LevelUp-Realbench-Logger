# 737NG Realism Study Method

Status: `2026-08-24`
Document state: working draft, study design and methodology.
Scope: Zibo Mod Boeing 737-800 baseline cohort, with active cohort-separated
multi-aircraft and multi-variant 737NG extension.

This document describes the study approach, source base, measurement method,
benchmark design, phase model, scoring model and validity limits. Current
observations and data-derived findings are maintained separately in
`REAL_737_REALISM_STUDY_RESULTS.md`.

## Publication Guardrails

This method may be shared publicly as a logging and benchmark framework. It
should not be introduced as a completed statistical study or as a proof that
the Zibo 737-800 has a single global realism percentage.

Acceptable public claims:

- The logger collects repeatable simulator 737NG runtime data from normal user
  flights. The current baseline cohort is Zibo 737-800; other packages or
  variants must be identified as separate cohorts.
- The method evaluates selected phase metrics against documented public and
  operator-private reference envelopes where a meaningful reference exists.
- Procedure-aware scoring uses the simulator navdata actually used by the
  flight, so a non-3-degree published approach is not misclassified as a
  generic 3-degree failure.
- Each flight phase is classified as accepted, accepted with caution,
  diagnostic or excluded before it contributes to aggregate results.

Claims to avoid:

- that the study certifies the aircraft.
- that one log proves or disproves aircraft-wide realism.
- that operator-private references can be independently audited by every
  reader.
- that the current dataset is free of sample bias.
- that the logger package contains final results.

Distribution cautions:

- The public package should be described as an optional community logging
  candidate.
- The DataRefMonitor plugin should be identified clearly as an additional
  X-Plane plugin, not as an official Zibo Mod or Laminar Research component.
- The package should state that logs are written locally and are not uploaded
  automatically.
- The package should state that results are not included and that broad
  conclusions require classified aggregate data.
- Any public post should invite review of the method and the data collection
  procedure before arguing about final conclusions.

## Release Metadata

Current community data-collection build:

| Item | Value |
| --- | --- |
| Release state | `2026-08-24` public beta `v0.1.4` |
| Logger profile | `zibomod-realbench.cfg` |
| Public channel count | `515` |
| Internal master channel count | `556`; port/forensics channels are not distributed |
| Public logger profile SHA-256 | `c9d2bc100e0af46ac2ff2844b006ece39a43d971b90591085873a573081f1a8a` |
| DataRefMonitor plugin | stripped `0.9.3` packaged binaries |
| Prepared output format | `text` for distributed package logs |
| Prepared network mode | no upload; no network query service enabled or required |
| Hard-scored aircraft cohort | Zibo 737-800 baseline |
| Extension cohort | LevelUp 737NG collection/diagnostic support; variant-specific hard scoring is not complete unless the reference coverage matrix says so |
| Analyzer source | `tools/real_737_benchmark.py` |
| Analyzer SHA-256 | `8592e8e6a69d839443159524e5f13a12e8d737681a7a06f60b0aee3b242d5243` |
| Current local navdata check | AIRAC `2607`, valid `09/JUL/2026 - 06/AUG/2026` |

The logger package ships method and logging instructions only. Result snapshots
are maintained separately and should be published only as explicitly frozen
pilot-case or dataset releases.

The LevelUp extension has its own completion checklist:

```text
Documentation/LEVELUP_REFERENCE_GAP_MATRIX.md
```

In this document, "LevelUp support" means collection, parsing and
cohort-separated storage unless a phase is explicitly marked hard-score-ready
for the matching 737NG variant.

## Method Abstract

This study evaluates how closely a logged simulator 737NG aircraft behaves
relative to the matching real 737NG performance and handling references. The
current baseline cohort is the Zibo Mod Boeing 737-800 compared with real
Boeing 737-800 references. The method is intended to support additional
aircraft packages such as LevelUp, but those observations must be separated by
aircraft package, simulator variant and real reference variant.

The study does not ask whether the simulator currently matches a specific
historical Zibo or LevelUp binary or source revision. The research question is
whether observed runtime behavior is plausible when compared with the real
aircraft variant that the logged simulator aircraft represents.

The method is longitudinal. Individual flights are treated as observations in
a growing dataset, not as standalone proof. Phase-specific confidence bands
should only be published after enough accepted observations exist and after
confounders such as wind, ATC/vectoring, pilot technique, speedbrake use and
taxiway exit before stop have been classified.

Fuel added on the ground after flight-plan load and before the first takeoff is
normal flight preparation, not an anomaly. Fuel-burn context therefore starts
at the maximum stable pre-takeoff fuel value rather than at the first logger
sample. Only an unexplained fuel increase after dispatch/takeoff is treated as
a potential confounder.

The study is not a certification exercise. Public sources do not provide a
complete Boeing aerodynamic model, certified airline AFM performance tables,
CFM in-flight engine decks or real QAR/FDR traces with all boundary
conditions. The study can therefore make defensible engineering statements
about plausibility, phase quality and large deviations, but not certify that
the simulator is numerically identical to an actual aircraft.

## Research Question

Primary question:

```text
How close is the logged simulator 737NG aircraft/variant runtime behavior to
the matching real Boeing 737NG aircraft/variant under comparable weight,
configuration, atmospheric and operational conditions?
```

Secondary questions:

1. Which flight phases are close enough to real references for practical
   procedural and handling use?
2. Which phase metrics can be scored numerically from public or
   operator-private references?
3. Which deviations are likely aircraft-model deviations, and which are caused
   by wind, ATC/vectoring, pilot technique, simulator setup or incomplete logs?
4. Which reference sources are authoritative for each metric, and which are
   only broad plausibility anchors?
5. How should repeated logged flights be combined into a cumulative realism
   assessment?
6. How many independent observations are needed before a phase score is stable
   enough to publish as a study result rather than a pilot-case result?

## Scope And Non-Scope

In scope:

- Initial baseline: Boeing 737-800 / 737-800W with CFM56-7B-family engines.
- Extension cohorts: other 737NG simulator packages and variants, including
  LevelUp, separated by aircraft package, simulator variant and reference
  variant; hard scoring depends on documented variant-specific reference
  coverage.
- Normal all-engine operation.
- Realism of measured takeoff, climb, cruise, descent, approach, touchdown,
  lateral runway alignment and rollout behavior.
- Public manufacturer/regulatory/ATM sources.
- A separate operator-private reference layer for metrics that public sources
  do not provide.
- Current simulator navdata as the procedure reference for departure,
  SID, STAR, approach, final path and constraint evaluation.
- Repeatable measurement from simulator datarefs.
- Phase-by-phase scoring with documented exclusions.
- Longitudinal aggregation across many logged flights.
- Cohort-separated aggregation by aircraft package, simulator variant and real
  reference variant.

Out of scope:

- Debugging or fixing the simulator aircraft.
- Reconciliation against a specific Zibo DLL or source revision.
- Certification-level aerodynamic or engine model validation.
- Dispatch-legal takeoff or landing performance.
- Non-normal performance, engine-out operation, contamination performance or
  abnormal checklists.
- A single blended realism percentage across different aircraft packages or
  737NG variants.
- Claiming 737-800 numerical references as valid for 737-600/700/900/900ER
  without variant-specific normalization or explicit plausibility-only marking.

## Multi-Aircraft And Variant Extension

The study uses a cohort model. A cohort is the combination of simulator
package, simulator aircraft variant and real reference variant. The current
cohort is:

```text
package=Zibo Mod
simulator_variant=737-800
reference_variant=737-800 / 737-800W
```

LevelUp is added as one or more separate cohorts, not merged into the existing
Zibo 737-800 aggregate. For example, LevelUp 737-700, 737-800 and 737-900ER
observations are three different variant questions unless a metric is explicitly
normalized across variants.

### Cohort Rules

1. Every flight must identify the simulator package, aircraft file, aircraft
   description, simulator variant and intended real reference variant.
2. Aggregation is first by phase within one cohort. Cross-cohort comparison is
   secondary and must be shown explicitly as comparison, not as one combined
   score.
3. A metric may be shared across cohorts only when its reference is truly
   variant-independent or when the analyzer applies a documented
   variant-normalization rule.
4. A 737-800 reference may be used for a different 737NG variant only as a
   broad plausibility anchor and must be marked `UNRATED` or diagnostic unless
   a defensible variant correction exists.
5. Missing package-specific datarefs do not automatically fail the aircraft.
   They reduce the affected metric to diagnostic or `UNRATED` until an
   equivalent source is mapped.

### Reference Policy

The Boeing 737NG ACAP covers the 737-600 through 737-900 family and is useful
for weight, airport-planning and broad variant context. It does not by itself
provide every phase target needed by this study. Variant expansion therefore
requires a reference matrix before scoring:

| Reference area | Expansion requirement |
| --- | --- |
| Airframe constants | select the correct 737NG variant row, including MTOW, MLW, MZFW, OEW and usable fuel |
| Takeoff and landing distance | use variant-correct charts or mark as plausibility-only |
| Stabilizer trim | use variant/weight/CG/flap/thrust-rating reference or do not rate |
| Approach VREF / flap speed | use simulator-logged variant speeds when credible, otherwise variant-specific reference |
| Engine / N1 / fuel flow | bind to the installed CFM56-7B rating family where possible |
| Procedure path | remains navdata-bound and package-independent if the active route can be read reliably |

### Current Variant Reference Coverage

The explicit LevelUp gap and completion matrix is maintained in:

```text
Documentation/LEVELUP_REFERENCE_GAP_MATRIX.md
```

The public source layer now contains variant airframe constants for 737-600,
737-700, 737-800, 737-900 and 737-900ER:

```text
Documentation/real_737ng_variant_airframe_constants.csv
Documentation/real_737ng_reference_coverage.csv
```

Those files are enough to identify the correct real variant envelope for
structural weights, baseline OEW, usable fuel, seating/capacity context, maximum
operating altitude, MAC and tyre-speed differences. They are not by themselves
enough to score every flight phase at 737-800 quality.

Current scoring readiness:

| Variant | Current reference status | Scoring policy |
| --- | --- | --- |
| 737-600 | public airframe data present; FCOM-derived clean-idle descent pitch/V/S anchors and direct descent-distance tables present; ACAP runway charts present but not digitized; non-descent phase tables missing | collect as separate cohort; hard-score only strict clean-idle descent pitch/V/S windows where the gate is satisfied; keep other phases diagnostic |
| 737-700 | public airframe data present; FCOM-derived clean-idle descent pitch/V/S anchors and direct descent-distance tables present for the 7B24 primary match; ACAP runway charts present but not digitized; non-descent phase tables missing | collect as separate cohort; hard-score only strict clean-idle descent pitch/V/S windows where the gate is satisfied; keep other phases diagnostic |
| 737-800 | public airframe data present; preliminary digitized ACAP runway tables present; operator-private 737-800 phase tables present | current fully scored baseline cohort |
| 737-900 | public airframe data present; FCOM-derived clean-idle descent pitch/V/S anchors and direct descent-distance tables present; ACAP runway charts present but not digitized; non-descent phase tables missing | collect as separate cohort; hard-score only strict clean-idle descent pitch/V/S windows where the gate is satisfied; keep other phases diagnostic |
| 737-900ER | public airframe data present including high-weight and auxiliary-fuel options; FCOM-derived clean-idle descent pitch/V/S anchors and direct descent-distance tables present for the 7B27 primary match; ACAP runway charts present but not digitized; non-descent phase tables missing | collect as separate cohort; hard-score only strict clean-idle descent pitch/V/S windows where the gate is satisfied; keep other phases diagnostic |

In practical terms, LevelUp logging is supported at the collection level before
every variant table is complete. The current analyzer carries aircraft package,
simulator variant and reference variant context and must not silently apply
737-800 VREF, trim, pitch, N1 or landing-distance targets to a
737-600/700/900/900ER. The current non-800 hard-score extension is limited to
strict clean-idle descent pitch/V/S windows from the model-specific
FCOM-derived table. Takeoff, climb, cruise, approach, landing, deceleration,
flap/non-clean descent and landing-distance targets remain `UNRATED`,
diagnostic or broad plausibility only until variant-correct phase targets
exist.

The local manual/reference layer now contains model-specific 737NG clean-idle
descent data for the complete NG family. The key files are:

```text
Documentation/levelup_vnav_descent_model/known_model_data.csv
Documentation/levelup_vnav_descent_model/direct_descent_distance_tables.csv
Documentation/levelup_vnav_descent_model/known_reference_weights.csv
```

`known_model_data.csv` provides `.76M/280KIAS` clean-idle pitch and
vertical-speed anchors for 737-600/CFM56-7B22, 737-700/CFM56-7B24,
737-800/CFM56-7B26, 737-900/CFM56-7B26 and 737-900ER/CFM56-7B27. The analyzer
uses those anchors for non-800 clean-idle descent only when all strict gates are
satisfied: flaps physically up, gear up, speedbrake retracted, idle thrust,
and no active approach-speed/app-flap context. Configured approach segments,
low-speed flap schedule segments and VNAV target-speed/drop transients are not
clean-idle descent scores.

`direct_descent_distance_tables.csv` provides direct `.78M/280KIAS/250KIAS`
clean-idle cumulative descent-distance data for the same model family. That
data is available for VNAV-model development and future distance/range
benchmarking, but it is not yet enabled as a hard study score because the
current analyzer does not reconstruct a full TOD-to-approach clean idle range
with wind, ISA and procedure constraints.

### Analyzer And Database Implications

The CSV/SQLite dataset is variant-aware. Each flight row carries at least:

- `aircraft_package`, for example `zibo` or `levelup`.
- `simulator_variant`, for example `737-800`, `737-900ER`.
- `reference_variant`, for example `737-800W`, `737-900ER`.
- `aircraft_path`, `acf_descrip`, `acf_author` and, where available, package
  build/version.
- `profile_compatibility`, indicating whether the selected logger profile
  fully bound, partially bound or required package-specific fallbacks.
- `scoring_policy`, indicating whether the current 737-800 operator-private
  hard-score layer is enabled or whether the flight is retained as
  variant-context / diagnostic evidence.

Existing Zibo 737-800 imports can be migrated by assigning
`aircraft_package=zibo`, `simulator_variant=737-800` and
`reference_variant=737-800W` where the aircraft metadata supports that mapping.

### Logger Package Impact

The logger package should remain one small DataRefMonitor kit if possible. A
separate package is only necessary if LevelUp cannot bind enough of the current
profile. The preferred approach is:

1. Keep the shared sim/X-Plane datarefs unchanged.
2. Keep package-specific Zibo/LevelUp datarefs only when they are upstream-safe
   and bind in the target aircraft.
3. Generate the distributed profile from the master by retaining native
   DataRefs and aircraft-owned DataRefs whose complete strings occur in every
   supported upstream Lua/XPL inventory; keep port-only fields internal.
4. Keep profile compatibility documented per package and variant in package
   metadata and import records.

## Terminology

| Term | Meaning in this study |
| --- | --- |
| Aircraft package | The simulator aircraft family being measured, e.g. Zibo Mod or LevelUp. |
| Simulator variant | The aircraft variant represented by the loaded `.acf`, e.g. 737-800 or 737-900ER. |
| Reference variant | The real Boeing 737NG variant used for the reference comparison. |
| Cohort | One aircraft-package / simulator-variant / reference-variant grouping. |
| Zibo | The current baseline simulator aircraft package. |
| LevelUp | Additional 737NG simulator aircraft package, collected as separate cohorts and hard-scored only where reference coverage supports the variant. |
| Realism | Agreement with real Boeing 737NG reference values within the tolerances defined here for the relevant cohort. |
| Public source | Source that can be cited directly, e.g. Boeing, EASA, ICAO/EASA, EUROCONTROL, NASA. |
| Operator-private source | Locally available airline/operator reference material; useful but not redistributed as public evidence. |
| Observation | One scored or unscored flight-phase segment from one logged flight. |
| Accepted observation | A phase segment with enough metadata and no major invalidating confounder. |
| Diagnostic observation | Useful behavior evidence, but not clean enough for scoring. |
| Rated metric | A measured value with a matching numerical reference and tolerance. |
| Unrated metric | A measured value shown for context but not scored numerically. |
| Confounder | A condition that can invalidate or soften a score, e.g. speedbrake use, an incomplete touchdown-to-30-kt segment or a missing takeoff segment. |
| Procedure-aware metric | A metric normalized against the actual logged DEP/SID/STAR/APP procedure geometry and constraints. |
| Navdata binding | The association between one logged flight and the navdata cycle, airports, runways and procedures used to define the expected path. |

## External Source Base

This section is intentionally self-contained. A reader should not need access
to the project repository to understand which outside sources were used, what
the source is suitable for and which numerical anchors are taken from it.

### Boeing 737NG Airplane Characteristics For Airport Planning

Source:

- Boeing Commercial Airplanes, "Airplane Characteristics for Airport
  Planning", plan manual index:
  <https://www.boeing.com/commercial/airports/plan-manuals>
- Boeing 737 airplane characteristics for airport planning, document
  `D6-58325-7`, revision `C`, October 2025.
- Direct PDF URL used for this study:
  <https://www.boeing.com/content/dam/boeing/v2/airports/acaps/737NG_REV_C.pdf>

Use in this study:

| Category | Use |
| --- | --- |
| Aircraft constants | 737-800/-800W scope, seating baseline, weight columns |
| Weights | taxi, takeoff, landing and zero-fuel sanity bounds |
| Fuel | usable fuel quantity sanity bound |
| Runway charts | takeoff and landing runway-length plausibility anchors |
| Ground geometry | gear layout, turning and airport-maneuvering context |
| Pavement / gear data | ground-contact plausibility, not detailed tire-model validation |

Key extracted Boeing ACAP values used as public anchors:

| Parameter | Value | Unit | Study use |
| --- | ---: | --- | --- |
| Max design taxi weight, high column | `79,242` | kg | upper weight sanity bound |
| Max design takeoff weight, high column | `79,015` | kg | takeoff-weight sanity bound |
| Max design landing weight, high column | `66,360` | kg | landing-weight sanity bound |
| Max design zero-fuel weight, high column | `62,731` | kg | payload/fuel sanity bound |
| Operating empty weight, baseline mixed class | `41,412` | kg | rough empty-weight baseline |
| Max structural payload, high column | `21,318` | kg | payload sanity bound |
| Usable fuel | `20,897` | kg | fuel-capacity sanity bound |
| Two-class seating baseline | `160` | seats | configuration context |
| All-economy seating baseline | `184` | seats | configuration context |

Limitations:

- ACAP is authoritative airport-planning material, not a full airline AFM.
- Runway charts are graphical and require digitizing before precise automated
  scoring.
- The document does not expose the full in-flight aerodynamic or engine model.

### EASA Boeing 737 Type Certificate Data Sheet

Source:

- European Union Aviation Safety Agency, type certificate data sheet
  `EASA.IM.A.120`, Boeing 737:
  <https://www.easa.europa.eu/en/document-library/type-certificates/aircraft-cs-25-cs-22-cs-23-cs-vla-cs-lsa/easaima120-boeing-737>

Use in this study:

| Parameter | Value | Unit | Study use |
| --- | ---: | --- | --- |
| Maximum operating altitude | `41,000` | ft | cruise altitude envelope |
| Mean aerodynamic chord | `3.96` | m | CG/MAC context |
| Maximum passenger evacuation basis | `189` | seats | configuration context |

Limitations:

- The TCDS defines certification limits and eligible configurations.
- It is not a flight-phase performance target table.

### EASA CFM56-7B Type Certificate Data Sheet

Source:

- European Union Aviation Safety Agency, type certificate data sheet
  `EASA.E.004`, CFM International CFM56-7B series:
  <https://www.easa.europa.eu/en/document-library/type-certificates/engine-cs-e/easae004-cfm-international-sa-cfm56-7b-series>

Representative 737NG thrust-rating anchors:

| Engine rating | Rated thrust | Unit | Study use |
| --- | ---: | --- | --- |
| CFM56-7B24 family | `107.65` | kN | lower 737-800 engine rating anchor |
| CFM56-7B26 family | `116.99` | kN | common 737-800 rating anchor |
| CFM56-7B27 family | `121.43` | kN | high 737-800 rating anchor |

Limitations:

- These are certified static rating anchors.
- They are not a complete in-flight thrust deck by altitude, Mach,
  temperature and bleed configuration.

### ICAO / EASA Aircraft Engine Emissions Databank

Source:

- ICAO Aircraft Engine Emissions Databank, hosted by EASA:
  <https://www.easa.europa.eu/en/domains/environment/icao-aircraft-engine-emissions-databank>

The databank publishes standardized ICAO Annex 16 Volume II engine-emissions
and LTO fuel-flow data. The data is not a cruise fuel-flow model, but it is an
important static sanity check for engine family and fuel-flow magnitude.

Selected CFM56-7B LTO fuel-flow anchors:

| Engine | Rated thrust kN | T/O FF kg/s | Climb FF kg/s | Approach FF kg/s | Idle FF kg/s |
| --- | ---: | ---: | ---: | ---: | ---: |
| CFM56-7B24 | `107.65` | `1.103` | `0.910` | `0.316` | `0.109` |
| CFM56-7B24/3 | `107.65` | `1.086` | `0.895` | `0.308` | `0.103` |
| CFM56-7B26 | `116.99` | `1.221` | `0.999` | `0.338` | `0.113` |
| CFM56-7B26/3 | `116.99` | `1.213` | `0.986` | `0.331` | `0.108` |
| CFM56-7B27 | `121.44` | `1.284` | `1.043` | `0.349` | `0.116` |
| CFM56-7B27/3 | `121.44` | `1.293` | `1.031` | `0.343` | `0.110` |

Study convention:

```text
total_fuel_flow_kg_h = sum(engine_fuel_flow_kg_s) * 3600
```

Limitations:

- LTO points are static certification points.
- They are not directly comparable to high-altitude cruise fuel flow.
- They are useful to detect order-of-magnitude errors or wrong engine-family
  assumptions.
- The current local LTO extraction covers `7B24/7B26/7B27`; common 737-700
  `7B20/7B22` rows are not locally captured yet, so 737-700 fuel/N1 checks
  remain diagnostic until the exact LevelUp rating is identified and covered.

### EUROCONTROL Aircraft Performance Database And BADA

Sources:

- EUROCONTROL Aircraft Performance Database, B738 entry:
  <https://contentzone.eurocontrol.int/aircraftperformance/details.aspx?ICAO=B738&NameFilter=737>
- EUROCONTROL Base of Aircraft Data:
  <https://www.eurocontrol.int/model/bada>
- EUROCONTROL BADA summary tables:
  <https://www.eurocontrol.int/node/10065>

EUROCONTROL describes BADA as an aircraft performance model for trajectory
prediction and air-traffic-management use. The public APDB/BADA information is
therefore treated as an indicative operational envelope, not as exact Boeing
flight-test truth.

Indicative public APDB anchors for B738:

| Phase | Public APDB anchor | Study use |
| --- | ---: | --- |
| V2 | `145 kt` | broad takeoff-speed plausibility |
| Takeoff distance | `2300 m` | broad runway-length plausibility |
| Initial climb | `165 kt`, `3000 ft/min` | climb plausibility |
| Climb | `290 kt`, `2000 ft/min` | climb plausibility |
| Mach climb | `M0.78`, `1500 ft/min` | high-altitude climb plausibility |
| Cruise | `M0.79`, `460 kt TAS` | cruise Mach/TAS anchor |
| Descent high altitude | `M0.78` to FL240 | descent regime anchor |
| Descent to FL100 | `280 kt`, `3500 ft/min` | descent plausibility |
| Landing VAT | `147 kt` | broad approach-speed anchor |
| Landing distance | `1600 m` | broad landing-distance plausibility |

Limitations:

- APDB values are generic and often not conditioned on actual aircraft weight,
  wind, runway, airline procedure or flap setting.
- BADA is not a substitute for Boeing AFM or operator performance data.

### NASA SELECT 737-800 Study

Sources:

- NASA Technical Reports Server record `20100042399`:
  <https://ntrs.nasa.gov/citations/20100042399>
- Direct PDF:
  <https://ntrs.nasa.gov/api/citations/20100042399/downloads/20100042399.pdf>

Study use:

- secondary 737-800 modelling context.
- methodology and plausibility context for aircraft performance studies.
- not used as the primary source for operational B737-800 performance scoring.

Limitations:

- This is not a Boeing operational performance manual.
- It does not replace AFM, FCOM, QRH or operator performance data.

### Operator-Private Reference Layer

The operator-private layer is analytically valuable but must remain separate
from public references. It is used only where public sources cannot provide
phase-specific operational targets.

Use of this layer:

- VREF and approach-speed matching.
- clean idle descent pitch / vertical-speed matching.
- final approach pitch / N1 matching.
- landing distance and correction context.
- takeoff stabilizer-trim and N1 plausibility.

Publication rule:

- Public study text may describe the role of operator-private references.
- Detailed private tables are not redistributed in the public study.
- Public conclusions must identify whether a score relies on public data,
  private operator data or both.

### Simulator Navdata Procedure Reference

The study uses the currently installed X-Plane navdata as the operational
procedure reference for departure, SID, STAR and approach geometry. This is not
a real-world navigation source and is not redistributed. It is used because it
is the same reference data the simulator aircraft and its FMS use at runtime.

Canonical local source on the study workstation:

```text
/Users/wahltho/X-Plane 12/Custom Data/cycle_info.txt
/Users/wahltho/X-Plane 12/Custom Data/CIFP/
```

Fallback source, only when Custom Data is absent and explicitly documented:

```text
/Users/wahltho/X-Plane 12/Resources/default data/CIFP/
```

Current checked cycle at the time this method was updated:

| Field | Value |
| --- | --- |
| AIRAC cycle | `2606` |
| Valid from | `11/JUN/2026` |
| Valid to | `09/JUL/2026` |
| Provider | Navigraph / Jeppesen |
| Parser | `DFD v1.0 26.0513` |

Navdata freshness is a required pre-analysis check. The local installation is
expected to be kept on the newest monthly AIRAC cycle. If `cycle_info.txt`
shows an expired, missing or otherwise implausible cycle for the analysis date,
the analyst must stop and warn the study owner before rating procedure-aware
metrics. A stale cycle may still be used for diagnostic reproduction, but the
result must be marked `navdata_stale` and must not be merged into rated
procedure statistics.

Use in this study:

| Category | Use |
| --- | --- |
| DEP/SID | runway transition, first legs, altitude and speed constraints, RF/TF/CF/DF leg types |
| STAR | arrival constraints, speed windows, vertical path and deceleration context |
| Approach | final course, final path angle, threshold/final-leg geometry, missed-approach path |
| Constraint evaluation | determine whether the logged aircraft met the actual procedure requirement |
| Path normalization | compare lateral and vertical behavior against the actual active procedure instead of a generic path |

Important limitations:

- The navdata is licensed simulator data and must not be copied into public
  study packages.
- Procedure records should be snapshotted only as derived metadata: cycle,
  airport, procedure name, runway, transition, selected leg identifiers,
  relevant constraints, path angle and source-file hash.
- Real-world procedure charts may differ from the simulator cycle. The study
  evaluates simulator behavior against the navdata actually used by the
  simulator unless a separate chart audit is explicitly performed.
- If the logged active procedure cannot be bound with confidence, related
  lateral/vertical/path metrics are diagnostic or `UNRATED`, not failed.

## Measurement Instrumentation

Primary external logger:

```text
DataRefMonitor profile: zibomod-realbench.cfg
Current public channel count: 515
Internal master channel count: 556
Sampling mode: onChange, nominal analysis interval around 0.25 s
Output format for distributed logging: text
```

The profile records:

- general simulator and aircraft context, including X-Plane internal version,
  replay mode, aircraft description, author, tail number and livery path.
- time, simulator session and phase context.
- altitude, pressure altitude, radio altitude, IAS, TAS, Mach and vertical
  speed.
- attitude, track, heading and flight path context.
- weather, pressure, temperature, wind speed, wind direction and density
  context, including runway friction, dewpoint, turbulence and wind-shear
  profiles.
- weight, fuel, CG and MAC where available.
- V-speeds, VREF and FMC flap selections.
- VNAV/FMC target-speed producers, VNAV path error and AP/MCP/A-T modes.
- active route, selected SID/STAR/approach/runway, active speed and altitude
  constraint arrays, HOLD state and EXEC-pending state.
- lateral path context, including LNAV status, active-route distance, FMS
  cross-track and FMS target-track state.
- engine N1, fuel flow, thrust, throttle and retard-state surfaces.
- flaps, slats, speedbrakes, spoilers and gear.
- yoke, trim, elevator, roll-command, flight-director and AP servo state.
- ground contact, braking, reverse and rollout state.
- selected X-Plane force and moment channels for diagnostic context.

Diagnostic attribution profile:

```text
DataRefMonitor profile: zibomod-realbench-forensics.cfg
Current active channel count: 677
Use: targeted internal producer attribution after the lean profile shows a
benchmark delta that needs explanation.
```

The diagnostic profile is not the default distributed logger profile. It may
include internal producer and event-ringbuffer fields that are useful for
debugging, but those fields are not required for normal external benchmark
collection.

Wind handling:

```text
headwind_kts = wind_speed_kts * cos(wind_from_direction - aircraft_track)
crosswind_kts = wind_speed_kts * sin(wind_from_direction - aircraft_track)
```

Positive headwind means the aircraft flies into the wind. Negative headwind is
tailwind. Descent and landing metrics are flagged if tailwind materially
affects groundspeed, path or rollout distance.

Analyzer:

```bash
python3 tools/real_737_benchmark.py <DataRefMonitor log>
```

The analyzer uses the latest DataRefMonitor session by default. This avoids
mixing multiple simulator starts or monitor sessions into one result.

Before phase scoring, the analyzer builds one ordered flight-configuration
timeline. It records AP/FMA and A/T mode transitions, MCP altitude and speed
changes, SPD/ALT intervention, route/procedure/constraint changes, HOLD and
EXEC state, flap/gear/speedbrake changes, approach selection, pause, replay and
time acceleration. Each event retains timestamp, sequence, altitude and a
bounded attribution class. Explicit MCP/configuration inputs are marked
`pilot_associated`; an FMA transition by itself remains
`automation_or_commanded` because the log does not prove who initiated it.

The timeline produces separate eligibility views for general phase evidence,
VNAV path tracking, VNAV speed tracking and approach evidence. Invalid
simulation-time samples and their recovery window are excluded from hard
scoring. MCP, EXEC, route, vertical-mode and approach changes create bounded
context/recovery windows. Existing HOLD, speedbrake and material-route-change
handling remains visible as separate diagnostic evidence. AP path metrics and
A/T speed metrics are hard-score eligible only when both observed state
coverage and the engaged/available ratio reach 80 percent. Missing, `null` or
sparsely logged state never counts as proof of active automation.

Coverage is reported per context group. A legacy log without EXEC or active
constraint arrays is marked `partial`; the analyzer uses the context that is
present and does not infer that an unlogged intervention did not occur.

The analyzer separates hard benchmark eligibility from diagnostic scoring.
Clean, high-altitude, gear-up/flaps-up VNAV or clean-idle windows are eligible
for hard scoring when the sample count and configuration gates are satisfied.
Operational or manually influenced events, such as SPD INTV, ALT INTV,
approach-speed handling or selected MCP speed changes, are not treated as pure
aircraft-performance failures. They still receive diagnostic/context scores
for measurable recovery behavior, so the study can distinguish "not a hard
benchmark" from "not analyzed". Short but usable clean-idle windows with 15 to
29 valid samples are likewise kept as low-confidence diagnostic evidence rather
than being silently dropped.

For terminal VNAV speed capture, the analyzer separates the first 15 seconds
after actual speedbrake deployment from stable capture scoring. This finite
post-speedbrake interval remains visible as diagnostic recovery evidence but
cannot by itself hard-fail the descent. Samples after the interval return to
the hard-scored capture group, so a continuing speed error remains a genuine
failure. A `drag_required` advisory without actual speedbrake deployment does
not start or extend the recovery interval because it indicates an unresolved
energy condition rather than recovery action.

## Procedure-Aware Benchmarking Layer

The basic phase model remains useful, but it is not enough for robust
departure, arrival and approach scoring. A simulator can look "wrong" against a
generic 3 deg final path while being correct for a published 3.5 deg or 4.0 deg
procedure. Conversely, a flight can show plausible pitch and vertical speed
while missing an altitude or speed constraint. Therefore the study includes a
procedure-aware layer on top of the raw phase KPIs.

The layer answers a different question:

```text
Given the navdata procedure the aircraft was expected to fly, did the logged
aircraft follow the lateral path, vertical constraints, speed constraints and
final-path geometry within defensible tolerances?
```

### Navdata Binding

Each rated procedure observation must bind the log to the actual local navdata
cycle and a concrete procedure chain:

| Element | Required binding |
| --- | --- |
| Navdata | cycle, validity range, source path and source-file hash |
| Departure | origin airport, runway and runway transition |
| SID | SID name, runway transition and enroute transition when selected |
| STAR | STAR name, runway transition and arrival transition when selected |
| Approach | approach identifier, runway, transition, final segment and missed approach |
| Flight plan | logged route/fixes sufficient to match procedure legs |

The binding can be explicit, from FMC procedure names in the log, or inferred
from logged legs and aircraft track. Inference is allowed only when the matched
procedure is unambiguous. If two plausible procedures match the same track, the
procedure-aware metrics remain `UNRATED`.

### Procedure Leg Model

For each bound procedure, the analyzer should extract a compact procedure
snapshot from CIFP rather than copying full navdata files:

- leg sequence and leg type, e.g. `IF`, `TF`, `CF`, `DF`, `RF`, `HM`, `HA`,
  `HF`, `CA`, `CD`, `CI`, `VM`.
- fix identifier and fix role.
- course, track, turn direction, radius and distance where present.
- altitude constraints, including at/above, at/below and window constraints.
- speed constraints.
- runway and threshold/final-leg references.
- final approach path angle, TCH/threshold crossing information and missed
  approach legs where available.

This snapshot becomes part of the reproducible study record for the flight.
It is derived metadata, not redistributed navdata.

### Rated Procedure Metrics

Departure and SID:

- runway alignment and early track capture.
- compliance with initial altitude and speed constraints.
- lateral deviation against straight and curved legs.
- turn anticipation and RF-leg adherence where applicable.
- acceleration and cleanup timing only in relation to procedure constraints,
  not as a generic pilot-technique score.

STAR:

- altitude and speed constraint capture at named fixes.
- VNAV descent path behavior relative to the procedure chain.
- deceleration timing before constraints, not just raw speed error.
- path discontinuities, vector legs and manual intervention flags.

Approach:

- final course and lateral deviation.
- glidepath or final path angle from the actual procedure, not a generic
  3 deg assumption.
- expected vertical speed from groundspeed and published path angle:

```text
expected_vs_fpm = groundspeed_kt * 6076.12 / 60 * tan(path_angle_deg)
```

- vertical-speed error and geometric path error relative to the procedure.
- pitch and N1 only after normalizing for path angle, speed, flap setting,
  gross weight, wind and temperature.
- stabilized approach criteria below 1000 ft RA using the actual procedure
  path and logged configuration.

Missed approach:

- missed-approach activation point and path capture.
- altitude and speed compliance after go-around.
- procedure leg capture after missed-approach sequencing.

### Rating Rules

1. A procedure metric is rated only when the navdata cycle is current for the
   analysis date or the study owner explicitly accepts the stale-cycle
   diagnostic context.
2. A procedure metric is rated only when the procedure binding is unambiguous.
3. Generic 3 deg approach scoring is forbidden unless the bound procedure
   actually has a 3 deg final path or the scenario is explicitly defined as a
   synthetic 3 deg benchmark.
4. If the aircraft is vectored away from the published procedure, the affected
   segment is diagnostic unless the vector clearance is manually documented
   and a new expected path is reconstructed.
5. If the simulator/FMS uses a different navdata cycle than the analyzed local
   cycle, the result is diagnostic until the cycle mismatch is resolved.

## Longitudinal Study Design

### Maturity Levels

The study has three maturity levels. The current document is still level 1.

| Level | Name | Meaning | Minimum evidence |
| --- | --- | --- | --- |
| 1 | Pilot evidence | The method works and individual flights can be evaluated. | `1-5` analyzed flights, at least one detailed case write-up |
| 2 | Phase evidence | One flight phase has enough valid samples for a preliminary phase score. | about `10+` valid observations for that phase, with confounders classified |
| 3 | Study evidence | Aircraft-level realism can be stated with defensible confidence bands. | dozens of flights, repeated scenarios, multiple realistic weights, winds and configurations |

No single flight should be used as the final answer. A single flight can be:

- a pilot case used to validate the measurement method.
- a regression check against a previous simulator build.
- an outlier that triggers deeper review.
- one accepted sample in the cumulative dataset.

### Target Sample Size

Working targets:

| Phase / scenario | Minimum useful sample | Preferred sample before final statement |
| --- | ---: | ---: |
| Takeoff | `10` takeoff runs | `25+` takeoff runs |
| Climb | `10` climb segments | `25+` climb segments |
| Cruise | `10` cruise segments | `25+` cruise segments |
| Clean idle descent | `10` clean-idle descent segments | `25+` descent segments |
| Managed / VNAV descent | `10` managed descents | `25+` descents |
| Stabilized approach flaps 30 | `10` approaches | `25+` approaches |
| Stabilized approach flaps 40 | `5` approaches | `15+` approaches |
| Touchdown | `10` touchdown events | `25+` touchdown events |
| Automated rollout reference segment | `10` rollouts | `25+` rollouts |

These numbers are engineering targets, not statistical guarantees. Their main
purpose is to prevent premature conclusions from a small number of flights.

### Observation Classes

Each flight or phase segment is classified before scoring.

| Class | Meaning | Scored? |
| --- | --- | --- |
| accepted | Required metadata is present and no major confounder invalidates the phase. | yes |
| accepted_with_caution | Usable, but wind, pilot action or route context weakens the score. | yes, lower confidence |
| diagnostic | Useful to understand behavior but not clean enough for a realism score. | no, evidence only |
| excluded | Missing data, invalid setup, simulator reload, incomplete phase or major pilot intervention. | no |

The study should retain excluded and diagnostic flights in the dataset. They
are not part of the scoring denominator, but they are important for auditability
and for understanding why a flight was not scored.

Analyzer phase status and study classification are separate. When a phase has
hard average or event metrics, only those metrics determine `PASS`, `SUSPECT`
or `FAIL`. Isolated maximum excursions, low-confidence subsets and the defined
post-speedbrake recovery windows remain explicit diagnostic cautions; they can
justify `accepted_with_caution`, but cannot by themselves downgrade the
analyzer phase status. A sustained hard exceedance still fails the phase, and
a hard average near its tolerance can still produce `SUSPECT`.

## Phase KPI Model

### Procedure Navigation

Core metrics:

- navdata cycle and procedure-binding confidence.
- departure runway and initial procedure-leg capture.
- SID lateral path, turn and constraint adherence.
- STAR path, altitude and speed-constraint adherence.
- approach final course, path angle and threshold geometry.
- missed-approach sequencing where a go-around is flown.

Primary references:

- current local X-Plane Custom Data CIFP files for the bound airports.
- logged FMS route and active-leg state.
- runway, wind and aircraft track data from the Realbench profile.

Scoring rule:

- Procedure metrics are scored only against a bound procedure from the current
  navdata cycle. Without a confident binding, the metric is diagnostic or
  `UNRATED`.

### Cruise

Core metrics:

- altitude hold stability.
- Mach / IAS / TAS.
- N1 and total fuel flow.
- pitch attitude and trim.
- wind, ISA deviation and pressure altitude.

Primary references:

- EASA altitude envelope.
- EUROCONTROL APDB/BADA cruise Mach/TAS as public plausibility anchor.
- operator-private cruise N1 and fuel references where available.

### Takeoff

Core metrics:

- gross weight, flap setting, CG and stabilizer trim.
- takeoff N1 and acceleration.
- V1/VR/V2 where logged.
- rotation rate, liftoff speed and pitch at liftoff.
- runway distance to liftoff.
- wind and pressure/temperature context.

Primary references:

- Boeing ACAP runway charts after digitizing.
- EUROCONTROL APDB V2 and takeoff-distance values as broad public anchors.
- operator-private takeoff stabilizer-trim and N1 references where available.

### Climb

Core metrics:

- speed schedule, Mach schedule and altitude bands.
- vertical speed and climb gradient.
- N1 and fuel flow.
- pitch attitude.
- gross weight and temperature.

Primary references:

- EUROCONTROL APDB/BADA climb values as public plausibility anchors.
- EASA engine-rating context.
- operator-private thrust/N1 references where available.

### Idle Descent

Core metrics:

- clean idle vertical speed at Mach `.76` and around 280 KIAS.
- pitch attitude.
- speed error to target.
- N1 / idle thrust.
- speedbrake, flap and gear state.
- wind component and ISA deviation.
- MCP/VNAV target-speed source, vertical-mode state and SPD/ALT intervention
  context.
- descent-start coupling between thrust retard, target-speed capture, VNAV
  path error and commanded vertical speed.

Primary references:

- operator-private airspeed-unreliable pitch/N1 tables.
- model-specific 737NG FCOM-derived `.76M/280KIAS` clean-idle pitch/V/S
  anchors where available and mapped to the simulator/reference variant.
- direct `.78M/280KIAS/250KIAS` descent-distance tables for future
  distance-based clean idle checks, currently diagnostic and not hard-scored.
- EUROCONTROL descent rates only as broad plausibility context.

Current pitch/V/S descent scoring requires, at minimum, flaps up, gear up,
speedbrake retracted, idle thrust, no active approach-speed/app-flap context and
enough samples in the active Mach .76 or 280 KIAS reference window. Future
distance-based descent scoring must be separate from the current pitch/V/S/N1
check. It also requires stable target schedule, no manual thrust, no
conflicting ALT/SPD intervention, usable wind context and a clearly bounded
start/end altitude band. Without those gates the result remains a managed-VNAV
diagnostic instead of a clean-idle performance score.

### Managed VNAV And AP Path Response

This study separates a pure clean-idle descent benchmark from managed VNAV
descent behavior. A normal operational descent may include MCP altitude
changes, ALT INTV, speed intervention, STAR constraints, vectoring, manual
thrust, manual speedbrake and shortcuts to an IAF. Such segments are still
valuable, but they should not be scored as if they were a clean, uninterrupted
idle-performance test.

Recent contributor feedback identified a higher-priority managed-descent
hypothesis: at the beginning of descent, thrust can retard slowly toward idle,
then vertical-speed command and path capture may appear delayed or poorly
coupled once the descent target speed is reached. The reported effect is
sensitive to Cost Index. Because upstream Zibo does not expose Cost Index as a
stable public DataRef, Cost Index must be supplied as a flight note until a
safe logger source exists.

The extended public profile records the data needed to study this behavior
with logs:

- thrust retard state, throttle target/raw, N1 target and actual N1.
- VNAV target speed, MCP speed, VNAV path altitude, path error, VNAV V/S
  target and path-error rate.
- MCP altitude, altitude mode, VNAV status, SPD/ALT intervention state and
  descent-now state.
- LNAV status, FMS cross-track, FMS target tracks, active-route distances and
  route-region context.
- actual roll, roll rate, flight-director roll, bank-angle selector, FMS bank
  angle, AP roll servo state and yoke/roll inputs.

These channels allow the analyzer to distinguish several different cases:

- correct idle retard with delayed or insufficient vertical-speed command.
- correct vertical-speed command with insufficient pitch/servo response.
- lateral path error caused by route geometry or navdata binding rather than
  AP response.
- localizer or SID/STAR overshoot where commanded bank is too small, actual
  bank lags command, or the aircraft is simply too fast for the path.

This is currently a diagnostic hypothesis, not a final benchmark conclusion.
It becomes scoreable only after repeatable scenarios, Cost Index context,
procedure binding, speed/configuration gates and intervention gates are
defined.

### Approach

Core metrics below 1000 ft RA:

- IAS relative to VREF/additive.
- actual final path angle from the bound approach procedure.
- vertical-speed and geometric-path error relative to that path angle.
- lateral runway-centerline offset in the short final when runway geometry is
  available.
- track error relative to the selected landing runway course.
- ILS/LOC and glideslope deviation dots where the logging profile provides
  receiver deviation data.
- pitch attitude after normalizing for path angle, speed, flap setting, weight
  and wind.
- N1 and fuel flow.
- flap/gear configuration.
- wind component.

Primary references:

- current local X-Plane CIFP approach geometry for final course, final path
  angle, threshold/final-leg and missed-approach context.
- operator-private approach-speed and final-approach pitch/N1 tables.
- EUROCONTROL landing VAT as broad public plausibility context.

Important exclusion:

- An approach must not be marked suspect merely because its vertical speed is
  higher than a generic 3 deg ILS expectation. Non-standard paths, including
  3.5 deg or 4.0 deg approaches, must be scored against their actual navdata
  path angle.

### Landing / Rollout

Core metrics:

- touchdown IAS, pitch and vertical speed.
- touchdown centerline offset, computed from logged aircraft latitude/longitude
  and the selected active FMS destination-runway endpoint geometry.
- short-final centerline-offset trend below 700 ft and below 200 ft RA.
- track error to runway course during the short final.
- autoland/flare/rollout status and ILS/LOC deviation context where logged.
- speedbrake and reverse deployment timing.
- ground contact continuity.
- deceleration through 80 kt and 30 kt.
- brake / autobrake / reverse state.
- touchdown-to-reference-endpoint distance, normalized from actual touchdown
  groundspeed to the ODM `VREF-5` touchdown-speed basis. The endpoint is first
  below 30 kt or an earlier pilot/manual braking takeover at no more than
  60 kt.
- full-stop distance as optional diagnostic context only.

Important exclusion:

- Normal autobrake disengagement for pilot/manual braking, runway exit or
  continued taxi does not invalidate the landing score. The canonical endpoint
  is first below 30 kt or pilot takeover at no more than 60 kt; later movement
  is never part of the hard score.
- The reference segment is hard-score eligible only when autobrake selection
  and activation plus timely two-engine reverse match the selected ODM
  reference configuration and automatic deceleration continues to the valid
  endpoint.
- Lateral landing metrics are initially diagnostic. A landing can pass vertical
  touchdown and rollout checks while still showing poor centerline tracking.
  Hard scoring should wait until enough autoland and manual-landing samples are
  separated by wind, runway, aircraft variant and guidance mode.
- Numeric lateral centerline metrics require complete active FMS destination
  runway endpoint geometry (`dest_runway_start_lat/lon` and
  `dest_runway_end_lat/lon`) from the log. Do not synthesize a centerline from
  partial runway start/course/length fields for scoring or user-facing
  interpretation, because scenery, navdata and selected-arrival state can
  differ.

## Scoring Model

The analyzer reports phase scores from rated numerical metrics. The score is
not a certification statement.

Recommended interpretation:

| Score band | Meaning |
| --- | --- |
| 95-100 | Very close for the measured scenario |
| 90-95 | Realistic / operationally plausible |
| 80-90 | Plausible with visible deviations or confounders |
| 65-80 | Suspect; needs scenario/context review |
| <65 | Not realistic for the measured metric set |

Confounders that can invalidate or soften a score:

- incomplete flight phase in log.
- manual speedbrake use.
- SPD INTV, ALT INTV, ATC-driven descent clearance or manual MCP-speed
  intervention.
- ATC vectoring or late descent clearance.
- incomplete automated reference segment, including autobrake termination
  above 60 kt.
- strong wind/tailwind/crosswind.
- non-standard flap/gear timing.
- simulator pause, reload or time jump.

### Aggregating Many Flights

The aircraft-level realism percentage is not the arithmetic average of every
raw analyzer score. Aggregation must happen in layers:

1. Metric observations are computed per phase segment.
2. Confounded metrics are marked unrated before phase scoring.
3. Phase scores are computed for each accepted phase segment.
4. Phase-level medians and percentile bands are computed across the dataset.
5. Aircraft-level realism is computed from phase-level bands, not directly
   from all raw samples.

Recommended reporting format once enough flights exist:

| Report item | Meaning |
| --- | --- |
| median score | central behavior across accepted samples |
| P10 / P90 | spread of observed behavior |
| N accepted | number of scored phase observations |
| N caution | number of accepted-with-caution observations |
| N excluded | number of unusable observations |
| dominant confounders | wind, speedbrake, pilot technique, ATC/vectoring, incomplete rollout |
| stability note | whether more flights are likely to move the score materially |

This prevents one very good approach, one poor landing or one wind-contaminated
descent from dominating the overall conclusion.

## Lightweight Study Database

A plain Markdown dataset register is enough for the first few flights. Once the
sample grows beyond roughly `10` flights, a small SQLite database is preferable
because each flight produces multiple phase observations, confounders and
metric rows.

Recommended database file:

```text
Documentation/real_737_study/real_737_realism_study.sqlite
```

Implemented dataset location:

```text
Documentation/real_737_study/
```

The implemented dataset stores versioned CSV files plus a generated SQLite
copy. The SQLite file can be regenerated with:

```bash
python3 tools/real_737_study_db.py
```

The database should store summaries and computed metrics, not raw
DataRefMonitor logs. Raw logs remain external artifacts. The database should
therefore be small, reviewable and easy to regenerate.

### Tables

```sql
create table navdata_sources (
    navdata_id text primary key,
    airac_cycle text not null,
    valid_from text,
    valid_to text,
    provider text,
    source_root text not null,
    cycle_info_hash text,
    freshness_status text not null,
    notes text
);

create table flights (
    flight_id text primary key,
    date_utc text not null,
    log_filename text not null,
    monitor_profile text not null,
    channel_count integer,
    aircraft_version text,
    zibo_build text,
    data_source text not null default 'internal',
    navdata_id text references navdata_sources(navdata_id),
    route text,
    departure_icao text,
    arrival_icao text,
    departure_runway text,
    arrival_runway text,
    sid_name text,
    sid_transition text,
    star_name text,
    star_transition text,
    approach_id text,
    approach_transition text,
    notes text
);

create table flight_procedure_bindings (
    binding_id text primary key,
    flight_id text not null references flights(flight_id),
    navdata_id text not null references navdata_sources(navdata_id),
    procedure_kind text not null,
    airport_icao text not null,
    runway text,
    procedure_name text not null,
    transition_name text,
    source_file text not null,
    source_file_hash text not null,
    binding_method text not null,
    binding_confidence text not null,
    exclusion_reason text
);

create table procedure_legs (
    leg_id text primary key,
    binding_id text not null references flight_procedure_bindings(binding_id),
    sequence integer not null,
    leg_type text,
    fix_id text,
    course_deg real,
    distance_nm real,
    turn_direction text,
    radius_nm real,
    altitude_constraint text,
    speed_constraint_kt real,
    path_angle_deg real,
    tch_ft real,
    role text,
    raw_record_hash text
);

create table phases (
    phase_id text primary key,
    flight_id text not null references flights(flight_id),
    phase_name text not null,
    procedure_binding_id text references flight_procedure_bindings(binding_id),
    classification text not null,
    score real,
    confidence text,
    start_time_s real,
    end_time_s real,
    gross_weight_start_kg real,
    gross_weight_end_kg real,
    fuel_start_kg real,
    fuel_end_kg real,
    cg_mac_start real,
    cg_mac_end real,
    headwind_avg_kt real,
    tailwind_max_kt real,
    crosswind_avg_kt real,
    primary_reference_layer text,
    exclusion_reason text
);

create table metrics (
    metric_id integer primary key autoincrement,
    phase_id text not null references phases(phase_id),
    metric_name text not null,
    measured_value real,
    measured_unit text,
    reference_value real,
    reference_unit text,
    tolerance real,
    score real,
    rated integer not null,
    reference_source text,
    notes text
);

create table confounders (
    confounder_id integer primary key autoincrement,
    phase_id text not null references phases(phase_id),
    confounder_name text not null,
    severity text not null,
    effect_on_scoring text not null,
    notes text
);

create table procedure_metrics (
    metric_id integer primary key autoincrement,
    binding_id text not null references flight_procedure_bindings(binding_id),
    phase_id text references phases(phase_id),
    leg_id text references procedure_legs(leg_id),
    metric_name text not null,
    measured_value real,
    measured_unit text,
    reference_value real,
    reference_unit text,
    tolerance real,
    score real,
    rated integer not null,
    status text not null,
    notes text
);
```

### Why A Database Helps

The study needs to answer questions that become awkward in a single Markdown
table:

- How many accepted clean-idle descents do we have?
- How many approaches were flaps 30 with mild headwind?
- Did a later Zibo build shift cruise fuel flow?
- Are poor descent scores clustered in tailwind scenarios?
- Are landing rollout scores invalid because the touchdown-to-30-kt segment or
  reference configuration is incomplete, or does the aircraft actually
  decelerate poorly?
- Are autoland or manually flown landings laterally stable on the selected
  runway centerline, or do lateral deviations cluster by aircraft package,
  runway, wind or approach guidance mode?
- What is the median approach speed error across all accepted approaches?
- What is the P10/P90 spread for touchdown vertical speed?

The database should be treated as an analysis cache. The source of truth
remains the raw log plus the documented external references. If the analyzer
changes, the database can be regenerated.

## Required Standard Benchmark Flights

To turn this into a real study rather than isolated case notes, the following
standard scenarios should be flown and logged repeatedly.

### Scenario S1: Full Normal Flight

Purpose:

- Cover takeoff, climb, cruise, descent, approach and landing in one log.

Required setup:

| Parameter | Target |
| --- | --- |
| Aircraft | B737-800, normal Zibo configuration |
| Failures | off |
| Wind | calm or fully logged real weather |
| QNH / temperature | logged |
| Route | known route with navdata-resolvable SID/STAR/approach |
| Navdata | current local X-Plane Custom Data cycle recorded |
| Flaps takeoff | documented |
| Flaps landing | preferably 30 |
| Cost Index | documented when VNAV behavior is evaluated |
| VNAV Wakeup Speed | documented when changed from the normal/default setup |
| Autobrake | documented |
| Reverse | documented |
| Speedbrake | no manual use unless deliberately testing it |
| Landing | preserve automatic deceleration to 60 kt or below; later manual braking and runway exit are allowed |

### Scenario S2: Clean Idle Descent Test

Purpose:

- Isolate clean-aircraft drag and idle-thrust plausibility.

Required setup:

| Parameter | Target |
| --- | --- |
| Start | high altitude, stable cruise |
| Configuration | clean, gear up, flaps up |
| Thrust | idle |
| Speed schedule | Mach `.76` to transition, then around 280 KIAS |
| Speedbrake | off |
| MCP intervention | no manual SPD INTV or MCP speed target change during scored window |
| ALT intervention | no ALT INTV event during scored window unless explicitly testing ATC descent behavior |
| Wind | calm preferred, otherwise logged |
| End | before flap/gear extension |

Descent target-speed-drop scoring is limited to clean, high-altitude descent
events. A speed target reduction is diagnostic but not hard-scored when it is
coincident with flap extension, approach/flap-speed logic, SPD INTV, ALT INTV,
manual MCP speed changes, or an ATC-driven early/late descent clearance. Those
events remain useful for VNAV behavior analysis, but they are not interpreted as
a pure aircraft energy-management failure.

### Scenario S3: Stabilized Approach Test

Purpose:

- Isolate final approach speed, pitch and N1.

Required setup:

| Parameter | Target |
| --- | --- |
| Approach | bound published approach from current navdata |
| Final path | actual procedure path angle recorded, not assumed 3 deg |
| Flaps | 30, optional separate 40 run |
| Gear | down before 1000 ft RA |
| Speed | VREF + additive |
| Autothrottle | normal use documented |
| Wind | calm preferred, otherwise logged |
| Manual deviations | documented |

### Scenario S4: Automated Landing Rollout Reference-Segment Test

Purpose:

- Score landing distance, deceleration, autobrake, spoiler and reverse
  behavior.

Required setup:

| Parameter | Target |
| --- | --- |
| Runway | long, level, dry |
| Landing | within normal touchdown zone |
| Autobrake | fixed setting, e.g. 2 or 3 |
| Reverse | fixed procedure, e.g. normal reverse |
| Speedbrake | armed and automatic |
| Exit | pilot braking/takeover at 60 kt or below is allowed; exit or continued taxi afterward is allowed |
| Wind | calm preferred, otherwise logged |

## Required Metadata Per Future Flight

Before analysis, record:

| Field | Required |
| --- | --- |
| Aircraft package | yes |
| Simulator variant | yes |
| Reference variant | yes |
| Aircraft file / path | yes |
| Aircraft version / package build | yes where available |
| Zibo / LevelUp plugin build | yes where available |
| DataRefMonitor profile and channel count | yes |
| Profile compatibility class | yes for non-Zibo cohorts |
| Route / departure / arrival / runway | yes |
| Navdata cycle / validity / source path | yes |
| SID / STAR / approach / transitions | yes where selected |
| Procedure-binding confidence | analyzer-derived |
| Gross weight and fuel at key phases | logged; setup-window fuel changes are session context unless excluded |
| CG MAC | logged |
| Wind / ISA / QNH | logged |
| Flap configuration | logged |
| Speedbrake use | logged and manually noted |
| Autobrake / reverse use | logged and manually noted |
| Autoland / flare / rollout status | logged where available |
| Touchdown centerline offset | analyzer-derived from logged aircraft position and complete active FMS destination-runway endpoint geometry |
| Short-final lateral deviation | analyzer-derived only when complete FMS destination-runway endpoint geometry is logged; diagnostic until cohort thresholds exist |
| Pilot confounders | manually noted |
| Whether aircraft rolled to full runway stop | manually noted |
| Contributor background / qualification | manually noted when relevant; used for evidence weighting, never inflated |
| Qualitative contributor feedback | manually noted as hypothesis or confounder unless independently verified by logged metrics or repeat samples |

## Threats To Validity

1. Public data is incomplete. Boeing ACAP is excellent for airport planning,
   but it is not a full airline AFM or engine deck.
2. EASA TCDS values are certification limits, not phase targets.
3. ICAO LTO fuel-flow data is static and cannot be directly applied to cruise.
4. EUROCONTROL APDB/BADA values are indicative and should not be treated as
   exact aircraft-performance targets.
5. Operator-private data may reflect airline configuration, assumptions and
   corrections that are not universally valid for every 737-800.
6. Simulator weather and wind can change descent and landing results
   materially.
7. A single flight is not a statistical sample.
8. Pilot technique can dominate touchdown, rollout and energy-management
   outcomes.
9. ADS-B or public trajectory data is not sufficient for high-confidence
   validation without weight, CG, wind and configuration.
10. Raw simulator datarefs may expose internal states that do not map one-to-one
    to real aircraft sensors.
11. Navdata changes monthly. Procedure-aware scores are valid only for the
    bound cycle; stale-cycle or cycle-mismatch observations are diagnostic
    unless explicitly accepted by the study owner.
12. Procedure coding may differ between simulator navdata and published charts.
    The default study reference is the simulator navdata actually used, not a
    separate chart reconstruction.
13. Some logs include normal ground fueling after flight-plan load before
    taxi and takeoff. Fuel changes in that setup window are not aircraft
    performance findings; whole-log fuel delta is therefore treated only as
    session context unless the fueling window is excluded.
14. Multi-package or multi-variant results can be misleading if variant,
    package and reference-variant fields are not kept separate. Cross-package
    comparisons must not be published as one blended aircraft score.
15. Contributor expertise can improve hypothesis quality but must not be
    overstated. If a contributor clarifies that they are not a real-world 737
    pilot, the dataset must say so explicitly. Procedure-aware simulator
    feedback remains useful, but it is weighted as qualitative operational
    review unless supported by logged metrics or repeated samples.
16. Qualitative handling feedback, such as an approach feeling too low-drag or
    "soapy", is treated as a follow-up hypothesis. It can guide new logging and
    benchmark design, but it is not a standalone defect conclusion.
17. Cost Index can materially change VNAV descent behavior but is not exposed
    by upstream Zibo as a stable public DataRef. CI-dependent conclusions must
    be based on written notes, screenshots or a future upstream-safe logging
    source.

## Next Study Steps

1. Continue collecting logs until each major phase has at least the minimum
   useful sample size.
2. Maintain the implemented versioned CSV dataset and regenerated SQLite copy
   as the analysis register.
3. Keep public result snapshots separate from the logger package and publish
   them only as explicitly frozen pilot-case or dataset releases.
4. Separate phase-level scoring from flight-level scoring.
5. Continue hardening navdata freshness checks and procedure binding before
   rating DEP/SID, STAR or APP metrics.
6. Mark invalid/confounded metrics automatically, especially incomplete
   automated landing-reference segments, reference configuration mismatches and
   descent segments with strong tailwind or manual speedbrake.
7. Add procedure-aware charts for lateral deviation, vertical path error,
   constraint capture and final path-angle-normalized V/S.
8. Add a stable "overall realism band" calculation that excludes unrated or
   invalid phases.
9. Add charts for speed error vs altitude, vertical speed vs reference band,
   N1 / fuel flow vs phase and approach stabilization from 1000 ft to
   touchdown.
10. Add an approach drag / idle-thrust plausibility benchmark for early landing
    configuration, including Flap 5 around 190 kt on a 3 deg glide path, with
    logged thrust, fuel flow, speed error, path angle and configuration state.
11. Add a managed-VNAV descent-start diagnostic that compares thrust retard,
    target-speed capture, VNAV path error and commanded/actual vertical speed.
12. Add an AP lateral response diagnostic for SID/STAR turns and localizer
    intercepts, separating commanded bank, actual bank/roll rate, cross-track
    error, target-track changes and aircraft speed.

## Bibliography

The following external sources are sufficient to understand the study without
access to the project repository.

1. Boeing Commercial Airplanes. "Airplane Characteristics for Airport
   Planning." Plan manual index.
   <https://www.boeing.com/commercial/airports/plan-manuals>
2. Boeing Commercial Airplanes. "737 Airplane Characteristics for Airport
   Planning: 737-600 through 737-900." Document `D6-58325-7`, Revision `C`,
   October 2025. Direct PDF:
   <https://www.boeing.com/content/dam/boeing/v2/airports/acaps/737NG_REV_C.pdf>
3. European Union Aviation Safety Agency. "EASA.IM.A.120 - Boeing 737." Type
   Certificate Data Sheet page.
   <https://www.easa.europa.eu/en/document-library/type-certificates/aircraft-cs-25-cs-22-cs-23-cs-vla-cs-lsa/easaima120-boeing-737>
4. European Union Aviation Safety Agency. "EASA.E.004 - CFM International
   S.A. CFM56-7B series engines." Type Certificate Data Sheet page.
   <https://www.easa.europa.eu/en/document-library/type-certificates/engine-cs-e/easae004-cfm-international-sa-cfm56-7b-series>
5. European Union Aviation Safety Agency / ICAO. "ICAO Aircraft Engine
   Emissions Databank."
   <https://www.easa.europa.eu/en/domains/environment/icao-aircraft-engine-emissions-databank>
6. EUROCONTROL. "Aircraft Performance Database", B738 entry.
   <https://contentzone.eurocontrol.int/aircraftperformance/details.aspx?ICAO=B738&NameFilter=737>
7. EUROCONTROL. "Base of Aircraft Data (BADA)."
   <https://www.eurocontrol.int/model/bada>
8. EUROCONTROL. "BADA aircraft performance summary tables."
   <https://www.eurocontrol.int/node/10065>
9. NASA Technical Reports Server. "N+3 Subsonic Fixed Wing Silent Efficient
   Low-Emissions Commercial Transport (SELECT) Vehicle Study", record
   `20100042399`, report `NASA/CR-2010-216798/REVA`.
   <https://ntrs.nasa.gov/citations/20100042399>
10. NASA Technical Reports Server. Direct PDF for the SELECT study.
    <https://ntrs.nasa.gov/api/citations/20100042399/downloads/20100042399.pdf>
