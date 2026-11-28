# Oil Market BBB — 28 November 2026 (pre-OPEC+; TTF gas path added)

**Status:** skill `oil-market-bbb` **2026-11-26.1** · Final · full update (weekly run, Sat 28 Nov) · settlements of **Fri 27 Nov 2026** (ICE Brent via Barchart `CB*0` = Yahoo BZ; NYMEX ULSD and WTI; ICE gasoil; EEX TTF) and Barchart ICE Brent options (27 Nov) · **pre-OPEC+**: the group meets Sun 29 Nov; its outcome is not in this baseline (re-run rule in the Interface) · **stale after 28 Dec 2026**.

## Interface (values other documents read)

As of **27 Nov 2026 settlements** (all rows). Nominal USD (gas: EUR), period averages, front-month basis for oil, delivery basis for TTF calendar years. Weights 25/50/25 are a convention, never a probability. Tags: `[F]` fact · `[E]` external forecast or secondary · `[A]` own assumption · `[?]` unknown.

**Paths and references** (point values; ranges in the sections below)

| Period average | Stub Q4-26 | 2027 | 2028 | 2029 | Mid-cycle |
|---|---|---|---|---|---|
| Brent $/bbl Bear / Base / Bull | 98.0 / 98.0 / 98.0 | 65 / **80** / 118 | 60 / **73** / 102 | 60 / **72** / 90 | 60 / **70** / 82 |
| Brent Base 2027 by quarter (Q1 / Q2 / Q3 / Q4) | | 85 / 81 / 78 / 76 | | | |
| Diesel crack (ULSD − Brent) Bear / Base / Bull | 77.5 / 77.5 / 77.5 | 35 / **58** / 110 | 25 / **41** / 75 | 20 / **33** / 45 | 18 / **25** / 35 |
| Diesel crack Base 2027 by quarter | | 64 / 59 / 56 / 53 | | | |
| Diesel price Base ($/bbl; $/t) | 175.6; 1,308 | 138; 1,028 | 114; 849 | 105; 782 | 95; 708 |
| Jet crack (NWE − Brent) Base | `[?]` | 48 | 33 | 28 | 22 |
| Brent–WTI Base | 8.8 | 6.0 | 5.0 | 4.5 | 4.0 |
| European diesel: gasoil crack vs ULSD crack | −5.0 (Dec) | about −10 | about −8 | — | — |
| **TTF gas €/MWh Bear / Base / Bull** (new) | 85.7 / 85.7 / 85.7 | 45 / **64** / 100 | 26 / **37** / 60 | 21 / **28** / 40 | 20 / **26** / 32 |
| TTF Base 2027 by quarter (€/MWh) | | 82 / 62 / 57 / 55 | | | |
| TTF Base in $/boe ($/MMBtu); EUR/USD 1.0957 | 160 (27.5) | 119 (20.6) | 69 (11.9) | 52 (9.0) | 48 (8.3) |
| Forward curve (Brent / ULSD crack, front-month basis) | 98.0 / 77.5 | 80.7 / 57.8 | 73.1 / 40.9 | 70.7 / 35.6 (marks) | — |
| TTF forward strip (EEX calendar years) | 85.7 (front basis) | Cal-27 63.58 | Cal-28 37.36 | Cal-29 27.82 | Cal-30 25.40 · Cal-31 25.20 · Cal-32 24.74 |
| Long end (Brent Dec contracts) | | Dec-27 77.02 | Dec-28 72.08 | Dec-29 70.20 | Dec-30 68.83 · Dec-31 67.51 · Dec-34 63.82 |

**Futures read (27 Nov 2026; `references/futures.py` and the Barchart curves). Base = the strip unless a qualifying turn call names what the market is missing; gaps below the minimum change ($3/bbl, €3/MWh) are noted, not applied.**

| Year | Brent strip (quarters) | Base | Gap | ULSD crack strip | Crack Base | Gap | Brent–WTI strip / Base | TTF strip / Base |
|---|---|---|---|---|---|---|---|---|
| 2027 | **80.7** (86.1 / 81.8 / 78.7 / 76.3) | **80** | −0.7 | **57.8** (63.4 / 58.7 / 56.3 / 52.9) | **58** (was 64) | +0.2 | 4.5 / 6.0 (kept) | 63.6 / **64** |
| 2028 | 73.1 | 73 | −0.1 | 40.9 | **41** (was 48) | +0.1 | — / 5.0 | 37.4 / **37** |
| 2029 | 70.7 | 72 | +1.3 (kept) | 35.6 (zero-OI marks) | 33 | −2.6 (kept) | — / 4.5 | 27.8 / **28** |

| Options on ICE Brent (Barchart, 27 Nov; Black-76 smile on OTM prices) | Jun-27 (exp 27 Apr 27) | **Dec-27 (exp 26 Oct 27)** | Dec-28 (exp 26 Oct 28) |
|---|---|---|---|
| Futures / ATM vol (Barchart IV) | 82.95 / 40.6% (40.5%) | 77.02 / 35.7% (35.1%) | 72.08 / 29.3% (28.0%) |
| Percentiles p10 / p25 / p50 / p75 / p90 | 58 / 68 / 80 / 94 / 110 | **47 / 59 / 74 / 91 / 111** | 38 / 53 / 70 / 89 / 109 |
| Implied odds: ≤ Bear / ≤ Base / ≥ Bull (levels used) | 20% / 52% / 6% (65 / Q2 81 / 118) | **35% / 54% / 7%** (65 / Q4 76 / 118) | 35% / 54% / 14% (60 / 73 / 102) |
| Skew (vol at 0.8F − 1.2F) / put-call premium | −0.5 pp / 1.16 | +1.4 pp / 1.32 (downside paid) | +3.9 pp / 1.09 |

- **What the market says:** prompt tightness that fades (M1−M4 +6.5 on G27, +9.5 on the expiring F27; Dec-27 − Dec-28 +4.9, Dec-28 − Dec-29 +1.9: normalisation by 2029). Options are where they were on 18 Nov: late-2027 Bear (65) ~35%, Bull (118) ~7%; the market leans to the Bear side. Odds are risk-neutral (they include risk premia). ETF options (BNO 45–49%, USO 40–44% front vol) are a cross-check only; OVX 45.9 (49.7 on 18 Nov). TTF options are thin: no gas odds.
- **Moved this run:** Base diesel crack 2027 64 → **58** and 2028 48 → **41** (the strip fell $6–7; no qualifying turn call), jet 54 → 48 and 40 → 33, the stubs re-marked, and the **TTF gas path added** (Base = the EEX strip). Brent Base, Bear, Bull, mid-cycle and the crack 2029 and mid-cycle stay.

**Turn calls (28 Nov; Leading view; probabilities are our own estimates). None met the rule: Base = strip.**

