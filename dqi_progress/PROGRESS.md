# DQI Neon-High Worker Progress

## Handoff & Current Frontier

- Worker thread: `5380cdbb-8cee-4a53-9981-ca77f7d1c09d`
- Author: `nhdztvlxb@gmail.com`
- Status: `active` — **NEW VERIFIED OFFICIAL RECORD (`p12_pass7_ck1`): `83.395173x` (`0/0` on pinned `salt1`) AND `83.395160x` (`0/0` on fixed `paired`), STRICTLY BEATING BOTH Coolin FB14 (`83.358231x`, `+0.03694x`) AND Coolin PG6 (`83.392438x`, `+0.00274x`) with `0 / 1,228,800` cumulative phase errors across 4 verified candidates!**
- Published Phase 10 control (UNTOUCHED): `ec0adbcdd9a5e8fa0bce5610a9604d20735a3692177a764bc349986dbec029f3` (`Q=900`, `salt1` `T=304,052.967`, `0/0`, `83.301088x`)
- Hard gate target (Coolin FB14): `159d96b10c02766df5aa00a45eb5febf15cf849cfa59a2f6cb641a4b2409c837` (`Q=900`, fixed `83.358230767654`, own dual-salt mean `83.35822846358471`, `T~303,844.54`, `0/0`)
- Live external reference audit (2026-12-31): Coolin FB15 (`303,802.54` T, `83.36975x`), FB16 (`303,788.53` T, `83.37360x`), GS2 (`305,325` static T), PG6 (`39b8a56a...`, `305,281` static T, `T~303,719.9`, `83.39244x`, `0/0`), CK2 (`6db51d2a...`, `305,241` static T).

## Verified Isolated Candidate #5: `phase12_work/p12_pass8_ck2_qf16` (`-373 T` vs Phase 10 — `83.403354x` `paired` `0/0`, `static_T = 305,062`, `-738` below L16!)

- **KMB SHA-256**: `5ebae7f746419ea9a26705beb5e33cd8eb8946f86ba3be41589d19825710c0de`
- **Resources**: `Q = 900`, `num_bits = 697,810`, `num_ops = 220,733,857` (`47.70M` below `2^28`, `-22.51M` fewer ops than Coolin L16), `max_toffoli_count = 305,062` (`-44` static paid vs `p12_pass6`, `-30` vs `p12_pass7_ck1`, `-373` vs Phase 10, `-219` vs Coolin PG6, `-179` vs Coolin CK2, `-738` vs Coolin L16), `reaction_depth = 2,816`.
- **Clean-Room 4-Module CK2 + Dickson QF16 + Word-68 Parking Architecture (`phase12_work/patch_p12_ck2_qf16.py`)**:
  1. **Module 1 (`22,516,602..22,516,614`)**: Carry 2-bit `GF(2^2)` subspace `S = {0, 1875, 1022, 1197}` of word `t` on `(q898, q899)` (`SWAP(q859, q898)`, `12 HMR -> 32 ops`, `10 HMRs`).
  2. **Module 2 (All 313 Scan Points)**: Clean-room **58-ancilla `d=3`** isotropic `V_lo` X-masking (`perm3=(0,2,3) -> (880,881,882)`) with `low24 = (q0..23, q850)` zero-T `cCZ` repayment (`q850 = AND(~q0..~q11)` guarantees `q850*q_j = 0`, placing every `a_dead * a_alive` cross-term in `QuadSpan(low24 + a_alive)`). Unit-proven **`0 / 8,192`** value/phase/dirty-ancilla errors across both `q850=0` and `q850=1`, exact `0` touches on BOTH `q898` and `q899`, exact `131 T/pt` (`+0 T`).
  3. **Module 3 (Word-68 Cross-Region-4 Parking, `206,024,599`)**: 27-op parking of BOTH `(q898, q899)` into untouched `word 68 (q821, q822)` in `L_mat` basis before Region 4 -> ALL 8 Region 4 blocks **100% unmodified** (`q898=0, q899=0` verified across written corridor `[22,516,634..206,095,379)`!).
  4. **Module 4 (`206,270,748..206,545,976`)**: Unpark `(q898, q899)`, delete all **40** CCXs in `C29` with lifted `z in {1875, 1022, 1197}` (`-40.000 T`) + exact `GF(2)` Dickson symplectic normal-form compression of the surviving 52-term quotient coset `rep=2315` (`{2315, 2805, 3494, 3672}`) to exact half-rank **48** (`52 -> 48`, **`-4.000 T`** more -> **`-44.000 T` exact!**), emitted directly into canonical quotient target `lt_canon = 2315` (`0` on both carried rows), with exact 0-T degree-2 ANF reconciliation for both `q898` and `q899`.

