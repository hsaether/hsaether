# DNB Bank ASA (DNB) — IAF analysis, stub Q4 2026 + 2027–2029

**v1.2, 30 Nov 2026 (re-run on the HY BBB market NIBOR path and Equity BBB of 28 Nov; Capital Markets Day taken into the model; price re-mark)** · P = **NOK 325.10** (Oslo close Mon 30 Nov 2026) · skills: **iaf-valuation 2026-11-27.1** · inputs: hy-market-bbb 28 Nov (skill 2026-11-18.2), equity-market-bbb 28 Nov (skill 2026-11-28.1) · model `references/models/dnb/` · **Verdict: fails** (Base margin of safety −13.7%)

## Summary

**In plain terms**
1. **Where the return comes from:** mostly the dividend, about NOK 19 a share a year (~6%). Earnings per share grow ~3% a year to 2030, about 40% of it from buybacks. Against that, the price pays 11.4× next year's earnings (12.1× this year's underlying earnings), while Base expects the market to pay DNB's usual ~10.5× once interest rates are back at normal after 2029; that step down costs ~2.6% a year.
2. **What must be true for the price:** the market keeps paying ~12.5× earnings in 2030, near the top of DNB's own range since 2021 (7.7–12.9×), or earnings run ~19% above Base (a return on equity near 17%).
3. **What breaks it further:** a 2027 recession with an oil and gas price fall (rates cut to 3.5%, loan losses 0.3–0.4% of loans, 9× earnings) loses ~12% of the money; the bank stays well capitalised and keeps paying NOK 18.50.

