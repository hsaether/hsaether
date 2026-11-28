# Nordic HY Market BBB — 28 November 2026 (weekly run; market NIBOR path re-marked; credit values of 5 Nov)

**Status:** Final · weekly update **Sat 28 Nov 2026** (Steps 0–12) · skill `hy-market-bbb` revision **2026-11-18.2**, `iaf-valuation` **2026-11-27.1** · **HY Market BBB changed: Base NIBOR 2028–29 to the market path** (4.78 / 4.58 → 4.49 / 4.31); spreads, defaults, LGD, GDP, scenarios and E / R re-tested and kept (credit values of 5 Nov; no November anchor yet) · as of **28 Nov 2026** (rates 26–27 Nov; Stamdata to 27 Nov) · **stale after 17 Dec 2026** (MPR 4/26; earlier on the triggers below).

## Interface (values other documents read)

As of **28 Nov 2026** (NIBOR and policy Base 2028–29 and Base returns set 28 Nov on the market path; credit values of 5 Nov, re-tested 28 Nov). Cells Bear / **Base** / Bull; one value = Base or common to all scenarios. Window = stub Q4-26 + 2027–2029 (T = 3.24 years from 1 Oct 2026). Returns in NOK, hedged, before fees. 25/50/25 is a labelled convention, never a probability. Ranges and method: "Paths: basis and ranges". Tags: `[F]` fact · `[E]` external forecast or secondary · `[A]` own assumption · `[?]` unknown.

**Turn calls (28 Nov 2026; Leading view, Step 4b; probabilities are our own estimates, not the 25/50/25 convention). No credit or GDP call met the rule (≥ 2 families, ≥ 60%): credit Base and GDP kept; the NIBOR path follows the market.**

| Row | Call vs Base | Prob. | Families | Base moved? | Market vs Base | Reversal / confirmation (date) |
|---|---|---|---|---|---|---|
| Nordic spread 2027 (Base 490) | Wider, ~+50 bp | 50% | L2 −1 (US HY OAS 343 → 377 bp, Euro HY 337 → 359 bp, CCC OAS 13.29 → 14.17%, 17 → 26 Nov; Fondsfinans High Yield B +0.26% in November to 26 Nov, about half its carry) · **L4 −1 (new: ~13 distress issuers in November; Norse bankruptcy; EHAB debt-to-equity vote)** · L1 0 (window open: six new bond terms and six calls in 6–27 Nov; Pearl closed USD 500m; new issues "mid-to-high 500s") · against: DNB Carnegie's October widening came from 14 of 339 bonds; Euro HY OAS flat over the month (359 → 359) | No (watch: second family gained, probability below 60%) | ~At Base (DNB Carnegie 492 at end-Oct) | November anchor (~4 Dec): ≥ 540 bp confirms (and tests the 550 Bear signpost); ≤ 460 reverses |
| Energy rows (E&P, Oil Service) 2027–28 | Flat (no energy call) | 60% | L6 0 (Oil BBB 28 Nov: Brent Base 80 / 73 / 72, mid-cycle 70 kept; rig 28 Nov: drillship MCU 2027 91 → 93%, rates kept; supply 28 Nov kept) · L5 0 | No | — | OPEC+ (29 Nov) or an oil turn call |
| FTD market 2027 (Base 3.0%) | Higher, toward 4% | 50% | L4 −1 (~13 distress issuers in November vs ~8 in October) · L2 −1 (CCC +90 bp in November) · L3 −1 (mainland Q3 +0.1%) · against: the 2026 replica is ≥ 1.65% of the market by 27 Nov and the pace since 1 Sep ~1.8% a year, below Base; the size is short of the 1.0 pp minimum | No (watch) | — | > 10 distress issuers a month for 3 months (Bear signpost; November is the first); EHAB vote 7 Dec |
| NIBOR path (Base = market path) | Market path applied: 2028 4.78 → **4.49**, 2029 4.58 → **4.31**; 2027 gap +0.06, kept 4.79 | — | NOK swaps vs 6M NIBOR (27 Nov: 1Y 4.97, 2Y 4.77, 3Y 4.63, 4Y 4.51) and the government curve (26 Nov) fell 15–25 bp since 18 Nov, with US 2Y −19 bp and weak Q3 GDP · no turn call holds Base away (CPI-ATE 2.7% on path; I-44 110.7, krone weaker) | **Yes** | Market = Base | MPR 4/26 (17 Dec): read against the market path |
| Norway mainland GDP 2027 (Base 1.0%; new) | Lower, ~0.7% | 45% | L3 −1 (Q3 +0.1% q/q vs Norges Bank's 0.3; Q2 revised 0.3 → 0.1; August −0.4% m/m; mainland investment −1.8%) · L5 −1 (market rate path −0.3 pp in 2028–29) · against: household consumption +1.5% q/q, registered unemployment 2.0% | No (watch; −0.3 pp is short of the 0.5 pp minimum) | — | MPR 4/26 GDP path (17 Dec); Q4 accounts (Feb 2027) |
| Swedish real estate (secondary) | Weaker | 50% | L3 −1 (Riksbank 2.00%, more hikes signalled) · L4 −1 (Point Properties' third extension "to avoid bankruptcy") · L1 +1 (new bonds from CA Fastigheter, Compactor, FastPartner; Holmström partial redemption) | No (watch) | — | Riksbank MPR (16 Dec); Q4 property values |

- **Scorecard:** the five calls of 18 Nov stay open (no anchor print, no NT figure); the GDP call opened 28 Nov; hit rate n/a.
- **For fund analyses:** NIBOR 2028–29 moved (total returns −0.3 pp a year); excess returns, R and the E / R reference 0.254 are unchanged, so no E / R verdict moves. The watch calls lean to the Bear side; fund verdicts read "Base kept, risks leaning Bear" until the November anchor.

**Rates and macro** (annual averages, %)

| Series Bear / Base / Bull | Stub Q4-26 | 2027 | 2028 | 2029 | Mid-cycle |
|---|---|---|---|---|---|
| Policy rate, annual avg (%) | 4.51 / 4.51 / 4.51 | 3.96 / **4.55** / 4.42 | 3.25 / **4.24** / 3.90 | 3.25 / **4.06** / 3.40 | 3.0 / 3.2 / 3.2 |
| 3M NIBOR, annual avg (%) | 4.80 / 4.80 / 4.80 | 4.21 / **4.79** / 4.65 | 3.55 / **4.49** / 4.15 | 3.50 / **4.31** / 3.65 | 3.25 / 3.45 / 3.45 |
| Norway mainland GDP growth (%) | 0.9 / 0.9 / 0.9 (2026) | −0.5 / **1.0** / 1.5 | 0.5 / **1.0** / 1.8 | 1.5 / **1.3** / 1.8 | 1.3 |
| Sweden GDP growth (%) | 2.8 / 2.8 / 2.8 (2026) | 0.0 / **2.4** / 2.8 | 1.0 / **1.3** / 2.0 | 2.0 / **1.6** / 1.8 | 1.5 |
| Norway unemployment, registered NAV (%) | 2.1 / 2.1 / 2.1 | 2.6 / **2.3** / 2.1 | 3.0 / **2.4** / 2.2 | 2.9 / **2.4** / 2.3 | 2.4 |
| Sweden unemployment, LFS (%) | 8.6 / 8.6 / 8.6 | 9.2 / **8.1** / 7.9 | 9.4 / **7.6** / 7.4 | 8.9 / **7.4** / 7.2 | 7.5 |
| Fiscal (Base only): SOBU % of mainland trend GDP / withdrawal % of GPFG / budget indicator (pp) | 12.7 / 2.7 / +1.1 (2026) | 12.6 / 2.7 / 0.0 | `[?]` (next budget Oct 2027) | `[?]` | — |
| **Market NIBOR path (= Base where the gap ≥ 25 bp)**: NOK swaps vs 6M NIBOR (27 Nov) less 0.10 basis `[A]` / government forwards (26 Nov) + 0.28 `[A]` | — | 4.83 / 4.86 | 4.45 / 4.53 | 4.23 / 4.39 | — |
| Norges Bank MPR 3/26 path (reference; MPR 4/26 on 17 Dec) | — | 4.79 | 4.39 | 3.86 | — |

**Credit and return** (FTD, LGD and EL in % a year; returns in %)

| Row Bear / Base / Bull | Stub Q4-26 | 2027 | 2028 | 2029 | Window (ann.) | Mid-cycle |
|---|---|---|---|---|---|---|
| Nordic HY spread, annual avg (bp) | 490 / 490 / 490 | 680 / **490** / 440 | 720 / **490** / 400 | 570 / **495** / 410 | — | 575 / 500 / 450 |
| Nordic HY spread, year-end (bp) | 490 / 490 / 490 | 850 / **490** / 390 | 650 / **495** / 400 | 520 / **500** / 420 | — | — |
| FTD rate Nordic HY (%) | 3.0 / 3.0 / 3.0 | 5.6 / **3.0** / 2.3 | 8.6 / **3.5** / 2.2 | 6.6 / **3.5** / 2.3 | — | 5.5 / 4.0 / 3.0 |
| FTD O&G E&P (%) | 3.0 / 3.0 / 3.0 | 8.0 / **3.0** / 2.5 | 15.0 / **3.5** / 3.0 | 12.0 / **4.0** / 3.0 | — | 9.0 / 5.0 / 4.0 |
| FTD Oil Service (%) | 1.5 / 1.5 / 1.5 | 4.0 / **1.5** / 1.0 | 12.0 / **1.5** / 1.0 | 10.0 / **1.5** / 1.0 | — | 7.0 / 3.0 / 2.0 |
| FTD Shipping (%) | 1.5 / 1.5 / 1.5 | 3.0 / **1.5** / 1.0 | 7.0 / **2.5** / 1.5 | 6.0 / **3.5** / 2.0 | — | 5.0 / 3.0 / 2.0 |
| FTD Real Estate (%) | 2.5 / 2.5 / 2.5 | 5.0 / **2.5** / 1.5 | 6.0 / **2.5** / 1.5 | 4.0 / **2.5** / 1.5 | — | 4.0 / 2.5 / 1.5 |
| FTD Other non-energy (secondary, %) | — | 6 / **3.5** / 2.8 | 8 / **4.0** / 2.5 | 6 / **3.75** / 2.5 | — | — / 4.5 / — |
| LGD Nordic HY (%) | 55 / 55 / 55 | 65 / **55** / 50 | 65 / **55** / 50 | 65 / **55** / 50 | — | 60 / 55 / 50 |
| Expected loss Nordic HY (% p.a.) | 1.65 / 1.65 / 1.65 | 3.64 / **1.65** / 1.15 | 5.59 / **1.93** / 1.10 | 4.29 / **1.93** / 1.15 | — | 3.3 / 2.2 / 1.5 |
| Nordic HY total return | 1.1 / 1.1 / 1.1 | −0.4 / **8.0** / 10.7 | 10.8 / **7.3** / 7.1 | 8.2 / **7.2** / 6.1 | 6.0 / **7.3** / 7.7 | 5.7 / 6.3 / 6.5 |
| Nordic HY excess return over NIBOR | −0.1 / −0.1 / −0.1 | −4.6 / **3.25** / 6.05 | 7.2 / **2.84** / 2.95 | 4.7 / **2.9** / 2.45 | 2.1 / **2.75** / 3.5 | 2.5 / 2.8 / 3.0 |
| Norway HY total return | 1.2 / 1.2 / 1.2 | −1.4 / **8.4** / 11.1 | 11.6 / **7.7** / 7.5 | 8.7 / **7.5** / 6.4 | 6.1 / **7.7** / 8.1 | 5.8 / 6.5 / 6.7 |

**References, scenarios, triggers and signposts**

| Item | Value |
|---|---|
| HY market reference E / R (fund rule) | **0.254** (from 5 Nov) = E **2.15** pp ÷ R **8.47** pp. E = Base window excess 2.75 pp less the 0.6% fee convention; R = Base 2027 (8.04) − Bear 2027 (−0.43). Sensitivity with Bear read as a shock (+420 bp from the start, YE-27 910): R 9.97, E / R 0.216 |
| NIBOR window for E / R | Base **4.55%** (4.72 until 28 Nov): the Base 3M NIBOR path (4.80 stub, 4.79 / 4.49 / 4.31) averaged over the 3.24-year window, stub weighted by its length `[A]`. Base window return 7.3% = NIBOR + 2.75 pp. **E / R 0.254 is unchanged** (excess returns do not depend on the NIBOR path in the return model) |
| Bear macro | Global recession from H1 2027 on top of oil Bear (Brent 65 / 60 / 60): Norway mainland −0.5% (2027), NAV unemployment 3.0% (2028); Sweden GDP 0.0% (2027), unemployment 9.4% (2028); Norges Bank cuts from Q2-27 to 3.50% by Q4-27, 3.25% in 2028–29; new-issue window shut for 2–3 quarters |
| Scenarios (25 / 50 / 25) | **Bear:** oil Bear (durable Iran–USA deal + OPEC+ market-share fight) + recession + global HY repricing; spreads YE-27 850 bp (mid-2027 peak ~900), FTD peak 8.6% (2028). **Base:** market NIBOR path (4.8 / 4.5 / 4.3%); mainland GDP ~1%; oil Base (Brent 80 / 73 / 72); spreads near the 500 bp normal; FTD 3.0–3.5%. **Bull:** soft landing; first Norges Bank cut Q3-27; oil Base; spreads ~390–410 bp; FTD ~2.2% |
| Bear refinancing (IAF; DOF, Scatec) | Add ~300 bp to the issuer's spread and assume no market access for 2–3 quarters in 2027. Nordic Bear spread year-end 850 / 650 / 520 bp (2027–29); Norway ~35 bp wider |
| Norway HY | Spread ≈ Nordic + 35 bp (~525 bp now `[A]`). FTD on Norwegian sector weights: Base 2.9 / 3.3 / 3.35, Bear 5.5 / 9.0 / 7.0 |
| Norges Bank | 4.50%, held 5 Nov ("elevated for a time", ready to hike); next decision and MPR 4/26 on 17 Dec 2026. Base is the market path; the MPR 3/26 path is 0.0 / 0.1 / 0.45 pp below it (2027–29) |
| Riksbank (Swedish issuers) | 2.00% from 11 Nov 2026; further hikes likely over the coming year, ~2.4% by Q3-27 on the Riksbank's own path `[E]` (a reading, not a STIBOR path set here). Sweden HY (secondary, low confidence): Base FTD 3.0%, NOK-hedged return ≈ 7.5 / 7.2 / 7.1% (NIBOR + 440 − 165 bp) |
| New-issue spreads (IAF) | 2025 averages: E&P ~620 bp, Oil Service ~520 bp (Norway), Real Estate ~430 bp. October new issues averaged 589 bp (DNB Carnegie `[E]`); "mid-to-high 500s" in November (HedgeNordic, 12 Nov `[E]`). The secondary market is ~60 bp wider than at end-September |
| Status scale (watchlist; skill Definitions) | Watch · Stressed · Distressed · Vote or standstill · In restructuring. Year-1 status values used: Watch 5% · Stressed 10% · Distressed 20% · Vote or standstill 50% |
| Recalibration triggers (stale earlier than 17 Dec) | The November anchor spread (~4 Dec) ≥ 50 bp from 490 (≤ 440: re-mark Base back toward the lower path; ≥ 540: test the 550 Bear signpost) · OPEC+ (29 Nov) if the oil baseline flags HY · MPR 4/26 (17 Dec) needs a full run: move Base if its path or the market path sits ≥ 0.25 pp from Base in a window year · EHAB vote (7 Dec) adds ~NOK 1.6bn to the 2026 replica if adopted (no row moves on it alone) |
| Signpost states (28 Nov) | No Bear or Bull threshold crossed. Nordic spread 490 bp (30 Oct; Bear > 550 / Bull < 400) · distress notices ~13 issuers in November, the first month above 10 (Bear: > 10 a month for 3 months) · NAV unemployment 2.0% SA (Oct), at the Bull threshold · CPI-ATE 2.7% (Oct), on path · Nordic–Euro gap ~130 bp (490 vs 359) · US HY OAS 377 bp (Bear > 450) · Brent Dec-27 77.0 (27 Nov) vs Bear < 70 |

## Metadata

- **Analysis date:** Sat 28 Nov 2026 (cut-off 18:00 Europe/Oslo): Norges Bank API to 26 Nov (zero
  curve, T-bills, NOWA, FCI), FX 27 Nov; NOK swaps 27 Nov 14:58 London; FRED to 26 Nov; SSB national
  accounts Q3 (26 Nov) and LFS (25 Nov); Stamdata feed to 27 Nov; upstream baselines of 28 Nov.
  Previous baseline 18 Nov (10 days).
- **Status: Final.** Weekly run (Steps 0–12): Base NIBOR 2028–29 moved to the market path; spreads,
  default rates, LGD, GDP, scenarios, weights and mid-cycle values were re-tested and kept (credit
  values of 5 Nov; the November anchor comes ~4 Dec). Known weaknesses: the 2026 default log is
  incomplete for Jan–Aug; the anchor series starts in Aug 2025; watchlist volumes are mostly `[?]`.
- **Skill revisions:** `hy-market-bbb` **2026-11-18.2**; `iaf-valuation` **2026-11-27.1** (time grid
  and scenario convention only). Credit values set 5 Nov under `hy-market-bbb` 2026-10-24.1.
- **Stale after 17 Dec 2026** (MPR 4/26 needs a full run), or earlier on the recalibration triggers
  in the Interface (the November anchor, ~4 Dec).
- **Upstream baselines used** (all read 28 Nov: Final, as of 28 Nov, stale after 28 Dec):

| Baseline | Used for | Reading (28 Nov) |
|---|---|---|
| Oil Market BBB | E&P row; scenario mapping (Bear = oil Bear, Base and Bull = oil Base); stagflation side case = oil Bull | Brent Base 80 / 73 / 72, mid-cycle 70, Bear 65 / 60 / 60 kept; diesel crack cut and TTF path added (no HY row reads them); pre-OPEC+ (29 Nov). It named HY "not affected": agreed |
| Rig Market BBB | Oil Service row (drillers) | Drillship Base $420k, MCU 2027 91 → 93%; all rates and mid-cycles kept (affects none): no row change |
| Supply Market BBB | Oil Service row (OSV, subsea) | Kept unchanged (Petrobras PN 2027–31 confirms Base); NS AHTS 2027 £52k (set 18 Nov): no row change |
| Oil Shipping BBB | Shipping row (tanker part) | Suezmax Base 2028–29 44 / 30 → 39 / 27; other paths kept. Tankers are a minority of Nordic HY shipping: below the 2.0 pp sector minimum |

- **Series used** (skill "Fixed series"): spread "Kredittpåslag Norden / Norge", monthly, Heimdal
  Høyrente reports (provider not named `[?]`; from Aug 2025); **October anchor 490 bp** (30 Oct)
  `[F]`. DNB Carnegie's own index spread, **492 bp at end-October** (+48 bp; 14 of 339 bonds made half
  the rise; new issues 589 bp; DNB note of 3 Nov via search `[E]`), is a cross-check only, never
  mixed in. Monthly index return: DNB Carnegie Nordic HY as quoted by Heimdal and Fondsfinans `[E]`.
  Annual return and FTD: Nordic Trustee 2025 report. Rates: Norges Bank API, NOK swaps and MPR 3/26.
- **Stamdata scan coverage** (stated here only; the issuer and fund files refer to it):
  **market-wide feed 1 Sep–27 Nov 2026** (S8, S17, S25, S33, S42); **held companies** page by page to
  19 Nov and for Norse and Trustly to 26 Nov (`docs/hy-issuers.md`; the 6–27 Nov market-wide page
  adds Norse's bankruptcy notice and EHAB's procedure for held names). August market-wide `[?]`;
  Jan–Jul 2026 from press and later notices only.
- **FX** (Norges Bank): 30 Sep 2026 (holdings prices) USD/NOK 9.6006 · EUR/NOK 10.9015 · SEK/NOK
  0.9621. **27 Nov 2026 (log volumes added 28 Nov): USD/NOK 9.7518 · EUR/NOK 10.685 · SEK/NOK 0.9533
  · I-44 110.74**; earlier entries keep the 5 Nov FX (USD 9.2984, EUR 10.4365, SEK 0.9501).
- **Hedge carry:** 3M NIBOR (Q4-26 ~4.80) − SOFR 3.95 (FRED, 25 Nov) ≈ **+0.85 pp** for USD bonds
  hedged to NOK; − STIBOR 3M ~2.15 `[A]` ≈ **+2.65 pp** for SEK bonds.

## Conclusion

- **HY Market BBB changed on 28 Nov: Base NIBOR 2028–29 moved to the market path** (4.78 / 4.58 →
  4.49 / 4.31; NOK swaps and the government curve fell 15–25 bp since 18 Nov), lowering Base total
  returns by ~0.3 pp a year in 2028–29. Spreads, defaults, LGD, GDP, scenarios and E / R are kept.
- **Base:** Nordic HY earns about **7.3% a year in NOK (2.75 pp over NIBOR) through 2029** (8.0 /
  7.3 / 7.2% in 2027–29). NIBOR holds 4.8% in 2027 and eases to 4.5% and 4.3%, while spreads hold
  near the 5.0% normal. First-time defaults rise from the 2025 low (2.6%) to **3.0–3.5%**: energy
  issuers stay healthy on the upstream baselines; the risk sits in sponsor-backed continental and
  consumer issuers and Swedish finance and real estate.
- **Rates and macro:** Norges Bank held 4.50% on 5 Nov; MPR 4/26 on 17 Dec. **Mainland GDP grew
  0.1% in Q3** (SSB, 26 Nov; Norges Bank projected 0.3%) and Q2 was revised to 0.1%, while household
  consumption rose 1.5%. The 2027 GDP Base (1.0%) is kept: the weaker momentum points to ~0.7%
  (watch call), short of the 0.5 pp minimum. CPI-ATE 2.7% (Oct) is on path.
- **Spreads:** the Nordic anchor is 490 bp (October; DNB Carnegie 492); November prints ~4 Dec.
  Global HY widened again from mid-November (US OAS 343 → 377 bp, Euro 337 → 359, CCC +90 bp), and a
  quality-fund proxy earned about half its carry in November: the spread watch call (wider) has two
  families now but stays at 50%.
- **Defaults:** ~13 distress issuers in November (October ~8), the first month above 10, mostly
  small: Norse Atlantic's airline filed for bankruptcy (~NOK 0.8bn of bonds and facility; held by
  the Heimdal funds), EHAB proposes a debt-to-equity swap of SEK 1.65bn (vote 7 Dec), and North
  Investment Group, Booster and Caybon re-defaulted or restructured. The 2026 replica is ≥ 1.65% of
  the market by 27 Nov; the pace since 1 Sep ~1.8% a year `[A]`, below Base's 3.0%.