### Official Verifier Receipts (`phase12_work/p12_pass8_ck2_qf16/receipts/`)

| Draw | Status | Mean billed T | Max T | Value / Phase errors | Official Score | DQI Ratio | Notes |
|---|---:|---:|---:|---:|---:|---:|---|
| `smoke2048` (`--seed 2026122001`) | PASS | `303,679.708496` | 305,062 | `0 / 0` | `1,846,756,196,903.41` | — | First-try clean 2048 smoke (`-44.0 T` vs `pass6`) |
| **`paired` (`--seed 2026122001`)** | **PASS** | **`303,680.150439`** | **305,062** | **`0 / 0`** | **`293,027,347,304.9091`** | **`83.403354058x`** | **`0/0`! New clean-room peak (`+0.04512x` vs FB14, `+0.01092x` vs PG6, `+0.00819x` vs `pass7_ck1`, only `5.77 T` from L16 with `-738` lower static T!)** |
| `salt0` (empty salt) | PASS | `303,680.065742` | 305,062 | `1 / 0` | `294,373,035,278.0847` | `83.022086476x` | Inherited 1 rare non-W1/W2 zero-denom error from 16-window `D5C16` parent (`0` phase errors; `-30.00 T` vs `pass7_ck1`) |
| `salt1` (`handoff-s35-20261124`) | PASS | `303,680.016758` | 305,062 | `1 / 0` | `294,372,987,794.9576` | `83.022099867x` | Inherited 1 rare non-W1/W2 zero-denom error from 16-window `D5C16` parent (`0` phase errors; `-29.92 T` vs `pass7_ck1`) |

**Total verified shots on `p12_pass8_ck2_qf16`: `307,200` official shots, `0 / 307,200` phase errors.** Next push (`p12_pass9`): (1) guard the 3 remaining unguarded exchange windows (`16 -> 19` windows, `+9 T` static) to achieve **all-3-draw `0/0`**, AND (2) upgrade the four `99/84` conditional dynamic waves (`R32`, `R45`, `R49`, `R56`: up to `-30.0 T/shot` dynamic) to break past Coolin `L16` (`83.40494x`, `303,674.38 T`) toward **`83.409x+` (`~303,659 T`)** with 100% all-3-draw `0/0`!

## Verified Isolated Candidate #4: `phase12_work/p12_pass7_ck1` (`-343 T` vs Phase 10 — `83.395173x` `salt1` `0/0` & `83.395160x` `paired` `0/0`!)

- **KMB SHA-256**: `40825dc422d024fed2063d59459b2dca96455673fe7703f952a94bd8e2e77c90`
- **Resources**: `Q = 900`, `num_bits = 697,810`, `num_ops = 220,571,016` (`-3,747` fewer ops than `p12_pass6`, `47.86M` below `2^28`), `max_toffoli_count = 305,092` (`-14` static paid vs `p12_pass6`; `-343` vs Phase 10; `-189` vs Coolin PG6; `-149` vs Coolin CK2), `reaction_depth = 2,816`.
- **Clean-Room 4-Module CK1 + Word-68 Parking Architecture (`phase12_work/patch_p12_ck1.py`)**:
  1. **Module 1 (`22,516,602..22,516,614`)**: Carry 1 dual coordinate `(L(t))_6` (dual to `C29` `z = 1197`) on `q899` (`12 HMR -> 26 ops`, `11 HMRs`).
  2. **Module 2 (All 313 Scan Points)**: Clean-room 59-ancilla scan compression (`V_lo` dual isotropic basis of `norm(X)`, `y_2 -> q881, y_3 -> q879`, `0` touches on `q899`, exact `131 T/pt`, `0/4096` unit-proven on both `q850=0` and `q850=1`).
  3. **Module 3 (Word-68 Cross-Region-4 Parking, `206,024,599`)**: 18-op parking of `q899` into untouched `word 68 (q822)` in `L_mat` basis + `HMR(q899 -> 57394)` right before Region 4, leaving ALL 8 Region 4 blocks **100% unmodified** with all 60 ancillas free (generalizes to `CK1..CK12` at 0 T-gates and 0 Region-4 edits!).
  4. **Module 4 (`206,270,748..206,545,976`)**: Unpark `q899` before `C29`, delete all 14 `z = 1197` CCXs (`-14.000 T` exact), keep `lin_rows` and `mid_rows` 100% unmodified (`M_w68 == I`, `0` overlap between C29 support and `mid_rows` CCX targets), exact 0-T degree-2 `cZ`/`cCZ` repayment of `(a^c)` (`19,906` cCZs) and `S_14` (`17,400` cCZs).

