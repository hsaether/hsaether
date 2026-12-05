# Nordic HY Market BBB — 5 December 2026 (weekly run; November anchor 500 bp; P2 horizon blend applied)

**Status:** Final · weekly update **Sat 5 Dec 2026** (Steps 0–12) · skill `hy-market-bbb` revision **2026-11-29.3**, `iaf-valuation` **2026-11-27.1** · **HY Market BBB changed: method P2 (horizon blend of the non-energy Base FTD) lifts the market FTD 2028–29 3.5 / 3.5 → 3.55 / 3.7, and the stub takes the November index (+0.3%) and anchor (500 bp): HY reference E / R 0.254 → 0.244.** NIBOR path (market path within 0.10 pp), spread path, LGD, GDP, scenarios kept; P7 (E&P reads TTF) and P9 (cross-asset Bear check) applied, no value moved · as of **5 Dec 2026** (swaps 4 Dec, government curve 3 Dec, Stamdata to 4 Dec) · **stale after 17 Dec 2026** (MPR 4/26; earlier on the triggers below).

## Interface (values other documents read)

As of **5 Dec 2026** (stub on the October and November index returns and the 30 Nov anchor; FTD 2028–29 on the P2 blend; NIBOR Base of 28 Nov re-tested on 3–4 Dec curves; credit path of 5 Nov). Cells Bear / **Base** / Bull; one value = Base or common to all scenarios. Window = stub Q4-26 + 2027–2029 (T = 3.24 years from 1 Oct 2026). Returns in NOK, hedged, before fees. 25/50/25 is a labelled convention, never a probability. Ranges and method: "Paths: basis and ranges". Tags: `[F]` fact · `[E]` external forecast or secondary · `[A]` own assumption · `[?]` unknown.

**Turn calls (5 Dec 2026; Leading view, Step 4b; probabilities are our own estimates, not the 25/50/25 convention). No call met the rule (≥ 2 families, ≥ 60%): credit Base, GDP and NIBOR kept.**