| Path | Call vs strip | Prob. | Families | Base moved? | Reversal / confirmation (date) |
|---|---|---|---|---|---|
| Brent 2027 | Above (no deal for longer than priced) | 50% | L1 +1 (Trump "inclined" to resume strikes after New Year without a deal, 22 Nov; Iran hit Bahrain; Houthis hit Jazan, targeted Ras Tanura) · L2 0 (F27 squeezed +4.6 over G27 at expiry, but Dated − front +0.4 and M1−M4 +6.5 on G27 vs +7.3) · L3 −1 (Kpler Hormuz 9.25 mb/d, +18% in two weeks; Saudi output 9.2) · L5 0 (strip +0.9 since 18 Nov) | No (watch) | Strike on Gulf energy infrastructure with lasting loss, or Hormuz < 8 mb/d for two weeks; window to end-Q1 2027 |
| Brent 2028–29 | Below (quota and market-share fight) | 40% | L1 −1 (Iraq claims 5.2 mb/d capacity vs ~4.9 assessed and may leave; UAE outside OPEC since May, > 4 mb/d) · L5 −1 (Dec-28 put skew +3.9 pp) · against: OPEC+ set to hold Q1-27 targets (Reuters, 27 Nov) | No (watch) | OPEC+ 29 Nov: 2027 targets adding > 1 mb/d, or an Iraq exit, confirm |
| Diesel crack 2027 | Above (Russian refining halved) | 45% | L4 +1 (Russian runs 2.6–2.7 mb/d, half of 30 Oct, Rystad) · L3 −1 (US distillate +5.6 mb since end-October; US runs 95.7%) · L5 −1 (strip −5.9 since 18 Nov) | No (watch); Base moved to the strip | US and ARA distillate stocks into January; Russian runs back > 4 mb/d reverses |
| TTF 2027 | Above (storage deficit) | 45% | L3 +1 (EU storage ~69% on 21–23 Nov vs ~89% 5-year average, a decade low) · L1 +1 (Qatar force majeure to end-December; EU Russian-LNG ban from 1 Jan) · L5 −1 (Cal-27 −€7 since 24 Nov) | No (watch) | EU storage < 30% on 1 Feb 2027 `[A]`, or Qatar force majeure extended into 2027 |
| TTF 2028–29 | Below (LNG supply wave) | 40% | L4 −1 (US and Qatar start-ups 2026–28) · L5 0 (Cal-28 → Cal-29 already −€9.5) | No (watch) | Start-up delays at Golden Pass or North Field East reverse |

- Crack 2028–29 and the mid-cycles carry no call (2029 ULSD months are zero-open-interest marks).
- **Scorecard (18 Nov calls):** Brent 2027 above — open (strip 79.8 → 80.7, front 91.95 → 95.44); Brent 2028–29 below — open (OPEC+ 29 Nov); crack 2027 above — **miss** (strip 63.7 → 57.8; US distillate stocks rebuilt, its reversal signpost). Hit rate 0/1 closed; L3 and L4 one miss each. A watch call never moved Base, so no Base error.

**Scenarios, disruption status and triggers**

| Item | State (27 Nov 2026) |
|---|---|
| Bear (25%) | Durable Iran–USA deal plus OPEC+ market-share quotas; enablers a Democratic Congress from 3 Jan 2027 and Russia–Ukraine sanctions relief; gas: Qatari LNG back plus the LNG wave. **Not triggered, no closer** (no deal; Iran wants the blockade lifted first; OPEC+ set to hold Q1-27) |
| Base (50%) | Armed normalisation without a deal: ME crude to market ~15–16 mb/d via bypass and escort, ME output outside Iran near pre-war by mid-2027, Iran constrained; products tight but easing at the market's pace |
| Bull (25%) | Renewed strikes with retaliation on Gulf energy infrastructure; 3–5 mb/d lost again. **Closer, not triggered:** Trump leans to strikes after New Year if no deal; Houthi strike disrupted Jazan (26 Nov); no lasting Saudi loss |
| Disruption / chokepoints | Hormuz contested, US blockade stays. Kpler Hormuz oil **9.25 mb/d** (7 days to 24 Nov, 54% of 17.14; 7.82 to 8 Nov). IEA (13 Nov): Gulf oil exports 18.4 mb/d in October (−26% vs pre-war), crude 15.0 (82%). Gulf LNG: Ras Laffan port calls 29% of normal; Qatar force majeure to end-December. Russian refining runs 2.6–2.7 mb/d (Rystad, 23 Nov), half of 30 Oct |
| Gulf export row (defense, on hold) | Gulf crude ~82% of pre-war (IEA, October), products and LNG well below; contested, no deal |
| **OPEC+ 29 Nov (after this run)** | Expected: Q1-27 targets unchanged, the capacity dispute unresolved (Reuters, 27 Nov, three delegates): BBB kept. **Oil note on Mon 30 Nov if** the decision changes 2027 supply by > 0.5 mb/d (skill trigger), a member (Iraq) leaves, or the front moves ±15% |
| Front 15% trigger | Not fired (F27 89.37–96.57 since 10 Nov). Re-armed on G27 90.84: full update if it settles ≤ 77.2 or ≥ 104.5 to 28 Dec (then H27). Dec-27: ≤ 65.5 or ≥ 88.6 (77.02) |
| Fired this run, tested | Diesel crack −26% within a month (front 82.0 on 10 Nov → 60.6 on 27 Nov): crack Base to the strip. Refining > 0.5 mb/d (Russian runs −2.5 mb/d): crude-bearish, crack fell anyway; no extra move |
| Other triggers | 2027 strip > $5 from Base (< 75 or > 85) for a week; Dec-27 Bear odds > 50% (now 35%); Dec-27 vol ±10 pp (now 36%); TTF Cal-27 ≥ €3 from Base at a run; M1−M4 < $5 for two weeks (now +6.5) |

**Readers** (`affects`: var (new gas path), shipping (crack paths, Russian volumes))

| Reader | Reads here | Note |
|---|---|---|
| shipping | Crude and product prices, volumes, disruptions | Crack Base 2027 64 → 58, 2028 48 → 41; Russian runs halved (more crude, fewer products for export); Hormuz 9.25 mb/d; Brent–WTI front 12.4 at F27 expiry (G27 pair 8.9) |
| rig, supply | Brent path, long end, mid-cycle | Unchanged (Base 80 / 73 / 72, mid-cycle 70; long end within $0.7 of 10 Nov) |
| hy | E&P row; scenario mapping | Brent unchanged; USD/NOK 9.7518 (27 Nov) |
| equity | Oslo and World energy; TTF for the gas share | Brent unchanged; the TTF path is ready for its 6 Dec decision on splitting Oslo energy into oil and gas |
| var (and other gas producers) | Brent and **TTF** paths and mid-cycles | Gas Base now here: 64 / 37 / 28, mid-cycle 26 (Vår v1.0 used the 24 Nov strip 70.5 / 39.6 / 28.7 and its own mid-cycle 28); Bear 45 / 26 / 21 (20), Bull 100 / 60 / 40 (32) |
| defense (hold), global-index, sed, borr, odl, capt, hafnia, dof | Background via sector baselines | Nothing direct |

## Metadata

- **Analysis date:** Sat 28 Nov 2026. Settlements of **Fri 27 Nov** (US post-Thanksgiving short session; ICE also settled Thu 26 Nov, F27 96.57). **Previous baseline:** 18 Nov 2026 (futures update; 10 days). **Window:** stub Q4-26 + 2027–2029; no roll.
- **Why this run:** weekly market-baseline run (user, 27 Nov); register event: add the TTF gas path (skill 2026-11-26.1); the diesel-crack trigger fired; stale after 30 Nov.
- **Stale after 28 Dec 2026** (30-day rule). Earlier: the OPEC+ rule above, the front ±15% trigger, an agency demand revision > 0.5 mb/d (EIA STEO 8 Dec, OPEC MOMR and IEA OMR ~10–11 Dec), or a Bull strike.
- **Series:** as in the skill Benchmarks. **New:** TTF = EEX TTF calendar-year futures (€/MWh, delivery basis), quarter and month futures for Year 1; the TTF stub uses the front month like Brent `[A]`. NBP is a noted basis.
- **Data gaps `[?]`:** OPEC MOMR (November) not read; IEA 2027 balance figure; Kpler and Vortexa November Gulf export totals; East–West throughput (IMF PortWatch AIS shows Yanbu at 2% of normal, likely dark ships); NWE jet crack after 16 Oct; ARA, Singapore and China stocks; EIA WPSR for the week to 27 Nov (holiday); Russian November diesel exports; EUA price; EU storage only from secondary sources (GIE AGSI+ not opened); JKM.
- **Oldest inputs:** jet regrade (16 Oct); EIA STEO (10 Nov); IEA OMR (13 Nov).

## Conclusion