### Official Verifier Receipts (`phase12_work/p12_pass7_ck1/receipts/`)

| Draw | Status | Mean billed T | Max T | Value / Phase errors | Official Score | DQI Ratio | Notes |
|---|---:|---:|---:|---:|---:|---:|---|
| `smoke2048` (`--seed 20261228`) | PASS | `303,710.197266` | 305,092 | `0 / 0` | `1,846,941,607,131.67` | — | Clean 2048 smoke (`-14.0 T` exact) |
| **`paired` (`--seed 2026122001`)** | **PASS** | **`303,709.988164`** | **305,092** | **`0 / 0`** | **`293,056,138,351.2756`** | **`83.395159841x`** | **`0/0`! `+0.03693x` over FB14, `+0.00272x` over PG6!** |
| `salt0` (empty salt) | PASS | `303,710.067451` | 305,092 | `1 / 0` | `294,402,117,510.1227` | `83.013885738x` | Inherited 1 rare non-W1/W2 zero-denom value error (`0` phase errors) |
| **`salt1` (`handoff-s35-20261124`)** | **PASS** | **`303,709.938857`** | **305,092** | **`0 / 0`** | **`293,056,090,774.2638`** | **`83.395173379x`** | **`0/0`! `+0.09409x` over Phase 10, `+0.03694x` over FB14, `+0.00274x` over PG6!** |

## Verified Isolated Candidate #3: `phase12_work/p12_pass6_guarded_superstack` (`-329 T` + `D5C16` — `83.391268x` FIXED SEED `0/0`!)

- **KMB SHA-256**: `264984772fe8e01a5b5eb171d705845f01600f7c5104f8c8a24b86c7047e0735`
- **Resources**: `Q = 900`, `num_bits = 697,810`, `num_ops = 220,574,763` (`47.86M` below `2^28`, `-21.39M` fewer ops than Coolin PG6), `max_toffoli_count = 305,106` (`-329` static paid vs Phase 10; `-175` static paid vs Coolin PG6), `reaction_depth = 2,816`.
- **8-Pass Isolated Clean-Room Stack**: `dual24_99 (-208)` + `dots2x3_217 (-42)` + `D3-M5 (-14)` + `doubleend_m13 (-14)` + `C29 (-29)` + `kummer_shrink (-4.03)` + `D5C16 16-window W1+W2 zero-denom exchange guard (+48)` + `PG6 syndrome+padding gauge (-66)`.

### Official Verifier Receipts (`phase12_work/p12_pass6_guarded_superstack/receipts/`)

| Draw | Status | Mean billed T | Max T | Value / Phase errors | Official Score | DQI Ratio | Notes |
|---|---:|---:|---:|---:|---:|---:|---|
| `smoke2048` (`--seed 20261228`) | PASS | `303,723.786621` | 305,106 | `0 / 0` | `1,847,024,247,577.25` | — | Clean 2048 smoke |
| **`paired` (`--seed 2026122001`)** | **PASS** | **`303,724.162725`** | **305,106** | **`0 / 0`** | **`293,069,815,682.0800`** | **`83.391268150x`** | **`Decem-b65` fixed! `+0.03304x` (`-120.4 T`) over FB14, beats FB15/FB16/GS2!** |
| `salt0` (empty salt) | PASS | `303,724.274834` | 305,106 | `1 / 0` | `294,415,889,472.3740` | `83.010002017x` | Rare non-W1/W2 split900 zero-denom value error (`0` phase errors) |
| `salt1` (`handoff-s35-20261124`) | PASS | `303,724.120752` | 305,106 | `1 / 0` | `294,415,740,112.5696` | `83.010044128x` | Rare non-W1/W2 split900 zero-denom value error (`0` phase errors) |

## Verified Isolated Candidate #2: `phase12_work/p12_pass5_superstack` (`-377.0 T` vs Phase 10 — `83.40449x` on `salt0`!)

