# Public RealBench profile review — 2026-10-04

**Subsequent status:** the user approved adoption. The 385 rows are now the
public package's v0.1.5 source profile; implementation and package validation
are recorded in [IMPLEMENTATION.md](IMPLEMENTATION.md). The original review
and proposal below remain historical evidence, including the v0.1.4 inventory.

## Verdict

The distributed **515-channel v0.1.4 profile is compatible with the two original
aircraft inventories checked here**. Its main problems are unnecessary breadth
and missing attribution context, rather than leaked private plugin diagnostics.
Recommend the isolated **385-channel review draft**: keep 361 existing rows,
omit 154 bounded-review candidates, and add 24 native/common context rows.
The reduction is **130 channels / 25.2%**, not a measured log-size or CPU saving.

This is a review and proposal. The distributed profile, preferences, package,
version, manifests, binaries and release remain unchanged. No dry tests,
analyzer execution, build, deployment, Git mutation, simulator command or
restart was performed. Only this new review directory was written.

## Baseline and evidence

- Repository: `Zibo-LevelUp-Realbench-Logger`, clean `main` at entry,
  `b42cc2b2bbfd1cd0baccce2154652b5db17befbe`. Read-only `git ls-remote`
  confirms the same current remote `main` and remote HEAD.
- Latest GitHub release inspected through the GitHub API: **v0.1.4**, published
  2026-08-24. The repository package version is also 0.1.4.
- Actual package profile: `ZiboRealbenchLogger/Resources/plugins/DataRefMonitor/profiles/zibomod-realbench.cfg`.
  Its 515 rows have SHA-256
  `c9d2bc100e0af46ac2ff2844b006ece39a43d971b90591085873a573081f1a8a`.
- Original upstream inputs: 17 Lua files and three `zibomod.xpl` binaries under
  `/Users/wahltho/dev/Zibo Mod/Original/Zibo Mod Original/B737-800X`, and
  20 Lua files and three binaries under
  `/Users/wahltho/dev/Zibo Mod/Original/737NG Series_V2.S1.50A`.
  Every aircraft-owned public name occurs in each inventory, also passing a
  stricter token-boundary check. This does not prove live registration, correct
  values, all future upstream releases or every OS-specific registration path.
- All public `sim/` names occur in the local X-Plane DataRefs registry dated
  2026-09-30. Provider/type/runtime limits remain separate from name presence.
- Current analyzer: `Zibo Mod/tools/real_737_benchmark.py`, SHA-256
  `f1b3ae5a3900528324085aab3faf5a0d13c31cbc0c469dae55b4e5975b49a25c`.
- Selection evidence: the completed internal profile review's
  `revised-channel-decisions.csv` and `RECENT_USAGE.md`; the current internal
  profile has 447 rows. The earlier internal audit covered F510–F519 plus
  selected KDEN, ESSB, BPB and ESKN follow-ups, not all public user flights.
- Existing public-flight evidence inspected: saved metadata and findings for
  F439 GMAD–GCFV and F441 GMMX–GCRR, both actual 515-channel text captures.
  Original raw `.log` files were unavailable at their recorded local paths;
  no public text-byte projection or flight reanalysis is claimed.

Full input hashes, upstream per-file hashes, release metadata and archive
checks are in [inventory.json](inventory.json). The
[inventory script](inventory.py) writes only this review directory.

## Findings

### 1. Essential BARO/STD/QNH attribution is missing

The public profile has indicated altitude, geometric altitude and ambient
pressure but lacks both-seat BARO settings, the Zibo selected BARO values,
both STD flags and aircraft QNH. Ambient pressure is not an equivalent record
of the pilot's selected altimeter setting or STD state.

The independent F520 audit provides a concrete reason to retain these fields:
at sequence 19169, indicated altitude changed by about -149.8 ft while geometric
altitude changed by -16.2 ft and calculated path by -9.6 ft; the selected BARO
was changing after STD was switched off. That is relevant attribution evidence
when assessing an apparent path discontinuity. F520 is an internal capture,
not a demonstration that this public profile already contains those values.

The draft adds all seven BARO/STD/QNH aliases. Four further airdata aliases
preserve physical Mach, AP Mach and the second-seat IAS/Mach context. These
names are native or occur in both original aircraft inventories.

### 2. Size can be reduced without dropping any existing analyzer label

The bounded internal decisions intersect the public profile as follows:

| Selection | Rows |
| --- | ---: |
| Retain existing public rows | 361 |
| Public omission candidates | 154 |
| Add native/common current context rows | 24 |
| Proposed public draft | **385** |

The 154 candidates comprise navigation 33, flightmodel 30, W&B 19, LNAV 16,
display 15, AP/FD 14, thrust 10, VNAV 8, environment 5, schedule 2 and metadata 2.
Every row and rationale is in [channel-decisions.csv](channel-decisions.csv).

The 361 retained rows include **67 channels restored by the empirical internal
review** for recent result use, diagnostic selection or copied context. These
67 are not all indispensable scoring inputs. Conversely, no demonstrated use
in the bounded audit does not prove an omitted field can never help a future
public flight. The draft is a conservative proposal, not validated equivalence
over the full public-flight corpus.

