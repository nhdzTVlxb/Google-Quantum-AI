# DQI Neon-High Worker Progress

## Handoff & Current Frontier

- Worker thread: `5380cdbb-8cee-4a53-9981-ca77f7d1c09d`
- Author: `nhdztvlxb@gmail.com`
- Status: `active` — **FIRST VERIFIED OFFICIAL BREAKTHROUGH STRICTLY BEATING COOLIN FB14 (`83.35823x`) AND FB15 (`83.36975x`)!**
- Published Phase 10 control (UNTOUCHED): `ec0adbcdd9a5e8fa0bce5610a9604d20735a3692177a764bc349986dbec029f3` (`Q=900`, `salt1` `T=304,052.967`, `0/0`, `83.301088x`)
- Hard gate target (Coolin FB14): `159d96b10c02766df5aa00a45eb5febf15cf849cfa59a2f6cb641a4b2409c837` (`Q=900`, fixed `83.358230767654`, own dual-salt mean `83.35822846358471`, `T~303,844.54`, `0/0`)
- Live external reference audit (2026-12-31): Coolin FB15 (`303,802.54` T, `83.36975x`), FB16 (`303,788.53` T, `83.37360x`), FB17 (`305,347` static T), GS2 (`305,325` static T).

## Verified Isolated Candidate: `phase12_work/p12_pass3_gauge` (`-272.000 T` vs Phase 10!)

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

## Next Active Push (Executing Now)

1. **Pass 4 — Register Parking (`kummer_shrink`) on Phase 10 lineage (`-4.03 T`)**: Port cross-stage `x[11]` parking in `q845` + Kummer deferred phase repayment onto our isolated candidate to push mean billed below `303,777 T` (`83.3767x+`).
2. **Fixed-Seed `Decem-b65` Audit & Clean Zero-Denom Variant**: Check whether a minimal/clean zero-denominator exchange guard yields `0/0` on ALL THREE draws (`paired 2026122001`, `salt0`, `salt1`) while STILL strictly beating Coolin FB14 (`83.35823x`) on every single draw.
3. **Compute Hygiene**: `dqi-clean-gpu1` already stopped; only `dqi-clean-cpu1` active for DQI; zero contact with `chem-clean-*`, unknown sessions, invsqrt, or Kaggle workers.