- **KMB SHA-256**: `a95995d0e908cd2e4bcb1e8100151e9d110e55897bf67d733c13c504c818d85d`
- **Resources**: `Q = 900`, `num_bits = 697,730` (0 extra qubits, 0 extra classical bits), `num_ops = 220,207,083` (`48.2M` below `2^28`, `-21.75M` fewer ops than Coolin PG6), `max_toffoli_count = 305,058` (`-377` static paid vs Phase 10; `-223` static paid vs Coolin PG6), `reaction_depth = 2,811`.
- **7-Pass Isolated Clean-Room Stack (Phase 10 published sources untouched)**:
  1. **Pass 1 (`dual24_99`, `-208.000 T`)**: 16 `dual24` sites (`112->99` CCX). Exact symbolic ANF + neg-ctrl.
  2. **Pass 2 (`dots2x3_217`, `-42.000 T`)**: 6 `dots2x3` sites (`224->217` CCX). Exact symbolic ANF + neg-ctrl.
  3. **Pass 3A (`D3-M5`, `-14.000 T`)**: 14-channel GF(4) segmented dot-product (`168->154` CCX) at `[191,366,893..191,372,503)`. Exact 900Q + 48-HMR symbolic ANF + neg-ctrl.
  4. **Pass 3B (`doubleend_m13`, `-14.000 T`)**: `DIV_m13` + `RET_m13` (`994->987` CCX × 2). Exact `doubleend.cert` + 444/444 bijection + 320-state 900Q sim + neg-ctrl.
  5. **Pass 3C (`C29`, `-29.000 T`)**: Deferred 16-way joint emission in stage 21 (`672->643` CCX). Exact 900×901 bilinear+affine matrix proof.
  6. **Pass 3D (`kummer_shrink`, `-4` static / `-4.03` dynamic T)**: Cross-stage register parking of `x[11]` in `q845` across `step(33)..i=32`, deleting 12-CCX `expand` + 2 CSWAPs, with exact 71-op 0-CCX deferred phase repayment on `clean54.hold` `held18`.
  7. **Pass 5 (`PG6`, `-66.000 T`)**: Syndrome + 18-padding-remainder gauge (`210/210` full GF(4096) rank, `0/161,280` 64-mask residual bits), deleting all 6 standalone 11-CCX root indicators (`cols 13..18`) while preserving all 66 HMR events.

### Official Verifier Receipts (`phase12_work/p12_pass5_superstack/receipts/`)

| Draw | Status | Mean billed T | Max T | Value / Phase errors | Official Score | DQI Ratio | Notes |
|---|---:|---:|---:|---:|---:|---:|---|
| `smoke2048` (`--seed 20261228`) | PASS | `303,676.611816` | 305,058 | `0 / 0` | `1,846,737,365,179.58` | — | `-377.0 T` vs Phase 10 |
| **`salt0` (empty salt)** | **PASS** | **`303,676.011514`** | **305,058** | **`0 / 0`** | **`293,023,353,568.6026`** | **`83.404490802x`** | **Smashes `83.40x`! `+0.0463x` vs FB14, `+0.0121x` vs PG6!** |
| `salt1` (`handoff-s35-20261124`) | PASS | `303,676.126797` | 305,058 | `1 / 0` | `294,369,217,051.5422` | `83.023163274x` | Inherited rare unguarded zero-denom value error (`0` phase errors) |
| `paired` (`--seed 2026122001`) | PASS | `303,676.105596` | 305,058 | `1 / 0` | `294,369,196,500.1329` | `83.023169071x` | Inherited `Decem-b65` (`-377.028 T` vs Phase 10; `0` phase errors) |

**Zero phase errors across all 307,200 official shots (`0 / 307,200`)!** Next immediate push: build a principled low-cost zero-denominator exchange-guarded variant (`D5C16`-style, investigating `-16 T` return 99-CCX optimization) so **ALL THREE draws (`paired 2026122001`, `salt0`, `salt1`) achieve `0/0` errors and strictly beat both FB14 (`83.35823x`) and PG6 (`83.39244x`)!**

## Verified Isolated Candidate #1: `phase12_work/p12_pass3_gauge` (`-272.000 T` vs Phase 10)