- **Row ranking by risk premium (spread − expected loss, Base), strongest → weakest:** (1) **Oil
  Service** ~440 bp (rig and OSV baselines firm through 2029); (2) **O&G E&P** ~430 bp, but 8.3% FTD
  in 2025 (small single-asset issuers); (3) **Other non-energy** ~345 bp, where most 2026 defaults
  are; (4) **Real Estate** ~300 bp (Swedish FTD 3.0% in 2025, but the Riksbank is hiking). Shipping:
  no sector spread `[?]`. Premiums use the 2025 new-issue spreads (NT), not re-marked for October.
- **Main Bear catalyst:** oil Bear (a durable Iran–USA deal plus an OPEC+ market-share fight) with
  a global recession in H1 2027, hitting the 25% energy block and leveraged non-energy issuers at
  once: spreads ~850 bp by end-2027, defaults peak ~8.6% in 2028 (the 2016 analogue), return −0.4%
  in 2027, recovered through carry in 2028–29. Not triggered (oil BBB 28 Nov: no deal, no closer).
- **Main Bull catalyst:** a soft landing: inflation falls faster, Norges Bank cuts from mid-2027,
  oil on its Base path, Nordic spreads towards ~390–400 bp (10.7% in 2027).

## Paths: basis and ranges

**Rates and macro**

- **Base NIBOR = the market path (18 Nov rule, skill 2026-11-18.2)** for 2028–29 (2027 within 25 bp: the
  MPR 3/26 quarters kept); policy Base = NIBOR − 0.25. **Base GDP and unemployment = Norges Bank MPR 3/26**
  (24 Sep 2026) `[E]`: mainland GDP and registered unemployment from the dataset; Sweden from the
  Riksbank MPR (Sep 2026), 2029 extended at potential `[A]`. Norwegian unemployment is registered
  (NAV), the measure Norges Bank projects. MPR 3/26 stays the anchor until MPR 4/26 (17 Dec).
- **SSB Q3 test (26 Nov) `[F]`:** mainland GDP Q1 / Q2 / Q3 2026 +0.3 / +0.1 / +0.1% q/q (were 0.1 /
  0.3 / —; MPR 3/26 had Q3 and Q4 at 0.3); 2025 now 2.0% (MPR 1.7). On SSB's levels, 2026 comes out
  ~1.1% with Q4 at +0.3 `[A]` (point 0.9), but the carry-over into 2027 is only ~0.2 pp, so 2027
  leans to ~0.7% (watch call). Both gaps (+0.2, −0.3) are below the 0.5 pp minimum: GDP kept.
- **Mid-cycle NIBOR:** Norges Bank's model normal rate **3.2%** (raised 0.2 pp in MPR 3/26) + the
  0.25 pp money-market premium = 3.45% `[E/A]`; neutral real rate 0.25–1.75% `[E]`; Bear 3.25% `[A]`.
- Ranges: NIBOR Base ±0.3 pp in 2027 and ±0.5 pp in 2028–29; GDP ±0.7 pp. Denmark and Finland
  (≈ EUR 1bn and 3bn, 6% of the Nordic market) are not assessed.
- **Market path (27 Nov) `[F]`, derived `[A]`:** NOK swaps vs 6M NIBOR (bluegamma, 27 Nov 14:58 London): 1Y 4.97,
  2Y 4.77, 3Y 4.63, 4Y 4.51, 5Y 4.42 (18 Nov: 5.08 / 4.99 / 4.88 / 4.77 / 4.68) → 6M forwards ~4.97 / 4.57 / 4.35 /
  4.15 (Nov-to-Nov), calendar years ~4.93 / 4.55 / 4.33, less a 3M/6M basis of ~0.10 `[A]` = **4.83 / 4.45 / 4.23**.
  Government zero curve (26 Nov: 12M 4.618, 2Y 4.439, 3Y 4.331, 4Y 4.258; 17 Nov 4.702 / 4.606 / 4.524 / 4.468) →
  calendar forwards 4.58 / 4.25 / 4.11 + NIBOR–T-bill ~0.28 `[A]` = **4.86 / 4.53 / 4.39**. The same-day swap route
  (26 Nov) gives 4.86 / 4.53 / 4.28, so the 0.16 gap in 2029 is mostly one more day's fall in swaps. Base = the
  average of the two routes: 4.85 / **4.49 / 4.31**; 2027 (+0.06) stays 4.79. No term premium deducted; at −0.1 /
  −0.2 pp Base 2028–29 would be 4.39 / 4.21 and 4.29 / 4.11, and the window return 7.3 / 7.2% (excess unchanged).

**Credit**