- **Oil Market BBB changed: diesel crack Base 2027 64 → 58 and 2028 48 → 41 (jet 48 / 33), stubs re-marked (Brent 97.1 → 98.0, crack 85.1 → 77.5, Brent–WTI 7.0 → 8.8), and a TTF gas path added.** Brent Base 80 / 73 / 72, mid-cycle 70, Bear, Bull and the weights (25/50/25, convention) stay: the Brent strip is within $1.3 of Base in each year.
- **Base in two sentences:** armed normalisation without a deal at the market's pace, with Brent **80 → 73 → 72** (mid-cycle 70), from ~85 in Q1-27 to ~76 in Q4-27. The ULSD crack is **58 → 41 → 33** (mid-cycle 25); TTF is **64 → 37 → 28 €/MWh** (mid-cycle 26) as Qatari LNG and the LNG wave refill Europe from 2028.
- **Main Bear catalyst:** a durable Iran–USA deal plus OPEC+ market-share quotas — not triggered and no closer. **Main Bull catalyst:** renewed strikes with retaliation on Gulf energy infrastructure — closer (Trump's post-New-Year strike line, Houthi hits on Saudi plants), not triggered.
- **Diesel:** the front crack fell 26% in a month (82.0 → 60.6) while Russian refining halved: the market prices US and European distillate supply catching up (US stocks +5.6 mb, US runs 95.7%; IEA sees a Q1-27 gasoil surplus `[E]`). Base follows the strip.
- **Pre-OPEC+:** nothing here prices the 29 Nov decision beyond the expected hold.

## Scenario definitions

Signpost status is in the monitoring table. Gas catalysts are in the TTF section.

| Scenario | Weight (convention) | Catalyst(s) | Mechanism | Earliest | Signposts |
|---|---|---|---|---|---|
| **Bear** | 25% | **Supply:** durable Iran–USA deal (blockade lifted, Iranian barrels and Qatari LNG back) and OPEC+ 2027 quotas set for market share (Iraq's capacity claim, UAE outside OPEC). **Enablers:** Democratic Congress from 3 Jan 2027 presses to end the war; Russia–Ukraine settlement with sanctions relief. **Products:** Russian refineries repaired, Gulf product exports restored. **Demand:** recession; a December Fed hike | The agencies' 2027 surplus (EIA +4.0 mb/d) materialises; stocks rebuild, contango; the crack collapses towards its normal band | Q1 2027 (deal in Dec–Jan; barrels after mine clearance and insurance) | Ceasefire signed and holding > 60 days · M1−M4 < $2 · Dec-27 < $70 · ME product exports (IEA) > 3.3 mb/d · Russian diesel exports > 0.6 mb/d · PMIs < 48 |
| **Base** | 50% | Armed normalisation: war without a deal; crude moves mostly via bypass and escort; products tight but easing | ME crude to market ~15–16 mb/d (IEA October 15.0); ME output outside Iran near pre-war by mid-2027 (EIA); Iran constrained; Russian refining recovers in repairs over months; ~1 bn bbl of restocking absorbs much of the 2027 surplus | Ongoing | ME crude incl. bypass ≥ 15 mb/d · East–West ≥ 5 mb/d · ME product exports towards ~2.6 mb/d by mid-2027 · China quotas ~3.5–4 Mt/month · ULSD crack < $65 by mid-2027 |
| **Bull** | 25% | **Supply:** renewed US (or US–Israeli) strikes; Iranian or Houthi retaliation on Ras Tanura, Abqaiq, Jazan, East–West, Yanbu, Fujairah, Ras Laffan; the escort and ship-to-ship system fails. **Products:** Russian refining stays halved; China cuts quotas | 3–5 mb/d of crude lost again with stocks still low; price rations demand; record Dated premium | Dec 2026 – Q1 2027 (Trump: strikes after New Year if no deal; Israel holds until a new government) | Hormuz < 8 mb/d for two weeks · East–West down · ME crude incl. bypass < 13 mb/d · Saudi facility hit with lasting loss · ship-to-ship shuttle suspended · ULSD crack > $100 sustained · Dated–futures > $30 · China quota < 2 Mt/month |

## Brent ($/bbl) — point (range)

| Scenario | Stub | 2027 | 2028 | 2029 | 3-yr avg | Mid-cycle |
|---|---|---|---|---|---|---|
| Bear | 98.0 | 65 (60–70) | 60 (55–65) | 60 (55–65) | 61.7 | 60 (55–65) |
| **Base** | **98.0** | **80 (74–87)** | **73 (66–80)** | **72 (65–80)** | **75.0** | **70 (65–75)** |
| Bull | 98.0 | 118 (105–130) | 102 (90–115) | 90 (80–100) | 103.3 | 82 (75–90) |

**Stub (27 Nov settlements), identical across scenarios `[F]`, 30 Nov `[A]`:**
- **Brent 98.0:** October 108.34 (actual); November **94.90** (21 days: ICE settlements 2–27 Nov incl. 26 Nov 96.57, and 30 Nov at the 27 Nov F27 95.44); December 90.84 (G27).
- **Crack 77.5:** October 92.85; November **76.22** (20 NYMEX days, HO Z26 − BZ F27; 26 Nov a holiday); December 63.52 (HO F27 − BZ G27).
- **Brent–WTI 8.8:** October 10.35; November 8.17 (BZ F27 − WTI front, Yahoo `CL=F`); December 7.76 (BZ G27 − CL F27).

**Anchors:**
- **Forward (front-month basis, Barchart CB all months = Yahoo BZ) `[F]`:** **80.7 / 73.1 / 70.7**; 2027 quarters 86.1 / 81.8 / 78.7 / 76.3 (18 Nov: 79.8 / 72.8 / ~70.5).
- **EIA STEO (10 Nov; spot basis) `[E]`:** 2027 $86, Q4-27 $77; on a futures basis nearer $84 `[A]`. Base 80 is $4 under: the futures default, the Dated premium gone (Dated proxy − front +0.4 on 24 Nov) and the IEA's Q4-26 surplus of 2 mb/d.

**Test of Base:** the strip sits within $1.3 of Base in every year, the options are unchanged, and the leads point both ways (Bull leads closer, flows and Saudi output up): **Base kept**. Placed against the options, the late-2027 Bear 65 is about p31 and the Bull 118 about p93.

**Mid-cycle 70 `[A]`:** long end flat since 10 Nov (Dec-30 68.83 vs 69.06; Dec-31 67.51 vs 67.70; Dec-34 63.82 vs 64.24; Mar-35 63.61). Brent's 2015–2025 median ~$66; marginal non-OPEC full-cycle cost $60–65 WTI `[E]`; a post-war structural premium (restocking, risk inventories).

## Year 1 by quarter ($/bbl)

Shape from the 27 Nov forward, rescaled to each scenario's 2027 average: Brent 86.1 / 81.8 / 78.7 / 76.3; crack 63.4 / 58.7 / 56.3 / 52.9.

| Scenario | Brent Q1 / Q2 / Q3 / Q4 | Diesel crack Q1 / Q2 / Q3 / Q4 |
|---|---|---|
| Bear | 69 / 66 / 63 / 62 | 38 / 36 / 34 / 32 |
| **Base** | **85 / 81 / 78 / 76** | **64 / 59 / 56 / 53** |
| Bull | 126 / 119 / 115 / 112 | 120 / 112 / 107 / 101 |

- The quarters average to the annual values (65 / 80 / 118 and 35 / 58 / 110).

## Distillate cracks ($/bbl) — point (range)

| Scenario | Diesel (ULSD−Brent) 27 / 28 / 29 / mid-cycle | Jet (NWE−Brent) 27 / 28 / 29 |
|---|---|---|
| Bear | 35 (25–45) / 25 (18–32) / 20 (15–25) / 18 (14–22) | 30 (20–40) / 21 (15–28) / 16 (12–22) |
| **Base** | **58 (48–68) / 41 (32–50) / 33 (25–44) / 25 (20–30)** | **48 (36–60) / 33 (25–42) / 28 (20–35)** |
| Bull | 110 (90–130) / 75 (55–90) / 45 (35–55) / 35 (28–40) | 105 (80–130) / 70 (50–85) / 40 (30–50) |

- **Historical band, ULSD−Brent (quarter-end 2015–2025) `[F]`:** median $18, interquartile $14–24; 2022–23 averaged $47.
- **Forward vs Base `[F]`:** 2027 **57.8** (Q1 63.4 → Q4 52.9; 18 Nov 63.7); 2028 40.9 (46.5); 2029 35.6 vs Base 33 (−2.6, kept: all 2029 HO months have zero open interest except F29 83 lots and Z29 64, so the settlement is an exchange mark).
- **Test of the crack path (Step 8):**
  - **For a higher crack:** Ukraine hit 15 Russian refineries in November, > 3.6 mb/d nameplate (Bloomberg); runs 2.6–2.7 mb/d on 23 Nov, half of 30 Oct and a 20-year low (Rystad) `[E]` — ~0.9–1.0 mb/d less Russian diesel output while it lasts `[A]`; Middle East and Russian diesel exports ~2 mb/d below normal `[E]`; Gulf products still well below pre-war.
  - **For a lower crack:** US runs 95.7% and distillate stocks 104.9 mb (99.3 on 30 Oct), now 7.7% below the 5-year average (13% at end-October) `[E]`; London gasoil −9% in the week to ~20 Nov; the IEA sees a Q1-27 gasoil surplus of ~0.46 mb/d turning to a Q2 deficit (secondary summary) `[E]`; demand destruction at $160–190/bbl diesel.
  - **Result:** the traded 2027 crack fell $5.9 and 2028 $5.6 since 18 Nov with no qualifying turn call against it: **Base 2027 64 → 58, 2028 48 → 41** (futures default). Why the crack fell while Russian refining halved is only partly explained `[?]`; the crack call stays a watch.
- **Gasoil cross-check (ICE gasoil, Barchart `LF*0`, 27 Nov; LF(m+1) ÷ 7.45 − BZ(m+2)) `[F]`:** front LFZ26 $1,148.00/t − BZ F27 = **58.7**, vs ULSD 60.6 for the same month.

  | $/bbl | Dec-26 | Q1-27 | Q2-27 | Q3-27 | Q4-27 | 2027 | 2028 (Jan–Nov) |
  |---|---|---|---|---|---|---|---|
  | Gasoil − Brent | 58.6 | 55.8 | 49.2 | 45.2 | 41.4 | 47.9 | 33.1 |
  | ULSD − Brent | 63.5 | 63.4 | 58.7 | 56.3 | 52.9 | 57.8 | 41.3 |
  | Gap (Europe − US) | −5.0 | −7.7 | −9.5 | −11.1 | −11.5 | −9.9 | −8.3 |

  - **Reading `[A]`:** the US stays the tighter distillate market, by $5 now and ~$10 through 2027. Downstream analyses that price European diesel apply about −$10 (2027) and −$8 (2028) to the ULSD crack.
- **Gas-to-oil switching (context):** ICE gasoil and EEX TTF 27 Nov `[F, Barchart]`; EUR/USD **1.0957** = EURNOK 10.685 ÷ USDNOK 9.7518 `[F, Norges Bank, 27 Nov]`; 11.94 MWh/t; gasoil months mapped LF(m+1).

  | Period | Gasoil €/MWh | TTF €/MWh | Ratio | Band |
  |---|---|---|---|---|
  | Dec-26 (LFF27 vs TTF Jan-27 front; Dec-26 month last 87.55) | 85.1 | 82.9 | **1.03** (0.97) | Partial switching |
  | Q1-27 (LFG/H/J27 vs TTF Q1 future) | 80.8 | 81.6 | **0.99** | Gas dearer: strong switching |
  | Summer-27 (LFK–V27 vs TTF season) | 72.6 | 59.2 | 1.23 | Partial |
  | Cal-27 (LFG27–F28 vs TTF Cal-27) | 73.2 | 63.6 | 1.15 | Partial |

  - **Reading `[A]`:** gasoil fell faster than gas, so Q1-27 is at parity: the context signpost (< 1.0) is touched. The retest condition (ratio < 1.0 for two weeks while the ULSD Q1-27 forward is > 80) is not met (Q1 crack 63.4). Switching volume not quantified `[?]`; EUA not sourced `[?]`.
- **Jet:** 48 / 33 / 28, moved with diesel at the same regrade (−10 / −8 / −5), low confidence. Last NWE jet print: jet above the diesel crack by up to $11.75 (Platts, 16 Oct) `[E]`. Russia's jet export ban ends 30 Nov.

## Distillate sensitivity

**Diesel price = Brent + ULSD crack**, $/bbl ($/t at 7.45 bbl/t).

2027:

| Brent \ crack | Bear 35 | Base 58 | Bull 110 |
|---|---|---|---|
| Bear 65 | 100 (745) | 123 (916) — *consistent: deal restores crude, products stay short* | 175 (1,304) — *plausible: product-led shortage* |
| Base 80 | 115 (857) | **138 (1,028)** | 190 (1,416) |
| Bull 118 | 153 (1,140) — *unlikely: crude shock without product shortage* | 176 (1,311) | 228 (1,699) |

3-year average 2027–2029:

| Brent \ crack | Bear 26.7 | Base 44.0 | Bull 76.7 |
|---|---|---|---|
| Bear 61.7 | 88 (658) | 106 (787) | 138 (1,031) |
| Base 75.0 | 102 (757) | **119 (887)** | 152 (1,130) |
| Bull 103.3 | 130 (969) — *unlikely* | 147 (1,098) | 180 (1,341) |

**Decomposition of the ULSD price change** (front month, settlements) `[F]`:

| Period | Δ ULSD | Δ Brent | Δ Crack |
|---|---|---|---|
| Pre-war (27 Feb) → 27 Nov (front series; now HO Z26 / BZ F27) | +43.9 | +23.0 (52%) | +21.0 (48%) |
| 10 Nov → 27 Nov, same contracts | −17.5 | +4.0 | −21.4 |
| 18 Nov → 27 Nov, same contracts | −10.8 | +3.5 | −14.3 |

**Reading:** the late-November fall came entirely out of the crack, the reverse of late October (when crude fell and the crack held). Crude's share of the war-time diesel rise is back to 52% (31% on 10 Nov): the market now prices the product shortage out faster than the crude risk.

## European gas (TTF) path

New in this run (skill 2026-11-26.1). Benchmark: EEX TTF futures, €/MWh, calendar-year contracts (delivery basis); Year-1 quarters from the quarter and month futures; stub on the front month (`TTF=F` and EEX), the same basis as Brent `[A]`. Conversions: 1 boe ≈ 1.7 MWh; $/MMBtu = €/MWh × EUR/USD ÷ 3.412; EUR/USD 1.0957 (27 Nov).

**Strip (EEX, 27 Nov settlements, Barchart) `[F]`:** Cal-27 **63.58** · Cal-28 **37.36** · Cal-29 **27.82** · Cal-30 25.40 · Cal-31 25.20 · Cal-32 24.74. Q1-27 future 81.61; Summer-27 59.19. Month averages: 2027 63.7 (quarters 81.6 / 61.7 / 56.7 / 54.7), 2028 37.4 (Q1 51.4, then 31.7–34.0 from April 2028), 2029 27.9. On 24 Nov (Vår v1.0) the strip was 70.5 / 39.6 / 28.7: the front fell from 91.7 to 82.9 this week.

**Stub 85.7 `[F/A]`:** October 86.79 (front, 22 days), November 87.33 (21 days; 26 Nov Dec-26 87.55; 27 and 30 Nov EEX Jan-27 82.95), December 82.95 (Jan-27).

| €/MWh (range); $/boe | Stub | 2027 | 2028 | 2029 | Mid-cycle |
|---|---|---|---|---|---|
| Bear | 85.7 | 45 (38–52); 84 | 26 (22–30); 48 | 21 (18–24); 39 | 20 (17–23); 37 |
| **Base** | **85.7; 160** | **64 (56–72); 119** | **37 (31–44); 69** | **28 (24–33); 52** | **26 (23–29); 48** |
| Bull | 85.7 | 100 (85–130); 186 | 60 (48–75); 112 | 40 (32–48); 75 | 32 (28–38); 60 |

| TTF 2027 by quarter (€/MWh) | Q1 / Q2 / Q3 / Q4 |
|---|---|
| Bear | 65 / 40 / 38 / 37 |
| **Base** | **82 / 62 / 57 / 55** |
| Bull | 130 / 95 / 90 / 85 |

| Gas scenario | Catalyst(s) | Mechanism | Earliest | Signposts |
|---|---|---|---|---|
| **Bear** | Oil Bear's Iran–USA deal reopens Hormuz to Qatari LNG (~20% of global LNG pre-war); the 2026–28 LNG wave (Qatar North Field East, US Golden Pass, Plaquemines, Corpus Christi Stage 3, LNG Canada) `[E]`; mild winter; weak Asian demand | Europe refills from cheap LNG; storage rebuilt by end-2027; TTF falls to the US short-run cost floor (~€18–20) by 2029 | Q1 2027 | Ras Laffan port calls > 4/day (now 1.4, 29% of normal) · EU storage > 35% on 1 Apr 2027 · Cal-28 < €30 · Qatar force majeure lifted |
| **Base** | The strip: deficit winter 2026/27 (storage a decade low), then Qatari return and the LNG wave from Q2 2028 | Prices stay high through the 2027 refill and fall in 2028 | Ongoing | Storage vs 5-year average; Qatar loadings; Cal-28 / Cal-29 prints |
| **Bull** | Oil Bull's strikes reach Gulf gas (Ras Laffan, Das Island); cold winter drains EU storage below 15% by end-March (the IEA's stress case models < 10%) `[E]`; EU ban on Russian LNG under long-term contracts from 1 Jan 2027 `[E]`; Norwegian outages | Europe outbids Asia (TTF already above Japan LNG: $28.5 vs $16.6/MMBtu in October, World Bank `[E]`); demand destruction and gas-to-oil switching ration gas; an expensive 2027 refill | Dec 2026 (weather) – Q1 2027 (strikes) | EU storage < 15% on 1 Apr · Qatar force majeure extended into 2027 or Ras Laffan hit · front > €110 for two weeks · Gassco unplanned outage > 30 mcm/d for > 2 weeks |

**Mid-cycle build (terminal values) `[E/A]`:**

| Anchor | Value |
|---|---|
| Longest liquid TTF calendar years (27 Nov) | Cal-30 25.40 · Cal-31 25.20 · Cal-32 24.74 |
| US LNG delivered full-cycle cost to NW Europe | Henry Hub $3.7–4.25 (NYMEX Dec-28 4.24, Dec-30 4.21) × 1.15 + liquefaction $2.75 + shipping $1.0 + regas $0.5 = $8.5–9.1/MMBtu ≈ **€26.5–28.5/MWh** |
| US LNG short-run cost (liquefaction sunk) | $5.8–6.4/MMBtu ≈ €18–20: the glut floor |
| 2015–19 range | €15–25 (typical ~€18) |
| **Mid-cycle** | Bear **20** (the short-run floor) · Base **26** (at the long strip, just under full-cycle LNG) · Bull **32** (full cycle plus a risk premium for a Europe without Russian gas) |

- **Basis and context `[F]`:** NBP Jan-27 207.02 p/therm = €84.6/MWh (GBP/EUR 1.1976, Norges Bank) vs ICE Endex TTF Jan-27 83.01: NBP +€1.6 (noted, not modelled). Henry Hub Jan-27 $3.49/MMBtu.
- **Storage `[E]`:** GIE AGSI+ 70.15% on 17 Nov (81.89% a year earlier; IndexBox); ~69% on 21–23 Nov vs a 5-year average of ~89% (secondary summaries): the lowest for the date in more than a decade. QatarEnergy force majeure runs to end-December (Edison, Pakistani buyers). Visund (Equinor) export capacity removed 4 Nov after a fire, restart planned 16 Nov (not confirmed).
- **Test of Base:** the deficit and the Qatar and Russian risks are known and priced (the front is ~3x pre-war); the Cal-27 fell €7 between 24 and 27 Nov (driver not identified beyond mild US weather forecasts `[?]`). No call reaches 60%: **Base = strip**.

## Drivers

### Crude supply (incl. disruptions in barrels reaching market)

- **Iran–USA `[E]`:** Trump says he is giving diplomacy more time but is inclined to resume strikes after New Year if there is no deal, and that blockade runners "will be sunk" (Iran International, Fox, 22 Nov). Iran proposes ending its Hormuz blockade in return for the US lifting its port blockade and some sanctions, with nuclear talks after; the US wants nuclear limits first. Qatar mediates; Trump's advisers are reported split. Israel's Eisenkot: no basis for a new attack until a new government is formed. **No deal; blockade stays.**
- **Attacks `[E]`:** Iran struck Bahrain (IRGC claims two US bases; fire at a Sitra industrial plant, 21–22 Nov); two tankers hit near Hormuz (Iran: mines); Saudi Arabia intercepted four Houthi drones at Ras Tanura (550 kb/d refinery and export hub, 25 Nov); a Houthi strike on the **Jazan refinery** temporarily disrupted operations and killed a worker (26 Nov); a projectile exploded near a tanker 93 km west of Dubai (26 Nov); two Italians died of injuries from an Iranian attack in Kuwait. **No lasting production or export loss reported.**
- **Flows `[E]`:**

  | Source | Scope | Value | Period |
  |---|---|---|---|
  | Kpler (The National, 27 Nov) | Hormuz clearance, excl. Iran | **9.25 mb/d**, 54% of 17.14 | 7 days to 24 Nov |
  | Kpler (hormuz.now) | Crude and products: 5.66 through the strait + 2.60 ship-to-ship in the Gulf of Oman | 8.26, 48% | 7 days to 11 Nov |
  | Kpler (The National, 10 Nov) | Hormuz oil, excl. Iran | 7.82 | 7 days to 8 Nov |
  | IEA OMR (13 Nov) | Gulf oil exports excl. Oman / crude | 18.4 (−26%) / 15.0 (82% of pre-war) | October |
  | Bloomberg tankers | Crude exports Saudi + UAE + Iraq + Kuwait | 15.53 (+10%) | October |
  | IMF PortWatch (AIS) | Yanbu / Fujairah exports vs normal | 2% / 95% | to 20 Nov (dark ships uncounted) |

- **ME crude incl. bypass (Bull < 13, Base ≥ 15):** IEA 15.0 and Bloomberg 15.5 for October: **Base met**; Kpler weekly Hormuz rising (7.8 → 9.3).
- **Saudi Arabia and OPEC `[E]`:** Saudi October crude 9.2 mb/d (+0.97, from a 36-year low in August); OPEC October crude 22.8 mb/d (+0.93, 8-month high).
- **OPEC+ `[E]`:** the 1 Nov meeting held December targets. **29 Nov** (online, full ministerial): three delegates say the group agreed in principle to keep Q1-27 targets unchanged (Reuters, 27 Nov). Iraq rejects the commissioned capacity assessment (~4.9 mb/d) and claims 5.2 (current target 4.431); Kazakhstan also disputes; Iraq has threatened to leave before. The **UAE left OPEC and OPEC+ on 1 May 2026** and pumped > 4 mb/d in October. Analysts see a 2027 surplus of 2–3.8 mb/d.
- **Russia `[E]`:** refinery strikes push crude to export (crude-bearish); Ust-Luga and Black Sea loadings not re-read `[?]`. Abu Dhabi talks (10 Nov) produced no settlement.
- **US `[E]`:** crude output a record 14.065 mb/d (week to 20 Nov); oil rigs 470, an 18-month high (Baker Hughes); SPR ~282.6 mb, no refill funding.
- **For BBB `[A]`:** barrels to market rose a little (Hormuz, Saudi, US), and attacks rose too. Neither moves the Brent path; the Bull tail is closer.

### Demand

- **IEA (13 Nov) `[E]`:** 2026 demand 102.29 mb/d (−0.09 vs October); 2027 growth +2.0 mb/d, unchanged (below the 0.5 trigger). **EIA (10 Nov):** 102.4 (2026) and 104.4 (2027). OPEC MOMR (11 Nov) not read `[?]`.
- **Macro:** a December Fed hike is being weighed (The National, 27 Nov) after a hot October CPI — a Bear demand tail.
- **Price effect:** Brent $89–97 and diesel ~$155–190/bbl in November still destroy some demand, less than in October.

### Inventories

- **US `[E]`:** EIA week to 20 Nov: crude +1.1 mb (3.0% below the 5-year average), gasoline +1.7 (+2.2%), distillate +0.7 (**−7.7%**, from −13% at end-October), Cushing −0.5. Distillate stocks 104.9 mb (99.3 on 30 Oct); refinery utilisation 95.7%, the highest for mid-November since 1998 (secondary). The week to 27 Nov is delayed by Thanksgiving `[?]`.
- **Global `[E]`:** IEA: the market swings to a ~2 mb/d surplus in Q4-26, the first since the war began. Vortexa floating storage (stationary ≥ 7 days) 79.3 mb, −5.5% w/w (20 Nov).
- **ARA, Singapore, China:** no new data `[?]`.
- **Reading `[A]`:** crude stocks low but building slowly; distillate stocks rebuilding fast in the US: consistent with a lower crack and an unchanged Brent path.

### Refining and distillate supply (incl. regional balances in mb/d)

- **Russia (refining trigger, fired again) `[E]`:** 15 refineries hit in November, > 3.6 mb/d nameplate, over half of capacity (Bloomberg); runs **2.6–2.7 mb/d** on 23 Nov, half of 30 Oct and the lowest in more than 20 years (Rystad); two more Samara facilities hit 25 Nov. Earlier strikes were repaired in 2–6 weeks; repeat strikes now outpace repairs.
- **Barrels `[A]`:** ~2.5 mb/d less crude run → ~0.9–1.0 mb/d less diesel output and ~2 mb/d more crude available for export. Russian November diesel exports (plan 2.15 Mt) not verified `[?]`; the Bear product signpost (> 0.6 mb/d exports) is very unlikely crossed.
- **Gulf:** Jazan refinery briefly disrupted (26 Nov); Ras Tanura drones intercepted. Gulf product exports still well below pre-war (IEA October totals above).
- **US:** runs 95.7%; distillate builds. **China:** no new quota data `[?]`.
- **Freight and price effects** (rates in [[oil-shipping-bbb]]): **Brent–WTI** front 12.36 on 27 Nov (BZ F27 − CL F27, F27 squeezed at expiry; G27 pair 8.88; Dec-26 mapping 7.76); 2027 strip **4.5**. The 2027 Base 6.0 is kept (gap 1.5 < $3). No freight-cost or Murban–Dubai re-read `[?]`.
- **Regional balance:** Europe imports ~1.5 mb/d of diesel (about half from the US); the US–Europe crack gap of $5–11 keeps the transatlantic arbitrage open.

### Forward curve (M1−M4, classification, long end, Dated–futures spread)

- **Brent M1−M4 (27 Nov) `[F]`:** F27 95.44 − J27 85.94 = **+9.5** on the expiring contract (F27 − G27 +4.6, an expiry squeeze); on the roll, G27 90.84 − K27 84.31 = **+6.5 → Clearly tight** (18 Nov +7.3). M1−M12 (G27 − Z27) +13.8. With US crude building slowly: "backwardation, inventories building: normalisation may be under way".
- **Long end (Barchart `CB*0`, 99 months to H35, 27 Nov settlements) `[F]`:** Dec-27 77.02 · Dec-28 72.08 · Dec-29 70.20 · Dec-30 68.83 · Dec-31 67.51 · Dec-34 63.82. Dec–Dec: +4.94 / +1.88 / +1.37.
- **Overlap check `[F]`:** Barchart CB equals Yahoo BZ for every month both carry (F27–H28, M28, Z28, Z29, F30, M30, Z30); Yahoo's "stale" flags on F28–H28 and Z29 were old last-trade times on current settlements. Barchart HO equals Yahoo HO for X27–G28 and Z28.
- **WTI (Yahoo, 27 Nov):** F27 83.08 · M27 77.36 · Z27 72.08 · Z28 67.80 · Z29 65.42 · Z30 63.13.
- **Dated–futures** (EIA Brent spot, FRED `DCOILBRENTEU`, minus the front future) `[F]`: 20 Nov 92.76 − 92.57 = +0.2; 23 Nov 91.20 − 89.37 = +1.8; **24 Nov 91.80 − 91.40 = +0.4** (FRED updated 25 Nov). The physical premium is gone; the Bull signpost (> $30) is far.
- **USD and NOK `[F, Norges Bank, 27 Nov]`:** USD/NOK 9.7518 (9.4663 on 10 Nov); EUR/USD 1.0957 (1.1214): a firmer dollar.

### Balance check (implied stock change per scenario and year vs IEA/EIA)

| mb/d, + = build | 2026 | 2027 | 2028 | 2029 | Comment |
|---|---|---|---|---|---|
| IEA (Nov) | Q4 ~+2.0 | larger surplus `[?]` | — | — | 2026 supply +0.92 vs October; demand 102.29 `[E]` |
| EIA (Nov) | −0.7 | **+4.0** | — | — | Supply 101.7 / 108.4, demand 102.4 / 104.4; 1H27 +3.5 `[E]` |
| Analysts (late Nov) | — | +2 to +3.8 | — | — | Pre-OPEC+ coverage `[E]` |
| Base | ~−1.5 | **+1.5 to +2.5** | +0.5 to +1.0 | 0 to +0.5 | ME ex-Iran back by mid-2027; about half the surplus goes to strategic refill and risk stocks; stocks normal by end-2028 `[A]` |
| Bear | — | +4 to +5 | +1.5 to +2.5 | ~0 | Stocks rebuilt in 2027 → contango; OPEC+ cuts in 2029 `[A]` |
| Bull | — | −1 to 0 | −0.5 to +0.5 | +0.5 | Low stocks force price rationing `[A]` |

- **Reading `[A]`:** the Base build (~180 mb more in 2027 than the EIA's restocking-absorbed path implies) still leaves end-2027 stocks below pre-war, so a backwardated path above Bear holds. The IEA's Q4-26 swing to surplus fits the falling Dated premium.

## Signposts and monitoring

| Signpost | Threshold (Bear / Bull) | Now (27 Nov) | Direction |
|---|---|---|---|
| Hormuz oil (Kpler 7d) | Bear ≥ 13 · Bull < 8 for two weeks | 9.25 (to 24 Nov); 8.26 (to 11 Nov); 7.82 (to 8 Nov) | Rising; away from Bull |
| ME crude incl. bypass | Bull < 13 · Base ≥ 15 | IEA 15.0, Bloomberg 15.5 (October) | Base |
| East–West / Yanbu | Bull if down · Base ≥ 5 | Struck 9 Nov, "unaffected" (ministry); no throughput figure; AIS 2% | Unconfirmed |
| Saudi facilities | Bull: hit with lasting loss | Jazan refinery disrupted briefly (26 Nov); Ras Tanura drones intercepted (25 Nov) | Not crossed; closer |
| Tanker attacks / shuttle | Bull: system fails | Two tankers hit near Hormuz (~22 Nov); projectile near a tanker off Dubai (26 Nov) | Not crossed; attacks continue |
| Iran–USA | Bear: ceasefire > 60 d · Bull: strikes with retaliation on energy | Talks via Qatar; blockade stays; Trump leans to strikes after New Year | Bull closer |
| US Congress | Bear support: war funding cut | Democratic Congress seated 3 Jan; stopgap 11 Dec | Unchanged |
| Russia–Ukraine | Bear enabler: settlement with sanctions relief | No settlement; refinery strikes escalate | Away from Bear |
| ME product exports (IEA) | Bear > 3.3 · Base ~2.6 by mid-2027 | Gulf oil exports 18.4 (October, total) | Base |
| China product exports | Bull: quota < 2 Mt/month | No new data | Base |
| Russian diesel exports | Bear: > 0.6 mb/d | Runs halved; November exports not verified | Away from Bear |
| Russian refining | Bull crack: outage lasts or spreads | Runs 2.6–2.7 mb/d (half of 30 Oct) | Spread; crack fell anyway |
| Brent M1−M4 | Bear < $2 (regime change < $5 for two weeks) | +6.5 (G27 − K27); +9.5 on expiring F27 | Clearly tight |
| Dated–futures (EIA proxy) | Bull > $30 sustained | +0.4 (24 Nov) | Away from Bull |
| ULSD−Brent crack (front) | Bull > $100 · Base < $65 by mid-2027 | 60.6 (27 Nov) | Below the Base marker already |
| Gas-to-oil switching | Bull crack: gasoil/TTF < 1.0 | Q1-27 0.99; Dec 1.03; Cal-27 1.15 | Touched |
| EU gas storage | Gas Bull < 15% on 1 Apr · Bear > 35% | ~69% (21–23 Nov) vs ~89% 5-year average | Toward Bull |
| Qatar LNG | Gas Bear: force majeure lifted, Ras Laffan > 4 calls/day | Force majeure to end-December; 1.4 calls/day | Base |
| TTF Cal-28 | Gas Bear < €30 · Bull > €45 | 37.36 | Base |
| Brent 2027 strip vs Base | Full update if > $5 from Base for a week; Dec-27 Bear odds > 50%; Dec-27 vol ±10 pp | 80.7 vs 80; 35%; 36% | At Base |
| Brent front 15% trigger | G27 ≤ 77.2 or ≥ 104.5 to 28 Dec | 90.84 | Armed |
| Dec-27 15% trigger | ≤ 65.5 or ≥ 88.6 to 28 Dec | 77.02 | Armed |
| Brent–WTI (same month) | Stress > $12 | 12.36 on the expiring F27; 8.88 on G27 | Touched at expiry, not sustained |
| OPEC+ 2027 quotas | Bear: market-share quotas | Meets 29 Nov; hold of Q1-27 expected | Open, 29 Nov |

**Watch before the next update:**
- **OPEC+ (29 Nov):** the rule in the Interface; Iraq's quota and exit threat.
- **Iran–USA:** a signed deal and reopening steps (Bear), or strikes with retaliation on Gulf energy (Bull) — Trump's post-New-Year window.
- **Products:** US and ARA distillate stocks; Russian refinery repairs vs new strikes; Russian diesel exports after the jet ban ends (30 Nov).
- **Gas:** EU storage draw in December; Qatar force majeure (end-December); the 1 Jan EU Russian-LNG ban; Cal-28 vs €30 / €45.
- **Agencies:** EIA STEO (8 Dec), OPEC MOMR and IEA OMR (~10–11 Dec): a demand revision > 0.5 mb/d means a full update.

**Dated events:** OPEC+ (29 Nov); BZ F27 and HO Z26 expiry, end of the Russian jet export ban (30 Nov); EIA STEO (8 Dec); OPEC MOMR and IEA OMR (~10–11 Dec, approx); US stopgap expiry (11 Dec); front ±15% window (28 Dec); Qatar LNG force majeure ends (31 Dec); EU ban on Russian LNG under long-term contracts (1 Jan 2027) `[E]`; new Congress (3 Jan); Trump's post-New-Year strike window (January, approx); EU storage end-winter reading (1 Apr 2027).

## Change log

- **28 Nov 2026 — full update (skill 2026-11-26.1, weekly run; pre-OPEC+), BBB changed:** diesel crack Base 2027 64 → 58 (quarters 71/64/63/58 → 64/59/56/53), 2028 48 → 41; jet 54 → 48, 40 → 33; stubs Brent 97.1 → 98.0, crack 85.1 → 77.5, Brent–WTI 7.0 → 8.8; **TTF gas path added** (Base 64 / 37 / 28, mid-cycle 26; Bear 45 / 26 / 21 (20); Bull 100 / 60 / 40 (32)). Brent paths, mid-cycle and weights kept. Changed yes; affects var, shipping.
- **18 Nov 2026 — futures update (skill 2026-11-18.2), BBB changed:** Base Brent 2027 84 → 80 (quarters 85/82/77/76), 2028 77 → 73; crack 2027 70 → 64, jet 60 → 54; options odds introduced. Affects none.
- **11 Nov 2026 — full update (skill 2026-10-24.4), BBB changed:** Base Brent 2027 88 → 84 (physical premium gone, faster recovery outside Iran); stub 104.3 → 97.1, crack 88.1 → 85.1, Brent–WTI 8.0 → 7.0. Affects none.

## Appendix: sources

| Source | Content | Observed / published |
|---|---|---|
| Barchart futures grids (in-app browser, shadow-DOM read; cookie banner denied; no sign-in): ICE Brent `CB*0` (99 months to H35), NYMEX ULSD `HO*0` (X27–F30), ICE gasoil `LF*0` (Z26–Z33), EEX TTF month `GHM` (F27–V33) and year `GHY` (Cal-27–Cal-32), EEX European gas overview (TTF Q1-27, Summer-27; THE, PEG, PVB), ICE UK NBP `NFF27`, ICE Endex `TGF27` | Settlements for the curves, gas and gasoil | 27 Nov settlements / read 28 Nov |
| Barchart ICE Brent options `CBM27`, `CBZ27`, `CBZ28` (merged view); `futures.py --chains`; file `references/data/chains_20261128.txt` | Vols, smile, percentiles, implied odds | 27 Nov / read 28 Nov |
| Yahoo connector and `futures.py` (BZ, CL, HO, NG months; `BZ=F`, `CL=F`, `HO=F`, `TTF=F`, `^OVX`; BNO and USO options) | Daily front settlements 9–27 Nov, WTI strip, stub, HH strip, ETF vols | 27 Nov / retrieved 28 Nov ~10:20 UTC |
| FRED `DCOILBRENTEU` | Dated proxy to 24 Nov (updated 25 Nov) | 24 Nov |
| Norges Bank `get_exchange_rate` EUR, USD, GBP | EURNOK 10.685, USDNOK 9.7518, GBPNOK 12.7958 → EUR/USD 1.0957, GBP/EUR 1.1976 | 27 Nov fixings |
| Barchart (R. Asplund), "Crude Prices Push Higher…" (25 Nov) and "Crude Prices Retreat on Possible Increase in OPEC Crude Output" (27 Nov) | Iraq capacity claim; Jazan, Ras Tanura; Russian refining (Bloomberg 15 refineries, Rystad runs); IEA OMR 13 Nov figures and Gulf exports; Bloomberg Gulf crude exports; Saudi and OPEC output; Vortexa floating storage; EIA week to 20 Nov; Baker Hughes | 25 and 27 Nov |
| The National (27 Nov) | Brent 95.44 settle (96.57 on 26 Nov); Kpler 9.25 mb/d to 24 Nov; Jazan, Kuwait; OPEC+ hold expected | 27–28 Nov |
| hormuz.now (page of 28 Nov) | Kpler 8.26 to 11 Nov (split); IEA OMR Gulf exports; bypass capacities; IMF PortWatch AIS; LNG: Ras Laffan calls 29%; Qatar force majeure | Data to 11–22 Nov |
| Search summaries: Iran International, Breitbart (Fox), Arabian Business, HNGN, Gulf News, Terminair | Trump strikes after New Year; blockade runners; Iran's proposal; Bahrain strikes; tankers hit | 22–23 Nov |
| Search summaries: qz.com, Forbes, Reuters via Startup Fortune and others | Iraq 5.2 vs ~4.9 mb/d; Q1-27 hold in principle; UAE exit 1 May 2026; 2027 surplus 2–3.8 mb/d | 24–27 Nov |
| IndexBox (18 Nov); search summaries (FinScans 23 Nov, Energy Flux, EnergyRiskIQ) | TTF path in November; AGSI+ 70.15% on 17 Nov (81.89% a year ago); ~69% on 21–23 Nov vs ~89% 5-year average; Qatar force majeure; Visund outage; World Bank TTF $28.50 vs Japan LNG $16.59 (October); IEA storage stress case | 17–27 Nov |
| Search summaries (diesel): Energy News Beat, Kalkine, thetrading.tools and others (aggregators) | US diesel crack slide; US runs 95.7%, distillate 104.9 mb; London gasoil −9% in a week; IEA Q1-27 gasoil surplus 0.46 mb/d (secondary, unverified) | 19–27 Nov |
| EIA STEO (10 Nov), carried | Brent $86 (2027), balances, retail diesel | 10 Nov |
| Sources carried from 11 and 18 Nov (details in git) | Historical crack band; Platts jet regrade (16 Oct); pre-war decomposition base | Oct–Nov |

**Raw settlements 27 Nov `[F]`:**
- **Brent (Barchart CB = Yahoo BZ):** F27 95.44 · G27 90.84 · H27 88.05 · J27 85.94 · K27 84.31 · M27 82.95 · N27 81.73 · Q27 80.61 · U27 79.58 · V27 78.64 · X27 77.79 · Z27 77.02 · F28 76.31 · G28 75.66 · H28 75.09 · J28 74.60 · K28 74.18 · M28 73.81 · N28 73.47 · Q28 73.15 · U28 72.85 · V28 72.56 · X28 72.30 · Z28 72.08 · F29 71.86 · G29 71.66 · H29 71.52 · J29 71.39 · K29 71.26 · M29 71.13 · N29 70.98 · Q29 70.82 · U29 70.65 · V29 70.49 · X29 70.34 · Z29 70.20 · F30 70.09 · G30 69.97 · Z30 68.83 · Z31 67.51 · Z32 66.23 · Z33 64.84 · Z34 63.82 · H35 63.61.
- **Brent front daily (BZ F27):** 9 Nov 92.57 · 10 Nov 91.49 · 11 Nov 92.76 · 12 Nov 95.82 · 13 Nov 95.84 · 16 Nov 92.44 · 17 Nov 93.14 · 18 Nov 91.95 · 19 Nov 91.98 · 20 Nov 92.57 · 23 Nov 89.37 · 24 Nov 91.40 · 25 Nov 94.61 · 26 Nov 96.57 (ICE) · 27 Nov 95.44 (2–6 Nov in git).
- **ULSD ($/gal; Yahoo to V27, Barchart from X27):** Z26 3.7145 · F27 3.6752 · G27 3.6312 · H27 3.5658 · J27 3.4813 · K27 3.4041 · M27 3.3364 · N27 3.2893 · Q27 3.2487 · U27 3.2140 · V27 3.1797 · X27 3.1344 · Z27 3.0779 · F28 3.0214 · G28 2.9641 · H28 2.9048 · J28 2.8310 · K28 2.7769 · M28 2.7255 · N28 2.6853 · Q28 2.6503 · U28 2.6334 · V28 2.6252 · X28 2.6164 · Z28 2.6024 · F29 2.5767 · G29 2.5737 · H29 2.5653 · J29 2.5481 · K29 2.5365 · M29 2.5308 · N29 2.5326 · Q29 2.5354 · U29 2.5143 · V29 2.5158 · X29 2.5141 · Z29 2.4994 · F30 2.5063. Open interest: Z28 1,847; F29 83; G29–X29 0–1; Z29 64.
- **ULSD front daily (HO Z26):** 10 Nov 4.1309 · 11 Nov 4.2113 · 12 Nov 4.2865 · 13 Nov 4.2585 · 16 Nov 4.0818 · 17 Nov 4.0475 · 18 Nov 3.9723 · 19 Nov 3.9514 · 20 Nov 3.9216 · 23 Nov 3.6975 · 24 Nov 3.7030 · 25 Nov 3.7025 · 27 Nov 3.7145.
- **WTI front (Yahoo `CL=F`):** 2–27 Nov 96.46 · 96.09 · 88.12 · 90.52 · 90.83 · 86.85 · 86.04 · 86.53 · 88.74 · 88.56 · 85.72 · 86.01 · 83.26 · 83.21 · 83.98 · 80.17 · 82.05 · 83.68 · 83.08. Strip: F27 83.08 · G27 81.96 · H27 80.81 · J27 79.62 · K27 78.42 · M27 77.36 · N27 76.31 · Q27 75.33 · U27 74.42 · V27 73.56 · X27 72.78 · Z27 72.08 · F28 71.44.
- **ICE gasoil ($/t):** Z26 1,148.00 · F27 1,113.00 · G27 1,086.50 · H27 1,058.00 · J27 1,025.75 · K27 998.50 · M27 974.00 · N27 954.00 · Q27 937.00 · U27 922.50 · V27 909.50 · X27 893.50 · Z27 876.25 · F28 862.50 · G28 849.75 · H28 836.25 · J28 820.75 · K28 807.25 · M28 794.00 · N28 783.25 · Q28 774.25 · U28 768.75 · V28 765.75 · X28 761.00 · Z28 755.25 · F29 751.75 · G29 749.25.
- **EEX TTF months (€/MWh):** F27 82.947 · G27 82.376 · H27 79.571 · J27 65.936 · K27 60.475 · M27 58.763 · N27 57.266 · Q27 56.699 · U27 56.105 · V27 54.932 · X27 54.674 · Z27 54.493 · F28 53.031 · G28 51.289 · H28 49.825 · J28 36.840 · K28 33.104 · M28 32.186 · N28 31.602 · Q28 31.736 · U28 31.689 · V28 32.294 · X28 32.380 · Z28 32.764 · F29 32.687 · G29 32.609 · H29 32.161 · J29 29.144 · K29 25.755 · M29 24.976 · N29 25.167 · Q29 25.438 · U29 25.892 · V29 26.560 · X29 26.715 · Z29 27.069. Years: Cal-27 63.583 (last) · Cal-28 37.362 · Cal-29 27.821 · Cal-30 25.400 · Cal-31 25.200 · Cal-32 24.742. Q1-27 81.607; Summer-27 59.191.
- **TTF front (Yahoo `TTF=F`):** October average 86.79 (22 days, 73.94 on 1 Oct → 103.94 on 30 Oct); November 2–25 Nov 94.86 … 87.30 (18 days), Dec-26 87.55 (26 Nov).
- **Henry Hub (NYMEX, $/MMBtu):** F27 3.491 · Z27 3.900 · Z28 4.242 · Z29 4.169 (stale since 13 Nov) · Z30 4.207 (thin).
- **Dated proxy (FRED, EIA spot):** 16 Nov 92.90 · 17 Nov 92.94 · 18 Nov 92.88 · 19 Nov 95.17 · 20 Nov 92.76 · 23 Nov 91.20 · 24 Nov 91.80.
- **Derived (front mapping):** Brent 2027 80.72 (Q 86.10 / 81.76 / 78.67 / 76.33), 2028 73.13, 2029 70.74. ULSD crack 2027 57.83 (Q 63.40 / 58.65 / 56.32 / 52.94), 2028 40.94, 2029 35.57. Gasoil crack 2027 47.90, 2028 (Jan–Nov) 33.09. Brent–WTI 2027 4.54. November averages: Brent 94.90, crack 76.22, Brent–WTI 8.17, TTF 87.33.
