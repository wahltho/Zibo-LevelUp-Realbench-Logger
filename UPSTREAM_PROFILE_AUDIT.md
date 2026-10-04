# Public Realbench Profile Audit — v0.1.5

Approved capture: 385 channels.
Previous public capture: 515; retained: 361; omitted: 154; additions: 24.
Current internal master: 447; outside the public capture: 62 (61 private/non-common and one optional-provider value).

Profile SHA-256: `6eeb7b5b8b7300583271b67d45b0f70b70bbf8ecc173224519ec3226f4d95c4e`.
Internal master SHA-256: `7200a063fdd55cec3930c3a5dd0fbd9eae77ba0e9efd943493b7012d430139b8`.
Approved review draft SHA-256: `bbb43bfeb673d47dd170597c51d7f065c13fb22e1c2084e2c3cbf4efb9b5dbb1`.

Aircraft-owned public DataRef names passed full-name/token-boundary checks
against both original upstream Lua and zibomod.xpl inventories. Immutable
input hashes and all 158 preserved public analyzer aliases are recorded in
[UPSTREAM_PROFILE_AUDIT.json](UPSTREAM_PROFILE_AUDIT.json). Every native sim/
name also occurs in the local X-Plane DataRefs registry. Name presence is not
live-registration, value, timing or simulator-load proof.

## Approved channel selection

Compatibility filtering alone does not select the public capture. The 385
rows were selected in the [review](Documentation/reviews/realbench_profile_2026_10_04/REVIEW.md)
and adopted after user approval. The distributed CFG is the public capture
contract. Do not regenerate it from the full internal master without applying
the approved selection; the package validator rejects a changed profile hash,
count, analyzer/context aliases or capture bounds until its audit is updated.

The 154 omissions have no demonstrated use in the bounded internal audit
of F510–F519 plus selected KDEN/ESSB/BPB/ESKN follow-ups. This is not proof
they can never help another public flight. All 67 recently used/selected/copied
public fields restored by that review remain.

## Added context

The 24 added fields are native or common upstream fields. There are no
BPB-owned, private command-counter or private VNAV reason-ring additions.
`bp/connected` is excluded despite occurring in upstream text because its
provider is optional.

- `tire_rotation_angle_deg`
- `tire_rotation_speed_rad_sec`
- `acf_gear_leglen_m`
- `nosewheel_replay_active`
- `nosewheel_steer_on`
- `override_gearbrake`
- `override_gear_forces`
- `override_wheel_steer`
- `override_timestep`
- `parkbrake`
- `wheel_brake_ratio`
- `wheel_brake_ratio_applied`
- `park_brake_valve`
- `sim_mach_no`
- `ap_airspeed_mach`
- `mach_copilot`
- `ias_kts_fo`
- `baro_inhg_pilot`
- `baro_inhg_copilot`
- `baro_sel_inhg_pilot`
- `baro_sel_inhg_copilot`
- `baro_std_pilot`
- `baro_std_copilot`
- `aircraft_qnh_pa`

## Capture limits

- Existing types, aliases, formats, string lengths and numeric array bounds are unchanged.
- Public text output, the 0.250-second minimum interval and 2000-us budget are unchanged.
- Short command pulses can be missed; absent pulses do not prove no manual input.
- Route constraint arrays retain 0..63; gear/contact arrays retain 0..9.
- Independent landing assessment remains possible when standardized rollout is UNRATED.
- Native double reads for latitude/longitude/elevation are deferred from this unchanged-type proposal.
- Channel count is 25.2% lower; no public text-size or CPU saving has been measured.