- The stub FTD and EL are annual rates; a quarter carries one quarter of them (EL 0.41%).
- Spreads: **start 490 bp** `[F]` (Nordic, end-Oct 2026, Heimdal's October reports). The stub holds
  490 to year-end (no scenario spread in the stub). Norway runs about 35 bp wider (Feb 2026: 519 vs
  484; Nov 2025: 520 vs 490 `[F]`), so Norway ≈ 525 bp now `[A]`.
  - **Base:** the start is at the 500 bp normal level, so Base holds ~490 in 2027 and drifts to 500
    by end-2029. The risk premium (spread − EL) is 325 bp in 2027, above the 280 bp normal, and
    ~300 in 2028–29 as EL rises.
  - **Bear and Bull are catalyst levels** (Bear YE-27 850, mid-2027 peak ~900; Bull YE-27 390);
    their 2027 averages follow from the 490 start.
- Ranges (Base): spread ±60 bp in 2027 and ±90 bp in 2028–29; FTD 2.0–4.0% (2027), 2.5–5.0%
  (2028–29); LGD 45–65%. Bear FTD peak 7–10%; Bull FTD 1.5–3.0%.

**Expected return**

- The stub is one quarter, not annualised: **October actual −0.2%** (DNB Carnegie Nordic HY, via
  Heimdal `[E]`) plus November–December carry at today's yield (NIBOR 4.80 + spread 4.90) less the
  Base EL pro rata = **+1.14%**. The window is geometric over 3.24 years, including the stub.
  Cumulative: Bear +20.6%, Base +25.7% (26.4% before the 28 Nov NIBOR path), Bull +27.2%.
  November to 26 Nov: a quality-fund proxy +0.26% (Market check); the stub is kept until the
  November index return (~4 Dec).
- Ranges (Base): 2027 6.5–9.0, 2028 5.6–8.6, 2029 5.4–8.4, window 6.3–8.1.
- Norway HY: spread +35 bp over Nordic; FTD on Norwegian sector weights; Bear spread moves × 1.15
  for the heavier energy weight `[A]`; the stub uses the Nordic October −0.2% (no Norway figure) `[A]`.
- **Sweden HY (secondary, Base only, low confidence):** FTD 3.0% (Swedish 2025 year-end, 10.1% a
  year earlier `[F]`); return ≈ NIBOR + ~440 bp (NT 2025 average Swedish issue spread `[F]`) − EL
  1.65, no MTM. No current Swedish HY spread level is published `[?]`.

## Year 1 by quarter — policy rate and 3M NIBOR (%)

| Scenario | Q1-27 | Q2-27 | Q3-27 | Q4-27 | Year avg |
|---|---|---|---|---|---|
| Bear — policy | 4.50 | 4.10 | 3.75 | 3.50 | 3.96 |
| Bear — NIBOR | 4.70 | 4.35 | 4.00 | 3.80 | 4.21 |
| **Base — policy** | **4.57** | **4.60** | **4.58** | **4.46** | **4.55** |
| **Base — NIBOR** | **4.84** | **4.85** | **4.78** | **4.68** | **4.79** |
| Bull — policy | 4.50 | 4.50 | 4.42 | 4.25 | 4.42 |
| Bull — NIBOR | 4.78 | 4.73 | 4.62 | 4.47 | 4.65 |

- Base is NB's quarterly path (2027 within 25 bp of the market, 4.85); the policy average above 4.50
  implies some chance of one more hike `[E]`. Bear: cuts from Q2-27 to 3.50% by Q4-27; Bull: the
  first cut in Q3-27 `[A]`. Premium 0.25 pp (Bear 0.20–0.30). Quarters average to the annual values.

## Scenario definitions

| Scenario | Weight (convention) | Rate path | Macro path | Oil BBB scenario (and sector BBBs) | Catalyst(s) | Mechanism | Earliest | Signposts |
|---|---|---|---|---|---|---|---|---|
| **Bear** | 25% | NB cuts from Q2-27 to 3.50% by Q4-27, 3.25% in 2028–29 | Global recession H1 2027; Norway mainland −0.5% in 2027; Sweden 0.0%, unemployment 9.4% in 2028 | **Oil Bear** (Brent 65 / 60 / 60); rig Bear, supply Bear, tanker Bear | **Energy:** durable Iran–USA deal + OPEC+ market-share fight. **Macro:** recession after the energy shock. **Market:** global HY repricing, fund outflows, a shut new-issue window for 2–3 quarters | Energy (25% of the index) loses cash flow while refinancing is shut. Leveraged sponsor-backed issuers miss on EBITDA. Spreads lead (YE-27 850 bp), defaults lag (peak 8.6% in 2028). Carry at ~7% spreads repays most MTM in 2028–29 | Q1 2027 | Oil Bear signposts (Dec-27 Brent < $70, ceasefire > 60 days) · Nordic spread > 550 bp · monthly issuance < NOK 10bn for 2 months · > 10 distress notices a month on Stamdata for 3 months · NAV unemployment > 2.6% · US HY OAS > 450 bp |
| **Base** | 50% | Market path: 4.50% held through 2027 (NIBOR 4.79), NIBOR 4.49 / 4.31 in 2028–29 | Mainland GDP ~1%; Sweden 2.4% then 1.3%; low unemployment | **Oil Base** (Brent 80 / 73 / 72); rig, supply and tanker Base | Higher-for-longer rates with a slowly fading energy upcycle; record issuance by foreign sponsor-backed issuers seasons into defaults in 2027–28 | Carry ~9%. FTD rises from 2.6% to 3.0–3.5%, concentrated in non-energy, non-Nordic and consumer issuers. Spreads hold near normal (490 → 500 bp) | Ongoing | Nordic spread 400–550 bp · issuance NOK 15–30bn a month · NB on path (next 17 Dec) · distress notices 3–8 a month |
| **Bull** | 25% | First NB cut Q3-27; policy 3.4% avg 2029 | Soft landing: mainland 1.5–1.8%, Sweden 2.8% in 2027 | **Oil Base** (energy cash flows stay strong) | Inflation falls faster than NB projects; global risk appetite holds; Nordic premium vs Europe narrows | Spreads compress to ~390–410 bp; FTD ~2.2%; MTM gain in 2027 | Q2 2027 | CPI-ATE < 2.5% by mid-2027 · NB signals cuts · Nordic spread < 400 bp · Nordic–Euro HY gap < 120 bp |

- **Why this Bear and not stagflation:** the alternative tail (oil Bull: renewed strikes, Brent 118;
  Norges Bank to ~5.0%; NIBOR 5.2%; spreads 600 bp YE-27; FTD 4.0%) gives about **+4.9% in 2027**
  `[A]`: FRN carry and healthy energy issuers cushion it, so it beats the Bear (−0.4%). Kept as a
  mixed path (strikes after New Year without a deal remain open in the oil baseline of 28 Nov).
- 25/50/25 is a labelled convention. Scenario-weighted window ≈ 7.1% a year (reference only).

## Return decomposition — Nordic HY, per scenario (%)

Credit duration 2.5 years, rate duration 1.2 years `[A]` (funds report 1.9–2.3 and 1.1–1.3;
FRN share 55% `[E]`, BNP AM Aug 2026). Spread MTM = −2.5 × change in year-end spread. Base has
no rate MTM because Base is the market path (18 Nov rule).

| Scenario | Year | NIBOR | Spread carry | Expected loss | Spread MTM | Rate MTM | Total | Excess |
|---|---|---|---|---|---|---|---|---|
| All | Stub Q4-26: October actual (DNB Carnegie) | — | — | — | — | — | −0.20 | — |
| All | Stub Q4-26: Nov–Dec (2 months) | 0.80 | 0.82 | −0.28 | 0.00 | 0.00 | 1.34 | 0.54 |
| All | **Stub Q4-26, quarter** | 1.20 | — | — | — | — | **1.14** | **−0.06** |
| Bear | 2027 | 4.21 | 6.80 | −3.64 | −9.00 | +1.20 | −0.43 | −4.64 |
| Bear | 2028 | 3.55 | 7.20 | −5.59 | +5.00 | +0.60 | 10.76 | 7.21 |
| Bear | 2029 | 3.50 | 5.70 | −4.29 | +3.25 | 0.00 | 8.16 | 4.66 |
| **Base** | **2027** | **4.79** | **4.90** | **−1.65** | **0.00** | **0.00** | **8.04** | **3.25** |
| **Base** | **2028** | **4.49** | **4.90** | **−1.93** | **−0.13** | **0.00** | **7.33** | **2.84** |
| **Base** | **2029** | **4.31** | **4.95** | **−1.93** | **−0.13** | **0.00** | **7.21** | **2.90** |
| Bull | 2027 | 4.65 | 4.40 | −1.15 | +2.50 | +0.30 | 10.70 | 6.05 |
| Bull | 2028 | 4.15 | 4.00 | −1.10 | −0.25 | +0.30 | 7.10 | 2.95 |
| Bull | 2029 | 3.65 | 4.10 | −1.15 | −0.50 | 0.00 | 6.10 | 2.45 |

- **Spread MTM is a timing effect:** October's widening cost ~0.8 pp in the stub and pays ~0.5 pp a
  year more carry from 2027.
- **Bear drawdown inside 2027:** with spreads peaking ~900 bp mid-year, the mark-to-market trough is
  about −7% from start `[A]`, milder than March 2020 (Heimdal Høyrente −15.6% in a month, −23%
  intra-month, yield 5.7% → 12.7% `[F]`).
- **Bear as a shock size (sensitivity, not applied):** +420 bp from the start (YE-27 910) instead of
  the 850 level gives Bear 2027 −1.9% and R 9.97. Base keeps the level reading: the analogues (2016,
  2020, 2022) peaked at 850–1,000 bp from different starts.
- **Risk premium (spread − EL), Base:** 325 / 297 / 302 bp (2027–29) vs 280 bp at mid-cycle: Base
  expected losses (1.65–1.93%) are below the 2.2% normal. Linear model: convexity, reinvestment
  timing, swing pricing and transaction costs are ignored.

## Defaults and losses per row — point (range)

Volume share = NBP Nordic HY index weight, end-2025 (O&G 17% split E&P 7 / Oil Service 10 using
the NT Norwegian shares 10 / 15) `[F/A]`. Default counts behind each row are not published, and
the own log starts in 2026 (`[?]`), so every row is **low confidence** until the log matures.

| Scenario | Row | 2027 | 2028 | 2029 | Mid-cycle | Volume share | n defaults (3 yrs) | Confidence |
|---|---|---|---|---|---|---|---|---|
| Base | O&G E&P | 3.0 (2–6) | 3.5 (2–7) | 4.0 (2–8) | 5.0 | 7% | `[?]` | Low |
| Base | Oil Service | 1.5 (0.5–3) | 1.5 (0.5–3.5) | 1.5 (0.5–4) | 3.0 | 10% | `[?]` | Low |
| Base | Shipping | 1.5 (0.5–3) | 2.5 (1–4) | 3.5 (1.5–5) | 3.0 | 8% | `[?]` | Low |
| Base | Real Estate | 2.5 (1.5–4) | 2.5 (1.5–4) | 2.5 (1.5–4) | 2.5 | 12% | `[?]` | Low |
| Base | Other non-energy (secondary) | 3.5 (2.5–5) | 4.0 (3–6) | 3.75 (2.5–5.5) | 4.5 | 63% | `[?]` | Low |
| **Base** | **Nordic HY total** | **3.0** | **3.5** | **3.5** | **4.0** | 100% | — | Low–medium |
| Bear | E&P / Oil Service / Shipping / RE / Other | 8 / 4 / 3 / 5 / 6 | 15 / 12 / 7 / 6 / 8 | 12 / 10 / 6 / 4 / 6 | — | — | — | Low |
| Bear | Nordic HY total | 5.6 | 8.6 | 6.6 | 5.5 | 100% | — | Low |
| Bull | E&P / Oil Service / Shipping / RE / Other | 2.5 / 1.0 / 1.0 / 1.5 / 2.8 | 3.0 / 1.0 / 1.5 / 1.5 / 2.5 | 3.0 / 1.0 / 2.0 / 1.5 / 2.5 | — | — | — | Low |
| Bull | Nordic HY total | 2.3 | 2.2 | 2.3 | 3.0 | 100% | — | Low |

- **Reconciliation:** Σ row × volume share vs the market rate: Base 2.99 / 3.42 / 3.37; Bear 5.58 /
  8.57 / 6.58; Bull 2.30 / 2.19 / 2.23. The 0.08–0.13 pp gap below the Base market point in 2028–29 is
  well below the 1.0 pp minimum change and moves no rounded return or E / R (2027 only); the market
  points are kept and the gap is reapplied at the next re-mark.
- **Other non-energy, split (secondary, Base 2027 / 28 / 29):** Finance (16%) 2.0 / 2.5 / 2.5 ·
  Industry (14%) 4.0 / 4.5 / 4.0 · Consumer (7%) 6.0 / 6.5 / 6.0 · Telecom/IT, Transportation,
  Other (26%) 3.5 / 4.0 / 3.75.
- **Base 2027 is set top-down** `[A]`: the 2025 FTD of 2.6–2.9%, a steady 2026 flow of small
  defaults, and the cohort pattern (most defaults 1.5–2.5 years after issue `[E]`) after record,
  increasingly non-Nordic 2025–26 issuance (56% international in 2026 `[E]`).
- **Year-1 build, partial check (28 Nov) `[A]`:** the priced part of the watchlist at status values,
  NOK m: Borr (Watch, ~18,800 × 5%) 940 · Intrum (Distressed, ~7,600 × 20%; XS notes, possibly
  outside the NT universe) 1,520 · Trustly (Distressed, ~3,870 × 20%) 770 · HX super senior
  (Stressed, ~800 × 10%) 80 · Dooba (Vote or standstill, ~1,030 × 50%) 515 · Engebø (~1,730 × 50%)
  865 · EHAB (vote on a debt-to-equity swap, ~1,570 × 50%) 785 · Oceanity (covenant breach, waiver
  talks, ~585 × 50%) 290 · Geoquip (Watch, ~2,140 × 5%) 105 · Achilles, Norse, North Investment Group
  (already in default, not counted again). Sum ≈ NOK 5.9bn ≈ **0.8% of the market**, leaving ~2.2%
  for the background rate and the names not priced. It supports the 3.0% point; it is not complete
  enough to replace the top-down set.
- **LGD:** Base 55% (market recovery ~45%), Bear 65%, Bull 50% `[A]`. NHH studies find Nordic
  recoveries comparable to international levels, with no clear benefit from security `[E]`; LR
  Health & Beauty ~1/3 written off (~67 ultimate `[E]`). Energy asset cover is good while upstream
  asset values are above mid-cycle.

### Do sector spreads pay for sector losses?

**Realised 2025** (NT 2025 report, Nordic table; issue spread = average spread of 2025 new issues;
loss = FTD × 55% LGD `[A]`):

| Sector | Issue spread (bp) | FTD 2025 (%) | Loss (bp) | Spread − loss (bp) | Market share (%) |
|---|---|---|---|---|---|
| Convenience goods | 599 | 10.9 | 600 | 0 | 3 |
| Agriculture | 394 | 9.7 | 534 | −140 | 1 |
| O&G E&P | 621 | 8.3 | 457 | 164 | 7 |
| Utilities | 591 | 7.9 | 434 | 156 | 2 |
| Transportation | 507 | 6.6 | 363 | 144 | 7 |
| Industry | 605 | 4.1 | 225 | 380 | 14 |
| Seafood | 594 | 2.8 | 154 | 440 | 2 |
| Consumer services | 446 | 2.8 | 154 | 292 | 6 |
| Real Estate | 435 | 2.1 | 116 | 320 | 18 |

- Spreads rise with defaults, but loosely (correlation 0.19 across sectors, 0.58 volume-weighted;
  spreads span 394–621 bp, FTD 2–11%). Caveat: 2025 defaults come from older bonds, while the issue
  spread is for new 2025 bonds; small sectors hold a handful of issuers. Oil Service and Shipping are
  not in the Nordic table (Norway's has Oil Service at FTD 0.8% and ~520 bp; its other values are
  not printed in label order `[?]`).

**Forward, baseline rows** (Base EL = average 2027–29 FTD × 55%; Bear EL = the Bear peak year ×
65%; Other non-energy spread = 550 bp, volume-weighted from the Nordic table):

| Row | Spread (bp) | Base EL (bp a year) | Premium in Base (bp) | Bear-peak EL (bp) | Spread ÷ Bear-peak EL |
|---|---|---|---|---|---|
| O&G E&P | 621 | 193 | 428 | 975 (2028) | 0.64 |
| Oil Service | ~520 (Norway) | 83 | ~440 | 780 (2028) | 0.67 |
| Other non-energy | ~550 | 206 | ~345 | 520 (2028) | 1.06 |
| Real Estate | 435 | 138 | 297 | 390 (2028) | 1.12 |
| Shipping | `[?]` (no sector spread published) | 138 | `[?]` | 455 (2028) | `[?]` |

- **In Base, the order holds:** energy pays the most premium over expected loss, Real Estate the
  least. **In Bear, it flips:** one Bear-peak year of losses is ~1.5× the spread in E&P and Oil
  Service; the market prices energy on today's cash flows, and oil-heavy funds carry that tail in R.

## Market check

| Measure | Latest (date, source) | Previous baseline | 12 months ago | Long-run (years) |
|---|---|---|---|---|
| Nordic HY spread (anchor) | **490 bp (30 Oct 2026, Heimdal October reports)** `[F]`; 430 at 30 Sep. DNB Carnegie index **492 bp at end-Oct (+48 bp)**, rebalancing −6 bp in November (DNB note 3 Nov, via search) `[E]`. November anchor ~4 Dec | 490 bp (18 Nov) | 450 bp (Sep 2025) | `[?]` series too short; BNP AM quotes "460 bp" (Aug 2026) as the current average `[E]`; mid-cycle set at 500 `[A]` |
| Norway HY spread | ~525 bp `[A]` (Nordic + 35; last quoted 519 bp, Feb 2026) | ~525 `[A]` | 470 (Sep 2025, as printed) | `[?]` |
| Euro / US HY OAS (context) | **359 / 377 bp (26 Nov)** `[F]` FRED; 337 / 343 on 17 Nov; lows 321 / 320 on 11–12 Nov; 359 / 344 on 30 Oct. US CCC OAS 14.17% (13.27 on 30 Oct) | 337 / 343 (17 Nov) | 281 (Sep 2025 avg) / `[?]` | FRED keeps 3 years only |
| New-issue spread, Nordic HY | 541 bp avg 2025; Norway 583 `[F]` NT | — | — | — |
| Index return (DNB Carnegie Nordic HY) | **Oct −0.2%, YTD +5.6%** (Heimdal October reports) `[E]`; Europe −1.1%, US +0.3% in Oct. Sep +0.4% (Heimdal) or +0.1% (Fondsfinans; variant `[?]`) | +6.1% YTD (Sep) | +7.0% YTD (Sep 2025) | NBP Norway HY CAGR 9.1% 2020–25 `[F]` |
| Index return 2025 (NBP) | Nordic 9.8%, Norway 9.3%, Sweden 8.5% `[F]` | — | — | — |
| FTD rate (NT, LTM) | 2.6% Nordic, Q4-25 (Energy 3.0%, RE 2.2%); Norway 2.6%; Sweden 3.0% `[F]` | — | Nordic 5.5%, Sweden 10.1% (Q4-24) | 5.4% average since 2007 `[E]` BNP AM; 8.0% end-2016 `[E]` |
| Running FTD 2026 (NT-definition replica) | Lower bound: logged 2026 FTDs ≥ **NOK 12.4bn (~1.65% of the market)** by 27 Nov (Jan–Aug from press and later notices only). Pace over 1 Sep–27 Nov ~1.8% a year `[A]` | ≥ NOK 11.7bn (~1.6%); pace ~2.2% (1 Sep–5 Nov) | — | — |
| Fund proxy for the index | Fondsfinans High Yield B **+0.26% in November to 26 Nov** (NAV 11,411.42 → 11,441.17; −0.35% on 19 Nov) `[F]` (Yahoo), about half a month's carry. October +0.16% (index −0.2%) | +0.16% (Oct) | — | — |
| Issuance | October ~EUR 1.9bn (~NOK 20bn), YTD EUR 21.1bn (Heimdal) `[E]`; November volume `[?]` (Heimdal ~4 Dec), but Stamdata shows six new bond terms and six calls 6–27 Nov. Open | ~NOK 20bn (Oct) | 2025: NOK 278bn by Nov | — |
| Market size | > EUR 70bn (Aug 2026) `[E]`; EUR 63bn at YE-25 (NO 42.2, SE 16.5, FI 3.1, DK 1.0) `[F]` | — | — | — |
| Distress ratio, maturity wall | `[?]` not available without a licence | — | — | — |

- **Anchor spread history** (Heimdal, Nordic / Norway, bp): Aug 2025 450 / 480 · Sep 2025 450 / 470
  · Nov 2025 490 / 520 · Jan 2026 480 / 520 · Feb 2026 484 / 519 · Apr 480 · May 470 · Jun 480 ·
  Jul 460 · Aug 450 · Sep 430 · **Oct 2026 490** (+60; Europe +90, US +50). Year-ends `[E]`: 6.1%
  (2023), 4.2% (2024), ~4.85% (2025): a yield measure moved by composition, not a clean MTM series.
- **DNB Carnegie Nordic HY `[E]`:** 2023 +9.1%, 2024 +12.4%, 2025 +8.4%; 2026 monthly Jan +1.0 · Feb
  +0.8 · Mar ≈ −0.2 · Apr +0.9 · May +0.8 · Jun +0.6 · Jul +0.8 · Aug +1.0 · Sep +0.4 · **Oct −0.2**
  (YTD +5.6 as printed; the months compound to ~5.9 `[?]`).

## Default tracking

Built from the log in the Appendix (Stamdata feed to 27 Nov, S42); scan coverage in Metadata. Market
size ≈ NOK 750bn `[A]` (EUR ~69bn at 10.9). Volumes at the 5 Nov FX (entries added 28 Nov: 27 Nov FX).

| Month | Window and pages read | Distress notices (issuers) | New FTDs (n / NOKm) | Pending (n / NOKm) | Routine or technical | Pace, annualised `[A]` |
|---|---|---|---|---|---|---|
| H1 2026 | Press only (S11); later notices (S33, S42) | `[?]` | 4 / ≥ 3,820 (LR Health & Beauty 1,400; Achilles Capital 1,770, maturity extension Apr–Jun; Booster 650, interest missed 28 May; Nordwest `[?]`) | — | — | Not scanned |
| Jul 2026 | Not scanned; seen in later notices | `[?]` | 4 / ≥ 1,050 (Point Properties ~200, SEK 212m outstanding; Calligo ≤ 520, debt-for-equity procedure 17 Jul; Magle Chemoswed ≤ 330, restructuring procedure 13 Jul; Taptravel `[?]`) | — | — | Not scanned |
| Aug 2026 | Held companies only | `[?]` market-wide | 1 / ~4,200 (HX, "likely y" `[A]`) | — | 2 (Ocean Yield, Kistefos) | Market-wide feed not read |
| Sep 2026 | Market-wide feed (S8, pages 1–5) | ~6–8 | 3 / ≥ 430 (Caybon ~430 incl. the junior bond `[A]`, amended terms and interest deferral; Jøtul and Catena `[?]`) | 2 / `[?]` (Convene, Solteq) | 3 (Eldorado, North Investment Group, Specac) | — |
| Oct 1–16 | Market-wide feed (S17, pages 1–3) | ~4 + 2 technical | 2 / 1,780 (Cabonline 1,170; SIBS 610, first default possibly 2025) | 1 / 1,030 (Dooba) | 5 (Kistos, Brightstar, Keystone, Storsala, Island Offshore legacy) | — |
| Oct 17–23 | Market-wide feed (S25, page 1 = 13–23 Oct) | 3 (Taptravel recapitalisation vote; Dooba information call; Rebellion covenant reset) | 0 | 1 / 1,030 (Dooba, carried) | 5 (Kistos adopted, DistIT cap, Eiendomskreditt tap, Elcano EGM; calls: Ventura, Airswift, First Mover) | — |
| Oct 24–31 | Market-wide feed (S33, page 2 = 19–29 Oct; page 1 from 30 Oct) | 3 (Proximar non-payment; Caybon interest deferral on both bonds; Dooba bondholder presentation) | 1 / 300 (Proximar, NOK 300m convertible; an earlier extension may be its first default `[?]`) | 1 / 1,030 (Dooba) | 6 (Konzmann issuer substitution into Nimlas for a fee; Thon Holding reorganisation; Banco Plata listing deadline; Grøntvedt guarantees; calls: Andfjord Salmon, Pearl Petroleum, Avarda) | — |
| Nov 1–5 | Market-wide feed (S33, page 1 = 30 Oct–5 Nov) | 4 (Achilles events of default; Calligo write-down effective; Engebø forbearance and priming bridge; Booster standstill prolonged to 1 Dec) | 0 new (Achilles and Calligo first defaulted in Jun and Jul; logged there) | 2 / ~2,760 (Dooba 1,030; Engebø ~1,730) | 4 (Galileo share distribution from the 2025 restructuring; Shamaran call condition met; Fortaco partial redemption; Oceanity Petrobras contract) | — |
| Nov 6–27 | Market-wide feed (S42: page 1 at 100 rows = 30 Oct–27 Nov) | 11 (Norse: airline subsidiary bankrupt; EHAB debt-to-equity procedure; North Investment Group coupon missed, standstill; Booster principal and interest postponed; Caybon swap adopted; Taptravel subsidiary bankrupt, new procedure; Magle PIK by procedure; Point Properties third extension; Engebø bridge; Oceanity covenant breaches; Geoquip board observer) | 1 / ~800 (Norse) | 3 / ~4,330 (EHAB 1,570, vote 7 Dec; Dooba 1,030; Engebø 1,730) | 14 (calls: Ellos, Pamica, MacGregor, CA Fastigheter, Holmström, Andfjord; new terms: Moank, Multitude, CA Fastigheter, Compactor, FastPartner; Pearl closing; Konzmann fee; Jacktel change of control) + legacy (Greenbit paid NOK 131m; Kvalitena, Prfx, Lauritz, Brödernas) | — |
| **Market-wide window, 1 Sep–27 Nov (88 days)** | | | **7 / ≥ 3,310** | **3 / ~4,330** | | **~1.8%** (1.5% without SIBS; 4.2% with EHAB, Dooba and Engebø) |

- Pace = FTD volume dated inside the window ÷ NOK 750bn × 365 ÷ 88 `[A]`; it understates if Jøtul's
  and Catena's volumes are material (both `[?]`). Booster's first default is re-dated to 28 May
  (interest postponed; NT notice 25 Nov), which takes NOK 650m out of the window.
- **November:** ~13 distress issuers (4 in 1–5 Nov, 11 in 6–27 Nov, two in both), after ~8 in
  October and ~6–8 in September: the first month above the Bear signpost's 10 (it needs three). Most
  are small; the largest are EHAB (SEK 1.65bn) and Geoquip (EUR 200m, Watch only).
- **Running FTD replica 2026:** ≥ **NOK 12.4bn ≈ 1.65% of the market by 27 Nov** (LR Health & Beauty
  1,400 · Booster 650 · Achilles 1,770 · Point Properties ~200 · Calligo ≤ 520 · Magle ≤ 330 · HX 4,200
  · Caybon ~430 · Cabonline 1,170 · SIBS 610 · Proximar 300 · Norse ~800); a lower bound (Jan–Aug from
  press and later notices; four volumes `[?]`: Nordwest, Taptravel, Jøtul, Catena). Annualised over
  Jan–Nov ~1.8%; EHAB, if adopted, adds ~0.2 pp.
- **Trigger status:** not testable yet: the market-wide reading (88 days) reaches a full quarter on
  30 Nov; the pace (1.8%) is 1.2 pp below the Base 3.0%, inside the 1.5 pp band anyway. NT's official
  2026 rate comes in Feb 2027.
- **Visible at 1 Jan:** HX (~85–90 at the start of 2026), SIBS (PIK since 2025) and Caybon (85.5 at
  end-2025) were visible; Norse (Watch from 6 Oct at an assumed ~95) is `[?]`; the rest are `[?]`.
  The column tests the funds' 2027 zero for unseen defaults (skill F4 item 5).

**Fund default record 2026** (FTD events among the tracked funds' holdings; weights at 30 Sep,
after markdowns):

| Fund | FTD events in 2026 | Weight (% of NAV) | Pending |
|---|---|---|---|
| Heimdal Høyrente | HX (Aug), Booster (May), Jøtul (Sep), **Norse (Nov)** | 1.83 + 0.30 + 0.28 + 0.80 = 3.21 (HX was NOK ~240m in Jan, ~153m in Sep; Norse at the 30 Oct mark) | Convene 1.10 (FTD `[?]`) |
| Heimdal Høyrente Pluss | HX, Booster, Jøtul, **Norse** | 1.58 + 0.26 + 0.12 + 2.10 = 4.06 | Convene 2.93 (FTD `[?]`) |
| Fondsfinans High Yield, Sissener Corporate Bond, Fondsfinans Kreditt, Arctic Return (reference) | None logged | 0 | EHAB (vote 7 Dec): Fondsfinans exited by Aug |

- The 2026 defaults among held bonds sit in the two Heimdal workout funds; those bonds are valued as
  restructurings in the fund analysis, not as named PDs. **Norse** (Norse Atlantic Airways AS filed
  for bankruptcy; EoD on the parent's convertible, NT 27 Nov) is In restructuring from now:
  `docs/hy-issuers.md` still shows Deep distress (26 Nov) and moves it at its next run. None of
  Achilles, Calligo, Caybon, Proximar, Magle, North Investment Group or Engebø is a known holding of
  a tracked fund (Fondsfinans sold Caybon during 2026). Holdings beyond the published lists are `[?]`.
- **Watchlist:** the held names are in the master watchlist in `docs/hy-issuers.md` (one status
  scale, open entries and an outcome record); the names that are not held are in the Appendix.

## Drivers

### Rates (Norges Bank path, NIBOR–policy spread, hedge carry)

- **Norges Bank, 5 Nov 2026** `[F]`: policy rate **kept at 4.50%**. "It will likely be necessary to
  keep the policy rate elevated for a time, and we are prepared to raise the policy rate if needed"
  (Governor Wolden Bache). Since September: **domestic inflation higher than projected**
  (CPI-ATE 3.0% in Sep), unemployment a bit lower, capacity utilisation slightly below normal,
  **the krone stronger than assumed**. No new forecasts; **MPR 4/26 and the next decision 17 Dec**.
- **Base path decision (28 Nov, skill 2026-11-18.2): the market path.** Since 18 Nov swaps fell
  11–26 bp and the government curve 8–21 bp (2–4 years), with the global rally (US 2Y 4.80 → 4.61,
  18 → 25 Nov), wider global HY and the weak Q3 GDP. The market now prices the policy rate held
  through 2027 and a slow decline from 2028 (4.85 / 4.49 / 4.31), still above the September MPR
  (4.79 / 4.39 / 3.86). No turn call holds Base away: CPI-ATE is on path and the krone weaker
  (I-44 110.7), but the growth data lean with the market. Base 2028–29 → 4.49 / 4.31; 2027 stays
  (gap 0.06). MPR 4/26 (17 Dec) is read against this path.
  - **Cross-check, DNB Capital Markets Day (10 Nov; as briefed `[E]`):** policy 4.00% after two cuts
    in H2 2027 → 3M NIBOR ≈ 4.6 / 4.25 / 4.25 (2027–29): −0.2 / −0.25 / −0.05 pp against Base. One
    house's view, not a trigger.
- **Policy rate history** `[F]`: 4.50 → 4.25 (Jun 2025) → 4.00 (Sep 2025) → 4.25 (May 2026) → 4.50
  (25 Sep 2026), held 5 Nov. MPR 3/26 holds 4.5% "for a while", then falls gradually from late 2027
  to just under 3.5% by end-2029 (inflation above target for years, strong cost growth).
- **Market rates** `[F]` (Norges Bank, 26 Nov): NOWA 4.50, 3M T-bill 4.71, 12M T-bill 4.77, 3Y 4.45,
  5Y 4.27, 10Y 4.17 (4 Nov: 3Y 4.64, 10Y 4.37); FCI −1.68 (26 Nov; loose). 3M money-market rate 4.62
  average in Q3-26 (NB); NIBOR fixings not read directly (NoRe). Money-market premium 0.22–0.25 pp in
  2026 (NB `[F]`), assumed 0.25 pp ahead.
- **Abroad:** the ECB and Fed hiked 25 bp in Sep 2026 and held at end-October; a December hike by
  both was priced in late October `[E]`; both meet in December. Since 18 Nov US yields fell (2Y −19
  bp) as US HY widened. NB's trading-partner policy expectation is 3.6–3.7% in 2027–29 (MPR 3/26).
- **Riksbank** `[F]`: **2.00% from 11 Nov** (+0.25 pp); further hikes likely (~2.4% by Q3-27 `[E]`);
  Q3 GDP +0.4% q/q (flash); risks named include AI investments and rising credit spreads. Minutes
  (10 Nov): unanimous, all members expect further hikes (~two). Next MPR 16 Dec. For Swedish issuers:
  +0.25 pp on STIBOR coupons now, ~0.4–0.6 pp by Q3-27, against a strong economy. No Swedish row moves.
- **Hedge carry:** USD bonds ~+0.85 pp, SEK bonds ~+2.65 pp (Metadata) `[A]`.
- **Norges Bank FX purchases** `[F]`: net NOK sale of **NOK 176m a day in November**, as in
  September and October; the December amount comes ~30 Nov.

### Nordic macro (GDP, unemployment, inflation, property)

- **Norway `[E]`, NB MPR 3/26:** mainland GDP 1.7% (2025; SSB now 2.0) → 0.9 / 1.0 / 1.0 / 1.3 (2026–29); total
  GDP falls in 2028–29 as petroleum output declines; the output gap turns negative.
  - **Registered unemployment 2.0% SA in October, unchanged** (59,100 unadjusted; NAV, 30 Oct) `[F]`,
    "a bit lower than projected" (Norges Bank); November on ~4 Dec. LFS 4.7% (trend, Oct; SSB 25 Nov)
    `[F]`, 4.6% since spring.
  - **GDP, Q3 national accounts (SSB, 26 Nov) `[F]`:** mainland **+0.1% q/q** (Norges Bank 0.3), Q2
    revised 0.3 → 0.1, Q1 0.1 → 0.3; +0.8% y/y; months Jul +0.1, Aug −0.4, Sep +0.2. Household
    consumption +1.5% (goods +2.2%), mainland investment −1.8% (manufacturing −5.7%), petroleum
    investment −8.5%, traditional exports +2.3%; total GDP −0.3%. Consumption is strong under 4.5%
    rates; investment carries the weakness. Reading and test: Paths ("SSB Q3 test"): GDP kept, watch
    call lower for 2027. IMF WEO (Oct 2026): 1.5% (2026), 1.3% (2027), total GDP `[E]`.
  - **Inflation:** October (SSB 14706, 10 Nov) `[F]` **CPI 3.6%, CPI-ATE 2.7%** against MPR 3/26's
    3.8 / 2.7: core on path, headline 0.2 pp below; neither the stagflation (> 3.3%) nor the Bull
    (< 2.5%) signpost is hit. CPI-ATE → 2.1% by 2029; wage growth 4.4% (2026).
  - Krone: I-44 ~7% stronger than in 2025 (119.6 → 110.7), 107.2–107.8 in early November, **110.74
    on 27 Nov** `[F]`: weaker again through November.
  - Real-estate development remains a stress point (Finanstilsynet, June 2026 `[E]`), which also
    warns that credit is priced with low risk premiums.
- **Sweden `[E]`, Riksbank Sep 2026:** GDP 2.8 / 2.4 / 1.3 (2026–28), a boom; unemployment 8.6% →
  7.6%. The November MPU finds Q3 in line, so Base is unchanged. September LFS (SCB) `[F]`: 8.7% SA,
  8.1% unadjusted. Swedish real estate: cash flow helped by growth, hurt by rates; net Base stable.

### Fiscal policy and the rate path

Tested against the user's view: rising oil-fund spending keeps inflation and rates high and limits
Norges Bank.

| Year | 2016 | 2019 | 2021 | 2023 | 2024 | 2025 | 2026 | 2027 (budget) |
|---|---|---|---|---|---|---|---|---|
| SOBU, % of mainland trend GDP | 7.2 | 7.2 | 9.6 | 9.0 | 9.8 | 11.6 | **12.7** | **12.6** |
| Budget indicator (impulse, pp; average 2001–27 +0.4) | +0.8 | +0.5 | −1.1 | +0.4 | +0.8 | **+1.8** | **+1.1** | **0.0** |
| Withdrawal, % of GPFG (rule: 3%) | 2.7 | 2.8 | 3.1 | 2.9 | 2.6 | 2.6 | 2.7 | 2.7 |
| Fund money, % of state spending | 16.7 | 17.1 | 21.9 | 20.1 | 21.5 | 24.5 | 26.5 | 26.6 |

Source: Nasjonalbudsjettet 2027, chapter 3 figure data (regjeringen.no, Oct 2026) `[F]`. SOBU 2027
NOK 608.4bn. GPFG NOK 21,919bn (23 Sep 2026) `[F]`.

- **What holds:** fund money in the economy rose from ~7% of mainland GDP (2016–19) to ~12.6%
  (2026–27); the withdrawal rate stayed at 2.6–2.7% only because the fund grew. In MPR 3/26 (Data K)
  the +0.26 pp at end-2027 came from the output gap (+0.16), wages (+0.07) and foreign rates (+0.09),
  less the stronger krone (−0.18) `[F]`.
- **What does not hold:** the 2027 budget is **neutral** (impulse 0.0) and Norges Bank sees a
  negative output gap (−0.8 / −1.1 / −1.0, 2027–29): fiscal policy delayed the room to cut, not
  removed it. A 20% fall in the fund lifts the withdrawal to **~3.4%** `[A]` (equity Bear).

| Year | CPI | CPI-ATE (core) | Wages | Real wage (wages − CPI) | I-44 change (+ = weaker NOK) | Money-market rate |
|---|---|---|---|---|---|---|
| 2022 | 5.8 | 3.9 | 4.3 | −1.5 | +1.2 | 2.1 |
| 2023 | 5.5 | **6.2** | 5.2 | −0.3 | **+8.5** | 4.2 |
| 2024 | 3.1 | 3.7 | 5.6 | **+2.5** | +0.8 | 4.7 |
| 2025 | 3.1 | 3.1 | 4.9 | +1.8 | −0.6 | 4.4 |
| 2026 (SSB fcst; Jan–Oct actual) | 3.2 (3.2) | 3.0 (3.0) | 4.3 | +1.1 | −6.2 | 4.5 |
| 2027 SSB / NB | 2.5 / 2.6 | 2.5 / 2.7 | 3.7 / 4.0 | +1.2 / +1.4 | −2.2 / — | 4.6 / 4.8 (NIBOR) |
| 2028 SSB / NB | 2.2 / 2.3 | 2.3 / 2.4 | 3.4 / 3.6 | +1.2 / +1.3 | 0 / — | 4.0 / 4.4 |
| 2029 SSB / NB | 2.1 / 2.1 | 2.1 / 2.1 | 3.0 / 3.4 | +0.9 / +1.3 | 0 / — | 3.8 / 3.9 |

Annual averages, %. Actuals and SSB forecasts: SSB table 12880 (15 Sep 2026); monthly CPI: SSB
table 14706. NB: MPR 3/26 Table 3 and the NIBOR path above `[F/E]`. Earlier years (2016–21) in git.

- CPI-ATE has been 2.7–3.4% all of 2026 (Jan–Oct average 3.0): **core inflation has been above the
  2% target for five years** (2022–2026). The krone strengthened this year, yet core is still 3.0%
  with wages rising 4.3–4.9%: the persistence is domestic. SSB and Norges Bank see core at ~2.1% only
  in 2029 `[E]`; real wages rise about 1% a year in every forecast year.
- **Reading `[A]`:** Base follows the market path (18 Nov rule), which after the late-November fall
  still sits 0.1 / 0.45 pp above Norges Bank's September path in 2028–29: the market keeps a "higher
  for longer" reading, consistent with five years of core inflation above target. A further rise
  raises HY carry (55% FRN) and hurts leveraged non-energy and real-estate issuers (the stagflation
  side case's mechanism). Re-test on MPR 4/26 (17 Dec).

### Energy issuers (translation from oil / rig / supply / shipping baselines)

- **E&P:** Brent Base **80** / 73 / 72 (oil BBB 28 Nov = the strip; mid-cycle 70) keeps cash flows
  strong: 2027 is $10 above mid-cycle and $15 above the Bear 2027 level, where this baseline puts
  borrowing-base and refinancing stress (Dec-27 options: ≤ $65 at ~35%, risk-neutral `[F]`).
  Kurdistan E&P credit is being refinanced, not stressed: Pearl closed its USD 500m 10.375% 2031 bond
  on 9 Nov despite a drone attack on Khor Mor the night before (no EoD; insurance and liquidity
  cited); Shamaran's call condition met. The 2025 FTD of 8.3% came from small single-asset issuers,
  not price. Base FTD 3–4%; Bear (Brent 65 / 60 / 60) breaks borrowing bases and refinancing for the
  smaller USD issuers: 8 / 15 / 12%.
- **Oil Service:** the upstream Base paths do not turn down in the window, so **Base is 1.5% a year,
  flat 2027–29** (energy rows come from the sector baselines, skill Step 6; only the ranges widen
  with the horizon, 0.5–3 → 0.5–4):
  - rig (28 Nov): drillships $420k at 93% (2027) → $455k at 95% (2028) → $470k at 94% (2029); NCS
    harsh-environment semis $425k → $450k → $470k, booked through 2027 and largely 2028;
  - supply (28 Nov, kept): North Sea large PSV term £19.5k / 19.0k / 19.5k; NS AHTS spot 2027 £52k
    (cut 18 Nov); Brazil firm on Petrobras PN 2027–31. Idiosyncratic OSV stress: Oceanity (USD 60m)
    restated a covenant breach and seeks a waiver; Geoquip (EUR 200m) has a bondholder board observer.
  - Norwegian Oil Service FTD was 0.8% in 2025 `[F]` with the largest market share (15–16%). Bull
    1.0% a year.
  - Bear (drillship 400 → 360k, utilization 83%; OSV Bear): 12% at the 2028 peak, below the 2016
    analogue (oil and gas ~23% `[E]`) because 2016–21 restructurings left lower leverage.
- **Shipping:** the tanker Base (Oil Shipping BBB, 28 Nov) falls from crisis levels: the crisis
  structure unwinds in H2-27, then the delivery wave sets 2028–29, with **2029 as the trough** `[E]`.
  Spot TCE, $k/day, Base 2027 / 2028 / 2029 (mid-cycle): VLCC **180 / 50 / 36** (44); Suezmax 115 /
  **39 / 27** (33; cut 28 Nov on the orderbook); Aframax and LR2 65 / 38 / 35 (30); MR 37 / 25 / 22
  (21). Tankers are a minority of Nordic HY shipping (dry bulk, car carriers and containers are not
  covered upstream `[A]`). Base FTD 1.5 → 2.5 → 3.5%, above the 3.0% mid-cycle in 2029 (tanker trough).

### Non-energy sectors (real estate, finance, industry, consumer)

- 2025 NT sector FTD `[F]`: Nordic: Convenience Goods 10.9%, Transportation 6.6%, Industry 4.1%,
  Consumer Services 2.8%, Real Estate 2.1%. Norway: Convenience Goods 17.5%, Transportation 9.5%,
  Industry 4.9%, Finance 0.4%. Sweden: Industry 5.8%, Consumer Services 6.1%, Real Estate 2.4%,
  Finance 1.5%.
- **Swedish real estate, finance and small corporates** (October–November; log): Point Properties
  (third extension to 30 Dec, SEK 212m), SIBS, Dooba; Achilles Capital, Caybon (swap adopted 17 Nov),
  Calligo, Proximar, Engebø; in November **EHAB** (investment holding, SEK 1.65bn: all bonds into 90%
  of a new MidCo, vote 7 Dec), **North Investment Group** (restructured 2025; 5 Nov coupon missed,
  standstill to 28 Feb 2027) and **Magle** (pharma; restructured in July, PIK on the new super
  senior). In the held book the theme shows as price stress in Swedish finance (Intrum 73.75, Trustly
  79; Trustly's Q3 and ~USD 60m equity read 26 Nov, status kept). Finance (non-bank) is a secondary
  row (Base 2.0 / 2.5 / 2.5%); EHAB alone is ~1.3 pp of the row (~NOK 120bn), still below the 2.0 pp
  sector minimum, so the row is kept and flagged (checkpoint 15).
- **2026 defaults cluster in non-Nordic sponsor-backed and consumer names** (LR Health & Beauty,
  Nordwest, Booster, Jøtul, Cabonline, Catena, Taptravel, Calligo). Bloomberg (Feb 2026) flags weaker
  covenants among foreign issuers (> $8.6bn of 2025 issuance from non-Nordic companies) `[E]`.

### Primary market and refinancing (issuance, maturity wall, covenants)

- Issuance ~NOK 220bn YTD Sep 2026, at record pace (record new-issue size, NOK 1.4bn in Norway,
  2025). **October ~EUR 1.9bn (~NOK 20bn)**, EUR 21.1bn YTD (Heimdal) `[E]`: slower but well above
  the Bear signpost (< NOK 10bn for two months); refinancings still clear (Pearl, Konzmann into
  Nimlas at 3.9x pro forma, calls by Shamaran, Andfjord, Avarda, Ventura, Airswift, First Mover).
  **November (Stamdata, 6–27 Nov):** new bond terms for Moank, Multitude Bank, CA Fastigheter,
  Compactor and FastPartner (Swedish real estate refinancing) and Caybon LP (restructuring); calls or
  redemptions by Ellos, Pamica, MacGregor, CA Fastigheter, Holmström (partial) and Andfjord; Pearl
  closed USD 500m. Open; volume `[?]` until the Heimdal reports (~4 Dec).
- Covenants (Norway 2025): maintenance 72% (82% in 2024), incurrence 23%, none 5% `[F]`: weakening,
  still stronger than Euro HY. Average new-issue tenor 4.2 years (Norway, Q4-25) `[F]`; maturity wall
  by year `[?]`. The open market lets weaker issuers refinance today; in Bear it shuts, as in 2016
  and March 2020.

### Recovery and restructuring practice

- Restructurings run through bondholder votes or written resolutions with a two-thirds majority,
  often with standstills, deferrals, PIK, equity conversion and bondholder new money (Jøtul and
  Convene in Sep, Engebø's super senior bridge in Nov 2026; Caybon's and EHAB's debt-to-equity swaps
  in Nov). Calligo (written down to zero for equity, 5 Nov) and Galileo (SPV shares to bondholders
  and Halliburton) have no published recovery value yet `[?]`. Greenbit Energy (2025 default) paid
  bondholders NOK 130.6m on 12 Nov from its sale process (amortisation 111.0m, 4% premium, interest);
  the recovery share needs the outstanding amount `[?]`. Market recovery = price ~30 days after the
  event; ultimate recovery includes new bonds and equity; both are thinly documented.

## Signposts and monitoring

| Signpost | Threshold (Bear / Bull) | Now | Previous | Direction |
|---|---|---|---|---|
| Nordic HY spread (Heimdal series) | > 550 bp / < 400 bp | **490 bp (30 Oct)** `[F]`, Base set to it; DNB Carnegie 492 (end-Oct) `[E]`; November ~4 Dec | 490 bp (18 Nov) | Wider in Oct; November `[?]` |
| Monthly Nordic HY issuance | < NOK 10bn for 2 months / > NOK 30bn | ~NOK 20bn (Oct) `[E]`; November `[?]`, six new bond terms 6–27 Nov | ~NOK 25.5–29bn (Sep) | Open |
| Distress notices on Stamdata (deferrals, EoD, standstills, distressed votes) | > 10 issuers a month for 3 months / < 3 | **November ~13 issuers** (Default tracking) | ~8 (Oct) | Rising; first month above 10 |
| Norges Bank policy rate | Cut before Q3-27 (Bear) / hike above 4.75% (stagflation path) | **4.50% held 5 Nov**; ready to hike; the market prices a hold through 2027 and 4.49 / 4.31 NIBOR in 2028–29 (= Base) | 4.50%; market 4.97 / 4.78 / 4.58 (18 Nov) | On path; market lower |
| Riksbank policy rate (Swedish issuers) | Cut (Bear) / — | **2.00% from 11 Nov**; all members expect further hikes (~two more); MPR 16 Dec | 2.00% | Rising, as signalled |
| Brent Dec-27 (oil BBB) | < $70 (Bear) / > $100 (stagflation path) | **77.02 (27 Nov)**; Base 2027 avg 80 (oil BBB 28 Nov) | Base 80 (18 Nov) | Flat |
| NAV registered unemployment | > 2.6% (Bear) / < 2.1% (Bull) | **2.0% SA (Oct)**: at the Bull threshold; November ~4 Dec. LFS 4.7% trend (Oct) | 2.0% (Oct) | Flat, low |
| Swedish unemployment (LFS) | > 9.2% / < 8.0% | 8.7% SA (Sep, SCB); October not read `[?]` | ~8.6% (2026 avg, Riksbank) | Flat |
| US HY OAS (global context) | > 450 bp / < 280 bp | **377 bp (26 Nov)**; 320 on 12 Nov; CCC OAS 14.17% | 343 bp (17 Nov) | Wider since mid-Nov |
| Nordic–Euro HY spread gap | > 250 bp / < 120 bp | **~130 bp** (Nordic 490 at 30 Oct vs Euro 359 at 26 Nov): narrow; read as a catch-up risk, **not** a Bull signal | ~150 bp (18 Nov, implied) | Narrow |
| CPI-ATE (Norway) | > 3.3% (stagflation path) / < 2.5% (Bull) | **2.7% (Oct; CPI 3.6%)**, on Norges Bank's projection; November on 10 Dec | 2.7% (Oct) | On path |
| Financial conditions (Norges Bank FCI) | > +1 (tight) / — | −1.68 (26 Nov), loose | −1.65 (29 Oct) | Flat |

- **Open checkpoints and data gaps** (numbers kept; 1 and 10 closed):
  2. 2026 default log back to January and the NT-definition running FTD: the market-wide feed is
     read 1 Sep–27 Nov; Jan–Aug remains (Achilles, Calligo, Booster's May default and Magle's July
     restructuring surfaced only in later notices). Stamdata's new site (stamdata.com/news) is public.
  3. Watchlist prices: held names in `docs/hy-issuers.md`; EHAB, Booster and Convene `[?]`; names not
     held mostly unpriced.
  4. Provider of the Heimdal series `[?]`; the DNB Carnegie level (492 at end-Oct vs Heimdal 490) agrees.
  5. 3M NIBOR fixings: licensed by NoRe; OECD/FRED 4.80 for September.
  6. DNB vintage study (Feb 2026) `[E]`: ~12% lifetime hard defaults (2015–22 cohorts); ~40% of
     defaults 1.5–2.5 years after issue; 2023–24 cohorts faster. BNP AM's "5.4% since 2007"
     definition unconfirmed.
  7. Maturity wall 2027–2029 by sector.
  8. Dooba (information by 30 Nov); Point Properties (extension vote 11 Dec, maturity 30 Dec); SIBS
     (first default 2025 or 2026); Taptravel (new procedure, vote 16 Dec; longstop 31 Mar 2027);
     Booster (standstill to 28 Dec); EHAB (vote 7 Dec); North Investment Group (standstill to 28 Feb
     2027); Oceanity (waiver); Norse (bankruptcy estate: recovery on the secured facility and the
     unsecured convertible).
  9. "Visible at 1 Jan" for every 2026 log entry.
  11. Rebellion Capital: what sits behind the covenant reset (Q3 report).
  12. **November anchor spread** (~4 Dec): ≤ 440 bp: re-mark Base back toward the lower path;
      ≥ 540: test the Bear signpost (550) and the spread watch call.
  13. **NIBOR re-test on MPR 4/26 (17 Dec):** move Base if Norges Bank's new path, or the market
      path, sits ≥ 0.25 pp above or below Base in a window year; GDP watch call against the MPR path.
  14. Engebø and Achilles: outcomes and recoveries. Calligo and Galileo: value of the equity.
  15. Finance (non-bank) row (Base 2.0 / 2.5 / 2.5%): Trustly's Q3 (read 26 Nov) kept its status;
      test again on the EHAB vote (7 Dec) and the Achilles outcome.
- **Next decisive observations:** OPEC+ (29 Nov); Dooba (30 Nov); NAV unemployment for November and
  the November anchor spread and index return (~4 Dec); EHAB vote (7 Dec); SSB November CPI (10 Dec);
  Point Properties vote (11 Dec); Riksbank MPR (16 Dec); Norges Bank MPR 4/26 (17 Dec); Booster's
  standstill (28 Dec); Achilles' EUR 100m amortisation (31 Dec).

## For fund analyses and IAF

- **28 Nov: NIBOR 2028–29 to the market path, 4.49 / 4.31** (total returns −0.3 pp a year in
  2028–29; excess and E / R unchanged, so fund verdicts on E / R do not move). Funds use the
  Interface (Base window 7.3% before fees, R 8.47 pp, reference E / R 0.254) and are judged on their
  own E / R, not on yield alone. β = 1 fund carry uses the Base spread path 490 / 490 / 490 / 495;
  the stub uses each fund's own October return. The Bear catalyst loss on the performing book uses
  the Bear − Base sector rates (weight × gap × 65% LGD × q); R uses 2027 only.
- **Held-name events for `docs/hy-issuers.md`:** Norse Atlantic Airways AS filed for bankruptcy (NT
  notice 27 Nov: EoD on the parent's USD 30m convertible) → In restructuring (HH 0.80, HH+ 2.10% at
  the 30 Oct marks); EHAB's debt-to-equity procedure (vote 7 Dec) → Vote or standstill.
- **IAF:** the NIBOR path is for NOK floating-rate debt service; Bear refinancing and new-issue
  spreads in the Interface (no October new-issue spread by sector is published `[?]`). Riksbank
  reading for Handelsbanken and Swedish issuers: Interface.
- **Watchlist issuers that are IAF companies:** **Borr Drilling** (`docs/borr-analysis.md`): Watch
  since 4 Nov, notes ~93 derived (`docs/hy-issuers.md`). DOF, CAPT, SED and Hafnia are not on it.

## Change log

- **28 Nov 2026 — weekly update (skill 2026-11-18.2), changed:** Base NIBOR 2028–29 4.78 / 4.58 → 4.49 / 4.31
  (market path; swaps −11 to −26 bp since 18 Nov), policy 4.53 / 4.33 → 4.24 / 4.06; Base total return 2028–29
  7.6 / 7.5 → 7.3 / 7.2, window 7.5 → 7.3 (Norway 7.8 → 7.7); NIBOR window 4.72 → 4.55; excess and E / R 0.254
  unchanged. SSB Q3 (mainland +0.1%) tested: GDP kept, new watch call. Spreads, FTD, LGD kept; Norse bankruptcy,
  ~13 November distress issuers and a corrected log (Booster May, Point SEK 212m, Magle July) recorded.
- **18 Nov 2026 (evening) — changed (skill 2026-11-18.2, market NIBOR path):** Base NIBOR 2028–29 4.39 / 3.86 →
  4.78 / 4.58; Base window return 7.2 → 7.5; NIBOR window 4.38 → 4.72; excess returns and E / R 0.254 unchanged.
- **18 Nov 2026** — kept unchanged (skill 2026-11-18.1, first Leading view): four watch calls, none met
  the rule; energy rows flat.

## Appendix

### Default and distress log, 2026 (incomplete: coverage in Metadata)

Volumes in NOK at the FX in Metadata. "FTD" follows the NT definition: non-payment, or a change to
terms without adequate compensation. `[A]` marks classifications made without the full proposal.
Entries that explain the current default count, pending cases and watch names are kept; routine and
closed notices are summarised below the table.

| Issuer | ISIN | Row | Currency | Outstanding NOKm | Event | Date | FTD y/n | Visible at 1 Jan | Price before / after | Recovery | Source | Tracked funds holding |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LR Health & Beauty SE (DE) | SE-law bond | Consumer | EUR 130m | ~1,400 | Restructuring, ~1/3 written off | H1 2026 (reported 24 Feb) | y | `[?]` | `[?]` | ~67 ultimate `[E]` | Bloomberg via Swissinfo | `[?]` |
| Nordwest Industrie Group (DE) | `[?]` | Industry | `[?]` | `[?]` | Court-enforced restructuring within a year of issue | H1 2026 | y `[A]` | `[?]` (default within a year of issue) | `[?]` | `[?]` | Bloomberg via Swissinfo | `[?]` |
| Achilles Capital AB (publ) (SE) | SE0015797683 (up to EUR 200m senior secured fixed 2021/2026; EUR 170m outstanding) | Finance (NPL and secured collections) | EUR 170m | ~1,770 | Maturity 19 Apr 2026 extended to 30 Apr 2027 with an ad hoc group (Arrow), EUR 100m amortisation due 31 Dec 2026, terms amended 23 Jul 2026. **19 Oct interest not paid; events of default notified 4 Nov** (non-payment; missing surplus cash-flow report). The issuer cites adviser costs > EUR 6m, slower collections and court delays, but expects to repay principal by 30 Apr 2027 | Apr–Jun 2026 (extension); 19 Oct / 4 Nov 2026 (non-payment, EoD) | **y `[A]`** (the extension without full repayment; the non-payment is a further default of the same bond) | `[?]` | `[?]` | `[?]` | Stamdata (S33: issuer update 3 Nov; NT&A notice of events of default 4 Nov) | — |
| Taptravel Nordic AB (SE) | NO0013699975 (super senior, max SEK 124m, 2025/28), NO0013326041 (senior secured PIK toggle, 2024) | Consumer | SEK ≤ 124m super senior + senior `[?]` | `[?]` | Missed interest 3 Jul and 3 Oct 2026; covenant breaches. **9 Nov: written procedures on both bonds approved** (quorum met; ≥ 66⅔% in favour); effective on conditions precedent (EGM; ≥ SEK 50m share issue, Ridge Capital ≥ 80% after; longstop **31 Mar 2027**, failure = event of default; the company sees bankruptcy as likely if the issue fails). Senior 8% PIK from 3 Oct 2026, maturity 31 Oct 2028 → 30 Apr 2030; super senior 6% cash + 4% PIK, maturity 30 Jun 2028 → 31 Dec 2029; deferred interest in cash by 31 Mar 2027. A re-default, not a new FTD. **12 Nov: guarantor subsidiary Taptian (dormant) declared bankrupt; 27 Nov: new written procedure** (release of Taptian, waivers, listing deadline +2 months; vote 16 Dec); Ridge Capital loans SEK 60m | 3 Jul 2026 (FTD); 9 Nov (approved); 27 Nov | y (Jul) | `[?]` | `[?]` | `[?]` | Stamdata, NT notices 5 and 23 Oct, 27 Nov; MFN 24 Oct, 9 and 24 Nov | — |
| Point Properties Portfolio 1 AB (SE) | SE0015556535 (max SEK 800m frame) | Real Estate | SEK 212.4m outstanding | ~200 | Written procedures: maturity extended 6 months (Jul 2026, to 15 Oct), 6 weeks (adopted 15 Oct, to 30 Nov) and a **third request to 30 Dec 2026 "to avoid a situation in which the Issuer may be forced to file for bankruptcy"** (24 Nov; vote 11 Dec); portfolio for sale; bondholder committee negotiating | Jul 2026 (first extension); 15 Oct; 24 Nov | y `[A]` (extension without redemption) | `[?]` | `[?]` | `[?]` | Stamdata, NT notices 25 Sep, 15 Oct, 24 Nov (S42) | — |
| Calligo (UK) Limited | NO0011179806 (max EUR 50m senior secured fixed compound interest) | Telecom/IT (IT services) | EUR ≤ 50m | ≤ ~520 | Written procedure (17 Jul 2026): debt-for-equity swap. Conditions met; **bonds, including capitalised and accrued interest, written down to zero on 5 Nov 2026**; bonds delisted | 17 Jul 2026 (procedure); 5 Nov 2026 (effective) | **y** (debt-for-equity conversion) | `[?]` | `[?]` | equity only, value `[?]` | Stamdata (S33: NT&A notice, 4 Nov) | — |
| HX Hold Co (formerly Hurtigruten Expeditions) | NO0010874548 (EUR 258m 7% senior secured), NO0013465997 (EUR 130m 12.5% senior secured 2025/30) | Consumer (cruise) / Transportation | EUR 388m | ~4,200 | Restructuring: written resolutions adopted 13 and 17 Aug 2026; secured on two modern expedition ships. Old 2030 loan 12.5, In restructuring; super senior bonds ~84, Stressed (`docs/hy-issuers.md`) | Aug 2026 | likely y `[A]` (terms not public) | y `[E]` (~85–90 at the start of 2026) | about −26% in Aug (Heimdal contribution −0.56 p.p. at ~2.2% weight) | `[?]` | Stamdata notices; Heimdal reports (Aug, Sep 2026) | Heimdal Høyrente 1.83%, Pluss 1.58% |
| Booster Precision Components Holding GmbH (DE) | NO0012713520 (also NO0013754499) | Industry (auto) | EUR ≤ 60m | ~650 | Interest due 28 May and 28 Aug postponed (EoD); standstill with the ad hoc group since 4 Jun; **25 Nov: interest and principal due 28 Nov postponed, standstill and a technical maturity extension to 28 Dec**, restructuring concept agreed in principle | **28 May 2026** (first non-payment; was logged at 3 Sep) | y | `[?]` | `[?]` | `[?]` | Stamdata, NT notices 3 Sep–25 Nov (S42) | Heimdal Høyrente (small; −0.02 pp in May) |
| Jøtul AS (NO) | multiple | Consumer | NOK | `[?]` | Written resolution; recapitalisation with new bondholder capital | 2 Sep 2026 (completed Sep) | y `[A]` | `[?]` | `[?]` | `[?]` | Stamdata; Heimdal Sep report | Heimdal Høyrente |
| Caybon Holding AB (SE) | SE0023950902 (SEK 180.6m super senior 2025/28), SE0021923562 (SEK 130m senior 2024/29), SE0017084478 (SEK ≤ 145m junior 2021/30) | Other | SEK ≤ 455m | ~430 `[A]` | Amended terms (21–23 Sep); interest deferred to redemption (30 Oct). **Written procedure 9 Nov, adopted 17 Nov: all junior and senior bonds and part of the super senior swapped for shares in Caybon LP**; new Caybon LP bonds (terms 27 Nov) | 21–23 Sep 2026; 17 Nov (swap) | **y `[A]`** (dated to Sep; the swap is a further default) | y (85.5 at end-2025, FF annual report) | 85.5 (YE-25) / `[?]` | equity in Caybon LP, value `[?]` | Stamdata (S33, S42) | — (FF sold in 2026) |
| Catena Media plc | SE0014262192 | Other (media) | SEK | `[?]` | Interest deferral | 30 Sep 2026 | y | `[?]` | `[?]` | `[?]` | Stamdata | — |
| Cabonline Group Holding AB (SE) | SE0017767346 + 1 | Transportation | SEK 1,225m | ~1,170 | Interest deferral on secured notes | 2 Oct 2026 (stub) | y | `[?]` | `[?]` | `[?]` | Stamdata, issuer notice | — |
| SIBS AB (publ) (SE) | SE0023112487 | Other / Industry `[?]` | SEK ≤ 1,000m (SEK 633m after the conversion, incl. PIK) | ~610 | Amended and restated terms 9 Oct 2026: partial debt-to-equity conversion under the July 2026 written procedure; PIK interest since the 2025 written procedure | 9 Oct 2026 (effective) | y `[A]` (first default possibly 2025, PIK) | y (PIK since 2025) | `[?]` | `[?]` | Stamdata (amended terms, 9 Oct) | — |
| Proximar Seafood AS (NO) | NO0012733387 (7.00% subordinated unsecured convertible NOK 300m 2022/2025) | Seafood | NOK 300m | ~300 | **Interest due 27 Oct 2026 not paid** (Clause 17.1(a)); the issuer is in talks with its main shareholders on funding. Still outstanding past its 2025 maturity, so an earlier amendment may be its first default `[?]` | 27 Oct 2026 | **y** (first default possibly earlier `[?]`) | `[?]` | `[?]` | `[?]` | Stamdata (S33: NT notice 27 Oct) | — |
| Dooba Finance AB (SE) | NO0013739201 (SEK 770.5m super senior 2026/29), NO0013219493 (SEK ≤ 300m senior 2024/31) | Real Estate/Finance `[?]` | SEK ~1,070m | ~1,030 | Events of default: cross-default on a bridge loan (Carlyon Bay Project) and failure to deliver audited accounts; information call 15 Oct; bondholder presentation circulated 27 Oct | 6 Oct 2026 | pending `[A]` (EoD, no payment default yet) | `[?]` | `[?]` | — | Stamdata, NT notices 6 and 12 Oct; S33 | — |
| Engebø Rutile and Garnet AS (NO; Nordic Mining) | NO0012734112 (12.5% senior secured USD 2022/2027; USD 100m + taps 33, 22.5, 30 and 0.7) | Other (mining) | USD ~186m `[A]` | ~1,730 | Sep 2026 written resolution: minimum-liquidity covenant suspended and a USD 30m tap for USD 7.5m of cash. **5 Nov: written resolution adopted the day it was summoned:** forbearance on the existing events of default (not waived) to an extended waiver date, further covenant suspension, and up to USD 6m of **super senior emergency bridge bonds** ranking ahead | 10 Sep 2026; 5 Nov 2026 | **pending `[A]`** (standstill and priming; no payment default seen; the Sep discounted tap may already qualify) | `[?]` | `[?]` | `[?]` | Stamdata (S33, 5 Nov) | — |
| Convene Midco S.à r.l. | NO0012883174 | Other | NOK | `[?]` | Written resolutions with a subscription (new money) | Sep 2026 | `[?]` | `[?]` | `[?]` | — | Stamdata; Heimdal Sep report (new NOK 250m bond) | Heimdal Høyrente |
| Solteq Oyj (FI) | FI4000442264 | Telecom/IT | EUR | `[?]` | Written procedure, revised proposal, outcome | 17 Sep 2026 | `[?]` | `[?]` | — | — | Stamdata | — |
| **Norse Atlantic ASA / Norse Atlantic Airways AS (NO)** | NO0013639088 (USD 30m 8.5% senior unsecured convertible 2025/27, ASA); USD 52m 15% senior secured facility (Aug 2026, Airways AS) | Other (airline) | USD 82m | ~800 | 25 Nov: "financial situation is critical"; flights stopped; **the operating subsidiary Norse Atlantic Airways AS filed for bankruptcy: an event of default under the convertible (Clause 17.1(e))**; a bondholder seeks contact with others | 26–27 Nov 2026 | **y** (bankruptcy) | `[?]` (Watch from 6 Oct at an assumed ~95) | ~95 assumed / ~40 assumed (facility) | `[?]` (estate) | Stamdata (S42: NT notice 27 Nov); `docs/hy-issuers.md` (26 Nov) | Heimdal Høyrente 0.80%, Pluss 2.10% (facility, `[A]`) |
| Magle Chemoswed Holding AB (SE) | SE0025197403 (SEK ≤ 350m senior secured 2025/28); NO0013758086 (SEK 203.3m super senior, Aug 2026) | Other (pharma) | SEK ≤ 553m | ≤ 330 (senior) + ~195 (super senior) | Restructuring written procedure on the senior bonds (13 Jul 2026; terms `[?]`); new super senior bonds 27 Aug. **Nov: PIK on the super senior approved by written procedure (17–26 Nov; 6% PIK + 5% cash for the first period)** | 13 Jul 2026; 26 Nov | y `[A]` (Jul restructuring; the PIK is a further amendment) | `[?]` | `[?]` | `[?]` | Stamdata (S42) | — |
| North Investment Group AB (SE) | SE0015938493 (SEK 285m senior secured FRN 2021, written down in the 2025 swap) | Real Estate / Other `[?]` | SEK ~197m `[A]` | ~190 | Restructured 2024–25 (extension; SEK 88m into preference shares, Nov 2025). **5 Nov 2026 interest not paid (EoD, 12 Nov); minimum-cash breach; standstill with > 2/3 of holders to 28 Feb 2027** | 5 Nov 2026 | n (re-default; first default 2024–25 `[A]`) | y (post-restructuring) | `[?]` | `[?]` | Stamdata (S42); Cision releases 2024–25 | — |
| Esmaeilzadeh Holding AB (EHAB) (SE) | SE0024990311 (SEK 1,649m senior secured fixed 2025/28) | Finance (investment holding) | SEK 1,649m | ~1,570 | **Written procedure 18 Nov: debt-to-equity swap, all bonds into 90% of the shares of a new MidCo; ad hoc group ~33% (Nordic Credit Partners, Ridge Capital and others); vote 7 Dec**; FDI approvals needed | 18 Nov 2026 (summons) | **pending** (an FTD if adopted) | `[?]` (76.25 at FF's exit, 2026) | `[?]` | 90% of MidCo equity, value `[?]` | Stamdata (S42) | Fondsfinans exited by Aug (`docs/hy-issuers.md`) |

- **Routine, technical or credit-positive notices** (no FTD; counted in Default tracking): Island
  Offshore (legacy), Storsala (2-day delay), Galileo (2025 default; SPV shares out 4 Nov), Rebellion,
  DistIT and Futura (watchlist), Solis (legacy, earlier default), Specac (late accounts), Kistos (escrow waiver, adopted 20 Oct,
  0.10% fee), Eldorado (terms amended; first contract), Brightstar (hedge counterparty), Keystone
  (minimum-liquidity covenant, 100% vote), Holmström (disposal amendments), Elcano (EGM on its
  refinancing), Konzmann (issuer substitution into Nimlas, consent fee paid 20 Nov), Thon, Banco
  Plata, Grøntvedt, Jacktel (change-of-control repurchase), Wallenius Wilhelmsen (buy-back); calls
  and refinancings by Ventura, Airswift, First Mover, Pearl Petroleum (USD 500m closed 9 Nov after the
  Khor Mor attack), Shamaran, Andfjord, Avarda, Fortaco, Ellos, Pamica, MacGregor, CA Fastigheter and
  Holmström. Legacy defaults: Greenbit (NOK 130.6m paid 12 Nov), Kvalitena (bankrupt Apr 2025), Prfx
  (unpaid since May 2024; demand for payment), Lauritz, Brödernas. Geoquip Marine (EUR 200m 2025/29):
  a bondholder board observer since the Aug written resolution (Watch). September procedures not
  read: Ocean Yield, DEAG, Jasmine Energy, Acroud (withdrawn); waiver Conapto.

### Watchlist — names not held (status scale, skill Definitions)

The held names (HX, Booster, Jøtul, Hofseth, Sigma and Flora, Magnolia, Varel, Shearwater, Tullow,
Viaplay, W&T, Foxway, Trustly, Intrum, Convene, Norse, EHAB) are in the master watchlist in
`docs/hy-issuers.md`, with entry dates and an outcome record.

| Issuer | ISIN | Status | Outstanding NOKm | Price / spread | Maturity | Trigger |
|---|---|---|---|---|---|---|
| Dooba Finance AB | NO0013739201, NO0013219493 | Vote or standstill (events of default) | ~1,030 | `[?]` | 2029 / 2031 | Cross-default and missing accounts; information public by 30 Nov |
| Engebø Rutile and Garnet AS | NO0012734112 | Vote or standstill (forbearance on existing events of default; priming super senior bridge) | ~1,730 | `[?]` | 2027 | Bridge funding and forbearance to an extended waiver date; FTD pending `[A]` |
| Achilles Capital AB | SE0015797683 | In restructuring (extension Apr–Jun 2026; 19 Oct interest unpaid; events of default 4 Nov) + maturity flag (30 Apr 2027; EUR 100m due 31 Dec 2026) | ~1,770 | `[?]` | 30 Apr 2027 | Collections behind plan; ad hoc group led by Arrow; recovery `[?]` |
| Proximar Seafood AS | NO0012733387 | In restructuring (interest due 27 Oct unpaid) | ~300 | `[?]` | past 2025 maturity (extended) | Funding talks with main shareholders |
| Calligo (UK) Limited | NO0011179806 | In restructuring: bonds written down to zero for equity (5 Nov) | ≤ ~520 | — | — | Leaves the list when the equity value (recovery) is logged |
| Point Properties Portfolio 1 AB | SE0015556535 | In restructuring (FTD y `[A]`) + maturity flag | ~200 (SEK 212m) | `[?]` | 30 Nov 2026 (30 Dec if the 11 Dec vote passes) | Portfolio sale needed to redeem; "to avoid" bankruptcy |
| Caybon Holding AB | SE0023950902, SE0021923562, SE0017084478 | In restructuring (debt-to-equity swap into Caybon LP adopted 17 Nov) | ~430 | `[?]` (85.5 at end-2025) | 2028–30 | Leaves the list when the Caybon LP equity and new bonds are valued |
| North Investment Group AB | SE0015938493 | In restructuring (5 Nov coupon unpaid; re-default after the 2025 swap) | ~190 | `[?]` | `[?]` | Standstill to 28 Feb 2027; minimum-cash breach |
| Magle Chemoswed Holding AB | SE0025197403, NO0013758086 | In restructuring (July restructuring; super senior PIK, Nov) | ~525 | `[?]` | 2028 | Next PIK election and cash coupon `[?]` |
| Oceanity (Compagnie Maritime Monégasque OSV) | NO0013509034 | Vote or standstill (covenant breaches restated 13 Nov; waiver talks) | ~585 | `[?]` | 2029 | Waiver or acceleration |
| Geoquip Marine Services | NO0013511121 | Watch (bondholder board observer since the Aug written resolution) | ~2,140 | `[?]` | 2029 | Bondholder meeting with the observer 2 Dec |
| Solteq Oyj | FI4000442264 | Vote or standstill (FTD `[?]`) | `[?]` | `[?]` | `[?]` | Written procedure, revised proposal, 17 Sep |
| Rebellion Capital AB | SE0023113790 | Watch (the vote was a compensated covenant reset) | ≤ ~960 | `[?]` | 2028 | Leverage covenant 4.5x → 5.5x (leverage 3.99x at 30 Jun); next: Q3 report |
| DistIT AB | SE0015949359 | Watch (routine working-capital amendment; post-restructuring) | `[?]` | `[?]` | 19 May 2028 | Restructured 2025 (debt-to-equity swap; interest deferral option) |
| Futura Resources | `[?]` | Watch | `[?]` | `[?]` | `[?]` | Trustee's technical review of the mines |
| Taptravel Nordic AB | NO0013699975, NO0013326041 | In restructuring (missed interest 3 Jul and 3 Oct) | `[?]` | `[?]` | Dec 2029 (super senior), Apr 2030 (senior) once effective | Recapitalisation approved 9 Nov (share issue, longstop 31 Mar 2027); new procedure after a subsidiary bankruptcy, vote 16 Dec; recovery `[?]` |
| Cabonline Group Holding AB | SE0017767346 + 1 | In restructuring (interest deferral) | ~1,170 | `[?]` | `[?]` | Recovery `[?]` |
| Catena Media plc | SE0014262192 | In restructuring (interest deferral) | `[?]` | `[?]` | `[?]` | Recovery `[?]` |
| SIBS AB | SE0023112487 | In restructuring (debt-to-equity conversion, effective 9 Oct) | ~610 | `[?]` | `[?]` | First default in 2025 or 2026 `[?]` |

- Names in restructuring stay on the list until their recovery is logged (the price ~30 days after
  the event, or the ultimate outcome).

### Maturity wall (year × sector, NOKbn)

`[?]` Not available from public sources read (Stamdata statistics need a licence). Open checkpoint 7.

### Sources

| ID | Source | Content | Definition / universe | Observed / published |
|---|---|---|---|---|
| S1 | Nordic Trustee / Ocorian, *Nordic Corporate Bond Market Report 2025* (PDF) | Market size, sector shares, FTD rates, issue spreads, NBP index returns, covenants, definitions | NT/Stamdata HY classification; FTD = first-time defaults ÷ outstanding (LTM chart; annual sector table) | YE-2025 / Feb 2026 |
| S2 | Norges Bank, MPR 3/26 and dataset `data-mpr-3-26.xlsx` | Policy rate and 3M money-market path (quarterly), macro projections, normal rate 3.2% | Quarterly averages | 24 Sep 2026 |
| S4 | Riksbank, MPR September 2026 (PDF) | Sweden GDP, unemployment, policy path | Annual / quarterly | 24 Sep 2026 |
| S5 | Heimdal Høyrente monthly reports, Aug 2025–Sep 2026 | Spread series (Nordic/Norway), DNB Carnegie index returns, issuance, fund metrics | As quoted; provider `[?]` | Monthly |
| S6 | Heimdal Høyrente March and April 2020 reports | Shock calibration (−15.6% month; yield 5.7% → 12.7%) | Fund NAV | Mar/Apr 2020 |
| S8 / S17 / S25 / S33 | Stamdata news (public, read in the in-app browser) and notice PDFs: pages 1–5 (read 5 Oct), 1–3 (17 Oct), 1 and 3 (24 Oct), 1–2 (5 Nov) | Distress and routine notices 1 Sep–5 Nov 2026 | Stamdata tags | 5 Oct–5 Nov 2026 |
| S10 | BNP Paribas AM, "Talking heads: Nordic high-yield bonds" | Market > EUR 70bn, spread 460 bp, FRN 55%, default 5.4% since 2007, international issuers 56% of 2026 issuance | Manager commentary `[E]` | 27 Aug 2026 |
| S11 | Bloomberg via Swissinfo, "Souring bond deals threaten to undermine a Nordic credit boom" | LR Health & Beauty, Nordwest Industrie, Flora Food | Press `[E]` | 24 Feb 2026 |
| S12 | Finanstilsynet, *Finansielt utsyn*, June 2026 | Low risk premiums; real-estate development stress | Supervisor `[E]` | Jun 2026 |
| S13 | TradeWinds / search summaries | Norwegian oil and gas bond default rate ~23% (2016); Nordic spec-grade 8.02% end-2016 vs 4.50% end-2015 | Grade C `[E]`, definition unclear | Historical |
| S16 | NHH master theses (open access) on Norwegian HY default and recovery | Recovery comparable to international; security adds little | Academic `[E]` | Various |
| S21 | IMF WEO October 2026, via Placera (Finwire) 13 Oct | Norway 1.5% / 1.3% (2026–27) | Total GDP `[E]` | 13 Oct 2026 |
| S22 | fondsfinans.fundlist.com holdings, High Yield and Kreditt (Morningstar) | Holdings prices at 30 Sep | Dirty prices | 30 Sep 2026 |
| S23 | DNB, "Uncovering the dark side of high-yield vintages" (via search, Feb 2026) | ~12% lifetime hard defaults (2015–22), timing of defaults, faster 2023–24 cohorts | DNB credit research `[E]` | Feb 2026 |
| S29 | SCB, Arbetskraftsundersökningarna (AKU), September 2026 | Swedish unemployment 8.7% SA, 8.1% unadjusted | LFS, 15–74 | 16 Oct 2026 |
| S31 | Norges Bank press release "Policy rate kept unchanged at 4.5 percent" | Decision, assessment, guidance; MPR 4/26 on 17 Dec | Primary | Meeting 4 Nov; published 5 Nov 2026 10:00 |
| S32 | Riksbank press release "Policy rate raised to 2 per cent", Monetary Policy Update November 2026, and minutes of 3 Nov (published 10 Nov) | Decision (2.00% from 11 Nov), guidance, Q3 GDP +0.4%, CPIF, risks; board views on further hikes | Primary | 4–10 Nov 2026 |
| S34 | Norges Bank API (KPRA, NOWA, GOVT_GENERIC_RATES, GOVT_ZEROCOUPON, FCI, EXR) and press releases on FX transactions (30 Sep, 30 Oct) | FX at 30 Sep; policy rate, NOWA, T-bill, 3Y, 10Y, zero curve (4 Nov), FCI (29 Oct), FX and I-44 (5 Nov); FX purchases NOK 176m a day (Sep–Nov) | Daily; monthly | 30 Sep–5 Nov 2026 |
| S35 | SSB tables 07129 (retail, 28 Oct), 13760 (LFS, 22 Oct) and 14706 (CPI, to 2026M10); NAV press release (30 Oct); Norges Bank `data-mpr-3-26.xlsx` Data C | Retail Sep −0.4% m/m; LFS 4.6%; registered unemployment 2.0% SA (Oct); October CPI 3.6 / CPI-ATE 2.7 vs MPR 3.8 / 2.7 | Official statistics | Sep–10 Nov 2026 |
| S36 | `docs/hy-issuers.md` (Heimdal October reports dated 30 Oct); FRED (BAMLHE00EHYIOAS, BAMLH0A0HYM2, SOFR, IR3TIB01SEM156N, IR3TIB01NOM156N); Yahoo `0P0001SXZ4.IR` | Nordic spread 490 bp, DNB Carnegie −0.2% (Oct), issuance; Euro / US HY OAS 345 / 332 (4 Nov); SOFR 3.94; STIBOR 3M 1.94 (Sep); NIBOR proxy 4.80 (Sep); FF HY B NAV to 3 Nov | As stated; OAS context only | 30 Oct–4 Nov 2026 |
| S37 | Upstream baselines of 28 Nov: `docs/oil-market-bbb.md`, `docs/rig-market-bbb.md`, `docs/supply-market-bbb.md`, `docs/oil-shipping-bbb.md` (Interface and change log) | Energy row drivers; Brent 80 / 73 / 72; drillship $420k / 93%; Suezmax 39 / 27 | As stated there | 28 Nov 2026 |
| S40 | Taptravel releases on MFN (24 Oct, 9 Nov) | Vote outcome, conditions precedent, longstop, new terms | Issuer | 9 Nov 2026 (read 11 Nov) |
| S41 | DNB Capital Markets Day view as briefed by the update chain (not found in a primary source `[E]`) | DNB rate and GDP cross-check | As stated | 10 Nov 2026 |
| S42 | Stamdata news, `stamdata.com/news?pageSize=100` page 1 (30 Oct–27 Nov), read 28 Nov in the in-app browser; notice PDFs (Norse, EHAB, NIG, Booster, Point, Caybon, Taptravel, Magle, Oceanity, Geoquip, Pearl, Greenbit, Kvalitena, Prfx) | November distress and routine notices | Stamdata tags | 27 Nov 2026 |
| S43 | SSB API table 09190 (quarterly national accounts, updated 26 Nov) and 13760 (LFS, 25 Nov); SSB national accounts page; Norges Bank `data-mpr-3-26.xlsx` sheets Data C (Table 2d, quarterly mainland GDP) and Data D | Mainland Q3 +0.1% q/q, revisions, demand components; LFS 4.7%; MPR Q3–Q4 projection 0.3 | Official statistics; SA volume | 25–26 Nov 2026 |
| S44 | bluegamma.io NOK swap rates vs 6M NIBOR (27 Nov 14:58 London, and 26 / 20 Nov columns); Norges Bank API (GOVT_ZEROCOUPON, GOVT_GENERIC_RATES, NOWA, KPRA, FCI to 26 Nov; EXR 27 Nov) | Market NIBOR path; T-bills, bonds; FX for log volumes | Mid swap rates; zero-coupon yields | 26–27 Nov 2026 |
| S45 | FRED (BAMLHE00EHYIOAS, BAMLH0A0HYM2, BAMLH0A3HYC, SOFR, DGS2) to 26 Nov; Yahoo `0P0001SXZ4.IR` to 26 Nov; DNB Carnegie Nordic HY October note (3 Nov) via search summary; HedgeNordic (12 Nov, via AlphaMaven) | Global HY context; fund proxy; DNB Carnegie spread 492 bp and new issues 589 bp; new issues "mid-to-high 500s" | OAS context only; DNB figures `[E]` (page not readable by fetch) | 3–26 Nov 2026 |

- **Input assessment:** the user's link (NT 2025 report) is the anchor for size, sectors and FTD. It
  gives Energy only as E&P + Service combined in the Nordic chart and leaves out shipping FTD, so the
  shipping row is `[A]`.