The analyzer inventory contains 165 matching/static or dynamic profile aliases;
**158 exist in the public package and all 158 survive the draft**. The other
seven are `selected_sid`, `selected_star`, `selected_app`, `real_cg_mac`,
`route_surface_last_mutation_seq`, `drag_req_speedbrake_assist` and
`drag_req_speedbrake_assist_active`. They are unavailable in the common upstream
capture contract, rather than accidentally removed by this proposal. Do not
add unsupported private names, substitute a different CG meaning under an
existing alias, or treat their absence as zero/false/full configuration proof.

All retained aliases, types, formatting, string limits and array ranges remain
byte-for-byte identical. The draft also preserves the glide-slope angles used
for ESSB, manual controls and AP/FD/moment context retained after KDEN, physical
gear contacts and independent landing assessment inputs.

### 3. Public logging cannot prove the absence of a manual command

The public preferences select one **text** profile with a 0.250-second minimum
interval and a 2,000-us sampling budget. A legacy CFG uses `onChange`, but a
changed value writes the full snapshot. Reads can span multiple simulator
frames; the next due time is completion time plus the interval. This is neither
an atomic snapshot nor guaranteed exact four-Hz event capture.

The public profile retains MCP/FMA, intervention/button state, EXEC lights,
active-leg and constraint state. Short button pulses or transient MOD/ERASE
activity can still occur between reads. F520's explicit ALT INTV command was
visible in private command telemetry while the sampled `alt_interv_pos` pulse
was absent. Its private command counter, route mutation counter and VNAV
reason ring cannot simply be copied into an upstream public profile.

For public feedback, reconstruct every observed route/MCP/mode/control change
and use provider notes for unobservable edits. An empty pulse list or unchanged
sampled constraints is insufficient to prove there was no manual interaction.
Retain PAUSE AT T/D context; an elapsed-time jump alone is not a missing log.

### 4. Route and landing resolution limits remain explicit

All four route constraint arrays remain at **start 0, count 64**, the legacy
CFG numeric-array cap. Routes can have more legs; the logger cannot supply
complete later constraint topology from these arrays. Increasing counts beyond
64 in this CFG would be silently normalized by the runtime. A full route
capture needs a separate design, not a claim of complete route coverage here.

Gear/contact arrays remain at count 10. Actual gear contact, attitude, speed,
vertical speed, g-load, yoke and AP/A/T transitions allow independent landing
assessment even when standardized rollout is UNRATED. Contacts in one sample
do not resolve their within-sample order, and sampled g is not peak impact load.

The draft's 13 additional native ground/control aliases preserve tire rotation,
gear length, steering/physics override state, actual brake application and
parking-brake state. This is generic contact/rollout context, not a requirement
to install BetterPushback. `bp/connected` occurs incidentally in original
aircraft sources but depends on a third-party provider; it is not added. No
BPB-owned or private port-owned channels are introduced.

### 5. Three position channels should eventually use native double reads

The native registry documents latitude, longitude and geometric elevation as
double values; the existing public rows configure `float`. DRM chooses
`XPLMGetDataf` versus `XPLMGetDatad` from that configured type. Float reads can
lose coordinate precision before the text formatter writes eight decimals.

This is a precision/portability improvement, not evidence that existing values
are missing: a current internal capture with the same float rows contains
finite position/elevation values. The 385-row draft deliberately preserves the
existing types. A future approved update can change these three types to
`double`, keeping their aliases and output formats, and verify availability in
fresh public Zibo/LevelUp captures.

### 6. Package contents are consistent; maintenance checks are limited

All eight `MANIFEST.txt` hashes match package files. Both local ZIPs contain
payloads identical to the unpacked package. All five Toolkit manifest paths,
sizes and hashes match; the Toolkit archive digest also matches the published
v0.1.4 asset digest. Local and published manual-ZIP container hashes differ;
the published manual ZIP was not downloaded, so remote payload equivalence is
not asserted. The local manual ZIP matches its local `.sha256` file.

All three packaged DRM binaries match the current DRM deploy binaries. This
is artifact comparison, not simulator-load or runtime validation. Preferences
disable the network service; privacy documentation already warns that routes,
locations and simulator/livery paths can be present in shared logs.

`validate_package.py` verifies eight hashes, the hard-coded count 515 and
selected preferences; it does not check analyzer/context coverage, all profile
types, array caps, duplicate aliases, upstream provenance or the actual 0.250
interval. The generator uses substring membership rather than token boundaries;
no current false-positive public row was found, but a future longer name could
satisfy a shorter prefix. The existing generator test does not cover that case.
The public generator also keeps every upstream-compatible master row; filtering
for compatibility alone does not enforce a bounded public capture contract.

The public audit records 556→515 from August but lacks immutable input hashes.
Future regeneration should record exact master and upstream input hashes and
separate channel selection from provider compatibility. A future release must
update the profile count/hash, package audit, validator, both READMEs, manifest
and package version together. Existing DRM users also need clear backup/restore
guidance before replacing global preferences or deleting the plugin folder.

## Proposed next step

Use [candidate-upstream-385.cfg](candidate-upstream-385.cfg) as the concrete
review proposal, SHA-256
`bbb43bfeb673d47dd170597c51d7f065c13fb22e1c2084e2c3cbf4efb9b5dbb1`.
It preserves the sampling/format contract and every existing analyzer label.
Adoption, type changes, validator/generator fixes, package preparation and a
public release remain separate authorized work. Do not replace the installed
internal 447-channel profile with this public candidate by accident.

No storage projection from the internal JSON review is transferred to these
public text logs. A fresh public capture can establish realized size/cadence,
field availability and the contribution of the newly added attribution fields.