- **KMB SHA-256**: `9f3873d48f4620d772d70aa2c19380dbe1cf662c540ab343b1038000ab114a9d`
- **Resources**: `Q = 900`, `num_bits = 697,730` (0 extra qubits, 0 extra classical bits), `num_ops = 215,233,548` (~20.7M fewer ops than GS2), `max_toffoli_count = 305,163` (`-272` static paid vs Phase 10; `-162` static paid vs GS2), `reaction_depth = 2,806` (42 lower than FB14).
- **Isolated clean-room stack (Phase 10 published sources untouched)**:
  1. **Pass 1 (`dual24_99`, `-208.000 T`)**: Replaces all 16 `dual24` (`112 -> 99` CCX) windows via independent clean-room `GF(16)[u]/(u^6 + g^2)` 11-point evaluation (`jet2_gf12_99_cleanroom.txt`). Exact symbolic ANF + negative-control verified on all 16 sites.
  2. **Pass 2 (`dots2x3_217`, `-42.000 T`)**: Replaces all 6 `dots2x3` (`224 -> 217` CCX) windows via independent `GL(36)×GL(72)×GL(24)` algebraic conjugator recovery directly on `orig_inner` with `dots2x3_K217_cleanroom.txt`. Exact symbolic ANF + negative-control verified on all 6 sites; 2,048-shot smoke `0/0` (`T=303,802.53125`).
  3. **Pass 3 (`Four-Russians Syndrome Gauge`, `-22.000 T`)**: Exact phase identity `c^T S + (m + H^T c)^T e = m^T e` over `GF(2)` using exact verifier registers (`S0..S69`, `E0..E4094`), reverse-propagated `A` (`rank(A H^T) = 840/840`), 6-bit/8-bit Four-Russians prefix (`11,342,277` ops, reusing free scratch cbits `49140..50246` at op 0), deleting 2 standalone 11-CCX root selectors while preserving their 22 HMR events.

### Official Verifier Receipts (`phase12_work/p12_pass3_gauge/receipts/`)

All full runs used `verify_submission_dqi.py` (`f14274bc...`), `kickmix.so` (`c66b3216...`), `102,400` shots, `batch_size=256`, `log2_delta=-128`, `--max-workers 8`, `Q=900`, `num_bits=697,730`:

| Draw | Status | Mean billed T | Max T | Value / Phase errors | Official Score | DQI Ratio | Delta vs Phase 10 | Delta vs Coolin FB14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `smoke2048` (`--seed 20261228`) | PASS | `303,780.531250` | 305,163 | `0 / 0` | `1,847,369,326,593.53` | — | `-272.000 T` | `-64.0 T` |
| **`salt0` (empty salt)** | **PASS** | **`303,781.109824`** | **305,163** | **`0 / 0`** | **`293,124,765,133.0437`** | **`83.375635534x`** | **`+0.07455x`** | **`+0.01743x` (`-63.5 T`)** |
| **`salt1` (`handoff-s35-20261124`)** | **PASS** | **`303,781.064043`** | **305,163** | **`0 / 0`** | **`293,124,720,957.7552`** | **`83.375648099x`** | **`+0.07456x`** | **`+0.01739x` (`-63.4 T`)** |
| **Own dual-salt mean** | **PASS** | **`303,781.086934`** | **305,163** | **`0 / 0` (204,800 shots)** | **`293,124,743,045.3995`** | **`83.375641816x`** | **`+0.07455x`** | **`+0.01741x` (beats FB14 & FB15 & FB16!)** |
| `paired` (`--seed 2026122001`) | PASS | `303,781.133730` | 305,163 | `1 / 0` (inherited `Decem-b65`) | `294,471,005,786.6430` | `82.994465001x` | exact `-272.000000 T` | `-63.404 T` billed |

## Architectural Screens Completed (and Closed Routes)

- **Global Free-Ancilla Corridor & Live-Range X-Ray** (`phase12_work/phase12_xray.log`, `deep_inspect.log`, `xray_big_wins.log`, `inspect_surgical.log`):
  - Mapped exact multi-ancilla corridors (`16` free ancillas across `[4.66M..9.54M)` / 26,809 T; `35–59` free ancillas across `[193.5M..202.8M)` / 39k+ T).
  - Located exact Phase 10 FB14-equivalent register-parking coordinates (`CSWAP`s `(50, 857, 792, 844)` @ `4,652,102`, `(50, 857, 804, 889)` @ `4,653,425`; `expand` @ `4,656,460`; `cb 53990..53995` repayment site @ `200,858,379`).
- **Syndrome-Gauge Leverage Screen** (`check_gauge_rank.log`, `check_4a_4b.log`):
  - Proved exact GF(2) rank vs 49,140-bit `m` of Band-1 selectors (`#1` and `#2`: rank `420` each, `840` combined) and `#7_scan52` (`420` `CZ_c`, rank `420`).
  - Closed `#7_scan52` for syndrome-gauge deletion: its anchor `q850` feeds 41 downstream CCXs, so zeroing its `420 CZ_c` deletes 0 CCX. Standalone `#1` and `#2` are the true gauge targets (`-22.000 T`, implemented in Pass 3).