| Row | Call vs Base | Prob. | Families | Base moved? | Market vs Base | Reversal / confirmation (date) |
|---|---|---|---|---|---|---|
| Nordic spread 2027 (Base 490) | Wider, ~+50 bp | 50% | L2 Nordic −1 (anchor 490 → **500** at 30 Nov; DNB Carnegie 492 → **506**; fund-implied +8 to +22 bp in the quality funds) · L1 −1 (**new: November issuance ~EUR 0.7bn**, "fell markedly"; investors "more selective") · L4 −1 (~13 distress issuers in November) · against: L2 global +1 (US HY OAS 377 → **348 bp**, Euro HY 359 → 351, CCC 14.17 → 13.50%, 26 Nov → 3 Dec; iTraxx Crossover −22 bp in November); Pair Finance priced at 615 bp and "well received"; Heimstaden hybrids +7–8 points | No (watch: the Nordic move was +10 bp, global credit reversed) | ~At Base (500 vs 490) | December anchor (~5 Jan): ≥ 540 bp confirms (and tests 550); ≤ 460 reverses |
| Energy rows (E&P, Oil Service) 2027–28 | Flat (no energy call) | 60% | L6 0 (OPEC+ 29 Nov kept targets, 2027 baselines deferred to 6 Jun; Brent Dec-27 76.9 on 4 Dec vs 77.0; TTF read in the E&P row, P7: Base unchanged) · L5 0 | No | — | An oil or gas turn call; OPEC/IEA December reports (~11 Dec) |
| FTD market 2027 (Base 3.0%) | Higher, toward 4% | 50% | L4 −1 (~13 distress issuers in November; HX super senior standstill 30 Nov; Point Properties' maturity default 3 Dec) · L1 −1 (issuance) · L3 −1 (mainland Q3 +0.1%) · against: the replica pace over 1 Sep–4 Dec is ~1.5% a year, half of Base; the size is short of the 1.0 pp minimum | No (watch) | — | > 10 distress issuers a month for 3 months (November the first); EHAB vote 7 Dec |
| NIBOR path (Base = market path) | Kept: market 4.89 / 4.57 / 4.36 vs Base 4.79 / 4.49 / 4.31 (gaps +0.10 / +0.08 / +0.05, all below 0.25) | — | NOK swaps 4 Dec (1Y 5.03, 2Y 4.86, 3Y 4.71, 4Y 4.59) +6 to +9 bp since 27 Nov with US yields (2Y 4.61 → 4.86; FOMC hike 9 Dec ~95% priced `[E]`); 3M NIBOR fell 4.78 → 4.67% in November (Fondsfinans) | No | Market ≈ Base | MPR 4/26 (17 Dec): read against the market path |
| Norway mainland GDP 2027 (Base 1.0%) | Lower, ~0.7% | 45% | L3 −1 (Q3 +0.1% q/q; investment −1.8%) · L5 −1 (market rate path below MPR 3/26 in 2028) · against: NAV unemployment 2.0% in November (unchanged), consumption +1.5% q/q | No (watch; short of the 0.5 pp minimum) | — | MPR 4/26 GDP path (17 Dec); Q4 accounts (Feb 2027) |
| Swedish real estate (secondary) | Weaker | 50% | L3 −1 (Riksbank 2.00%, more hikes signalled) · L4 −1 (Point Properties missed its 30 Nov maturity: event of default 3 Dec) · L1 +1 (Heimstaden hybrids +7–8 points; Magnolia gets SEK 200m of equity for a maturity extension) | No (watch) | — | Riksbank MPR (16 Dec); Point vote (11 Dec) |

- **Scorecard (5 Dec):** spread wider (18 Nov) — open (500: neither ≥ 540 nor ≤ 460); energy flat — confirmed through OPEC+ (kept open); FTD higher, Swedish RE weaker, GDP lower — open. No call closed; hit rate n/a.
- **For fund analyses:** **reference E / R 0.254 → 0.244** (E 2.15 → 2.07 pp, R 8.47 pp): P2 lifts Base EL 2028–29 1.93 / 1.93 → 1.95 / 2.04 (−0.04 pp a year on the window), and the November index (+0.3%, below a month's carry) lowers the stub 1.14 → 0.77 while the 2027 pull-back from 500 to 490 bp adds +0.25. Fund rows apply P2 to their performing loss (q × row FTD × LGD) on the same basis, so the market and the funds move together. Shock reading 0.216 → 0.202.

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
| **Market NIBOR path (= Base where the gap ≥ 25 bp)**: NOK swaps vs 6M NIBOR (4 Dec) less 0.10 basis `[A]` / government forwards (3 Dec) + 0.28 `[A]` | — | 4.90 / 4.88 | 4.57 / 4.58 | 4.30 / 4.43 | — |
| Norges Bank MPR 3/26 path (reference; MPR 4/26 on 17 Dec) | — | 4.79 | 4.39 | 3.86 | — |

**Credit and return** (FTD, LGD and EL in % a year; returns in %)

| Row Bear / Base / Bull | Stub Q4-26 | 2027 | 2028 | 2029 | Window (ann.) | Mid-cycle |
|---|---|---|---|---|---|---|
| Nordic HY spread, annual avg (bp) | 495 / 495 / 495 | 680 / **490** / 440 | 720 / **490** / 400 | 570 / **495** / 410 | — | 575 / 500 / 450 |
| Nordic HY spread, year-end (bp) | 500 / 500 / 500 | 850 / **490** / 390 | 650 / **495** / 400 | 520 / **500** / 420 | — | — |
| FTD rate Nordic HY (%) | 3.0 / 3.0 / 3.0 | 5.6 / **3.0** / 2.3 | 8.6 / **3.55** / 2.2 | 6.6 / **3.7** / 2.3 | — | 5.5 / 4.0 / 3.0 |
| FTD O&G E&P (%) | 3.0 / 3.0 / 3.0 | 8.0 / **3.0** / 2.5 | 15.0 / **3.5** / 3.0 | 12.0 / **4.0** / 3.0 | — | 9.0 / 5.0 / 4.0 |
| FTD Oil Service (%) | 1.5 / 1.5 / 1.5 | 4.0 / **1.5** / 1.0 | 12.0 / **1.5** / 1.0 | 10.0 / **1.5** / 1.0 | — | 7.0 / 3.0 / 2.0 |
| FTD Shipping (%) | 1.5 / 1.5 / 1.5 | 3.0 / **1.5** / 1.0 | 7.0 / **2.5** / 1.5 | 6.0 / **3.5** / 2.0 | — | 5.0 / 3.0 / 2.0 |
| FTD Real Estate (%) | 2.5 / 2.5 / 2.5 | 5.0 / **2.5** / 1.5 | 6.0 / **2.5** / 1.5 | 4.0 / **2.5** / 1.5 | — | 4.0 / 2.5 / 1.5 |
| FTD Other non-energy (secondary, %; Base blended, P2) | — | 6 / **3.5** / 2.8 | 8 / **4.2** / 2.5 | 6 / **4.3** / 2.5 | — | — / 4.5 / — |
| LGD Nordic HY (%) | 55 / 55 / 55 | 65 / **55** / 50 | 65 / **55** / 50 | 65 / **55** / 50 | — | 60 / 55 / 50 |
| Expected loss Nordic HY (% p.a.) | 1.65 / 1.65 / 1.65 | 3.64 / **1.65** / 1.15 | 5.59 / **1.95** / 1.10 | 4.29 / **2.04** / 1.15 | — | 3.3 / 2.2 / 1.5 |
| Nordic HY total return | 0.8 / 0.8 / 0.8 | −0.2 / **8.3** / 11.0 | 10.8 / **7.3** / 7.1 | 8.2 / **7.1** / 6.1 | 5.9 / **7.2** / 7.7 | 5.7 / 6.3 / 6.5 |
| Nordic HY excess return over NIBOR | −0.4 / −0.4 / −0.4 | −4.4 / **3.50** / 6.30 | 7.2 / **2.83** / 2.95 | 4.7 / **2.79** / 2.45 | 2.1 / **2.67** / 3.45 | 2.5 / 2.8 / 3.0 |
| Norway HY total return | 0.8 / 0.8 / 0.8 | −1.2 / **8.7** / 11.4 | 11.6 / **7.6** / 7.5 | 8.7 / **7.4** / 6.4 | 6.0 / **7.6** / 8.0 | 5.8 / 6.5 / 6.7 |

**References, scenarios, triggers and signposts**

| Item | Value |
|---|---|
| HY market reference E / R (fund rule) | **0.244** (5 Dec; 0.254 from 5 Nov to 28 Nov) = E **2.07** pp ÷ R **8.47** pp. E = Base window excess 2.67 pp less the 0.6% fee convention; R = Base 2027 (8.29) − Bear 2027 (−0.18). Sensitivity with Bear read as a shock (+420 bp from the start, YE-27 920): R 10.22, E / R 0.202 |
| NIBOR window for E / R | Base **4.55%**: the Base 3M NIBOR path (4.80 stub, 4.79 / 4.49 / 4.31) averaged over the 3.24-year window, stub weighted by its length `[A]`. Base window return 7.2% = NIBOR + 2.67 pp (excess against the geometric NIBOR window, 4.57%) |
| Cross-asset Bear check (P9; `docs/equity-market-bbb.md` (Equity Market BBB) Interface, 28 Nov) | HY Bear 2027 excess −4.4 pp against Oslo −31.9 and World (NOK) −21.6 pp: ratio **0.14 / 0.20** (shock reading −6.1 pp: 0.19 / 0.28). Same macro story (oil and gas Bear from one Iran–USA deal, recession H1 2027, Norges Bank to 3.50%, mainland −0.5%, Nordic spread YE-27 850); equity adds the AI Bear and a weaker krone, which a NOK-hedged FRN market does not carry. Level reading kept; the shock reading stays the upper-bound sensitivity |
| Bear macro | Global recession from H1 2027 on top of oil Bear (Brent 65 / 60 / 60): Norway mainland −0.5% (2027), NAV unemployment 3.0% (2028); Sweden GDP 0.0% (2027), unemployment 9.4% (2028); Norges Bank cuts from Q2-27 to 3.50% by Q4-27, 3.25% in 2028–29; new-issue window shut for 2–3 quarters |
| Scenarios (25 / 50 / 25) | **Bear:** oil and gas Bear (durable Iran–USA deal + OPEC+ market-share fight; TTF 45 / 26 / 21) + recession + global HY repricing; spreads YE-27 850 bp (mid-2027 peak ~900), FTD peak 8.6% (2028). **Base:** market NIBOR path (4.8 / 4.5 / 4.3%); mainland GDP ~1%; oil Base (Brent 80 / 73 / 72; TTF 64 / 37 / 28); spreads near the 500 bp normal; FTD 3.0 / 3.55 / 3.7%. **Bull:** soft landing; first Norges Bank cut Q3-27; oil Base; spreads ~390–410 bp; FTD ~2.2% |
| Bear refinancing (IAF; DOF, Scatec) | Add ~300 bp to the issuer's spread and assume no market access for 2–3 quarters in 2027. Nordic Bear spread year-end 850 / 650 / 520 bp (2027–29); Norway ~35 bp wider |
| Norway HY | Spread ≈ Nordic + 35 bp (~535 bp now `[A]`). FTD on Norwegian sector weights: Base 2.9 / 3.4 / 3.6 (P2), Bear 5.5 / 9.0 / 7.0 |
| Norges Bank | 4.50%, held 5 Nov ("elevated for a time", ready to hike); next decision and MPR 4/26 on 17 Dec 2026. Base is the market path; the MPR 3/26 path is 0.0 / 0.1 / 0.45 pp below it (2027–29) |
| Riksbank (Swedish issuers) | 2.00% from 11 Nov 2026; further hikes likely over the coming year, ~2.4% by Q3-27 on the Riksbank's own path `[E]` (a reading, not a STIBOR path set here). Sweden HY (secondary, low confidence): Base FTD 3.0%, NOK-hedged return ≈ 7.5 / 7.2 / 7.1% (NIBOR + 440 − 165 bp) |
| New-issue spreads (IAF) | 2025 averages: E&P ~620 bp, Oil Service ~520 bp (Norway), Real Estate ~430 bp. October new issues averaged 589 bp (DNB Carnegie `[E]`); November: Pair Finance (German debt collector) at 615 bp `[F]` (Fondsfinans). The secondary market is ~70 bp wider than at end-September |
| Status scale (watchlist; skill Definitions) | Watch · Stressed · Distressed · Vote or standstill · In restructuring. Year-1 status values used: Watch 5% · Stressed 10% · Distressed 20% · Vote or standstill 50% |
| Recalibration triggers (stale earlier than 17 Dec) | MPR 4/26 (17 Dec) needs a full run: move Base if its path or the market path sits ≥ 0.25 pp from Base in a window year · December anchor (~5 Jan) ≥ 50 bp from 490 · December issuance below NOK 10bn would make two months (Bear signpost; December is seasonally slow, so read it with Stamdata's new terms) · EHAB vote (7 Dec) adds ~NOK 1.6bn to the 2026 replica if adopted (no row moves on it alone) |
| Signpost states (5 Dec) | No Bear or Bull threshold crossed. Nordic spread 500 bp (30 Nov; Bear > 550 / Bull < 400) · distress notices ~13 issuers in November, the first month above 10 (Bear: 3 months) · **issuance ~EUR 0.7bn (~NOK 7.5bn) in November, the first month below NOK 10bn** (Bear: 2 months) · NAV unemployment 2.0% SA (Nov), at the Bull threshold · CPI-ATE 2.7% (Oct), on path · Nordic–Euro gap ~150 bp (500 vs 351) · US HY OAS 348 bp (3 Dec; Bear > 450) · Brent Dec-27 76.9 (4 Dec) vs Bear < 70 |

## Metadata

- **Analysis date:** Sat 5 Dec 2026 (cut-off 12:00 Europe/Oslo): Heimdal and Fondsfinans November
  reports (30 Nov, published 3–4 Dec); NOK swaps 4 Dec 15:12 London; Norges Bank API to 3 Dec (zero
  curve, T-bills, NOWA, FCI), FX 4 Dec; FRED to 3 Dec (payrolls 4 Dec); Yahoo NAVs to 3 Dec; Stamdata
  feed to 4 Dec; upstream baselines of 28 Nov (supply re-run 5 Dec, kept). Previous baseline 28 Nov
  (7 days).
- **Status: Final.** Weekly run (Steps 0–12) with method 2026-11-29.3: P2 applied (non-energy Base
  FTD blended toward mid-cycle in 2028–29), P7 (E&P reads TTF) and P9 (cross-asset Bear check) run
  with no value moved; the stub takes the November index and anchor. NIBOR, spreads, LGD, GDP,
  scenarios, weights and mid-cycle re-tested and kept. Known weaknesses: the 2026 default log is
  incomplete for Jan–Aug; the anchor series starts in Aug 2025; watchlist volumes are mostly `[?]`.
- **Skill revisions:** `hy-market-bbb` **2026-11-29.3**; `iaf-valuation` **2026-11-27.1** (time grid
  and scenario convention only). Spread path set 5 Nov (2026-10-24.1); NIBOR path 28 Nov (2026-11-18.2).
- **Stale after 17 Dec 2026** (MPR 4/26 needs a full run), or earlier on the recalibration triggers
  in the Interface.
- **Inputs used** (upstream read 28 Nov at their Interface; none changed since; equity and hy-issuers
  are loop inputs that move no HY value):

| Input | Used for | Reading |
|---|---|---|
| Oil Market BBB (28 Nov; stale 28 Dec) | E&P row on Brent **and TTF** (P7); scenario mapping (Bear = oil and gas Bear, Base and Bull = oil Base); stagflation side case = oil Bull | Brent 80 / 73 / 72 (mid-cycle 70, Bear 65 / 60 / 60); TTF 64 / 37 / 28 €/MWh (mid-cycle 26, Bear 45 / 26 / 21). OPEC+ 29 Nov held targets: no re-run |
| Rig Market BBB (28 Nov) | Oil Service row (drillers) | Drillship Base $420k, MCU 2027 93%: no row change |
| Supply Market BBB (re-run 5 Dec, kept) | Oil Service row (OSV, subsea) | No value moved: no row change |
| Oil Shipping BBB (28 Nov) | Shipping row (tanker part) | Suezmax 2028–29 39 / 27: below the 2.0 pp sector minimum |
| Equity Market BBB, `docs/equity-market-bbb.md` (28 Nov; loop) | Cross-asset Bear check only (P9) | Bear 2027 Oslo −27.7%, World (NOK) −17.4%; Bear NIBOR 4.21 |
| `docs/hy-issuers.md` (30 Nov; loop) | Held-name events behind the default log | Norse parent bankrupt 30 Nov (recovery 25 nominal, range 10–40); HX super senior notes: event of default, standstill to 15 Feb 2027 |

- **Series used** (skill "Fixed series"): spread "Kredittpåslag Norden", monthly, Heimdal reports
  (provider not named `[?]`; from Aug 2025): **November anchor 500 bp** (30 Nov; October 490) `[F]`.
  DNB Carnegie's own index spread, **506 bp at end-November (+13 bp**, "driven by single companies that
  have struggled for a while"; Fondsfinans November report `[E]`), is a cross-check only. Monthly
  index return: DNB Carnegie Nordic HY as quoted by Heimdal (+0.3% Nov, +5.9% YTD) `[E]`; Fondsfinans
  quotes +0.2% and +5.8% (variant `[?]`). Annual return and FTD: Nordic Trustee 2025 report.
- **Stamdata scan coverage** (stated here only; the issuer and fund files refer to it):
  **market-wide feed 1 Sep–4 Dec 2026** (S8, S17, S25, S33, S42, S48); **held companies** issuer by
  issuer to 30 Nov (`docs/hy-issuers.md`). August market-wide `[?]`; Jan–Jul 2026 from press and later
  notices only.
- **FX** (Norges Bank): 30 Sep 2026 (holdings prices) USD/NOK 9.6006 · EUR/NOK 10.9015 · SEK/NOK
  0.9621. **4 Dec 2026: USD/NOK 9.9514 · EUR/NOK 10.7485 · SEK/NOK 0.9566 · I-44 111.78**; log entries
  keep the FX of their run (27 Nov: USD 9.7518, EUR 10.685, SEK 0.9533; 5 Nov: 9.2984, 10.4365, 0.9501).
- **Hedge carry:** 3M NIBOR (4.67 at 30 Nov) − SOFR 3.93 (FRED, 3 Dec) ≈ **+0.75 pp** for USD bonds
  hedged to NOK; − STIBOR 3M ~2.15 `[A]` ≈ **+2.5 pp** for SEK bonds.

## Conclusion

- **HY Market BBB changed on 5 Dec:** the P2 horizon blend (skill 2026-11-29.3) lifts the Base FTD
  2028–29 from 3.5 / 3.5 to **3.55 / 3.7%**, and the stub takes the November index (+0.3%) and the
  500 bp anchor. **Reference E / R 0.254 → 0.244.** NIBOR, spread path, LGD, GDP and scenarios kept.
- **Base:** Nordic HY earns about **7.2% a year in NOK (2.67 pp over NIBOR) through 2029** (8.3 /
  7.3 / 7.1% in 2027–29; 2027 includes +0.25 pp as the spread returns from 500 to 490). NIBOR holds
  4.8% in 2027 and eases to 4.5% and 4.3%; spreads hold near the 5.0% normal. First-time defaults rise
  from the 2025 low (2.6%) to **3.0 / 3.55 / 3.7%**: energy issuers stay healthy on the upstream
  baselines; the risk sits in sponsor-backed continental and consumer issuers and Swedish finance and
  real estate, which now fade toward their 4.5% mid-cycle beyond Year 1.
- **Rates and macro:** Norges Bank held 4.50% on 5 Nov; MPR 4/26 on 17 Dec. The market path (4.89 /
  4.57 / 4.36, 3–4 Dec) sits within 0.10 pp of Base: NIBOR kept. 3M NIBOR fell 4.78 → 4.67% in
  November, then NOK swaps rose 6–9 bp this week with US yields (FOMC hike ~95% priced for 9 Dec
  despite payrolls −6k `[E]`). NAV unemployment 2.0% (November, unchanged); GDP kept (watch call ~0.7%
  for 2027).
- **Spreads:** the Nordic anchor ended November at **500 bp** (+10; DNB Carnegie 506, +13), the move
  "driven by single companies that have struggled for a while"; global HY tightened from 26 Nov (US
  OAS 377 → 348 bp). **Issuance fell to ~EUR 0.7bn in November**, the first month below the Bear
  signpost's NOK 10bn. The spread watch call (wider) gains L1 but stays at 50%.
- **Defaults:** ~13 distress issuers in November and ~4 in 1–4 Dec. Norse Atlantic ASA followed its
  airline into bankruptcy (30 Nov); HX's super senior notes are in a standstill (event of default);
  Point Properties missed its 30 Nov maturity (event of default 3 Dec; extension vote 11 Dec). The 2026
  replica is ≥ 1.6% of the market by 4 Dec (Proximar moved to 2025); the pace over 1 Sep–4 Dec (a full
  quarter now) is ~1.5% a year `[A]`, half of Base and just inside the 1.5 pp trigger band.
- **Row ranking by risk premium (spread − expected loss, Base), strongest → weakest:** (1) **Oil
  Service** ~440 bp (rig and OSV baselines firm through 2029); (2) **O&G E&P** ~430 bp, but 8.3% FTD
  in 2025 (small single-asset issuers; gas-weighted names lose more in a gas Bear, P7); (3) **Other
  non-energy** ~330 bp, where most 2026 defaults are; (4) **Real Estate** ~300 bp. Shipping: no sector
  spread `[?]`. Premiums use the 2025 new-issue spreads (NT).
- **Main Bear catalyst:** oil and gas Bear (a durable Iran–USA deal plus an OPEC+ market-share fight)
  with a global recession in H1 2027, hitting the 25% energy block and leveraged non-energy issuers at
  once: spreads ~850 bp by end-2027, defaults peak ~8.6% in 2028 (the 2016 analogue), return −0.2% in
  2027, recovered through carry in 2028–29. Not triggered (no deal; OPEC+ held targets on 29 Nov). The
  equity Bear tells the same story (P9); HY loses 0.14× Oslo's and 0.20× World's Bear excess in 2027.
- **Main Bull catalyst:** a soft landing: inflation falls faster, Norges Bank cuts from mid-2027,
  oil on its Base path, Nordic spreads towards ~390–400 bp (11.0% in 2027).

## Paths: basis and ranges

**Rates and macro**

- **Base NIBOR = the market path (18 Nov rule, skill 2026-11-18.2)** for 2028–29 (2027 within 25 bp: the
  MPR 3/26 quarters kept); policy Base = NIBOR − 0.25. **Base GDP and unemployment = Norges Bank MPR 3/26**
  (24 Sep 2026) `[E]`: mainland GDP and registered unemployment from the dataset; Sweden from the
  Riksbank MPR (Sep 2026), 2029 extended at potential `[A]`. Norwegian unemployment is registered
  (NAV), the measure Norges Bank projects. MPR 3/26 stays the anchor until MPR 4/26 (17 Dec).
- **SSB Q3 test (26 Nov) `[F]`:** mainland Q1–Q3 2026 +0.3 / +0.1 / +0.1% q/q (MPR 3/26: 0.3 in Q3);
  2026 ~1.1% `[A]` (point 0.9), 2027 leans to ~0.7% (watch call); both gaps < 0.5 pp: GDP kept.
- **Mid-cycle NIBOR:** Norges Bank's model normal rate **3.2%** (raised 0.2 pp in MPR 3/26) + the
  0.25 pp money-market premium = 3.45% `[E/A]`; neutral real rate 0.25–1.75% `[E]`; Bear 3.25% `[A]`.
- Ranges: NIBOR Base ±0.3 pp in 2027 and ±0.5 pp in 2028–29; GDP ±0.7 pp. Denmark and Finland
  (≈ EUR 1bn and 3bn, 6% of the Nordic market) are not assessed.
- **Market path (4 Dec) `[F]`, derived `[A]`:** NOK swaps vs 6M NIBOR (bluegamma, 4 Dec): 1Y 5.03, 2Y 4.86, 3Y
  4.71, 4Y 4.59, 5Y 4.50 (27 Nov: 4.97 / 4.77 / 4.63 / 4.51 / 4.42) → calendar forwards ~5.00 / 4.67 / 4.40, less a
  3M/6M basis of ~0.10 `[A]` = **4.90 / 4.57 / 4.30**. Government zero curve (3 Dec: 12M 4.626, 2Y 4.467, 3Y 4.362,
  4Y 4.291) → 4.60 / 4.30 / 4.15 + 0.28 `[A]` = **4.88 / 4.58 / 4.43**. Average: **4.89 / 4.57 / 4.36**; every gap to
  Base below 0.25, Base kept. The 0.28 is read at the 1-year point (1Y swap less basis vs 12M zero = 0.30): the
  generic 3M T-bill stepped 4.51 → 4.73 on 29 Oct (benchmark roll `[A]`). 3M NIBOR fixed 4.67 at 30 Nov `[F]`; a
  wider 3M/6M basis would lower the swap route by up to ~0.1. No term premium deducted; at −0.1 / −0.2 pp the window
  return is 7.2 / 7.1% (excess unchanged).

**Credit**

- The stub FTD and EL are annual rates; a quarter carries one quarter of them (EL 0.41%).
- Spreads: **start 500 bp** `[F]` (Nordic, end-Nov 2026, Heimdal's November reports; 490 at end-Oct).
  The stub holds 500 to year-end (no scenario spread in the stub). Norway runs about 35 bp wider (Feb
  2026: 519 vs 484; Nov 2025: 520 vs 490 `[F]`), so Norway ≈ 535 bp now `[A]`.
  - **Base:** the start is at the 500 bp normal level. The +10 bp is below the 50 bp minimum, so Base
    keeps ~490 in 2027 (a +0.25 pp pull-back in 2027) and drifts to 500 by end-2029. The risk premium
    (spread − EL) is 325 bp in 2027, above the 280 bp normal, and ~290–295 in 2028–29 as EL rises.
  - **Bear and Bull are catalyst levels** (Bear YE-27 850, mid-2027 peak ~900; Bull YE-27 390);
    their 2027 MTM is measured from the 500 start.
- Ranges (Base): spread ±60 bp in 2027 and ±90 bp in 2028–29; FTD 2.0–4.0% (2027), 2.5–5.0%
  (2028–29); LGD 45–65%. Bear FTD peak 7–10%; Bull FTD 1.5–3.0%.

**Expected return**

- The stub is one quarter, not annualised: **October −0.2% and November +0.3%** (DNB Carnegie Nordic
  HY, via Heimdal `[E]`) plus December carry at today's yield (NIBOR 4.67 + spread 5.00) less the Base
  EL pro rata (0.67) = **+0.77%**. The window is geometric over 3.24 years, including the stub.
  Cumulative: Bear +20.5%, Base +25.4%, Bull +27.0%. Forecast vs actual: November +0.3% vs ~+0.67
  carry; −0.25 is the +10 bp MTM, the rest single names. December to 3 Dec: FF HY B −0.02%, FFK +0.02%.
- Ranges (Base): 2027 6.8–9.3, 2028 5.6–8.6, 2029 5.3–8.3, window 6.2–8.0.
- Norway HY: spread +35 bp over Nordic; FTD on Norwegian sector weights (P2 on its non-energy half);
  Bear spread moves × 1.15 for the heavier energy weight `[A]`; the stub uses the Nordic index months
  (no Norway figure) `[A]`.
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

- Base is NB's quarterly path (2027 within 25 bp of the market, 4.89); the policy average above 4.50
  implies some chance of one more hike `[E]`. Bear: cuts from Q2-27 to 3.50% by Q4-27; Bull: the
  first cut in Q3-27 `[A]`. Premium 0.25 pp (Bear 0.20–0.30). Quarters average to the annual values.

## Scenario definitions

| Scenario | Weight (convention) | Rate path | Macro path | Oil BBB scenario (and sector BBBs) | Catalyst(s) | Mechanism | Earliest | Signposts |
|---|---|---|---|---|---|---|---|---|
| **Bear** | 25% | NB cuts from Q2-27 to 3.50% by Q4-27, 3.25% in 2028–29 | Global recession H1 2027; Norway mainland −0.5% in 2027; Sweden 0.0%, unemployment 9.4% in 2028 | **Oil Bear** (Brent 65 / 60 / 60; TTF 45 / 26 / 21); rig Bear, supply Bear, tanker Bear | **Energy:** durable Iran–USA deal + OPEC+ market-share fight. **Macro:** recession after the energy shock. **Market:** global HY repricing, fund outflows, a shut new-issue window for 2–3 quarters | Energy (25% of the index) loses cash flow while refinancing is shut. Leveraged sponsor-backed issuers miss on EBITDA. Spreads lead (YE-27 850 bp), defaults lag (peak 8.6% in 2028). Carry at ~7% spreads repays most MTM in 2028–29 | Q1 2027 | Oil Bear signposts (Dec-27 Brent < $70, ceasefire > 60 days) · Nordic spread > 550 bp · monthly issuance < NOK 10bn for 2 months · > 10 distress notices a month on Stamdata for 3 months · NAV unemployment > 2.6% · US HY OAS > 450 bp |
| **Base** | 50% | Market path: 4.50% held through 2027 (NIBOR 4.79), NIBOR 4.49 / 4.31 in 2028–29 | Mainland GDP ~1%; Sweden 2.4% then 1.3%; low unemployment | **Oil Base** (Brent 80 / 73 / 72; TTF 64 / 37 / 28); rig, supply and tanker Base | Higher-for-longer rates with a slowly fading energy upcycle; record issuance by foreign sponsor-backed issuers seasons into defaults in 2027–28 | Carry ~9%. FTD rises from 2.6% to 3.0 / 3.55 / 3.7%, concentrated in non-energy, non-Nordic and consumer issuers. Spreads hold near normal (490 → 500 bp) | Ongoing | Nordic spread 400–550 bp · issuance NOK 15–30bn a month · NB on path (next 17 Dec) · distress notices 3–8 a month |
| **Bull** | 25% | First NB cut Q3-27; policy 3.4% avg 2029 | Soft landing: mainland 1.5–1.8%, Sweden 2.8% in 2027 | **Oil Base** (energy cash flows stay strong) | Inflation falls faster than NB projects; global risk appetite holds; Nordic premium vs Europe narrows | Spreads compress to ~390–410 bp; FTD ~2.2%; MTM gain in 2027 | Q2 2027 | CPI-ATE < 2.5% by mid-2027 · NB signals cuts · Nordic spread < 400 bp · Nordic–Euro HY gap < 120 bp |

- **Why this Bear and not stagflation:** the alternative tail (oil Bull: renewed strikes, Brent 118;
  Norges Bank to ~5.0%; NIBOR 5.2%; spreads 600 bp YE-27; FTD 4.0%) gives about **+4.9% in 2027**
  `[A]`: FRN carry and healthy energy issuers cushion it, so it beats the Bear (−0.2%). Kept as a
  mixed path (strikes after New Year without a deal remain open in the oil baseline of 28 Nov).
- 25/50/25 is a labelled convention. Scenario-weighted window ≈ 7.0% a year (reference only).

## Return decomposition — Nordic HY, per scenario (%)

Credit duration 2.5 years, rate duration 1.2 years `[A]` (funds report 1.9–2.3 and 1.1–1.3;
FRN share 55% `[E]`, BNP AM Aug 2026). Spread MTM = −2.5 × change in year-end spread. Base has
no rate MTM because Base is the market path (18 Nov rule).

| Scenario | Year | NIBOR | Spread carry | Expected loss | Spread MTM | Rate MTM | Total | Excess |
|---|---|---|---|---|---|---|---|---|
| All | Stub Q4-26: October and November actual (DNB Carnegie, via Heimdal) | — | — | — | — | — | +0.10 | — |
| All | Stub Q4-26: December (1 month) | 0.39 | 0.42 | −0.14 | 0.00 | 0.00 | 0.67 | 0.28 |
| All | **Stub Q4-26, quarter** | 1.20 | — | — | — | — | **0.77** | **−0.43** |
| Bear | 2027 | 4.21 | 6.80 | −3.64 | −8.75 | +1.20 | −0.18 | −4.39 |
| Bear | 2028 | 3.55 | 7.20 | −5.59 | +5.00 | +0.60 | 10.76 | 7.21 |
| Bear | 2029 | 3.50 | 5.70 | −4.29 | +3.25 | 0.00 | 8.16 | 4.66 |
| **Base** | **2027** | **4.79** | **4.90** | **−1.65** | **+0.25** | **0.00** | **8.29** | **3.50** |
| **Base** | **2028** | **4.49** | **4.90** | **−1.95** | **−0.13** | **0.00** | **7.32** | **2.83** |
| **Base** | **2029** | **4.31** | **4.95** | **−2.04** | **−0.13** | **0.00** | **7.09** | **2.79** |
| Bull | 2027 | 4.65 | 4.40 | −1.15 | +2.75 | +0.30 | 10.95 | 6.30 |
| Bull | 2028 | 4.15 | 4.00 | −1.10 | −0.25 | +0.30 | 7.10 | 2.95 |
| Bull | 2029 | 3.65 | 4.10 | −1.15 | −0.50 | 0.00 | 6.10 | 2.45 |

- **Spread MTM is a timing effect:** October's and November's widening (+70 bp from end-Sep) cost
  ~1.8 pp, carried as +0.25 pp back in 2027 and ~0.5 pp a year more carry.
- **Bear drawdown inside 2027:** spreads peaking ~900 bp mid-year give a trough of about −7% `[A]`,
  milder than March 2020 (Heimdal Høyrente −15.6% in a month, yield 5.7% → 12.7% `[F]`).
- **Bear as a shock size (sensitivity, not applied):** +420 bp from the start (YE-27 920) instead of
  the 850 level gives Bear 2027 −1.9% and R 10.22. Base keeps the level reading: the analogues (2016,
  2020, 2022) peaked at 850–1,000 bp from different starts, and the equity Bear tells the same macro
  story (P9, Interface).
- **Risk premium (spread − EL), Base:** 325 / 295 / 291 bp (2027–29) vs 280 bp at mid-cycle: Base
  expected losses (1.65–2.04%) are below the 2.2% normal. Linear model: convexity, reinvestment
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
| Base | Other non-energy (secondary; blended, P2) | 3.5 (2.5–5) | 4.2 (3–6) | 4.3 (2.5–5.5) | 4.5 | 63% | `[?]` | Low |
| *Base, point in time* | *Other non-energy* | *3.5* | *4.0* | *3.75* | — | — | — | — |
| **Base** | **Nordic HY total** | **3.0** | **3.55** | **3.7** | **4.0** | 100% | — | Low–medium |
| Bear | E&P / Oil Service / Shipping / RE / Other | 8 / 4 / 3 / 5 / 6 | 15 / 12 / 7 / 6 / 8 | 12 / 10 / 6 / 4 / 6 | — | — | — | Low |
| Bear | Nordic HY total | 5.6 | 8.6 | 6.6 | 5.5 | 100% | — | Low |
| Bull | E&P / Oil Service / Shipping / RE / Other | 2.5 / 1.0 / 1.0 / 1.5 / 2.8 | 3.0 / 1.0 / 1.5 / 1.5 / 2.5 | 3.0 / 1.0 / 2.0 / 1.5 / 2.5 | — | — | — | Low |
| Bull | Nordic HY total | 2.3 | 2.2 | 2.3 | 3.0 | 100% | — | Low |

- **Horizon blend (P2, skill 2026-11-29.3) `[A]`:** non-energy Base FTD_t = w_t × point-in-time path +
  (1 − w_t) × mid-cycle, w = 1.0 / 0.6 / 0.3 (2027 / 28 / 29). Other non-energy: 3.5 / 4.0 / 3.75 →
  **3.5 / 4.2 / 4.3** (mid-cycle 4.5); Real Estate is at its mid-cycle (2.5), so unchanged. Energy rows
  (E&P, Oil Service, Shipping) keep the upstream translation. Market 3.0 / 3.5 / 3.5 → **3.0 / 3.55 /
  3.7**. The review's ~3.7 / 3.85 (`docs/review-hy-spread-and-loss.md`) blended the market total toward
  4.0; the row rule leaves Real Estate and energy out, so the effect is smaller (reference E / R 0.249
  from P2 alone, not ~0.243). No turn call holds a far year away from the blend.
- **Reconciliation:** Σ row × volume share vs the market rate: Base 2.99 / 3.54 / 3.70; Bear 5.58 /
  8.57 / 6.58; Bull 2.30 / 2.19 / 2.23. The market points equal the bottom-up sums (the 28 Nov gap of
  0.08–0.13 pp is closed).
- **Other non-energy, split (secondary, point in time, Base 2027 / 28 / 29):** Finance (16%) 2.0 /
  2.5 / 2.5 · Industry (14%) 4.0 / 4.5 / 4.0 · Consumer (7%) 6.0 / 6.5 / 6.0 · Telecom/IT,
  Transportation, Other (26%) 3.5 / 4.0 / 3.75; the blend applies to the row total.
- **Base 2027 is set top-down** `[A]`: the 2025 FTD of 2.6–2.9%, a steady 2026 flow of small
  defaults, and the cohort pattern (most defaults 1.5–2.5 years after issue `[E]`) after record,
  increasingly non-Nordic 2025–26 issuance (56% international in 2026 `[E]`).
- **Year-1 build, partial check (5 Dec) `[A]`:** the priced part of the watchlist at status values,
  NOK m: Borr (Watch, ~18,800 × 5%) 940 · Intrum (Distressed, ~7,600 × 20%; XS notes, possibly
  outside the NT universe) 1,520 · Trustly (Distressed, ~3,870 × 20%) 770 · **HX super senior (Vote or
  standstill from 30 Nov, ~800 × 50%) 400** · Magnolia (Stressed, vote to 23 Dec, ~790 × 10%) 80 ·
  Dooba (Vote or standstill, ~1,030 × 50%) 515 · Engebø (~1,730 × 50%) 865 · EHAB (~1,570 × 50%) 785
  · Oceanity (~585 × 50%) 290 · Geoquip (Watch, ~2,140 × 5%) 105 · names already in default not
  counted again. Sum ≈ NOK 6.3bn ≈ **0.84% of the market**: the visible share of the 3.0% Year 1 is
  ~28%, so the **invisible share is ~0.72** (the funds' 2027 performing-loss weight, F4 item 5). It
  supports the 3.0% point; it is not complete enough to replace the top-down set.
- **E&P on Brent and TTF (P7) `[A]`:** TTF-linked gas is ~30% of the held E&P issuers' output
  (BlueNord 50% `[F]`, being bought by Vår; OKEA ~30% of Q3 sales `[F]`; DNO ~20% `[A]`; Kistos mostly gas
  `[A]`; DGOC and W&T sell at Henry Hub and Pearl under local contracts, so they stay on the oil row).
  Blended price ($/boe, 70 / 30; TTF at $1.86/boe per €/MWh): Base 92 / 72 / 66 against a blended
  mid-cycle of 63, Bear 71 / 56 / 54. Base: gas lifts 2027 and the path meets the oil-only reading by
  2028–29 (1.13 / 1.04× mid-cycle vs 1.04 / 1.03×): **Base E&P FTD 3.0 / 3.5 / 4.0 kept.** Bear: 6–10%
  lower revenue than oil alone in 2028–29 (gas-heavy BlueNord and Kistos 10–18%): ~+1–2 pp on the Bear
  E&P rate (15 / 12), below the 2.0 pp sector minimum, so noted, not applied. The issuer-level Bear
  debt-service test for the largest energy holdings belongs to fund mode (F4 item 6).
- **LGD:** Base 55% (market recovery ~45%), Bear 65%, Bull 50% `[A]`. NHH studies find Nordic
  recoveries comparable to international levels, with no clear benefit from security `[E]`; LR
  Health & Beauty ~1/3 written off (~67 ultimate `[E]`). Energy asset cover is good while upstream
  asset values are above mid-cycle.

### Do sector spreads pay for sector losses?

- **Realised 2025** (NT 2025 Nordic table; 2025 issue spread vs FTD × 55% LGD `[A]`, bp): Convenience
  goods 599 vs 600 · Agriculture 394 vs 534 · E&P 621 vs 457 · Utilities 591 vs 434 · Transportation
  507 vs 363 · Industry 605 vs 225 · Seafood 594 vs 154 · Consumer services 446 vs 154 · Real Estate
  435 vs 116. Spreads rise with defaults, but loosely (correlation 0.19 across sectors, 0.58
  volume-weighted); 2025 defaults come from older bonds. Oil Service and Shipping are not in the
  Nordic table (Norway: Oil Service FTD 0.8%, ~520 bp).

**Forward, baseline rows** (Base EL = average 2027–29 FTD × 55%; Bear EL = the Bear peak year ×
65%; Other non-energy spread = 550 bp, volume-weighted from the Nordic table):

| Row | Spread (bp) | Base EL (bp a year) | Premium in Base (bp) | Bear-peak EL (bp) | Spread ÷ Bear-peak EL |
|---|---|---|---|---|---|
| O&G E&P | 621 | 193 | 428 | 975 (2028) | 0.64 |
| Oil Service | ~520 (Norway) | 83 | ~440 | 780 (2028) | 0.67 |
| Other non-energy | ~550 | 219 | ~330 | 520 (2028) | 1.06 |
| Real Estate | 435 | 138 | 297 | 390 (2028) | 1.12 |
| Shipping | `[?]` (no sector spread published) | 138 | `[?]` | 455 (2028) | `[?]` |

- **In Base, the order holds:** energy pays the most premium over expected loss, Real Estate the
  least. **In Bear, it flips:** one Bear-peak year of losses is ~1.5× the spread in E&P and Oil
  Service; the market prices energy on today's cash flows, and oil-heavy funds carry that tail in R.

## Market check

| Measure | Latest (date, source) | Previous baseline | 12 months ago | Long-run (years) |
|---|---|---|---|---|
| Nordic HY spread (anchor) | **500 bp (30 Nov 2026, Heimdal November reports)** `[F]`; 490 at 30 Oct, 430 at 30 Sep. DNB Carnegie index **506 bp at end-Nov (+13 bp)** (Fondsfinans November report) `[E]`. Europe 3.6%, US 3.9% as quoted by Heimdal | 490 bp (28 Nov) | 490 bp (Nov 2025) | `[?]` series too short; BNP AM quotes "460 bp" (Aug 2026) as the current average `[E]`; mid-cycle set at 500 `[A]` |
| Norway HY spread | ~535 bp `[A]` (Nordic + 35; last quoted 519 bp, Feb 2026) | ~525 `[A]` | 520 (Nov 2025) | `[?]` |
| Euro / US HY OAS (context) | **351 / 348 bp (3 Dec)** `[F]` FRED; 359 / 377 on 26 Nov; 359 / 360 on 30 Nov; US CCC OAS 13.50% (14.17 on 26 Nov). iTraxx Crossover −22 bp to 304 in November, US single-B +27 bp (Fondsfinans `[E]`) | 359 / 377 (26 Nov) | 281 (Sep 2025 avg) / `[?]` | FRED keeps 3 years only |
| New-issue spread, Nordic HY | 541 bp avg 2025; Norway 583 `[F]` NT; Pair Finance 615 bp (Nov 2026) | — | — | — |
| Index return (DNB Carnegie Nordic HY) | **Nov +0.3%, YTD +5.9%** (Heimdal November reports) `[E]`; Fondsfinans quotes +0.2% and +5.8% (variant `[?]`). Europe +0.2%, US −0.6% in Nov. Oct −0.2% | −0.2% (Oct), YTD +5.6% as printed | 2025: +8.4% for the year | NBP Norway HY CAGR 9.1% 2020–25 `[F]` |
| Index return 2025 (NBP) | Nordic 9.8%, Norway 9.3%, Sweden 8.5% `[F]` | — | — | — |
| FTD rate (NT, LTM) | 2.6% Nordic, Q4-25 (Energy 3.0%, RE 2.2%); Norway 2.6%; Sweden 3.0% `[F]` | — | Nordic 5.5%, Sweden 10.1% (Q4-24) | 5.4% average since 2007 `[E]` BNP AM; 8.0% end-2016 `[E]` |
| Running FTD 2026 (NT-definition replica) | Lower bound: logged 2026 FTDs ≥ **NOK 12.1bn (~1.6% of the market)** by 4 Dec (Jan–Aug from press and later notices only; Proximar moved to 2025). Pace over 1 Sep–4 Dec ~1.5% a year `[A]` | ≥ NOK 12.4bn (~1.65%); pace ~1.8% | — | — |
| Issuance | **November ~EUR 0.7bn (~NOK 7.5bn)**, "fell markedly"; YTD EUR 21.9bn vs 23.4bn a year earlier (Heimdal) `[E]`. Stamdata still shows new terms and calls; November 2025 alone `[?]` (the < 25% shut test cannot be run) | ~NOK 20bn (Oct) | YTD Nov 2025 EUR 23.4bn | — |
| Market size | > EUR 70bn (Aug 2026) `[E]`; EUR 63bn at YE-25 (NO 42.2, SE 16.5, FI 3.1, DK 1.0) `[F]` | — | — | — |
| Distress ratio, maturity wall | `[?]` not available without a licence | — | — | — |

- **Anchor spread history** (Heimdal, Nordic / Norway, bp): Aug 2025 450 / 480 · Sep 2025 450 / 470
  · Nov 2025 490 / 520 · Jan 2026 480 / 520 · Feb 2026 484 / 519 · Apr 480 · May 470 · Jun 480 ·
  Jul 460 · Aug 450 · Sep 430 · Oct 490 (+60) · **Nov 2026 500** (+10). Year-ends `[E]`: 6.1%
  (2023), 4.2% (2024), ~4.85% (2025): a yield measure moved by composition, not a clean MTM series.
- **DNB Carnegie Nordic HY `[E]`:** 2023 +9.1%, 2024 +12.4%, 2025 +8.4%; 2026 monthly Jan +1.0 · Feb
  +0.8 · Mar ≈ −0.2 · Apr +0.9 · May +0.8 · Jun +0.6 · Jul +0.8 · Aug +1.0 · Sep +0.4 · Oct −0.2 ·
  **Nov +0.3** (YTD +5.9 as printed; the quoted months compound to ~6.4 `[?]`; Heimdal Erik's "+5.6%
  to 1 Dec" on Nordnet `[E]` repeats the October YTD).

**Fund-implied spread check, November** (calendar month 30 Oct–30 Nov; residual = return − carry −
rate effect (rate duration × the −0.30 pp fall in the 2-year NOK swap) + published named losses;
implied move = −residual ÷ credit duration) `[A]`:

| Fund (class) | Return (source) | Carry | Rate effect | Named losses added back | Implied spread move | Reading |
|---|---|---|---|---|---|---|
| FF Kreditt B | +0.53% (Yahoo NAV) | 0.67 (7.84%) | +0.27 | +0.25 (Caybon 17, Hofseth 8 bp) | **+8 bp** | Market |
| FF High Yield B | +0.32% (Yahoo NAV) | 0.75 (8.84%) | +0.36 | +0.33 (Hofseth 11, two restructurings 22 bp) | **+22 bp** | Market (gains on Ellos shares and Heimstaden not netted) |
| Heimdal Høyrente A | −0.83% (report) | 0.82 (~9.6%) | +0.34 | +1.27 (Norse 0.62, Flora/Sigma 0.52, HX 0.13) | ~+33 bp, less month-end swing pricing | Own book |
| Heimdal Høyrente Pluss A | −1.76% (report) | 0.87 (10.28%) | +0.34 | +2.04 (Norse 1.51, Flora/Sigma 0.44, HX 0.09) | ~+44 bp, less swing pricing | Own book |
| Sissener R | not read (Nordnet API refused; November report not yet posted) | — | — | — | `[?]` | — |

- The quality funds agree with the anchor (+10) and DNB Carnegie (+13) within ± 15 bp once FF HY's
  unnetted name gains are allowed for: **market move ~+10–15 bp in November** (the NOK-swap rate effect
  is an upper bound for USD and EUR sleeves). Heimdal's NOK yields at 30 Nov (A 9.88%, Pluss A 10.61%)
  are 0.3 / 0.15 pp below the 20 Nov forum values, still wider than the market (`docs/hy-issuers.md`).

## Default tracking

Built from the log in the Appendix (Stamdata feed to 4 Dec, S48); scan coverage in Metadata. Market
size ≈ NOK 750bn `[A]` (EUR ~69bn at 10.9). Volumes at the FX of the run that logged them.

| Month | Window and pages read | Distress notices (issuers) | New FTDs (n / NOKm) | Pending (n / NOKm) | Routine or technical | Pace, annualised `[A]` |
|---|---|---|---|---|---|---|
| H1 2026 | Press only (S11); later notices (S33, S42) | `[?]` | 4 / ≥ 3,820 (LR Health & Beauty 1,400; Achilles Capital 1,770, maturity extension Apr–Jun; Booster 650, interest missed 28 May; Nordwest `[?]`) | — | — | Not scanned |
| Jul 2026 | Not scanned; seen in later notices | `[?]` | 4 / ≥ 1,050 (Point Properties ~200, SEK 212m outstanding; Calligo ≤ 520, debt-for-equity procedure 17 Jul; Magle Chemoswed ≤ 330, restructuring procedure 13 Jul; Taptravel `[?]`) | — | — | Not scanned |
| Aug 2026 | Held companies only | `[?]` market-wide | 1 / ~4,200 (HX, "likely y" `[A]`) | — | 2 (Ocean Yield, Kistefos) | Market-wide feed not read |
| Sep 2026 | Market-wide feed (S8, pages 1–5) | ~6–8 | 3 / ≥ 430 (Caybon ~430 incl. the junior bond `[A]`, amended terms and interest deferral; Jøtul and Catena `[?]`) | 2 / `[?]` (Convene, Solteq) | 3 (Eldorado, North Investment Group, Specac) | — |
| Oct 1–16 | Market-wide feed (S17, pages 1–3) | ~4 + 2 technical | 2 / 1,780 (Cabonline 1,170; SIBS 610, first default possibly 2025) | 1 / 1,030 (Dooba) | 5 (Kistos, Brightstar, Keystone, Storsala, Island Offshore legacy) | — |
| Oct 17–23 | Market-wide feed (S25, page 1 = 13–23 Oct) | 3 (Taptravel recapitalisation vote; Dooba information call; Rebellion covenant reset) | 0 | 1 / 1,030 (Dooba, carried) | 5 (Kistos adopted, DistIT cap, Eiendomskreditt tap, Elcano EGM; calls: Ventura, Airswift, First Mover) | — |
| Oct 24–31 | Market-wide feed (S33, page 2 = 19–29 Oct; page 1 from 30 Oct) | 3 (Proximar non-payment; Caybon interest deferral on both bonds; Dooba bondholder presentation) | 0 (Proximar's unpaid coupon is a re-default: its first default was the Sep 2025 extension and coupon cut, S48) | 1 / 1,030 (Dooba) | 6 (Konzmann issuer substitution into Nimlas for a fee; Thon Holding reorganisation; Banco Plata listing deadline; Grøntvedt guarantees; calls: Andfjord Salmon, Pearl Petroleum, Avarda) | — |
| Nov 1–5 | Market-wide feed (S33, page 1 = 30 Oct–5 Nov) | 4 (Achilles events of default; Calligo write-down effective; Engebø forbearance and priming bridge; Booster standstill prolonged to 1 Dec) | 0 new (Achilles and Calligo first defaulted in Jun and Jul; logged there) | 2 / ~2,760 (Dooba 1,030; Engebø ~1,730) | 4 (Galileo share distribution from the 2025 restructuring; Shamaran call condition met; Fortaco partial redemption; Oceanity Petrobras contract) | — |
| Nov 6–30 | Market-wide feed (S42: 30 Oct–27 Nov; S48: 27 Nov–4 Dec) | 11 (Norse: airline subsidiary bankrupt, parent ASA filed 30 Nov; EHAB debt-to-equity procedure; North Investment Group coupon missed, standstill; Booster principal and interest postponed; Caybon swap adopted; Taptravel subsidiary bankrupt, new procedure; Magle PIK by procedure; Point Properties third extension; Engebø bridge; Oceanity covenant breaches; Geoquip board observer) | 1 / ~800 (Norse) | 3 / ~4,330 (EHAB 1,570, vote 7 Dec; Dooba 1,030; Engebø 1,730) | 14 (calls: Ellos, Pamica, MacGregor, CA Fastigheter, Holmström, Andfjord; new terms: Moank, Multitude, CA Fastigheter, Compactor, FastPartner; Pearl closing; Konzmann fee; Jacktel change of control; Voim delisting amendments) + legacy (Greenbit paid NOK 131m; Kvalitena, Prfx, Lauritz, Brödernas) | — |
| Dec 1–4 | Market-wide feed (S48, page 1 at 100 rows = 16 Nov–4 Dec) | 4 (Point Properties: final maturity 30 Nov not paid, event of default 3 Dec; Proximar: all parent debt to equity at NOK 0.15, written resolutions 1 Dec; Brödernas: bonds written down and cancelled in full, 1–4 Dec; Magnolia: maturity +2 years and covenant relief for SEK 200m of equity and a 1% fee, vote 23 Dec) | 0 new (Point and Brödernas re-defaults; Proximar's 2026 convertible pending) | 5 / ~5,235 (EHAB 1,570; Dooba 1,030; Engebø 1,730; HX super senior ~800, standstill 30 Nov; Proximar 2026 convertible ~105) | 9 (Lime Petroleum: waiver for the Brage and Bestla sale to OKEA; LR TopCo and LR Health & Beauty delisting; NES Fircroft change of control; Airswift; calls: ACG HoldCo, NIP3, Ellos at 103.78 on 18 Dec; Oceanity and others' Q3 reports) | — |
| **Market-wide window, 1 Sep–4 Dec (95 days)** | | | **6 / ≥ 3,010** | **5 / ~5,235** | | **~1.5%** (1.2% without SIBS; 4.2% with the pending cases) |

- Pace = FTD volume dated inside the window ÷ NOK 750bn × 365 ÷ 95 `[A]`; it understates if Jøtul's
  and Catena's volumes are material (both `[?]`). Booster's first default is dated 28 May (interest
  postponed); Proximar's to Sep 2025 (maturity extended, coupon 7 → 5%, conversion price cut: not
  compensated `[A]`); its NO0012733387 has only ~NOK 42m left with the overdue interest.
- **November:** ~13 distress issuers, after ~8 in October and ~6–8 in September: the first month
  above the Bear signpost's 10 (it needs three). December started with 4 in four days, all small.
- **Running FTD replica 2026:** ≥ **NOK 12.1bn ≈ 1.6% of the market by 4 Dec** (LR Health & Beauty
  1,400 · Booster 650 · Achilles 1,770 · Point Properties ~200 · Calligo ≤ 520 · Magle ≤ 330 · HX 4,200
  · Caybon ~430 · Cabonline 1,170 · SIBS 610 · Norse ~800); a lower bound (Jan–Aug from press and
  later notices; four volumes `[?]`: Nordwest, Taptravel, Jøtul, Catena). Annualised over Jan–Nov
  ~1.8%; EHAB, if adopted, adds ~0.2 pp.
- **Trigger status (testable from this run: the window is a full quarter):** the pace (1.5%) is
  1.46 pp below the Base 3.0%, just inside the 1.5 pp band, and a lower bound: not fired. NT's
  official 2026 rate comes in Feb 2027.
- **Visible at 1 Jan:** HX, SIBS and Caybon were; Norse and the rest `[?]`. The column tests
  the 2027 performing-loss weight (invisible share ~0.72, skill F4 item 5) when NT reports in February.

**Fund default record 2026** (FTD events among the tracked funds' holdings; weights at 30 Sep,
after markdowns):

| Fund | FTD events in 2026 | Weight (% of NAV) | Pending |
|---|---|---|---|
| Heimdal Høyrente | HX (Aug), Booster (May), Jøtul (Sep), **Norse (Nov)** | 1.83 + 0.30 + 0.28 + 0.80 = 3.21 (HX was NOK ~240m in Jan, ~153m in Sep; Norse at the 30 Oct mark) | HX super senior (standstill 30 Nov); Convene 1.10 (FTD `[?]`) |
| Heimdal Høyrente Pluss | HX, Booster, Jøtul, **Norse** | 1.58 + 0.26 + 0.12 + 2.10 = 4.06 | HX super senior; Convene 2.93 (FTD `[?]`) |
| Fondsfinans Kreditt | **Caybon** (Sep; swap into Caybon LP adopted 17 Nov) | 0.2 (November report) | — |
| Fondsfinans High Yield | "two smaller positions under restructuring" (−22 bp in November; names `[?]`, likely Caybon among them) | `[?]` | EHAB (vote 7 Dec): Fondsfinans exited by Aug |
| Sissener Corporate Bond, Arctic Return (reference) | None logged | 0 | — |

- The 2026 defaults among held bonds sit mostly in the two Heimdal workout funds; those bonds are
  valued as restructurings in the fund analysis, not as named PDs. **Norse** (airline bankrupt 27 Nov,
  parent Norse Atlantic ASA 30 Nov, delisted 7 Dec) is In restructuring in `docs/hy-issuers.md`
  (recovery 25 nominal). **Caybon is still held by FF Kreditt** (0.2%, −17 bp in November), against the
  earlier note that Fondsfinans had sold it: for `docs/hy-issuers.md`. None of Achilles, Calligo,
  Proximar, Magle, North Investment Group, Point or Engebø is a known holding of a tracked fund.
  Holdings beyond the published lists are `[?]`.
- **Watchlist:** the held names are in the master watchlist in `docs/hy-issuers.md` (one status
  scale, open entries and an outcome record); the names that are not held are in the Appendix.

## Drivers

### Rates (Norges Bank path, NIBOR–policy spread, hedge carry)

- **Norges Bank, 5 Nov 2026** `[F]`: policy rate **kept at 4.50%**. "It will likely be necessary to
  keep the policy rate elevated for a time, and we are prepared to raise the policy rate if needed"
  (Governor Wolden Bache). Since September: **domestic inflation higher than projected**
  (CPI-ATE 3.0% in Sep), unemployment a bit lower, capacity utilisation slightly below normal,
  **the krone stronger than assumed**. No new forecasts; **MPR 4/26 and the next decision 17 Dec**.
- **Base path (market path, 18 Nov rule), re-tested 5 Dec:** set 28 Nov at 4.79 / 4.49 / 4.31. NOK
  rates fell through November (10-year government −~30 bp; 3M NIBOR 4.78 → 4.67, Fondsfinans `[F]`) as
  energy prices fell and hike expectations faded, then swaps rose 6–9 bp in 27 Nov–4 Dec with US
  yields. The market path (4.89 / 4.57 / 4.36) is 0.05–0.10 pp above Base: kept. MPR 4/26 (17 Dec) is
  read against it; the September MPR path is 4.79 / 4.39 / 3.86.
- **Policy rate history** `[F]`: 4.50 → 4.25 (Jun 2025) → 4.00 (Sep 2025) → 4.25 (May 2026) → 4.50
  (25 Sep 2026), held 5 Nov. MPR 3/26 holds 4.5% "for a while", then falls gradually from late 2027
  to just under 3.5% by end-2029 (inflation above target for years, strong cost growth).
- **Market rates** `[F]` (Norges Bank, 3 Dec): NOWA 4.50, 3M T-bill 4.71 (generic series stepped up
  0.22 on 29 Oct), 12M T-bill 4.75; zero curve 12M 4.63, 2Y 4.47, 5Y 4.24; FCI −1.57 (loose).
  Money-market premium 0.22–0.25 pp in 2026 (NB `[F]`), assumed 0.25 pp ahead.
- **Abroad `[E]` unless stated:** US November payrolls **−6k** (159,215k → 159,209k) and unemployment
  **4.0%** (4.1) `[F]` (FRED, 4 Dec), consensus ~+85k; yet a 25 bp FOMC hike on 9 Dec is ~95% priced
  and 2027 hikes were cut from three to two. US 2Y 4.61 → 4.86% and 10Y 4.85 → 5.08% (25 Nov → 3 Dec)
  `[F]`. ECB hike on 17 Dec largely priced (euro-area inflation 4.0% in Oct). Nasdaq −2.4% on 4 Dec
  (AI sell-off) `[F]` while US HY OAS held 348 bp. NB's trading-partner policy expectation is
  3.6–3.7% in 2027–29 (MPR 3/26).
- **Riksbank** `[F]`: **2.00% from 11 Nov** (+0.25 pp); further hikes likely (~2.4% by Q3-27 `[E]`);
  Q3 GDP +0.4% q/q (flash); risks named include AI investments and rising credit spreads. Minutes
  (10 Nov): unanimous, all members expect further hikes (~two). Next MPR 16 Dec. For Swedish issuers:
  +0.25 pp on STIBOR coupons now, ~0.4–0.6 pp by Q3-27, against a strong economy. No Swedish row moves.
- **Hedge carry:** USD bonds ~+0.75 pp, SEK bonds ~+2.5 pp (Metadata) `[A]`.
- **Norges Bank FX transactions for the government** `[F]` (press release 30 Nov): FX purchases of
  NOK 300m a day less FX sales of NOK 124m a day (to fund dividend and interest transfers) = **net FX
  purchases (NOK sales) of NOK 176m a day to 11 Dec**, as in September–November. No new krone tailwind.

### Nordic macro (GDP, unemployment, inflation, property)

- **Norway `[E]`, NB MPR 3/26:** mainland GDP 1.7% (2025; SSB now 2.0) → 0.9 / 1.0 / 1.0 / 1.3 (2026–29); total
  GDP falls in 2028–29 as petroleum output declines; the output gap turns negative.
  - **Registered unemployment 2.0% SA in November, unchanged** (−200 persons SA; 59,100 unadjusted;
    gross 2.6%; NAV, 27 Nov) `[F]`. LFS 4.7% (trend, Oct; SSB 25 Nov) `[F]`.
  - **GDP, Q3 national accounts (SSB, 26 Nov) `[F]`:** mainland **+0.1% q/q** (Norges Bank 0.3), Q2
    revised 0.3 → 0.1, Q1 0.1 → 0.3; +0.8% y/y; months Jul +0.1, Aug −0.4, Sep +0.2. Household
    consumption +1.5% (goods +2.2%), mainland investment −1.8% (manufacturing −5.7%), petroleum
    investment −8.5%, traditional exports +2.3%; total GDP −0.3%. Consumption is strong under 4.5%
    rates; investment carries the weakness. Reading and test: Paths ("SSB Q3 test"): GDP kept, watch
    call lower for 2027. IMF WEO (Oct 2026): 1.5% (2026), 1.3% (2027), total GDP `[E]`.
  - **Inflation:** October (SSB 14706, 10 Nov) `[F]` **CPI 3.6%, CPI-ATE 2.7%** against MPR 3/26's
    3.8 / 2.7: core on path, headline 0.2 pp below; neither the stagflation (> 3.3%) nor the Bull
    (< 2.5%) signpost is hit. CPI-ATE → 2.1% by 2029; wage growth 4.4% (2026).
  - Krone: I-44 ~7% stronger than in 2025 (119.6 → 110.7), 107.2–107.8 in early November, **111.78
    on 4 Dec** `[F]` (USD/NOK 9.95): weaker again since mid-November. November CPI on 10 Dec.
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
  (2026–27); the withdrawal rate stayed at 2.6–2.7% only because the fund grew. **What does not:** the
  2027 budget is **neutral** (impulse 0.0) and Norges Bank sees a negative output gap (−0.8 / −1.1 /
  −1.0, 2027–29): fiscal policy delayed the room to cut, not removed it. MPR 3/26 Data K: +0.26 pp at
  end-2027 from the output gap, wages and foreign rates, less the krone `[F]`. A 20% fall in the fund
  lifts the withdrawal to **~3.4%** `[A]` (equity Bear).

| Year | CPI | CPI-ATE (core) | Wages | Real wage (wages − CPI) | I-44 change (+ = weaker NOK) | Money-market rate |
|---|---|---|---|---|---|---|
| 2023 | 5.5 | **6.2** | 5.2 | −0.3 | **+8.5** | 4.2 |
| 2024 | 3.1 | 3.7 | 5.6 | **+2.5** | +0.8 | 4.7 |
| 2025 | 3.1 | 3.1 | 4.9 | +1.8 | −0.6 | 4.4 |
| 2026 (SSB fcst; Jan–Oct actual) | 3.2 (3.2) | 3.0 (3.0) | 4.3 | +1.1 | −6.2 | 4.5 |
| 2027 SSB / NB | 2.5 / 2.6 | 2.5 / 2.7 | 3.7 / 4.0 | +1.2 / +1.4 | −2.2 / — | 4.6 / 4.8 (NIBOR) |
| 2028 SSB / NB | 2.2 / 2.3 | 2.3 / 2.4 | 3.4 / 3.6 | +1.2 / +1.3 | 0 / — | 4.0 / 4.4 |
| 2029 SSB / NB | 2.1 / 2.1 | 2.1 / 2.1 | 3.0 / 3.4 | +0.9 / +1.3 | 0 / — | 3.8 / 3.9 |

Annual averages, %. SSB table 12880 (15 Sep 2026) and 14706; NB MPR 3/26 Table 3 `[F/E]`; 2016–22 in git.

- CPI-ATE has been 2.7–3.4% all of 2026 (Jan–Oct average 3.0): **core inflation has been above the
  2% target for five years**, with wages rising 4.3–4.9% despite a stronger krone: the persistence is
  domestic. SSB and Norges Bank see core at ~2.1% only in 2029 `[E]`.
- **Reading `[A]`:** the market path sits 0.2 / 0.5 pp above Norges Bank's September path in 2028–29
  (4 Dec): a "higher for longer" reading, consistent with five years of core above target. A further
  rise raises HY carry (55% FRN) and hurts leveraged non-energy and real-estate issuers (the
  stagflation side case's mechanism). Re-test on MPR 4/26 (17 Dec).

### Energy issuers (translation from oil / rig / supply / shipping baselines)

- **E&P (Brent and TTF, P7):** Brent Base **80** / 73 / 72 (the strip; mid-cycle 70) and TTF Base
  **64** / 37 / 28 €/MWh (the strip; mid-cycle 26) keep cash flows strong in 2027: the TTF-weighted
  price is ~45% above its mid-cycle, falling to ~4% above by 2029 (Defaults, "E&P on Brent and TTF").
  Dec-27 options: ≤ $65 at ~35%, risk-neutral `[F]`. Kurdistan E&P credit is being refinanced, not
  stressed (Pearl's USD 500m 2031 bond closed 9 Nov; Shamaran's call condition met). Lime Petroleum is
  selling its Brage and Bestla stakes to OKEA (economic date 1 Jan 2027; bondholders asked to waive a
  purchase option, 3 Dec). The 2025 FTD of 8.3% came from small single-asset issuers, not price. Base
  FTD 3–4%; Bear (Brent 65 / 60 / 60, TTF 45 / 26 / 21) breaks borrowing bases and refinancing for
  the smaller issuers: 8 / 15 / 12%, with ~+1–2 pp more for the gas-heavy names (not applied).
- **Oil Service:** the upstream Base paths do not turn down in the window, so **Base is 1.5% a year,
  flat 2027–29** (Bull 1.0; ranges widen with the horizon, 0.5–3 → 0.5–4). Rig (28 Nov): drillships
  $420k at 93% (2027) → $455k at 95% → $470k at 94%; NCS harsh-environment semis $425k → $470k, booked
  through 2027. Supply (re-run 5 Dec, kept): North Sea PSV term £19.5k / 19.0k / 19.5k; Brazil firm on
  Petrobras PN 2027–31. Idiosyncratic OSV stress: Oceanity (USD 60m; covenant breach, waiver talks; Q3
  accounts 2 Dec) and Geoquip (EUR 200m; board observer, meeting 2 Dec). Norwegian Oil Service FTD was
  0.8% in 2025 `[F]`. Bear (drillship 400 → 360k, 83%; OSV Bear): 12% at the 2028 peak, below the 2016
  analogue (~23% `[E]`) because 2016–21 restructurings left lower leverage.
- **Shipping:** the tanker Base (Oil Shipping BBB, 28 Nov) falls from crisis levels to a **2029
  trough** `[E]`: spot TCE $k/day 2027 / 28 / 29 (mid-cycle) VLCC 180 / 50 / 36 (44), Suezmax 115 / 39 /
  27 (33), Aframax and LR2 65 / 38 / 35 (30), MR 37 / 25 / 22 (21). Tankers are a minority of Nordic HY
  shipping (dry bulk, car carriers and containers not covered upstream `[A]`). Base FTD 1.5 / 2.5 / 3.5%.

### Non-energy sectors (real estate, finance, industry, consumer)

- 2025 NT sector FTD `[F]` (Nordic in "Do sector spreads pay"): Norway Convenience Goods 17.5%,
  Transportation 9.5%, Industry 4.9%, Finance 0.4%; Sweden Industry 5.8%, Consumer Services 6.1%, RE 2.4%.
- **Swedish real estate, finance and small corporates** (October–December; log): **Point Properties**
  (SEK 212m; final maturity 30 Nov not paid, event of default 3 Dec; extension to 30 Dec put to a vote,
  11 Dec), SIBS, Dooba (no notice since 27 Oct; the 30 Nov information point passed unseen `[?]`);
  Achilles Capital, Caybon (swap adopted 17 Nov), Calligo, Proximar (all parent debt to equity, 1 Dec),
  Engebø; **EHAB** (investment holding, SEK 1.65bn: all bonds into 90% of a new MidCo, vote 7 Dec),
  **North Investment Group** (standstill to 28 Feb 2027) and **Magle** (PIK on the super senior).
  Signs the other way: **Heimstaden** hybrids +7–8 points in November (Bostad refinancing a hybrid) and
  **Magnolia Bostad**'s owner offers SEK 200m of equity plus a 1% fee for a two-year extension and no
  covenant step-up (vote 23 Dec). In the held book the theme shows as price stress in Swedish finance
  (Intrum, Trustly; Trustly +0.27 pp for Heimdal in November after its ~USD 60m equity raise). Finance
  (non-bank) is a secondary row (Base 2.0 / 2.5 / 2.5%; blended with the Other non-energy total); EHAB
  alone is ~1.3 pp of the row (~NOK 120bn), still below the 2.0 pp sector minimum (checkpoint 15).
- **2026 defaults cluster in non-Nordic sponsor-backed and consumer names** (LR Health & Beauty,
  Nordwest, Booster, Jøtul, Cabonline, Catena, Taptravel, Calligo). Bloomberg (Feb 2026) flags weaker
  covenants among foreign issuers (> $8.6bn of 2025 issuance from non-Nordic companies) `[E]`.

### Primary market and refinancing (issuance, maturity wall, covenants)

- Issuance ran at record pace to September (~NOK 220bn YTD Sep). **October ~EUR 1.9bn; November
  ~EUR 0.7bn (~NOK 7.5bn), "fell markedly"**; YTD EUR 21.9bn vs 23.4bn a year earlier (Heimdal) `[E]`.
  November is the first month below the Bear signpost (< NOK 10bn for two months); December is
  seasonally slow, so a second month needs Stamdata's terms beside it. Deals still clear: Pair Finance
  at 615 bp "well received" (Fondsfinans); new terms for Moank, Multitude, CA Fastigheter, Compactor,
  FastPartner; calls and redemptions by Ellos (103.78 on 18 Dec, if refinanced by 10 Dec), Pamica,
  MacGregor, Holmström, Andfjord, ACG HoldCo and NIP3. "Investors have become more selective"
  (Fondsfinans): the window is narrower, not shut.
- Covenants (Norway 2025): maintenance 72% (82% in 2024), incurrence 23%, none 5% `[F]`: weakening,
  still stronger than Euro HY. Average new-issue tenor 4.2 years (Norway, Q4-25) `[F]`; maturity wall
  by year `[?]`. The open market lets weaker issuers refinance today; in Bear it shuts, as in 2016
  and March 2020.

### Recovery and restructuring practice

- Restructurings run through bondholder votes or written resolutions with a two-thirds majority,
  often with standstills, deferrals, PIK, equity conversion and bondholder new money (Jøtul and
  Convene in Sep, Engebø's super senior bridge in Nov 2026; Caybon's and EHAB's debt-to-equity swaps
  in Nov; Proximar's conversion of all parent debt at NOK 0.15 a share in Dec). Recoveries seen:
  **Brödernas** (senior secured 2024/29) written down and cancelled in full on 4 Dec, ~0 for the bond;
  **Norse** ~25 nominal estimated (range 10–40; `docs/hy-issuers.md`); Calligo and Galileo equity
  `[?]`; Greenbit Energy (2025 default) paid NOK 130.6m on 12 Nov from its sale (share of par `[?]`).
  Market recovery = price ~30 days after the event; ultimate recovery includes new bonds and equity;
  both are thinly documented.

## Signposts and monitoring

| Signpost | Threshold (Bear / Bull) | Now | Previous | Direction |
|---|---|---|---|---|
| Nordic HY spread (Heimdal series) | > 550 bp / < 400 bp | **500 bp (30 Nov)** `[F]`; DNB Carnegie 506 (end-Nov) `[E]` | 490 bp (30 Oct) | +10 bp in Nov |
| Monthly Nordic HY issuance | < NOK 10bn for 2 months / > NOK 30bn | **~NOK 7.5bn (EUR 0.7bn, Nov)** `[E]`: first month below | ~NOK 20bn (Oct) | Falling |
| Distress notices on Stamdata (deferrals, EoD, standstills, distressed votes) | > 10 issuers a month for 3 months / < 3 | **November ~13 issuers**; 1–4 Dec 4 (Default tracking) | ~8 (Oct) | Rising; first month above 10 |
| Norges Bank policy rate | Cut before Q3-27 (Bear) / hike above 4.75% (stagflation path) | **4.50% held 5 Nov**; ready to hike; market path 4.89 / 4.57 / 4.36 (4 Dec) ≈ Base | 4.50%; market 4.85 / 4.49 / 4.31 (27 Nov) | On path |
| Riksbank policy rate (Swedish issuers) | Cut (Bear) / — | **2.00% from 11 Nov**; all members expect further hikes (~two more); MPR 16 Dec | 2.00% | Rising, as signalled |
| Brent Dec-27 (oil BBB) | < $70 (Bear) / > $100 (stagflation path) | **76.86 (4 Dec)**; front 91.63; Base 2027 avg 80 (oil BBB 28 Nov) | 77.02 (27 Nov) | Flat |
| NAV registered unemployment | > 2.6% (Bear) / < 2.1% (Bull) | **2.0% SA (Nov)**: at the Bull threshold. LFS 4.7% trend (Oct) | 2.0% (Oct) | Flat, low |
| Swedish unemployment (LFS) | > 9.2% / < 8.0% | 8.7% SA (Sep, SCB); October not read `[?]` | ~8.6% (2026 avg, Riksbank) | Flat |
| US HY OAS (global context) | > 450 bp / < 280 bp | **348 bp (3 Dec)**; CCC OAS 13.50% | 377 bp (26 Nov) | Tighter since 26 Nov |
| Nordic–Euro HY spread gap | > 250 bp / < 120 bp | **~150 bp** (Nordic 500 at 30 Nov vs Euro 351 at 3 Dec): read as a catch-up risk, **not** a Bull signal | ~130 bp (28 Nov) | Wider |
| CPI-ATE (Norway) | > 3.3% (stagflation path) / < 2.5% (Bull) | **2.7% (Oct; CPI 3.6%)**, on Norges Bank's projection; November on 10 Dec | 2.7% (Oct) | On path |
| Financial conditions (Norges Bank FCI) | > +1 (tight) / — | −1.57 (3 Dec), loose | −1.68 (26 Nov) | Flat |

- **Open checkpoints and data gaps** (numbers kept; 1, 10 and 12 closed):
  2. 2026 default log back to January and the NT-definition running FTD: the market-wide feed is
     read 1 Sep–4 Dec; Jan–Aug remains (Achilles, Calligo, Booster's May default and Magle's July
     restructuring surfaced only in later notices).
  3. Watchlist prices: held names in `docs/hy-issuers.md`; EHAB, Booster and Convene `[?]`; names not
     held mostly unpriced.
  4. Provider of the Heimdal series `[?]`; the DNB Carnegie level (506 at end-Nov vs Heimdal 500) agrees.
  5. 3M NIBOR fixings: licensed by NoRe; 4.67 at 30 Nov via Fondsfinans. 6M NIBOR (the 3M/6M basis) `[?]`.
  6. DNB vintage study (Feb 2026) `[E]`: ~12% lifetime hard defaults (2015–22 cohorts); ~40% of
     defaults 1.5–2.5 years after issue; 2023–24 cohorts faster. BNP AM's "5.4% since 2007"
     definition unconfirmed.
  7. Maturity wall 2027–2029 by sector `[?]` (Stamdata statistics need a licence).
  8. Dooba (the 30 Nov information point passed with no Stamdata notice `[?]`); Point Properties
     (event of default 3 Dec; extension vote 11 Dec, to 30 Dec); Proximar (conversion of all parent
     debt; voting ~15 Dec, longstop 20 Dec); Taptravel (vote 16 Dec; longstop 31 Mar 2027); Booster
     (standstill to 28 Dec); EHAB (vote 7 Dec); North Investment Group (standstill to 28 Feb 2027);
     Oceanity (waiver); HX super senior (standstill to 15 Feb 2027); Norse (estates; recovery).
  9. "Visible at 1 Jan" for every 2026 log entry.
  11. Rebellion Capital: what sits behind the covenant reset (Q3 report).
  13. **NIBOR re-test on MPR 4/26 (17 Dec):** move Base if Norges Bank's new path, or the market
      path, sits ≥ 0.25 pp above or below Base in a window year; GDP watch call against the MPR path.
  14. Engebø and Achilles: outcomes and recoveries. Calligo and Galileo: value of the equity.
  15. Finance (non-bank) row (Base 2.0 / 2.5 / 2.5%): test on the EHAB vote (7 Dec) and the Achilles
      outcome.
  16. **December anchor and issuance** (Heimdal December reports, ~5 Jan): a second month below NOK
      10bn fires the issuance Bear signpost (read it against December's seasonal low); ≥ 540 bp
      confirms the spread watch call.
  17. P7 gas shares: DNO and Kistos `[A]`; replace with reported shares at the next run.
- **Next decisive observations:** EHAB vote (7 Dec); FOMC (9 Dec); SSB November CPI (10 Dec); Point
  Properties vote (11 Dec); Proximar vote (~15 Dec); Taptravel vote and Riksbank MPR (16 Dec); Norges
  Bank MPR 4/26 and ECB (17 Dec); Magnolia vote (23 Dec); Booster's standstill (28 Dec); Achilles'
  EUR 100m amortisation (31 Dec); December anchor (~5 Jan).

## For fund analyses and IAF

- **5 Dec: reference E / R 0.254 → 0.244** (E 2.07 pp, R 8.47 pp; shock reading 0.202). Base window
  7.2% before fees; Base FTD 3.0 / 3.55 / 3.7% (P2; Other non-energy 3.5 / 4.2 / 4.3, Real Estate and
  energy rows unchanged); EL 1.65 / 1.95 / 2.04%. Funds apply P2 to their performing book by row and
  take the 2027 performing-loss weight from the market's Year-1 build (**invisible share ~0.72**).
  β = 1 fund carry uses the Base spread path 490 / 490 / 490 / 495 from a 500 bp start (30 Nov); the
  stub uses each fund's own October and November returns. The Bear catalyst loss uses the Bear − Base
  sector rates (weight × gap × 65% LGD × q); R uses 2027 only.
- **Held-name events for `docs/hy-issuers.md`:** Magnolia Bostad written procedure (4 Dec: maturity
  Feb 2028 → Feb 2030, equity-ratio step-up removed, SEK 200m equity injection, 1% fee; vote 23 Dec)
  → a non-routine vote on a Stressed name (FF 0.60%); Ellos called at 103.78 for 18 Dec (if refinanced
  by 10 Dec); Caybon still held by FF Kreditt (0.2%) and two restructurings in FF HY (−22 bp, names
  `[?]`); Hofseth ~62.5 and Foxway 93.7 → 97.1 (Fondsfinans November report); Heimdal's November
  contributions (Norse −0.62 / −1.51, Flora/Sigma −0.52 / −0.44, HX −0.13 / −0.09, Trustly +0.27 /
  +0.23 pp, HH / HH+).
- **IAF:** the NIBOR path is for NOK floating-rate debt service; Bear refinancing and new-issue
  spreads in the Interface (no October new-issue spread by sector is published `[?]`). Riksbank
  reading for Handelsbanken and Swedish issuers: Interface.
- **Watchlist issuers that are IAF companies:** **Borr Drilling** (`docs/borr-analysis.md`): Watch
  since 4 Nov, notes ~93 derived (`docs/hy-issuers.md`). DOF, CAPT, SED and Hafnia are not on it.

## Change log

- **5 Dec 2026 — weekly update (skill 2026-11-29.3), changed:** P2 Base FTD 2028–29 3.5 / 3.5 → 3.55 / 3.7 (EL 1.93
  → 1.95 / 2.04); stub 1.14 → 0.77 (Nov index +0.3%, anchor 490 → 500); Base 8.0 / 7.3 / 7.2 → 8.3 / 7.3 / 7.1, window
  7.3 → 7.2 (excess 2.75 → 2.67; Norway 7.7 → 7.6); **E / R 0.254 → 0.244**. NIBOR, spreads, LGD, GDP kept; P7, P9 run.
- **28 Nov 2026 — weekly update (skill 2026-11-18.2), changed:** Base NIBOR 2028–29 4.78 / 4.58 → 4.49 / 4.31
  (market path); Base window 7.5 → 7.3; NIBOR window 4.72 → 4.55; E / R 0.254 unchanged.
- **18 Nov 2026 (evening) — changed (skill 2026-11-18.2, market NIBOR path):** Base NIBOR 2028–29 4.39 / 3.86 →
  4.78 / 4.58; Base window return 7.2 → 7.5; E / R 0.254 unchanged.

## Appendix

### Default and distress log, 2026 (incomplete: coverage in Metadata)

Volumes in NOK at the FX of the logging run. "FTD" = NT definition (non-payment, or a change to terms
without adequate compensation); `[A]` = classified without the full proposal. Routine notices below.

| Issuer | ISIN | Row | Currency | Outstanding NOKm | Event | Date | FTD y/n | Visible at 1 Jan | Price before / after | Recovery | Source | Tracked funds holding |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LR Health & Beauty SE (DE) | SE-law bond | Consumer | EUR 130m | ~1,400 | Restructuring, ~1/3 written off | H1 2026 (reported 24 Feb) | y | `[?]` | `[?]` | ~67 ultimate `[E]` | Bloomberg via Swissinfo | `[?]` |
| Nordwest Industrie Group (DE) | `[?]` | Industry | `[?]` | `[?]` | Court-enforced restructuring within a year of issue | H1 2026 | y `[A]` | `[?]` (default within a year of issue) | `[?]` | `[?]` | Bloomberg via Swissinfo | `[?]` |
| Achilles Capital AB (publ) (SE) | SE0015797683 (up to EUR 200m senior secured fixed 2021/2026; EUR 170m outstanding) | Finance (NPL and secured collections) | EUR 170m | ~1,770 | Maturity 19 Apr 2026 extended to 30 Apr 2027 with an ad hoc group (Arrow), EUR 100m amortisation due 31 Dec 2026, terms amended 23 Jul 2026. **19 Oct interest not paid; events of default notified 4 Nov** (non-payment; missing surplus cash-flow report). The issuer cites adviser costs > EUR 6m, slower collections and court delays, but expects to repay principal by 30 Apr 2027 | Apr–Jun 2026 (extension); 19 Oct / 4 Nov 2026 (non-payment, EoD) | **y `[A]`** (the extension without full repayment; the non-payment is a further default of the same bond) | `[?]` | `[?]` | `[?]` | Stamdata (S33: issuer update 3 Nov; NT&A notice of events of default 4 Nov) | — |
| Taptravel Nordic AB (SE) | NO0013699975 (super senior, max SEK 124m, 2025/28), NO0013326041 (senior secured PIK toggle, 2024) | Consumer | SEK ≤ 124m super senior + senior `[?]` | `[?]` | Missed interest 3 Jul and 3 Oct 2026; covenant breaches. **9 Nov: written procedures on both bonds approved** (quorum met; ≥ 66⅔% in favour); effective on conditions precedent (EGM; ≥ SEK 50m share issue, Ridge Capital ≥ 80% after; longstop **31 Mar 2027**, failure = event of default; the company sees bankruptcy as likely if the issue fails). Senior 8% PIK from 3 Oct 2026, maturity 31 Oct 2028 → 30 Apr 2030; super senior 6% cash + 4% PIK, maturity 30 Jun 2028 → 31 Dec 2029; deferred interest in cash by 31 Mar 2027. A re-default, not a new FTD. **12 Nov: guarantor subsidiary Taptian (dormant) declared bankrupt; 27 Nov: new written procedure** (release of Taptian, waivers, listing deadline +2 months; vote 16 Dec); Ridge Capital loans SEK 60m | 3 Jul 2026 (FTD); 9 Nov (approved); 27 Nov | y (Jul) | `[?]` | `[?]` | `[?]` | Stamdata, NT notices 5 and 23 Oct, 27 Nov; MFN 24 Oct, 9 and 24 Nov | — |
| Point Properties Portfolio 1 AB (SE) | SE0015556535 (max SEK 800m frame) | Real Estate | SEK 212.4m outstanding | ~200 | Written procedures: maturity extended 6 months (Jul 2026, to 15 Oct), 6 weeks (adopted 15 Oct, to 30 Nov) and a **third request to 30 Dec 2026 "to avoid a situation in which the Issuer may be forced to file for bankruptcy"** (24 Nov; vote 11 Dec); portfolio for sale. **Final maturity 30 Nov not paid: event of default (non-payment) notified 3 Dec**; the agent waits for the vote | Jul 2026 (first extension); 15 Oct; 24 Nov; 3 Dec | y `[A]` (extension without redemption; the non-payment is a re-default) | `[?]` | `[?]` | `[?]` | Stamdata, NT notices 25 Sep–3 Dec (S42, S48) | — |
| Calligo (UK) Limited | NO0011179806 (max EUR 50m senior secured fixed compound interest) | Telecom/IT (IT services) | EUR ≤ 50m | ≤ ~520 | Written procedure (17 Jul 2026): debt-for-equity swap. Conditions met; **bonds, including capitalised and accrued interest, written down to zero on 5 Nov 2026**; bonds delisted | 17 Jul 2026 (procedure); 5 Nov 2026 (effective) | **y** (debt-for-equity conversion) | `[?]` | `[?]` | equity only, value `[?]` | Stamdata (S33: NT&A notice, 4 Nov) | — |
| HX Hold Co (formerly Hurtigruten Expeditions) | NO0010874548 (EUR 258m 7% senior secured), NO0013465997 (EUR 130m 12.5% senior secured 2025/30) | Consumer (cruise) / Transportation | EUR 388m | ~4,200 | Restructuring: written resolutions adopted 13 and 17 Aug 2026; secured on two modern expedition ships. Old 2030 loan 12.5, In restructuring. **Super senior notes (~NOK 800m): event of default on the creditor talks, standstill to 15 Feb 2027 (Q3 report, 30 Nov)**: a separate FTD if amended without compensation (`docs/hy-issuers.md`) | Aug 2026 | likely y `[A]` (terms not public) | y `[E]` (~85–90 at the start of 2026) | about −26% in Aug (Heimdal contribution −0.56 p.p. at ~2.2% weight) | `[?]` | Stamdata notices; Heimdal reports (Aug, Sep 2026) | Heimdal Høyrente 1.83%, Pluss 1.58% |
| Booster Precision Components Holding GmbH (DE) | NO0012713520 (also NO0013754499) | Industry (auto) | EUR ≤ 60m | ~650 | Interest due 28 May and 28 Aug postponed (EoD); standstill with the ad hoc group since 4 Jun; **25 Nov: interest and principal due 28 Nov postponed, standstill and a technical maturity extension to 28 Dec**, restructuring concept agreed in principle | **28 May 2026** (first non-payment; was logged at 3 Sep) | y | `[?]` | `[?]` | `[?]` | Stamdata, NT notices 3 Sep–25 Nov (S42) | Heimdal Høyrente (small; −0.02 pp in May) |
| Jøtul AS (NO) | multiple | Consumer | NOK | `[?]` | Written resolution; recapitalisation with new bondholder capital | 2 Sep 2026 (completed Sep) | y `[A]` | `[?]` | `[?]` | `[?]` | Stamdata; Heimdal Sep report | Heimdal Høyrente |
| Caybon Holding AB (SE) | SE0023950902 (SEK 180.6m super senior 2025/28), SE0021923562 (SEK 130m senior 2024/29), SE0017084478 (SEK ≤ 145m junior 2021/30) | Other | SEK ≤ 455m | ~430 `[A]` | Amended terms (21–23 Sep); interest deferred to redemption (30 Oct). **Written procedure 9 Nov, adopted 17 Nov: all junior and senior bonds and part of the super senior swapped for shares in Caybon LP**; new Caybon LP bonds (terms 27 Nov) | 21–23 Sep 2026; 17 Nov (swap) | **y `[A]`** (dated to Sep; the swap is a further default) | y (85.5 at end-2025, FF annual report) | 85.5 (YE-25) / `[?]` | equity in Caybon LP, value `[?]` | Stamdata (S33, S42) | FF Kreditt 0.2% (November report, S47); FF HY `[?]` |
| Catena Media plc | SE0014262192 | Other (media) | SEK | `[?]` | Interest deferral | 30 Sep 2026 | y | `[?]` | `[?]` | `[?]` | Stamdata | — |
| Cabonline Group Holding AB (SE) | SE0017767346 + 1 | Transportation | SEK 1,225m | ~1,170 | Interest deferral on secured notes | 2 Oct 2026 (stub) | y | `[?]` | `[?]` | `[?]` | Stamdata, issuer notice | — |
| SIBS AB (publ) (SE) | SE0023112487 | Other / Industry `[?]` | SEK ≤ 1,000m (SEK 633m after the conversion, incl. PIK) | ~610 | Amended and restated terms 9 Oct 2026: partial debt-to-equity conversion under the July 2026 written procedure; PIK interest since the 2025 written procedure | 9 Oct 2026 (effective) | y `[A]` (first default possibly 2025, PIK) | y (PIK since 2025) | `[?]` | `[?]` | Stamdata (amended terms, 9 Oct) | — |
| Proximar Seafood AS (NO) | NO0012733387 (subordinated convertible, coupon 7 → 5% and maturity to 27 Jan 2027 by the Sep 2025 resolution); NO0013758144 (unsecured convertible 2026/29) | Seafood | NOK ~42m + ~104m (conversion amounts) | ~146 | Sep 2025: extension, coupon cut and conversion-price reset without compensation. **27 Oct 2026 interest not paid. 1 Dec: written resolutions to convert all parent debt (NOK 264m incl. both convertibles) into shares at NOK 0.15** (longstop 20 Dec) | Sep 2025; 27 Oct 2026; 1 Dec 2026 | NO0012733387: **2025** `[A]` (2026 events are re-defaults); 2026 convertible: pending | y (post-amendment) | `[?]` | equity, value `[?]` | Stamdata (S33, S48) | — |
| Dooba Finance AB (SE) | NO0013739201 (SEK 770.5m super senior 2026/29), NO0013219493 (SEK ≤ 300m senior 2024/31) | Real Estate/Finance `[?]` | SEK ~1,070m | ~1,030 | Events of default: cross-default on a bridge loan (Carlyon Bay Project) and failure to deliver audited accounts; information call 15 Oct; bondholder presentation circulated 27 Oct | 6 Oct 2026 | pending `[A]` (EoD, no payment default yet) | `[?]` | `[?]` | — | Stamdata, NT notices 6 and 12 Oct; S33 | — |
| Engebø Rutile and Garnet AS (NO; Nordic Mining) | NO0012734112 (12.5% senior secured USD 2022/2027; USD 100m + taps 33, 22.5, 30 and 0.7) | Other (mining) | USD ~186m `[A]` | ~1,730 | Sep 2026 written resolution: minimum-liquidity covenant suspended and a USD 30m tap for USD 7.5m of cash. **5 Nov: written resolution adopted the day it was summoned:** forbearance on the existing events of default (not waived) to an extended waiver date, further covenant suspension, and up to USD 6m of **super senior emergency bridge bonds** ranking ahead | 10 Sep 2026; 5 Nov 2026 | **pending `[A]`** (standstill and priming; no payment default seen; the Sep discounted tap may already qualify) | `[?]` | `[?]` | `[?]` | Stamdata (S33, 5 Nov) | — |
| Convene Midco S.à r.l. | NO0012883174 | Other | NOK | `[?]` | Written resolutions with a subscription (new money) | Sep 2026 | `[?]` | `[?]` | `[?]` | — | Stamdata; Heimdal Sep report (new NOK 250m bond) | Heimdal Høyrente |
| Solteq Oyj (FI) | FI4000442264 | Telecom/IT | EUR | `[?]` | Written procedure, revised proposal, outcome | 17 Sep 2026 | `[?]` | `[?]` | — | — | Stamdata | — |
| **Norse Atlantic ASA / Norse Atlantic Airways AS (NO)** | NO0013639088 (USD 30m 8.5% senior unsecured convertible 2025/27, ASA); USD 52m 15% senior secured facility (Aug 2026, Airways AS) | Other (airline) | USD 82m | ~800 | 25 Nov: "financial situation is critical"; flights stopped; **the operating subsidiary Norse Atlantic Airways AS filed for bankruptcy: an event of default under the convertible (Clause 17.1(e))**; a bondholder seeks contact with others; **parent Norse Atlantic ASA filed for bankruptcy 30 Nov** (Agder District Court; delisted 7 Dec) | 26–27 Nov 2026; 30 Nov | **y** (bankruptcy) | `[?]` (Watch from 6 Oct at an assumed ~95) | ~95 assumed / ~40 assumed (facility) | ~25 nominal est. (10–40; `docs/hy-issuers.md` 30 Nov) | Stamdata (S42, S48); `docs/hy-issuers.md` | Heimdal Høyrente 0.80%, Pluss 2.10% (facility, `[A]`) |
| Magle Chemoswed Holding AB (SE) | SE0025197403 (SEK ≤ 350m senior secured 2025/28); NO0013758086 (SEK 203.3m super senior, Aug 2026) | Other (pharma) | SEK ≤ 553m | ≤ 330 (senior) + ~195 (super senior) | Restructuring written procedure on the senior bonds (13 Jul 2026; terms `[?]`); new super senior bonds 27 Aug. **Nov: PIK on the super senior approved by written procedure (17–26 Nov; 6% PIK + 5% cash for the first period)** | 13 Jul 2026; 26 Nov | y `[A]` (Jul restructuring; the PIK is a further amendment) | `[?]` | `[?]` | `[?]` | Stamdata (S42) | — |
| North Investment Group AB (SE) | SE0015938493 (SEK 285m senior secured FRN 2021, written down in the 2025 swap) | Real Estate / Other `[?]` | SEK ~197m `[A]` | ~190 | Restructured 2024–25 (extension; SEK 88m into preference shares, Nov 2025). **5 Nov 2026 interest not paid (EoD, 12 Nov); minimum-cash breach; standstill with > 2/3 of holders to 28 Feb 2027** | 5 Nov 2026 | n (re-default; first default 2024–25 `[A]`) | y (post-restructuring) | `[?]` | `[?]` | Stamdata (S42); Cision releases 2024–25 | — |
| Esmaeilzadeh Holding AB (EHAB) (SE) | SE0024990311 (SEK 1,649m senior secured fixed 2025/28) | Finance (investment holding) | SEK 1,649m | ~1,570 | **Written procedure 18 Nov: debt-to-equity swap, all bonds into 90% of the shares of a new MidCo; ad hoc group ~33% (Nordic Credit Partners, Ridge Capital and others); vote 7 Dec**; FDI approvals needed | 18 Nov 2026 (summons) | **pending** (an FTD if adopted) | `[?]` (76.25 at FF's exit, 2026) | `[?]` | 90% of MidCo equity, value `[?]` | Stamdata (S42) | Fondsfinans exited by Aug (`docs/hy-issuers.md`) |

- **Routine, technical or credit-positive notices** (no FTD; counted in Default tracking): Island
  Offshore, Storsala, Galileo (SPV shares out 4 Nov), Rebellion, DistIT and Futura (watchlist), Solis,
  Specac, Kistos (escrow waiver, 0.10% fee), Eldorado, Brightstar, Keystone, Holmström, Elcano,
  Konzmann (into Nimlas, fee paid 20 Nov), Thon, Banco Plata, Grøntvedt, Jacktel and NES Fircroft
  (change of control), Wallenius Wilhelmsen; December: Lime Petroleum (waiver of a purchase option for
  the Brage and Bestla sale to OKEA), LR TopCo and LR Health & Beauty (delisting, investor page; votes
  21 Dec), Voim (ex-EMGS, delisting amendments, no business left). Calls and refinancings: Ventura,
  Airswift, First Mover, Pearl (USD 500m, 9 Nov), Shamaran, Andfjord, Avarda, Fortaco, Ellos (103.78,
  18 Dec), Pamica, MacGregor, CA Fastigheter, Holmström, ACG HoldCo, NIP3. Legacy defaults: Greenbit
  (NOK 130.6m paid 12 Nov), Kvalitena, Prfx, Lauritz, **Brödernas (bonds written off in full, 4 Dec)**.
  Magnolia's extension for equity and a fee (vote 23 Dec) is compensated, a held-name warning
  (`docs/hy-issuers.md`). September procedures not read: Ocean Yield, DEAG, Jasmine Energy, Acroud,
  Conapto.

### Watchlist — names not held (status scale, skill Definitions)

The held names (HX, Booster, Jøtul, Hofseth, Sigma and Flora, Magnolia, Varel, Shearwater, Tullow,
Viaplay, W&T, Foxway, Trustly, Intrum, Convene, Norse) are in the master watchlist in
`docs/hy-issuers.md`. Names in restructuring stay below until their recovery is logged.

| Issuer | ISIN | Status | Outstanding NOKm | Price / spread | Maturity | Trigger |
|---|---|---|---|---|---|---|
| Dooba Finance AB | NO0013739201, NO0013219493 | Vote or standstill (events of default) | ~1,030 | `[?]` | 2029 / 2031 | Cross-default and missing accounts; the 30 Nov information point passed with no notice `[?]` |
| Engebø Rutile and Garnet AS | NO0012734112 | Vote or standstill (forbearance on existing events of default; priming super senior bridge) | ~1,730 | `[?]` | 2027 | Bridge funding and forbearance to an extended waiver date; FTD pending `[A]` |
| Achilles Capital AB | SE0015797683 | In restructuring (extension Apr–Jun 2026; 19 Oct interest unpaid; events of default 4 Nov) + maturity flag (30 Apr 2027; EUR 100m due 31 Dec 2026) | ~1,770 | `[?]` | 30 Apr 2027 | Collections behind plan; ad hoc group led by Arrow; recovery `[?]` |
| Proximar Seafood AS | NO0012733387, NO0013758144 | In restructuring (first default Sep 2025; 27 Oct coupon unpaid) | ~146 | `[?]` | 27 Jan 2027 / 2029 | All parent debt to equity at NOK 0.15 (vote ~15 Dec, longstop 20 Dec) |
| Calligo (UK) Limited | NO0011179806 | In restructuring: bonds written down to zero for equity (5 Nov) | ≤ ~520 | — | — | Leaves the list when the equity value (recovery) is logged |
| Point Properties Portfolio 1 AB | SE0015556535 | In restructuring (FTD y `[A]`; maturity 30 Nov unpaid, event of default 3 Dec) | ~200 (SEK 212m) | `[?]` | 30 Nov 2026 (30 Dec if the 11 Dec vote passes) | Portfolio sale needed to redeem; "to avoid" bankruptcy |
| Caybon Holding AB | SE0023950902, SE0021923562, SE0017084478 | In restructuring (debt-to-equity swap into Caybon LP adopted 17 Nov) | ~430 | `[?]` (85.5 at end-2025) | 2028–30 | Held by FF Kreditt (0.2%, S47): moves to `docs/hy-issuers.md` |
| North Investment Group AB | SE0015938493 | In restructuring (5 Nov coupon unpaid; re-default after the 2025 swap) | ~190 | `[?]` | `[?]` | Standstill to 28 Feb 2027; minimum-cash breach |
| Magle Chemoswed Holding AB | SE0025197403, NO0013758086 | In restructuring (July restructuring; super senior PIK, Nov) | ~525 | `[?]` | 2028 | Next PIK election and cash coupon `[?]` |
| Oceanity (Compagnie Maritime Monégasque OSV) | NO0013509034 | Vote or standstill (covenant breaches restated 13 Nov; waiver talks) | ~585 | `[?]` | 2029 | Waiver or acceleration |
| Geoquip Marine Services | NO0013511121 | Watch (bondholder board observer since the Aug written resolution) | ~2,140 | `[?]` | 2029 | Bondholder meeting with the observer held 2 Dec; no notice since |
| Solteq Oyj | FI4000442264 | Vote or standstill (FTD `[?]`) | `[?]` | `[?]` | `[?]` | Written procedure, revised proposal, 17 Sep |
| Rebellion Capital AB | SE0023113790 | Watch (the vote was a compensated covenant reset) | ≤ ~960 | `[?]` | 2028 | Leverage covenant 4.5x → 5.5x (leverage 3.99x at 30 Jun); next: Q3 report |
| DistIT AB | SE0015949359 | Watch (routine working-capital amendment; post-restructuring) | `[?]` | `[?]` | 19 May 2028 | Restructured 2025 (debt-to-equity swap; interest deferral option) |
| Futura Resources | `[?]` | Watch | `[?]` | `[?]` | `[?]` | Trustee's technical review of the mines |
| Taptravel Nordic AB | NO0013699975, NO0013326041 | In restructuring (missed interest 3 Jul and 3 Oct) | `[?]` | `[?]` | Dec 2029 (super senior), Apr 2030 (senior) once effective | Recapitalisation approved 9 Nov (share issue, longstop 31 Mar 2027); new procedure after a subsidiary bankruptcy, vote 16 Dec; recovery `[?]` |
| Cabonline Group Holding AB | SE0017767346 + 1 | In restructuring (interest deferral) | ~1,170 | `[?]` | `[?]` | Recovery `[?]` |
| Catena Media plc | SE0014262192 | In restructuring (interest deferral) | `[?]` | `[?]` | `[?]` | Recovery `[?]` |
| SIBS AB | SE0023112487 | In restructuring (debt-to-equity conversion, effective 9 Oct) | ~610 | `[?]` | `[?]` | First default in 2025 or 2026 `[?]` |
| Esmaeilzadeh Holding AB (EHAB) | SE0024990311 | Vote or standstill (debt-to-equity swap into 90% of a new MidCo) | ~1,570 | `[?]` (76.25 at FF's exit) | 2028 | Vote 7 Dec; an FTD if adopted |

### Sources

| ID | Source | Content | Definition / universe | Observed / published |
|---|---|---|---|---|
| S1 | Nordic Trustee / Ocorian, *Nordic Corporate Bond Market Report 2025* (PDF) | Market size, sector shares, FTD rates, issue spreads, NBP index returns, covenants, definitions | NT/Stamdata HY classification; FTD = first-time defaults ÷ outstanding (LTM chart; annual sector table) | YE-2025 / Feb 2026 |
| S2 | Norges Bank, MPR 3/26 and dataset `data-mpr-3-26.xlsx`; press release 5 Nov (rate kept at 4.5%) | Policy and 3M money-market path, macro projections (Data C, D, K), normal rate 3.2%; guidance | Quarterly averages; primary | 24 Sep / 5 Nov 2026 |
| S4 | Riksbank, MPR September 2026, MPU and minutes of November 2026 | Sweden GDP, unemployment, policy path; 2.00% from 11 Nov; further hikes expected | Primary | 24 Sep–10 Nov 2026 |
| S5 | Heimdal Høyrente monthly reports, Aug 2025–Oct 2026; March and April 2020 reports | Anchor spread series, DNB Carnegie index returns, issuance; shock calibration (−15.6% in March 2020) | As quoted; provider `[?]` | Monthly |
| S8 / S17 / S25 / S33 / S42 | Stamdata news (public, read in the in-app browser) and notice PDFs, read 5 Oct, 17 Oct, 24 Oct, 5 Nov, 28 Nov | Distress and routine notices 1 Sep–27 Nov 2026 | Stamdata tags | 5 Oct–28 Nov 2026 |
| S10 | BNP Paribas AM, "Talking heads: Nordic high-yield bonds" | Market > EUR 70bn, spread 460 bp, FRN 55%, default 5.4% since 2007, international issuers 56% of 2026 issuance | Manager commentary `[E]` | 27 Aug 2026 |
| S11 | Bloomberg via Swissinfo, "Souring bond deals threaten to undermine a Nordic credit boom" | LR Health & Beauty, Nordwest Industrie, Flora Food | Press `[E]` | 24 Feb 2026 |
| S16 | NHH theses on Norwegian HY recovery; DNB "Uncovering the dark side of high-yield vintages" (via search); Finanstilsynet *Finansielt utsyn* (Jun 2026); TradeWinds (2016 oil and gas defaults ~23%); IMF WEO Oct 2026 | Recoveries; cohort default timing (~12% lifetime); low risk premiums; analogue; Norway GDP 1.5 / 1.3% | Secondary `[E]` | Various |
| S37 | Upstream baselines: `docs/oil-market-bbb.md`, `docs/rig-market-bbb.md`, `docs/oil-shipping-bbb.md` (28 Nov), `docs/supply-market-bbb.md` (5 Dec), `docs/equity-market-bbb.md` (28 Nov; P9 only), `docs/hy-issuers.md` (30 Nov) | Energy row drivers incl. TTF; equity Bear 2027; held-name events | Interface sections and latest change-log entries | 28 Nov–5 Dec 2026 |
| S43 | SSB API 09190 (national accounts, 26 Nov), 13760 (LFS, 25 Nov), 14706 (CPI to Oct), 12880; SCB AKU (Sep); NAV "Litt færre arbeidsledige i november" (27 Nov) | Mainland Q3 +0.1% q/q; LFS 4.7%; CPI 3.6 / CPI-ATE 2.7 (Oct); Sweden LFS 8.7%; NAV 2.0% SA (Nov) | Official statistics | 15 Sep–27 Nov 2026 |
| S46 | Heimdal Høyrente and Høyrente Pluss monthly reports, November 2026 (heimdalfondene.no, uploads 2026/12) | Anchor 500 bp (Europe 3.6%, US 3.9%); DNB Carnegie Nordic HY +0.3% Nov, +5.9% YTD; issuance EUR 0.7bn (YTD 21.9 vs 23.4); fund returns, yields, durations, contributions | As quoted `[F]` for the anchor; index `[E]` | 30 Nov / 3–4 Dec 2026 |
| S47 | Fondsfinans, Markedsrapport november 2026 (PDF, 4 Dec) | DNB Carnegie Nordic HY spread 506 bp (+13); iTraxx Crossover 304 (−22); 3M NIBOR 4.78 → 4.67%; Pair Finance 615 bp; Ellos call; Caybon 0.2% in Kreditt; Hofseth ~62.5 | Manager report `[E]`; NIBOR `[F]` | 30 Nov / 4 Dec 2026 |
| S48 | Stamdata news, `stamdata.com/news?pageSize=100` page 1 (16 Nov–4 Dec), read 5 Dec in the in-app browser; notice PDFs (Point Properties EoD, Proximar, Norse ASA, Brödernas, Magnolia, Lime Petroleum, LR TopCo and LR Health & Beauty, Voim) | December distress and routine notices | Stamdata tags | 4 Dec 2026 |
| S49 | bluegamma.io NOK swaps vs 6M NIBOR (4 Dec 15:12 London, with 3 Dec, 27 Nov, 4 Nov columns); Norges Bank API (GOVT_ZEROCOUPON, GOVT_GENERIC_RATES, NOWA, FCI to 3 Dec; EXR 4 Dec); Norges Bank press release on FX transactions (30 Nov); FRED (BAMLHE00EHYIOAS, BAMLH0A0HYM2, BAMLH0A3HYC, DGS2, DGS10, SOFR to 3 Dec; PAYEMS, UNRATE Nov); Yahoo (`0P0001SXZ4.IR`, `0P0001SXZ3.IR` to 3 Dec; `BZZ27.NYM`, `BZ=F`, `^IXIC`, `OSEBX.OL` to 4 Dec) | Market NIBOR path; T-bills; FX; global HY context; US labour data; fund NAVs; Brent Dec-27 | Mid swap rates; zero-coupon yields; OAS context only | 3–4 Dec 2026 |

- **Input assessment:** the NT 2025 report (user's link) anchors size, sectors and FTD; it gives no
  shipping FTD, so that row is `[A]`. Heimdal Erik's Nordnet posts are `[E]` and checked against reports.