**Verdict**
- **Fails.** Base IRR **6.3%** a year against k = 12%; P = NOK 325.10 against P_k **NOK 280.7: margin of safety −13.7%**. Track A screens also fail: Rule 1 d + g = 5.8 + 5.1 = 11.0% < 12% (assumes today's P/E holds); Rule 3 P/E 12.1 vs ceiling 7.6.
- **The Capital Markets Day (10 Nov) does not change the verdict.** Base takes part of the cost plan (costs +3.0% / +2.5% in 2027–28): ROE 14.9% and C/I 39.1% in 2029. DNB delivering its 2029 targets in full (C/I < 38%, fees +9%) gives 8.1%, P_k 294.0 (−9.6%).
- **Bear loses capital but the bank holds:** −4.5% a year, ΣD + V_T 12% below P; total return −37% in 2027; losses peak at 40 bp (NOK 8.6bn) in 2028; CET1 trough 16.5%, 0.2 pp above the FSA expectation.
- **What the price needs:** an exit P/E of **~12.5** (Base 10.5), or 2030 EPS of ~37 at 10.5×. An exit priced on Oslo's mid-cycle return (8.9%, P/E ~12.7) gives 12.4% (+0.9%: marginal). At NOK 325 the price assumes DNB trades like the index at exit.
- **Against the HY rule:** E / R 0.039 (HY market reference 0.254). **Triggers: NOK ~282 (−13%, Base = k) and NOK ~266 (−18%, E / R = 0.254).**

**Base in brief**
- NIBOR follows HY BBB's market path (4.79 / 4.49 / 4.31%; mid-cycle 3.45% in the 2030 exit year), NII +NOK 3.0bn per pp. Loans +3.5%, fees +7% (DNB: > 9%), losses 11 / 13 / 13 bp (normalised 15). EPS 2027 **28.58 = 0.99×** consensus 28.78 (16 analysts); 2029 31.28 (1.09×), lifted by NIBOR at 4.31%.
- Return: dividends NOK 57.0 (d = 5.7% a year) and V_T 329.3 (10.5 × 2030 EPS 31.37). EPS growth adds NOK 31.7 at today's multiple; the step down to 10.5× takes 27.5. 2030 EPS is only 0.3% above 2029: NIBOR falls 0.86 pp to mid-cycle (−NOK 2.6bn of NII).
- Break-even: exit P/E 12.5 on 2030 EPS, or EPS 19% above Base at 10.5×.

**Bear in brief**
- Story (Equity and HY Bear, from Q1 2027): recession plus oil and gas Bear (durable Iran–USA deal, OPEC+ market share, Qatari LNG back). Norges Bank cuts to 3.50% by Q4-27; NIBOR 4.21 / 3.55 / 3.50%; mainland GDP −0.5% (2027); Nordic HY defaults 8.6% (2028).
- Worst year 2027: total return −37% (P/E 9 on the 2028 trough EPS of 20.64). Losses 30 / 40 / 20 bp, NOK 19.3bn over 2027–29 (CRE, oil, gas and offshore, residential property, SMEs, consumer finance).
- Capital: ΣD + V_T = 286.1 against 325.10 (−12.0%). Survival is not in question: ROE ≥ 10.7%, book value grows, CET1 trough 16.5% (2028); dividend held at 18.50, buybacks stop.
- What does the damage: macro and credit −5.9 pp, the multiple −4.4 pp, NIBOR −0.9 pp (driver breakdown).

**Decision table (NOK per share)**

| | Bear | **Base** | Bull |
|---|---|---|---|
| IRR_T (exit 31 Dec 2029; NOK) | −4.5% | **6.3%** | 13.5% |
| V_T (31 Dec 2029) | 230.6 | **329.3** | 408.9 |
| P_k / margin of safety | 209.9 / −35.4% | **280.7 / −13.7%** | 337.9 / +4.0% |
| Capital preserved? (ΣD + V_T vs P) | **No: −12.0%** | Yes: +18.8% | Yes: +43.8% |
| ΣD_t paid 2027–29 (cash dividends) | 55.50 | **57.00** | 58.49 |
| Credit losses 2027–29, NOK bn (peak bp) | 19.3 (40) | **8.3 (13)** | 5.6 (9) |
| Buybacks 2027–29, NOK bn / shares end-2029 | 0 / 1,401m | **20.2 / 1,340m** | 14.0 / 1,361m |
| BVPS end-2029 / exit P/B | 199.1 / 1.16 | **214.3 / 1.54** | 219.9 / 1.86 |
| Balance sheet | CET1 trough 16.5% (2028), 0.2 pp above the FSA expectation; dividend held, no buybacks | CET1 held at 17.3% with buybacks of NOK 6–7bn a year; ROE 14.9% | Same as Base; ROE 15.4–15.6% |

**Per-share path (NOK; Track A rows; calendar = fiscal years)**

| | CY26E (9M actual + Q4E) | 2027 | 2028 | 2029 | 2030 (exit EPS) |
|---|---|---|---|---|---|
| Base EPS | 26.29 (26.91 excl. Luminor loss and restructuring) | 28.58 | 29.73 | 31.28 | 31.37 |
| Base EPS growth | −7.6% vs 2025's 28.45 | +8.7% (+6.2% underlying) | +4.0% | +5.2% | +0.3% |
| Base D_t paid (~May) | — | 18.50 (FY26) | 19.00 | 19.50 | (20.33 FY29, in V_T) |
| Base buyback, NOK per share | ~8.4 (2.75% programmes) | 5.1 | 4.6 | 5.0 | — |
| Base ROE / BVPS (year-end, incl. allocated dividend) | ~14.4% / 188.9 | 14.9% / 195.7 | 14.9% / 204.5 | 14.9% / 214.3 | 14.6% |
| Base V_t (year-end) | 325.1 (stub flat) | 329.6 | 337.5 | 329.3 | |
| Bear EPS / D_t / V_t | | 22.02 / 18.50 / 185.8 | 20.64 / 18.50 / 216.8 | 24.09 / 18.50 / 230.6 | 25.63 |
| Bull EPS / D_t / V_t | | 29.83 / 18.50 / 348.6 | 31.69 / 19.39 / 377.0 | 33.51 / 20.60 / 408.9 | 35.56 |

Tags: `[F]` fact from a filing or market print · `[B]` derived from a disclosed figure · `[E]` external or secondary · `[C]` carried from an earlier version · `[A]` own assumption · `[?]` not found or unverified.

## Header

| Item | Value |
|---|---|
| Company | DNB Bank ASA, Oslo Børs: **DNB**. Norway's largest financial group: personal banking, corporate customers Norway, large corporates and international, DNB Carnegie (Nordic investment bank), Wealth Management. Owners: Norwegian state 34%, Folketrygdfondet, DNB Savings Bank Foundation (insiders 45.6% per Yahoo) `[F/E]` |
| Price (P) | **NOK 325.10**, Yahoo `DNB.OL`, close 30 Nov 2026 (15:26 UTC; day range 325.1–327.1; volume 3.78m, ~2.5× the 3-month average) `[F]`. 52-week range 266.5–331.0. Cum the FY26 dividend (last ex-date 22 Apr 2026) |
| Valuation date / exit date | 30 Nov 2026 / 31 Dec 2029, **T = 3.09 years** |
| Shares | **1,417.3m outstanding** (Yahoo, 30 Nov) `[F]`: 1,421.65m after programme 2, less the 0.75% programme running to 18 Dec (3.50m bought by week 46 `[F]`; ~7.0m in the market in all `[A]`) → **~1,414.6m at end-2026**. The AGM on 27 Apr 2027 redeems **~13.4m** state shares (9.80m for programmes 1–2 `[F]` + ~3.6m for programme 3 `[A]`) → **~1,401.2m** |
| Market cap / book | NOK 460.8bn `[F]`. Book value per share **NOK 182.50** incl. allocated dividend (30 Sep 2026) `[F]` → **P/B 1.78** |
| P/E | **12.1×** CY26 underlying 26.91 (9M 19.58 + Luminor 0.50 + Q4E 6.83 before restructuring); 12.4× CY26E reported 26.29; **11.3×** CY27 consensus (28.78, 16 analysts) `[E]`; **11.4×** Base CY27 (28.58) |
| NAVs (Step 3) | Not applicable (bank; Track A). Book value is the anchor: P/B 1.78 at ROE ~14.5% |
| Capital | **CET1 17.3%** (30 Sep 2026) after deducting the 0.75% programme; **FSA expectation 16.3%** (incl. Pillar 2 guidance), **requirement 15.3%** `[F]`. Leverage ratio 6.3%; LCR 125%, NSFR 112%. Luminor sale adds ~+20 bp at closing (closing not confirmed) `[F]` |
| FX | NOK report and price: no conversion and no NOK-path IRR (no foreign-currency cash flows to the holder) |
| Track / k | **Track A**, decided on a dated IRR to an independent exit P/E and P_k (Step 2A). **k = 12%**, not raised: AA-class ratings, CET1 1 pp above the FSA expectation, very liquid share |
| Horizon | Stub Dec 2026 (price flat) + 2027–2029 annual; exit on 2030 EPS at mid-cycle NIBOR and normalised losses |
| Sector inputs | `docs/hy-market-bbb.md` 28 Nov (Interface): NIBOR path and mid-cycle, GDP and unemployment, Nordic FTD, NIBOR window 4.55%, E / R reference 0.254. `docs/equity-market-bbb.md` 28 Nov (Interface): scenarios, Oslo block F, Oslo exit P/E, P/B and mid-cycle return, index Base IRRs. Oil, shipping, rig, supply, defense and AI baselines enter only through the Equity and HY Bear |

## Scenarios

| Row | Bear | **Base** (decision) | Bull |
|---|---|---|---|
| Story, catalyst, earliest timing | Recession H1 2027 + oil and gas Bear (Brent 65 / 60 / 60, TTF 45 / 26 / 21); from Q1 2027 | Higher for longer: NIBOR on the market path, mainland GDP ~1%, oil Base, earnings at trend | Soft landing: first Norges Bank cut Q3-27, consensus met; from Q2 2027 |
| Baseline rows (HY BBB 28 Nov) | NIBOR 4.21 / 3.55 / 3.50, mid-cycle 3.25; mainland −0.5% (2027); NAV unemployment 3.0% (2028); Nordic FTD 5.6 / 8.6 / 6.6% | NIBOR **4.79 / 4.49 / 4.31**, mid-cycle 3.45; GDP 1.0 / 1.0 / 1.3%; unemployment 2.3–2.4%; FTD 3.0–3.5% | NIBOR 4.65 / 4.15 / 3.65, mid-cycle 3.45; GDP 1.5–1.8%; FTD ~2.2% |
| Company driver: loans, fees, losses (bp) | Loans 1 / 1 / 3%; fees −8% then +3 / +6%; losses 30 / 40 / 20, normalised 15 | Loans 3.5%; fees +7%; losses 11 / 13 / 13, normalised 15 | Loans 5%; fees +10%; losses 7 / 8 / 9, normalised 12 |
| Income / C/I (2029) | NOK 88.1bn / 42.8% | NOK 98.4bn / 39.1% | NOK 102.6bn / 37.8% |
| EPS 2027 / 2029 / 2030 (× CY27 consensus 28.78) | 22.02 / 24.09 / 25.63 (0.77 / 0.84 / 0.89) | 28.58 / 31.28 / 31.37 (0.99 / 1.09 / 1.09) | 29.83 / 33.51 / 35.56 (1.04 / 1.16 / 1.24) |
| Exit P/E (2030 EPS) | 9.0 (from end-2027) | 10.5 | 11.5 |
| Company-specific | Dividend held at 18.50, no buybacks; REA migration +4% / +3%; costs +2.0 / 2.0 / 2.5% | Buybacks above CET1 17.3%; DPS +0.50 a year or 65%; costs +3.0 / 2.5 / 3.0% (CMD measures) | DPS +0.75 or 65%; costs +3.0 / 3.0 / 3.5% |
| Macro and NOK world (Equity BBB 28 Nov) | Oslo 2027 −27.7%; Nordic HY spread YE-27 850 bp | Oslo Base 2.1% a year; NOK spot flat | Oslo 5.9% a year |
| Result: IRR_T / P_k / capital | −4.5% / 209.9 / −12.0% | **6.3% / 280.7 / +18.8%** | 13.5% / 337.9 / +43.8% |

The stub (30 Nov–31 Dec 2026) is the same in all scenarios: Q4 on the Q3 run-rate, no dividend before May 2027, price flat. Bear and Bull diverge from 1 Jan 2027.

**Driver breakdown (IRR_T after each step, from Base)**

| Step | Bear | Bull |
|---|---|---|
| Base | 6.3% | 6.3% |
| 1. NIBOR path (HY BBB) | 5.4% | 6.1% (Bull NIBOR is below Base from 2028) |
| 2. Macro and credit: loan growth, REA migration, fees, other income, losses | −0.5% | 10.8% |
| 3. Exit and interim P/E (9.0 / 11.0–11.5) | −4.9% | 13.9% |
| 4. Company: dividend held, no buybacks, costs (Bear) / DPS step 0.75, costs (Bull) | **−4.5%** | **13.5%** |

**Base return bridge (NOK per share)**

| Step | NOK |
|---|---|
| P (30 Nov 2026) = 11.38 × Base CY27 EPS 28.58 | 325.10 |
| Earnings growth at today's multiple: EPS 28.58 → 31.37 in 2030 (+3.1% a year); profit +5.3%, buybacks +4.2% | +31.7 |
| Multiple: 11.38 → 10.5 at exit (−2.6% a year) | −27.5 |
| **= V_T** (10.5 × 31.37) | **329.3** |
| + Dividends paid 2027–29 (18.50 + 19.00 + 19.50) | +57.0 |
| = ΣD + V_T | 386.3 (+18.8% over 3.09 years) |

## Company and status

| Key figures `[F]` (NOK m) | 3Q26 | 2Q26 | 1Q26 | 4Q25 | 3Q25 | 9M 2026 | FY 2025 |
|---|---|---|---|---|---|---|---|
| Net interest income | 15,504 | 15,132 | 15,299 | 16,179 | 15,990 | 45,935 | 64,731 |
| Net commissions and fees | 4,489 | 4,569 | 4,129 | 4,612 | 3,916 | 13,188 | 16,398 |
| Other income (FV, insurance, associates, other) | 1,700 | 2,622 | 2,365 | 2,764 | 2,784 | 6,686 | 9,520 |
| Operating expenses | (8,634) | (8,989) | (8,441) | (9,361) | (8,483) | (26,064) | (34,476) |
| Impairment (annualised % of loans) | (529) (0.09%) | (338) (0.06%) | (644) (0.11%) | (853) (0.15%) | (862) (0.15%) | (1,511) (0.09%) | (2,803) (0.12%) |
| Profit to shareholders | 9,371 | 9,404 | 9,466 | 11,193 | 10,268 | 28,241 | 41,944 |
| EPS (NOK) | 6.57 (7.07 excl. Luminor) | 6.50 | 6.50 | 7.65 | 6.98 | 19.58 | 28.45 |
| ROE / C/I | 14.5% / 39.8% | 14.6% / 40.3% | 14.0% / 38.7% | 16.6% / 39.7% | 15.8% / 37.4% | 14.4% / 39.6% | 15.9% / 38.0% |
| Combined customer spread; NIM | 1.20%; 1.71% | 1.18%; 1.70% | 1.24%; 1.74% | 1.29%; 1.81% | 1.35%; 1.80% | 1.21% | 1.34%; 1.84% |
| Average 3M NIBOR | 4.62% | 4.52% | 4.18% | 4.18% | 4.28% | 4.44% | 4.39% |

- **Q3 2026 (21 Oct)** `[F]`: one-offs Luminor −NOK 704m, property sale +277m, AT1 FX −534m, basis swaps +151m (underlying other income ~NOK 2.5bn a quarter). NII +2.5% q/q on the July repricing; mortgages and deposits reprice again from 29 Nov (full effect Q1 2027). Fees +14.6% y/y (investment banking +39%, asset management +13%; record fund inflow NOK 54.5bn, AUM NOK 1,849bn). Loans +5.0% y/y.
- **Capital Markets Day, 10 Nov 2026** `[F]` (DNB release; segment detail from the Quartr summary `[E]`): ROE > 14% and C/I < 40% continue for 2027–28; **for FY2029, ROE > 15% and C/I < 38%**, to be reached by end-2028; CET1 > the FSA expectation (16.3%); payout > 50% with a higher nominal DPS each year; loans +3–4% and fees > +9% a year through the cycle. Measures: workforce reductions in Technology & Services with **restructuring costs of ~NOK 225m in Q4 2026** `[F]`; DNB Carnegie fully integrated by end-2027 with annual synergies > NOK 800m and technology savings NOK 150m by end-2028 `[E]`. DNB met its 2024 CMD cost target (C/I 38.0% in 2025 against < 40%).
  - **How Base takes it** `[A]`: costs +3.0% (2027) and +2.5% (2028), 0.5 pp a year below the earlier path, ~NOK 0.4bn by 2028, under half the named measures (part of the synergies is revenue, part is already in the 2026 run-rate). Base ROE 2029 14.9%, C/I 39.1%: just short of the targets. The full targets are a sensitivity (8.1%).
- **Distributions** `[F]`: two 1% programmes completed in 2026 (19.0m shares in the market; 9.8m state shares to be redeemed for NOK 2.95bn); **0.75% programme 21 Oct–18 Dec 2026** (up to NOK 3,790m including the state's pro-rata redemption; 3.50m shares, 0.24%, bought by week 46). FY26 dividend proposed with the Q4 report.
- **Other news since 22 Oct:** Norges Bank held 4.50% on 5 Nov `[F]`. Risk-weight floors (25% mortgages, 35% CRE; expire 31 Dec 2026): Finanstilsynet advises keeping them; consultation closed 13 Nov; Norges Bank had no objection (11 Nov); the ministry's decision is pending `[F]`; Base assumed no change. Luminor: OTP's regulatory approval not confirmed (Lithuanian supervisor scrutiny, Sep) `[E]`; the +20 bp CET1 is moved into 2027 `[A]`. No insider trades found in the Newsweb search; no dividend, guidance or capital-policy change.
- **Market view** `[E]` (Yahoo, 30 Nov): 16 analysts, mean target NOK 334.5 (+2.9%), median 332.5, range 286–410, "hold" (2 strong buy, 2 buy, 7 hold, 2 sell, 3 strong sell; strong sell 0 three months ago). CY26 EPS 26.69 (15; likely ex Luminor), CY27 28.78 (16; 28.44 a month ago, 9 up and 3 down), Q4 6.70 (9).

## Credit losses: actual and expected

| NOK bn (bp of loans) | 2023 | 2024 | 2025 | 2026E | 2027 | 2028 | 2029 | 2030 (normalised, in V_T) |
|---|---|---|---|---|---|---|---|---|
| Actual `[F]` | 2.65 (13) | 1.21 (6) | 2.80 (12) | 2.11 (10; 9M 1.51) | | | | |
| **Base** | | | | | **2.39 (11)** | **2.92 (13)** | **3.02 (13)** | **3.61 (15)** |
| Bear | | | | | 6.36 (30) | 8.56 (40) | 4.41 (20) | 3.42 (15) |
| Bull | | | | | 1.54 (7) | 1.85 (8) | 2.19 (9) | 3.06 (12) |

- Cumulative 2027–29: Base NOK 8.3bn, Bear 19.3bn, Bull 5.6bn; after tax NOK 4.7, 10.6 and 3.1 a share. Each sustained +5 bp costs ~NOK 0.6 of EPS and ~0.7 pp of IRR.
- Pre-provision profit (~NOK 56bn in Base 2027, ~48bn in the Bear 2027–28) covers losses of ~2.2% of loans before a loss year, about 4× the 2016 and 2020 peaks.

**Portfolio and stages** (maximum exposure incl. commitments, NOK bn; factbook 1.5.1 `[F]`, 30 Sep 2026)

| Segment | Exposure | Stage 2 (Dec-25 → Sep-26) | Stage 3 (Dec-25 → Sep-26) | Allowance stage 1–3 | Impairment 9M26 (NOK m) |
|---|---|---|---|---|---|
| Personal customers | 1,369.8 | 35.2 → **49.2** | 5.4 → 4.7 | 1.16 | (216) |
| Commercial real estate | 304.4 | 25.1 → 21.9 | 3.2 → **4.2** | 1.01 | (198) |
| Residential property | 139.8 | 11.6 → 10.9 | 2.1 → 2.4 | 0.88 | (156) |
| Oil, gas and offshore | 125.8 | 8.8 → 4.8 | 1.15 → 0.54 | 0.32 | +116 |
| Shipping | 60.2 | 1.9 → 0.8 | 0.01 → 0.06 | 0.03 | in "other" |
| Power and renewables | 170.6 | 7.7 → 7.6 | 2.3 → 2.9 | 0.88 | +6 |
| Fishing, fish farming and farming | 127.5 | 6.9 → 7.2 | 0.9 → **1.7** | 0.32 | in "other" |
| Other corporate | 907.7 | 54.1 → **65.3** | 9.8 → 8.9 | 3.62 | (1,063) |
| **Total** | **3,206** | **151.3 → 167.6** (5.2%) | **25.0 → 25.4** (0.8%) | **8.22** | **(1,511)** |

- Stage 3 is flat at 0.86% of loans (allowance cover 24%); oil and offshore is cleaning up, CRE and fishing are rising. Stage 2 rose from NOK 130bn (Mar) to 168bn (Sep), led by personal customers (+14bn since Dec), manufacturing, services, retail, and bank and insurance; it carries only 0.6% coverage. High-risk EAD NOK 126.7bn (97.8bn two years ago). Q3 losses were "company-specific events"; macro forecasts had no significant effect `[F]`.
- **Normalised rate anchors:** recent realised 2023–9M26 ~10 bp; cycle average 2015–2025 ~15–20 bp `[A]` (2016 oil crisis and 2020 Covid at ~50–60 bp, recollection `[?]` and derived from 2020 profit `[A]`); portfolio PD × LGD by risk class ~20 bp `[A]` (low risk NOK 1,937bn × 0.15% × 15%; medium 541bn × 1.5% × 25%; high ex stage 3 102bn × 6% × 30% ≈ NOK 4.3bn).

**Sector build of the normalised and Bear-peak losses (NOK bn; % of exposure) `[A]`**

| Segment | Base normalised (2030) | Bear peak (2028) | Driver in the baselines |
|---|---|---|---|
| Personal customers | 0.41 (0.03%) | 1.37 (0.10%) | NAV unemployment 2.4% / 3.0% |
| Commercial real estate | 0.46 (0.15%) | 2.43 (0.80%) | NIBOR; Nordic real-estate FTD 2.5% / 6.0% |
| Residential property (developers) | 0.28 (0.20%) | 0.84 (0.60%) | Housing starts, rates |
| Oil, gas and offshore | 0.13 (0.10%) | 1.26 (1.0%) | Oil and gas Bear; oil-service FTD 12% |
| Shipping | 0.06 (0.10%) | 0.30 (0.5%) | Shipping FTD 7% |
| Power and renewables / fishing and farming | 0.36 | 0.72 | Contracted cash flows; salmon prices, resource tax |
| Other corporate | 1.82 (0.20%) | 1.82 (0.20%) | SMEs, retail, services, manufacturing |
| **Total** | **3.52 (~15 bp)** | **8.74 (~40 bp)** | Model: Base 3.61; Bear 8.56 |

The Base path (11 → 13 → 13 → 15 bp) assumes the rising stage 2 turns into somewhat higher losses, not a cycle: above the 2023–26 run-rate, at the low end of the cycle anchors. The Bear (40 bp peak) is about two thirds of the 2016/2020 peaks: the oil and offshore book is smaller and cleaner now, the CRE book larger.

## Near term: stub (all scenarios)

| NOK | Q3-26 actual | Q4-26E | CY26E | Consensus `[E]` |
|---|---|---|---|---|
| EPS | **6.57** (7.07 excl. Luminor) | **6.71** `[A]` (restructuring −0.12) | **26.29** | Q4 6.70 (9 analysts); CY26 26.69 (15) |
| Net interest income, NOK bn | 15.50 | 15.75 (29 Nov repricing one month) | 61.69 | |
| Net commissions and fees / other income | 4.49 / 1.70 | 4.70 / 2.40 | 17.89 / 9.09 | Q4 revenue 22.92 (7) |
| Operating expenses | 8.63 | 9.53 (incl. ~0.23 restructuring) | 35.59 (35.36 underlying) | |
| Impairments (bp) | 0.53 (9) | 0.60 (11) | 2.11 (10) | |
| Tax rate | 22% | 22% (guided) | 23% | |

- **CET1 at 31 Dec 2026** `[A]`: NOK 205.9bn (30 Sep, factbook) + Q4 profit 9.5 − the rest of the FY26 dividend 8.7 (NOK 26.1bn for NOK 18.50 a share, less 17.4bn already deducted) ≈ **NOK 206.7bn on REA ~1,203bn → ~17.2%**; Luminor's +2.4bn (~20 bp) follows at closing. The model starts 2027 at NOK 209.2bn with Luminor. FY26 dividend NOK 18.50 `[A]` (70% payout), ex ~28 Apr, paid ~6 May 2027.
- **Q4 test (report 4 Feb 2027):** NII ≥ NOK 15.7bn and lending spread ≥ 1.35%; impairments ≤ 15 bp; stage 2 ≤ NOK 175bn; C/I ≤ 42% including restructuring; FY26 dividend ≥ NOK 18.25; 2027 cost guidance consistent with +3%.
- **Dates:** buyback programme ends 18 Dec 2026; Norges Bank MPR 4/26 17 Dec 2026; risk-weight floor decision before 31 Dec 2026 `[?]`; **Q4 2026 report 4 Feb 2027** (Yahoo, confirmed `[F]`); AGM 27 Apr 2027 (DNB calendar `[E]`), ex-dividend ~28 Apr `[A]`, payment ~6 May 2027 `[A]`; Q1 2027 report 29 Apr 2027 `[E]`.

## Market input (Equity and HY baseline rows used and how they enter)

| Driver | Baseline row (Bear / **Base** / Bull) | DNB | How it enters |
|---|---|---|---|
| Scenario frame | Equity BBB 28 Nov: recession + oil and gas Bear / **trend** / soft landing | Bear from Q1 2027 | Catalysts and timing |
| **NIBOR** | HY BBB 28 Nov 3M NIBOR: 2027 4.21 / **4.79** / 4.65; 2028 3.55 / **4.49** / 4.15; 2029 3.50 / **4.31** / 3.65; mid-cycle (2030) 3.25 / **3.45** / 3.45. 2026 average 4.53 (Q1–Q3 actual, Q4 4.80) | NII vs 2026: 2027 −1.0 / **+0.8** / +0.4bn; 2029 −3.1 / **−0.7** / −2.6bn | **NOK 3.0bn of NII per 1 pp** `[A]` (Q3 check: interest on equity +NOK 71m q/q for +0.10 pp) |
| Growth, unemployment | HY BBB: mainland GDP −0.5 / **1.0** / 1.5 (2027); NAV unemployment 2.6 / **2.3** / 2.1 (2027), 3.0 / **2.4** / 2.2 (2028) | Loans 1 / **3.5** / 5% | Volumes, REA, personal-customer losses |
| Credit cycle | HY BBB Nordic FTD 5.6 / **3.0** / 2.3 (2027), 8.6 / **3.5** / 2.2 (2028); Bear sector peaks E&P 15, oil service 12, shipping 7, real estate 6% | Losses 30–40 / **11–13, normalised 15** / 7–9 bp | Sector build |
| Bank earnings reference | Equity BBB Oslo block F (DNB, Storebrand, Gjensidige), × CY27 consensus 2027–30: Bear 0.85 / 0.80 / 0.88 / 0.90, **Base 0.98 / 0.97 / 0.97 / 0.93**, Bull 1.00 / 1.03 / 1.05 / 1.02 | DNB Base 0.99 / 1.03 / 1.09 / 1.09 | Above block F from 2028: buybacks (−4% shares), NIBOR 4.3–4.5%, loans and fees |
| Exit multiple | Equity BBB Oslo exit P/E 10.5 / **11.5** / 12.5; exit P/B 1.43 / **1.71** / 1.92; mid-cycle return 8.0 / **8.9** / 9.2% | **9.0 / 10.5 / 11.5** `[A]` | Independent of the IAF ceiling; exit cross-check |
| Index context | Oslo Base IRR 2.1%, World 6.3%; HY market Base 7.3% before fees; NIBOR window 4.55% | — | Context only; k is not lowered |

## Common assumptions

- **Earnings build** `[A]` (detail in the appendix): CY26E = 9M actuals + Q4E. From 2027, NII = prior year × (1 + loan growth) + 3.0 × ΔNIBOR + margin competition (−0.4 / −0.8 / −1.0bn cumulative); fees +7%; other income NOK 9.4–10.0bn (AT1 FX and basis swaps net to zero); costs from the 2026 underlying NOK 35.36bn +3.0% / +2.5% / +3.0% / +3.0%; losses in bp of customer loans (NOK 2,098bn at 30 Sep, growing with loans); tax 23%; AT1 coupons NOK 1.63bn a year.
- **Capital** `[A]`: CET1 NOK 209.2bn and REA ~1,203bn at the start of 2027; REA grows with loans (Bear +4% / +3% migration). **Buybacks return all capital above a 17.3% working CET1** (FSA expectation 16.3% + DNB's current 1.0 pp buffer), done at the start-of-year price path including the state's pro-rata share; none in Bear while CET1 is below 17.3%. Unchanged risk-weight floors.
- **Dividends:** FY26 NOK 18.50 paid ~6 May 2027 in all scenarios; then Base max(prior + 0.50, 65% of EPS), Bull max(prior + 0.75, 65%), Bear held at 18.50 (payout 84–90% in 2027–28).
- **Exit:** V_T = exit P/E × 2030 EPS (cum the FY29 dividend); 2030 EPS at mid-cycle NIBOR and normalised losses. Exit P/E 9.0 / **10.5** / 11.5 `[A]`: DNB's year-end P/E 12.9 (2021), 9.25, 8.7, 7.7, 9.9 (2025), average ~9.7; 12.0 at 30 Sep 2026 on annualised year-to-date EPS; Oslo exit 10.5 / 11.5 / 12.5. The discount to Oslo is explained in the exit cross-check.
- **Interim V_t:** price flat at end-2026; Base P/E glides linearly from 11.38 (today, on Base CY27) to 10.5 at exit, each on the next year's EPS; Bear 9.0 from end-2027; Bull 11.0 / 11.25 / 11.5.

## Period tables and year-end path

**Base** (NOK bn unless stated)

| | 2027 | 2028 | 2029 | 2030 (exit EPS) |
|---|---|---|---|---|
| 3M NIBOR (HY BBB) | 4.79 | 4.49 | 4.31 | 3.45 (mid-cycle) |
| Net interest income | 64.23 | 65.18 | 66.72 | 66.47 |
| Net commissions and fees / other income | 19.14 / 9.4 | 20.48 / 9.6 | 21.92 / 9.8 | 23.45 / 10.0 |
| Total income | 92.77 | 95.26 | 98.43 | 99.92 |
| Operating expenses (C/I) | 36.42 (39.3%) | 37.33 (39.2%) | 38.45 (39.1%) | 39.60 (39.6%) |
| Credit losses (bp of loans) | 2.39 (11) | 2.92 (13) | 3.02 (13) | 3.61 (15) |
| Pre-tax profit | 53.96 | 55.01 | 56.96 | 56.71 |
| Profit to shareholders (23% tax, AT1) | 39.92 | 40.72 | 42.23 | 42.03 |
| **EPS** NOK (× CY27 consensus 28.78) | **28.58** (0.99) | **29.73** (1.03) | **31.28** (1.09) | **31.37** (1.09) |
| Dividend declared for the year (paid next May) | 19.00 | 19.50 | 20.33 | 20.83 |
| Buyback NOK bn (shares, m) | 7.12 (21.9) | 6.29 (19.1) | 6.77 (20.1) | |
| Shares outstanding, year-end (m) | 1,379.3 | 1,360.2 | 1,340.1 | |
| CET1 / ROE | 17.3% / 14.9% | 17.3% / 14.9% | 17.3% / 14.9% | — / 14.6% |
| BVPS incl. allocated dividend, year-end | 195.7 | 204.5 | 214.3 | |

**Bear** (lines that differ)

| | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|
| 3M NIBOR | 4.21 | 3.55 | 3.50 | 3.25 |
| NII / fees / other | 60.95 / 16.46 / 7.4 | 59.18 / 16.95 / 8.9 | 60.60 / 17.97 / 9.5 | 61.97 / 19.05 / 9.8 |
| Expenses / C/I | 36.07 / 42.5% | 36.79 / 43.3% | 37.71 / 42.8% | 38.65 / 42.6% |
| Credit losses (bp) | 6.36 (30) | 8.56 (40) | 4.41 (20) | 3.42 (15) |
| EPS / dividend declared | 22.02 / 18.50 | 20.64 / 18.50 | 24.09 / 18.50 | 25.63 / 18.50 |
| CET1 / ROE | 16.96% / 11.6% | **16.53%** / 10.7% | 16.63% / 12.3% | — / 12.9% |
| BVPS | 191.4 | 193.5 | 199.1 | |

**Bull** (lines that differ)

| | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|
| 3M NIBOR | 4.65 | 4.15 | 3.65 | 3.45 |
| Total income / C/I | 94.31 / 38.6% | 98.23 / 38.2% | 102.62 / 37.8% | 108.21 / 37.1% |
| Credit losses (bp) | 1.54 (7) | 1.85 (8) | 2.19 (9) | 3.06 (12) |
| EPS / dividend declared | 29.83 / 19.39 | 31.69 / 20.60 | 33.51 / 21.78 | 35.56 / 23.11 |
| Buyback NOK bn | 5.29 | 4.24 | 4.43 | |
| ROE / BVPS | 15.4% / 197.6 | 15.6% / 208.5 | 15.6% / 219.9 | 16.2% / — |

**Year-end path** (D_t paid in the year; V_t at year-end; NOK)

| | End-2026 (stub) | 2027 | 2028 | 2029 (exit) |
|---|---|---|---|---|
| Bear: D / V / P/E | 0 / 325.1 / 11.38 | 18.50 / 185.8 / 9.0 | 18.50 / 216.8 / 9.0 | 18.50 / 230.6 / 9.0 |
| Bear: r_t / IRR to year-end | 0.0% | **−37.2%** / −36.2% | 26.7% / −12.0% | 14.9% / −4.5% |
| **Base: D / V / P/E** | 0 / 325.1 / 11.38 | 18.50 / 329.6 / 11.08 | 19.00 / 337.5 / 10.79 | 19.50 / 329.3 / 10.5 |
| **Base: r_t / IRR to year-end** | 0.0% | **7.1%** / 6.7% | 8.2% / 7.5% | 3.3% / 6.3% |
| Bull: D / V / P/E | 0 / 325.1 / 11.38 | 18.50 / 348.6 / 11.0 | 19.39 / 377.0 / 11.25 | 20.60 / 408.9 / 11.5 |
| Bull: r_t / IRR to year-end | 0.0% | 12.9% / 12.3% | 13.7% / 13.1% | 13.9% / 13.5% |

- Base 2029 returns only 3.3%: the 2030 EPS on which the exit is priced barely grows (NIBOR to mid-cycle) while the multiple completes its step down. 2027–28 return 7–8% (a ~6% dividend plus EPS growth, less the glide).

## Exit value (V_T), cross-check and exit consistency

- **V_T (Base)** = 10.5 × 2030 EPS 31.37 = **NOK 329.3**, built in the Base return bridge (Scenarios): EPS growth +31.7, multiple −27.5. g = (329.3 / 325.1)^(1/3.09) − 1 = **0.4% a year**: EPS +3.1% a year and the multiple −2.6% a year. Buybacks run through the share count, so retained capital is counted once. BVPS end-2029 214.3 → exit P/B 1.54 (today 1.78).

**Exit cross-check against the equity market (Step 3)**

| | Bear | **Base** | Bull |
|---|---|---|---|
| Exit P/E (V_T ÷ 2030 EPS) | 9.0 | **10.5** | 11.5 |
| Exit P/B (V_T ÷ BVPS end-2029) | 1.16 | **1.54** | 1.86 |
| ROE 2030 (normalised) | 12.9% | **14.6%** | 16.2% |
| Buyer's implied return at exit (85% distribution ÷ P/E + ROE × 15% retained) | 11.4% | **10.3%** | 9.8% |
| Implied growth after exit, at Oslo mid-cycle r / r + 1 pp: g = (P/E × r − 1) / (P/E − 1/ROE) | n/m (P/E near 1/ROE) | **−1.8% / +1.1%** | +1.1% / +3.3% |
| Equity BBB Oslo: exit P/E / exit P/B / mid-cycle return | 10.5 / 1.43 / 8.0% | **11.5 / 1.71 / 8.9%** | 12.5 / 1.92 / 9.2% |

- **DNB's exit is priced ~1.4 pp a year more cheaply than the Oslo index** (buyer's return 10.3% against 8.9%). Stated reasons: DNB's own P/E has stayed in a 7.7–12.9 band since 2021 (average ~9.7 at year-ends); bank earnings carry rate and credit cyclicality the market discounts; DNB's normalised ROE (14.6%) is below Oslo's. The exit P/B of 1.54 sits inside Oslo's 1.4–1.9 range.
- **Implied growth after exit:** at 10.5× a buyer needs −1.8% perpetual growth at the index return, +1.1% at r + 1 pp, against Base EPS growth of 4.6% a year in 2028–29 (NIBOR-aided), 0.3% into 2030 and a sustainable ~2.2% (ROE × retention). The Base exit is conservative against the index, not demanding.
- **Exit P/E at which Base returns k: 12.5.** An exit priced on Oslo's Base mid-cycle return (8.9% → P/E ≈ 0.85 ÷ (0.089 − 0.022) ≈ 12.7) gives **12.4%, P_k 328.1 (+0.9%: marginal)**. The verdict rests on accepting that a bank exits below the index multiple; history supports it, and it is the assumption that matters most.
- **Exit consistency (Step 3):** the mean-reverting drivers are NIBOR and credit losses, and 2030 EPS is already at each scenario's mid-cycle NIBOR and normalised losses. Year 3 against mid-cycle, on profit after tax: Base NIBOR 4.31 vs 3.45 = NOK 2.0bn (4.7% of 2029 profit), losses 13 vs 15 bp −0.4bn (0.9%); Bear 1.7% / 2.6%; Bull 1.0% / 1.3%. All below the 10% materiality line: **no reversion tail**. The tail as a sensitivity: +NOK 1.3 a share in V_T, IRR 6.4%, P_k 281.6.

## Growth capex test (Step 4)

- Retained CET1 for loan growth: ~NOK 7bn a year in Base (17.3% × REA growth ~NOK 42bn) at an incremental ROE of ~14.5% `[A]`, above k: mildly value-creating if new lending is priced at today's spreads (lending spreads stabilised in Q3, +3 bp q/q, after −40 bp y/y).
- **Buybacks** at P/B 1.78 and ROE ~14.9% earn ~8.4% on the price paid, below k. For a holder they are about equal to a dividend reinvested at the market price: per-share growth, not value, at this price.

## Results

| | Bear | **Base** | Bull |
|---|---|---|---|
| IRR_T (dated, to the exit value; NOK) | −4.5% | **6.3%** | 13.5% |
| IRR_T in NOK on the Equity BBB NOK path | n/a (NOK cash flows) | n/a | n/a |
| Track A: Rule 1 screen d + g at constant P/E (assumes today's P/E holds; EPS CAGR CY26 underlying 26.91 → CY29) | 5.7 − 3.6 = 2.1% | **5.8 + 5.1 = 11.0% (fails)** | 6.0 + 7.6 = 13.6% |
| d / g / c (dated build) | 5.5 / −10.5 / 0.5 | **5.7 / 0.4 / 0.2** | 5.8 / 7.7 / 0.0 |
| g: EPS growth / multiple (2030 EPS vs Base CY27 28.58; exit P/E vs 11.38 today) | −3.5% / −7.3% | **+3.1% / −2.6%** | +7.3% / +0.3% |
| Structural IRR / cyclical (pp; Δd, Δg) | −4.5% / +0.1 (0.0, +0.1): a mid-cycle shift (NIBOR 3.25, P/E 9) | **5.4% / +0.8 (0.0, +0.9)** | 12.9% / +0.7 (+0.1, +0.6) |
| ΣD_t / V_T | 55.50 / 230.6 | **57.00 / 329.3** | 58.49 / 408.9 |
| P_k / margin of safety | 209.9 / −35.4% | **280.7 / −13.7%** | 337.9 / +4.0% |
| Rule 3: P/E vs ceiling (d + g) / k² | 12.1 vs 1.4 | **12.1 vs 7.6 (fails)** | 12.1 vs 9.4 |
| Capital preserved? ΣD + V_T vs P | **No (−12.0%)** | Yes (+18.8%) | Yes (+43.8%) |

- **Structural run:** NIBOR and credit losses at the scenario's own mid-cycle from 1 Jan 2027 (Base 3.45% and 15 bp). The cycle adds 0.8 pp in Base (NIBOR above mid-cycle in 2027–29, losses below normal), almost all through g (more buybacks, so fewer shares at exit). The Bear is a shift in the mid-cycle itself, not a rate path around it.
- **Scenario-weighted reference (convention, 25/50/25 on levels):** 5.8%. Not a decision figure. **Share of Bull already priced:** (325.1 − 280.7) / (337.9 − 280.7) = **78%**.
- **Bear balance sheet:** no survival question. ROE stays at 10.7–12.9% and book value grows; CET1 bottoms at 16.5% in 2028, 0.2 pp above the FSA expectation and 1.2 pp above the requirement. A dividend cut is not needed, but a further 1 pp of REA inflation would make one likely.
- **E / R (HY rule, NOK):** E = 6.3 − 4.55 = **1.7 pp**; R = Base 2027 (7.1%) − Bear 2027 (−37.2%) = 44.2 pp; **E / R = 0.039**, against Oslo −0.092, World 0.065 and the HY market reference 0.254.
- **Double-count check:** the Bear multiple (9×) is applied to 2030 EPS at normalised losses, not to trough earnings, so losses and multiple are not counted twice in V_T; the CMD restructuring charge (Q4 2026) and the savings (2027–28 cost path) are separate items; retained capital reaches the holder only through buybacks; NIBOR enters NII only (the exit P/E is not tied to rates).

**Sensitivities (Base IRR / P_k / margin of safety)**

| Change | IRR | P_k | MoS |
|---|---|---|---|
| Exit P/E 9.5 / 11.5 | 3.2% / 9.2% | 258.9 / 302.5 | −20.4% / −7.0% |
| **Break-even exit P/E** | **12.0% at ~12.5** | 325.1 | 0% |
| Exit on Oslo's mid-cycle return (P/E ~12.7) | 12.4% | 328.1 | +0.9% |
| Credit losses 15 / 20 bp every year | 6.2% / 5.3% | 280.1 / 273.7 | −13.8% / −15.8% |
| Credit losses 25 / 25 / 25 bp, normalised 20 | 5.1% | 272.4 | −16.2% |
| HY watch calls (GDP lower, FTD higher): loans +3.0%, losses +3 bp 2027–29 | 5.6% | 275.8 | −15.2% |
| NIBOR on Norges Bank's MPR 3/26 path (4.79 / 4.39 / 3.86) | 6.2% | 280.1 | −13.8% |
| NIBOR stays at 4.31% in 2030 (no fall to mid-cycle at exit) | 7.8% | 291.7 | −10.3% |
| NIBOR ~4.5% through 2030 | 8.1% | 294.2 | −9.5% |
| Costs +5% a year / +1.5% a year | 4.1% / 7.6% | 264.9 / 290.2 | −18.5% / −10.7% |
| No CMD cost credit (costs +3.5 / 3 / 3 / 3%) | 6.0% | 278.8 | −14.2% |
| DNB reaches C/I 38% in 2029 (ROE 15.2%) / plus fees +9% (CMD targets in full; ROE 15.5%) | 7.0% / 8.1% | 285.8 / 294.0 | −12.1% / −9.6% |
| Fees +9% a year (DNB's ambition) | 7.4% | 288.9 | −11.1% |
| Loan growth 5% a year | 8.0% | 293.3 | −9.8% |
| No buybacks (excess capital left idle and not priced) | 4.9% | 270.6 | −16.8% |

- **What moves the result:** the exit multiple (±1 P/E ≈ ±3 pp) > costs and fees > the NIBOR level at exit > credit losses (+5 bp sustained ≈ −0.7 pp). Credit losses matter most in the Bear, where they drive the 2027 drawdown together with the multiple.

## Price versus our call (Step 6b)

- **What the price implies:** an exit P/E of **~12.5** on 2030 EPS (Base 10.5; DNB's 2021–26 band 7.7–12.9; Oslo Base 11.5), or 2030 EPS of ~37.4 at 10.5× (19% above Base; ROE ~17% against the CMD's > 15%).
- **Sector turn calls:** HY BBB's NIBOR market path (applied 28 Nov) is in Base: P_k +0.7 against the MPR 3/26 path. HY watch calls on mainland GDP 2027 (lower, 45%) and FTD 2027 (toward 4%, 50%) are not in Base: together IRR 5.6%, P_k 275.8 (−4.9). The Nordic spread watch (wider, 50%) touches DNB Carnegie's debt fees only (not quantified). No Equity BBB call touches block F.
- **Company leading signals (30 Nov):**

| Signal | Score | Note |
|---|---|---|
| CMD 10 Nov: 2029 targets raised (ROE > 15%, C/I < 38%), workforce cuts with a Q4 charge | +1 | `[F]`; half of the named cost measures are in Base |
| Consensus revisions: CY27 EPS 28.44 → 28.78 in 30 days (9 up, 3 down) | +1 | `[E]` Yahoo |
| Broker ratings: strong sell 0 → 3 in three months; mean target +2.9% | −1 | `[E]` |
| Buyback 0.75% running to 18 Dec | 0 | Routine, at P/B 1.8 |
| Insider dealings since 22 Oct | 0 | None found `[?]` |
| Risk-weight floors: Finanstilsynet advises keeping 25% / 35%, decision pending | 0 | As in Base |
| Luminor closing delayed by supervisor scrutiny | 0 | +20 bp CET1 later, not lost |

- **Verdict line (30 Nov, NOK 325.10):** **with** the market on earnings (Base 2027 EPS 0.99× consensus); the fail rests on the exit multiple alone (10.5× from DNB's own history against the ~12.5× the price implies). We name no information the market is missing, so this is not an "ahead" call.
- **Scorecard:** 12 Oct (NOK 304.00, fails) and 22 Oct (NOK 314.70, fails): the price has since risen to 325.10 (+6.9% and +3.3%), away from our hurdle (P_k 280.7). Not confirmed so far: 0 of 2.

## Verdict and caveat

- **Band applied:** fails below −2% margin of safety; Base is at −13.7% (verdict in the Summary).
- **What would flip it:** a price near **NOK 282** (Base reaches k); the market keeping ~12.5× or more through 2029 (an index-consistent exit is marginal); DNB beating its own CMD targets (the full targets still give −9.6%) or lower risk-weight floors freeing capital; NIBOR staying near 4.5% beyond 2029 with losses near 10 bp.
- **Caveat:** a margin-of-safety screen, not an intrinsic valuation or a price target. Returns are before tax.

## Tracking

| Date | Event | Actual vs model | Base P_k (MoS) | Ahead / behind Base |
|---|---|---|---|---|
| 12 Oct 2026 | Initial analysis | — | 277.8 (−8.6% at 304.00) | — |
| 21–22 Oct 2026 | Q3 2026 report and Excel factbook | EPS 6.57 vs 6.33 (7.07 excl. Luminor); NII on path; fees +14.6% y/y (ahead); impairment 9 bp (on path); CET1 17.3% after the new 0.75% programme | 275.2 (−12.5% at 314.70) | Slightly ahead on earnings; on path on NII and losses |
| 30 Nov 2026 | CMD (10 Nov), HY market NIBOR path, re-mark | No report. CMD targets raised; Q4 restructuring ~NOK 225m; buyback on track (3.50m shares by week 46) | 280.7 (−13.7% at 325.10) | On path; the price rose 3.3% |

## Risks and signposts

| Signpost | Bear / Bull threshold | Now | Source |
|---|---|---|---|
| Norges Bank policy rate / 3M NIBOR | cut before Q3-27 / no cut in 2027 | 4.50% (held 5 Nov); NIBOR ~4.80% | Norges Bank; HY BBB `[F]` |
| **Impairment, % of loans annualised** | **> 0.20% two quarters / ≤ 0.06%** | 0.09% (3Q26), 0.09% 9M | Company `[F]` |
| **Stage 2, NOK bn (loans + commitments)** | **> 185 / < 140** | 167.6 (130 in Mar) | Factbook `[F]` |
| Stage 3, % of loans | > 1.0% / < 0.75% | 0.86% | Company `[F]` |
| High-risk EAD, NOK bn | > 140 / < 110 | 126.7 | Factbook `[F]` |
| CRE stage 3, NOK bn | > 5.5 / < 3.0 | 4.2 (3.2 at Dec) | Factbook `[F]` |
| Combined customer spread | < 1.15% two quarters / > 1.35% | 1.20% (3Q26) | Company `[F]` |
| Net commissions and fees, y/y | < 0% / > +12% | +14.6% (3Q26) | Company `[F]` |
| C/I ratio (reported) | > 42% / < 38% | 39.8% (3Q26); target < 38% for 2029 | Company `[F]` |
| CET1 vs FSA expectation (16.3%) | headroom < 0.5 pp / > 1.3 pp | 1.0 pp (17.3%) | Company `[F]` |
| NAV registered unemployment | > 2.6% / < 2.1% | **2.0% SA (Oct): Bull side** | HY BBB 28 Nov |
| Nordic HY FTD / distress notices | > 5% / < 2.5% | ~3.0%; ~13 distress issuers in November | HY BBB 28 Nov |
| Risk-weight floors (expire end-2026) | raised / lowered from 2027 | Finanstilsynet advises keeping 25% / 35%; decision pending | Finanstilsynet, regjeringen.no `[F]` |
| P/E on CY27 consensus | ≤ 9.8 (≈ NOK 282) / ≥ 11.5 | 11.3 | This analysis |
| **Price** | **≤ NOK 282 (Base = k); ≤ NOK 266 (E / R = 0.254)** | NOK 325.10 (30 Nov close) | Yahoo |
| Equity BBB Bear signposts | US HY OAS > 4.5%; Nordic HY spread > 550 bp; I-44 > 117 | OAS 3.77%; Nordic 490 bp; I-44 110.7 | `docs/equity-market-bbb.md` |

- **Other risks:** mortgage and SME price competition (lending spreads −40 bp y/y, stabilising in Q3); the CRE book (NOK 304bn, the largest corporate exposure) with stage 3 rising; consumer-finance migration; the legacy Polish FX mortgage portfolio; DNB Carnegie's ECM dependence; AT1 FX swings (±NOK 0.5bn a quarter); oil-related exposure (NOK 126bn) in the Bear.
- **Next update:** the Q4 report (4 Feb 2027); earlier if the MPR 4/26 (17 Dec) moves the HY NIBOR path by ≥ 0.25 pp, the risk-weight floors are lowered, or the price nears NOK 282.

## For other modules

- **equity-market-bbb:** difference, explained. Block F (DNB, Storebrand, Gjensidige) has Base 0.98 / 0.97 / 0.97 / 0.93 of CY27 consensus for 2027–30; DNB's bottom-up Base is 0.99 / 1.03 / 1.09 / 1.09. The gap is buybacks (~4% fewer shares by 2029), the HY market NIBOR path (4.49 / 4.31% in 2028–29) and loan and fee growth. Check at the next update whether block F is per share and on the market NIBOR path. No change made here.
- **hy-market-bbb:** no gap; the NIBOR path is used as set. No new DNB credit data since Q3. DNB Carnegie's CMD macro (policy rate 4.00% after two cuts in H2 2027, mainland GDP ~1.5% towards 2030) sits near the market path.
- **Portfolio:** no action implied. DNB at NOK 325 does not beat the HY reference on E / R (0.039 vs 0.254). Watch levels **NOK ~282 (Base = k)** and **~266 (E / R = HY reference)**, not a recommendation.

## Change log

- **30 Nov 2026 — v1.2** (iaf-valuation 2026-11-27.1; HY and Equity BBB of 28 Nov): NIBOR 2028–29 on the market path; CMD cost credit and Q4 restructuring; Luminor closing moved into 2027; linear P/E glide; model scripts kept; compacted from 667 lines. Price 314.70 → 325.10. Base IRR 7.0 → **6.3%**, P_k 275.2 → **280.7** (date +3.4, NIBOR +0.7, costs +1.9, price and Q4 −0.4), MoS −12.5 → **−13.7%**; Bear −3.5 → −4.5%; Bull 14.1 → 13.5%; still **fails**.
- **10 Nov 2026 — note on the Capital Markets Day** (no model change): ROE > 15% and C/I < 38% for 2029; payout > 50% and CET1 above the FSA expectation as before; verdict still fails.
- **21–22 Oct 2026 — Update 1 after the Q3 report** (iaf-valuation 2026-10-18.2): credit losses re-based (normalised 15 bp), fees +7%, 0.75% buyback, CET1 start corrected; Base 7.0%, P_k 275.2, MoS −12.5% at 314.70.

## Appendix: own assumptions `[A]`

| Item | Bear | Base | Bull | Basis |
|---|---|---|---|---|
| 3M NIBOR 2027 / 28 / 29 / 2030 | 4.21 / 3.55 / 3.50 / 3.25 | 4.79 / 4.49 / 4.31 / 3.45 | 4.65 / 4.15 / 3.65 / 3.45 | HY BBB 28 Nov (not own); 2030 = mid-cycle |
| NII sensitivity | NOK 3.0bn per 1 pp | same | same | Interest on equity and deposit margins; Q3 bridge consistent; not disclosed by DNB `[?]` |
| Margin competition (cumulative NII, NOK bn) | −0.4 / −0.8 / −1.0 / −1.0 | −0.4 / −0.8 / −1.0 / −1.0 | −0.2 / −0.4 / −0.4 / −0.4 | Lending spreads −40 bp y/y; +3 bp q/q in Q3 |
| Loan and REA growth | 1 / 1 / 3 / 3.5%; REA +4% / +3% migration | 3.5% | 5% | DNB 3–4% over time; +5.0% y/y (3Q26) |
| Fee growth | −8%, then +3 / +6 / +6% | +7% | +10% | DNB > 9% through the cycle; 9M +11.9% |
| Other income, NOK bn (2027–30) | 7.4 / 8.9 / 9.5 / 9.8 | 9.4 / 9.6 / 9.8 / 10.0 | 9.7 / 10.1 / 10.5 / 10.9 | Q3 underlying ~2.5bn a quarter; Luminor gone |
| Expense growth (from 35.36bn underlying 2026) | +2.0 / 2.0 / 2.5 / 2.5% | +3.0 / 2.5 / 3.0 / 3.0% | +3.0 / 3.0 / 3.5 / 3.5% | Wage growth ~3.5–4% `[E]`; CMD measures −0.5 pp a year in 2027–28 in all scenarios |
| **Credit losses, bp of loans** | **30 / 40 / 20 / 15** | **11 / 13 / 13 / 15** | **7 / 8 / 9 / 12** | Realised ~10 bp, cycle 15–20 bp, PD × LGD ~20 bp |
| Tax / AT1 coupons | 23% / NOK 1.63bn | same | same | DNB guidance; factbook |
| Q4-26 | EPS 6.71; NII 15.75; fees 4.70; other 2.40; costs 9.53 (incl. 0.225 restructuring); losses 0.60 | same | same | Q3 run-rate, seasonality, repricing; CMD release |
| Start of 2027 | CET1 NOK 209.2bn (incl. Luminor +2.4), REA 1,203bn; shares 1,414.6m, −13.4m state redemption in May 2027; book NOK 267.2bn | same | same | Factbook 3Q26, buyback releases |
| FY26 dividend (paid ~6 May 2027) | 18.50 | 18.50 | 18.50 | FY25 18.00 + the ambition to raise DPS |
| Dividend rule from FY27 | held at 18.50 | max(prior + 0.50, 65% EPS) | max(prior + 0.75, 65% EPS) | Policy > 50%; 2023–25 cash payout 63–65% |
| Buybacks | none while CET1 < 17.3% | all capital above CET1 17.3% | same | FSA expectation 16.3% + 1.0 pp |
| Exit P/E (2030 EPS) / interim | 9.0 from end-2027 | 10.5; linear glide from 11.38 | 11.0 / 11.25 / 11.5 | DNB 2021–26 year-end 7.7–12.9; exit cross-check |

## Appendix: sources

| # | Source | Content | As of |
|---|---|---|---|
| S1 | DNB Q3 2026 quarterly report, presentation and factbook (PDF and Excel; ir.dnb.no) | Income statement, NII and segments, impairment by industry, stages and allowances (notes G5–G7, factbook 1.5.1, 1.5.5, 1.6.1), capital (CET1 NOK 205.9bn, REA 1,190.9bn, foreseeable dividends 17.4bn), buyback table, DNB Carnegie macro, outlook `[F/E]` | 30 Sep 2026, published 21–22 Oct |
| S2 | DNB Q2 2026 factbook and presentation; CMD 2024 presentation | Quarterly history, FSA expectation, 2024 targets `[F]` | 30 Jun 2026; 19 Nov 2024 |
| S3 | Newsweb via Nordic Financial (`search_filings`, DNB, 2026) | Q4 2025–Q3 2026 releases, Luminor divestment (20 Jul), basis-swap and AT1 notices, CMD invitations (23 Oct, 6 Nov); Q4 2020 release for the 2020 loss level. No insider trades found after 22 Oct `[F]` | to 6 Nov 2026 |
| S4 | DNB release "Capital Markets Day: DNB well positioned for further profitable growth" (Inderes copy); Quartr CMD 2026 summary (AI-generated) | 2027–28 and 2029 targets, restructuring ~NOK 225m in Q4 2026 `[F]`; Carnegie synergies > NOK 800m and technology savings NOK 150m by end-2028 `[E]` | 10 Nov 2026 |
| S5 | DNB buyback status releases (Inderes copies) | 0.75% programme to 18 Dec, up to NOK 3,790m; 3,497,292 shares after week 46 `[F]` | 16 Nov 2026 |
| S6 | Yahoo `get_quote`, `get_chart`, `quote_summary` (DNB.OL) | Price 325.10 (30 Nov close), shares 1,417.3m, consensus (earningsTrend), targets, ratings, Q4 report date 4 Feb 2027 `[F/E]` | 30 Nov 2026 |
| S7 | Regjeringen.no / Finanstilsynet consultation on risk-weight floors; Norges Bank letter 11 Nov | Advice to keep the 25% / 35% floors; comments due 13 Nov `[F]` | Nov 2026 |
| S8 | DNB financial calendar (16 Feb 2026, via search); S&P Global Market Intelligence on OTP–Luminor | AGM 27 Apr 2027, Q1 2027 report 29 Apr 2027 `[E]`; Luminor: regulatory scrutiny, no closing timeline `[E]` | 16 Feb 2026; 14 Sep 2026 |
| S9 | `docs/hy-market-bbb.md` (Interface, change log) | NIBOR path and mid-cycle, macro and default rows, NIBOR window 4.55%, E / R 0.254, Norges Bank 5 Nov hold | 28 Nov 2026 |
| S10 | `docs/equity-market-bbb.md` (Interface, change log) | Scenarios, block F, Oslo exit P/E and P/B, mid-cycle returns, index IRRs and E / R | 28 Nov 2026 |

- **Quality notes:** the Q3 figures come from DNB's own report and factbook (primary), read from the PDFs and checked against the Excel factbook. The CMD synergy figures come from an AI-generated summary `[E]` and only shape the size of the cost credit, which is set at under half the named measures. The 2016 and 2020 loss levels are a recollection `[?]` and an estimate `[A]`; they set the cycle anchor, not the Base path. The NII sensitivity to NIBOR is an own estimate. The model was rebuilt at this run and reproduces v1.1 (Base 6.94% / P_k 275.1 against 7.0% / 275.2 published; Bear and Bull within 0.1 pp and 0.5%); v1.1's interim P/E glide (10.65 / 10.55) could not be reproduced and is now linear, which moves the 2027 Base return and R in E / R, not IRR_T or P_k.