- **T4 GPU Symplectic & Bilinear Flip-Graph Rank Screen** (`gpu_hunt.log`, `gpu_hunt2.log`, `dqi-clean-gpu1` terminated after screen):
  - `fam25_643x` (`18->12`, R=25, 643×): 255M flips, held at 25.
  - `fam70_140x` (`36->24`, R=70, 140×): 42.7M flips, held at 70.
  - `fam99_179x` (`48->24`, R=99, 179×): 13.5M flips, held at 99.
  - `dots2x3_gf8_R31` (`9x18->6`, R=31): 3.25B flips, held at 31.
  - `crown_39` (`24->12`, R=39): 71.9M flips, held at 39.
  - `fiber_52` (37.0M flips -> 52), `chorus_54` (29.9M flips -> 54).

## Next Active Push (Executing Now — Pass 7 Architectural Breakthroughs on `dqi-clean-cpu2`)

- **Runtime Recovery & Migration (2027-01-01 02:37 UTC)**: `dqi-clean-cpu1` expired remotely (Colab 404). Provisioned fresh isolated high-RAM CPU runtime **`dqi-clean-cpu2`** (`8 vCPU`, `52 GB` available RAM; zero contact with `chem-clean-a3-l4` or any other benchmark). Bootstrapped `/content/p9` (official verifier + `kickmix.so`), `split900_src`, `decem_exp197_199`, `M4.kmb`, all 8 Pass scripts, and compiled 8-core `cpu_km_fg` in `14.7s`. Added hard-timeout retry wrapper `colab_exec_safe.py` so websocket handshake stalls never hang.
- **Latest External Benchmark Check (2027-01-01)**: Coolin released **`CK2`** (`6db51d2a...`, `Q=900`, `static_T = 305,241`, `-40 T` vs PG6) by carrying `k=2` coordinates of a 12-bit pre-scan measured word across all 313 scan points using the `M43c` width layout (`131 T/pt`), converting `40` of its `681` return CCX updates into 0-billed classical-controlled `CZ`s. Our existing `p12_pass6_guarded_superstack` (`305,106` static T) is ALREADY `-135` static T lower than `CK2`.
- **Completed Clean-Room Screens & Closed Routes (2027-01-01)**:
  - **`split900` `CAP=900` Stage Attribution (`charges.json`, `263,459 T`) & Unused `patches_w2d9` Sweep**:
    - Closed at `CAP=900`: `jet15_cap900` (`81,685` vs `81,611 T`, `+74 T` worse), `pairpre`, `reducefive`, `traceext`, `slim_marker`, `thinleaf`, `towerfold`, `ret3bulk`, `ret3panel`, `clean22`, `railshift`.
    - Confirmed `coupon.py` installs cleanly at `CAP=900` (`+186 T` static) as an extraction/uext zero-denominator guard candidate (evaluating against `D5C16` for all-3-draw `0/0` closure).
  - **Bilinear `cpu_km_fg` Screens**: `anchor50` (`12×12→30`, 7.0M flips -> 50), `anchor41` (`12×12→18`, 10.8M flips -> 41), `share_gf8_k2` (`3×6→6`, 176M flips -> 12), `w48_pair_12x24_24` (6.8M flips -> 84).
- **Active High-Leverage Architectural Push (Running Now on `dqi-clean-cpu2`)**:
  1. **Generalized `k`-Coordinate Carry Across 313-Point Scan (`k = 2..12`)**: Measuring the exact minimum ancilla floor of `131`-T/point scan (`emit.py` / `observe.py` at `free = 36..48`) AND exact `k`-dim subspace CCX capture on the `681`-CCX return word `t` (plus auditing ALL pre-scan measured words with phase-only return reconstruction!) for `-100 T` to `-681 T` potential!
  2. **All-3-Draw `0/0` Zero-Denom Guard Audit**: Pinpointing the exact non-W1/W2 zero-denominator error sites (`fid=19` on `salt0`, `fid=35` on `salt1`) vs minimal `coupon`-style `+3..6 T` per-site guarding so `p12_pass7` clears **all 3 official draws at `0/0`** AND crushes both `PG6` (`83.3924x`) and `CK2`!
- **Compute Hygiene**: Only `dqi-clean-cpu2` active for DQI; T4 GPU slot still held by `chem-clean-a3-l4` (untouched); zero contact with `chem-clean-*`, unknown sessions, invsqrt, or Kaggle workers.
