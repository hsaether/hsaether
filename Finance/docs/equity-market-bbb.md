# Equity Market BBB — 28 November 2026 (weekly update; Oslo energy block split into oil and gas)

**Status: weekly update, Sat 28 Nov 2026** (skill `equity-market-bbb` **2026-11-28.1**). Both indices re-run at the
**27 Nov close** (US half-day after Thanksgiving). Oslo on a **refreshed consensus** (Yahoo, 28 Nov) and the **new oil/gas
energy block** (decision of the register event of ~6 Dec, taken here). **Base changed for both:** World 8.2% → **6.3%**
(price +5.5% at unchanged earnings), Oslo 4.0% → **2.1%** (gas split −1.8 pp). The World pre-alert is **no longer crossed**.
The World multiple watch call is **closed** (its reversal signpost VIX < 25 was hit). Linkage tables are the 6 Nov build
(October month-end). Values as of **28 Nov 2026** (prices 27 Nov) · **stale after 17 Dec 2026** (MPR 4/26; earlier on the
triggers below)

## Interface (values other documents read)

As of **28 Nov 2026**, prices at the 27 Nov close (scripts `world4.py`, `osl5.py`). NOK total return before fund fees.
Cells Bear / **Base** / Bull. The stub is identical across scenarios. Weights 25/50/25 are a convention, never a
probability. Market only: no named fund or single paper is analysed here.

**Index returns, % (stub one period of 34 days, not annualised; window = IRR over 3.09 years)**

| Bear / Base / Bull | Stub Q4-26 (period) | 2027 | 2028 | 2029 | Window (ann.) | Mid-cycle (ann.) |
|---|---|---|---|---|---|---|
| **Oslo (OSEBX)** | 0.55 / 0.55 / 0.55 | −27.7 / **1.0** / 5.2 | 9.5 / **2.4** / 6.7 | 9.1 / **2.5** / 5.2 | −5.2 / **2.1** / 5.9 | 8.0 / **8.9** / 9.2 |
| **World (MSCI World, NOK unhedged)** | 0.22 / 0.22 / 0.22 | −17.4 / **6.0** / 15.5 | 8.6 / **6.2** / 11.7 | 10.3 / **6.8** / 10.8 | −0.5 / **6.3** / 12.5 | 7.1 / **8.2** / 8.7 |
| World (USD, local) | 0.22 / 0.22 / 0.22 | −25.5 / **6.0** / 18.7 | 11.3 / **6.2** / 11.7 | 10.3 / **6.8** / 10.8 | −3.1 / **6.3** / 13.6 | 7.1 / **8.2** / 8.7 |
| *Reference: Nordic HY (hy-market-bbb, 28 Nov)* | *1.1* | *−0.4 / 8.0 / 10.7* | *10.8 / 7.3 / 7.1* | *8.2 / 7.2 / 6.1* | *6.0 / 7.3 / 7.7* | *5.7 / 6.3 / 6.5* |
| *Reference: 3M NIBOR (hy-market-bbb, 28 Nov market path)* | *4.80 (ann.)* | *4.21 / 4.79 / 4.65* | *3.55 / 4.49 / 4.15* | *3.50 / 4.31 / 3.65* | *— / 4.55 / —* | *3.25 / 3.45 / 3.45* |

- World's Bear 2027 is −17.4% in NOK against −25.5% in USD: the krone weakens in the Bear (USD/NOK +12%).
- NIBOR window 4.54% is the Base path over this baseline's 34-day stub window (HY BBB: 4.55% over its own window from 1 Oct).

**Turn calls and market-implied reads (28 Nov 2026; probabilities are our own estimates, not the 25/50/25 convention).
No call met the rule. Base moved on price (World) and on the energy-block method (Oslo), not on a call.**

| Path | Call vs Base | Prob. | Families (score) | Base moved? | Reversal / confirmation |
|---|---|---|---|---|---|
| World value multiple 2027–28 (Base 17.1 / 17.0; now 16.3 on CY27) | 20 Nov call "lower: the market keeps the de-rating" (55%) | — | Reversal hit: VIX **23.8** (< 25) on 27 Nov, curve flat (VIX3M 23.8, VIX6M 25.0); S&P 500 +5.6% since 20 Nov | **Closed: miss** (never applied, no Base error) | — |
| World value multiple 2027 (new watch) | Lower: credit does not follow the equity rebound | **40%** | L3 −1 (US HY OAS **3.77%** on 26 Nov, +25 bp since 19 Nov while equities rose; HY BBB credit watch calls lean Bear) · L2 0 (VIX 23.8, skew to Jun-27 +13.7 pp) · L1 +1 (S&P 500 CY27 **+16.4%**, FactSet 20 Nov; CY26 33.7%) · L4 +1 (issuance open) · L5 0 | No (watch: one family) | **Confirm:** US HY OAS > 4.0% with VIX > 30 again. **Reverse:** OAS < 3.4% |
| Oslo energy 2028–30 | Not a call: the gas part now follows the oil baseline's TTF Base (the strip) | — | L6 (oil BBB 28 Nov) | **Yes (method):** E block Base 2028–30 0.85 / 0.83 / 0.79 (oil-only rule at today's consensus) → **0.81 / 0.72 / 0.68** | TTF Cal-28 < €30 (gas Bear signpost) |
| NOK path | Spot flat, re-anchored at the 27 Nov fixing (I-44 110.74, USD/NOK 9.7518; same as 20 Nov) | — | — | Re-anchored; Bear and Bull relative moves kept | I-44 > 117 (Bear) |

| S&P 500 options (SPY 728.32, 27 Nov; smile fit, `futures.py`) | Jun-27 | **Dec-27** | Dec-28 |
|---|---|---|---|
| ATM vol / skew (vol at 0.8F − 1.2F) | 19.4% / +13.7 pp | **19.1% / +6.9 pp** | 19.3% / +5.7 pp |
| Price change p10 / p25 / p50 / p75 / p90 | −17 / −6 / +4 / +13 / +19% | **−22 / −9 / +4 / +17 / +28%** | −30 / −11 / +8 / +26 / +42% |
| Odds: ≤ −20% / ≤ −10% / ≤ 0% / ≥ +10% | 8 / 18 / 38 / 32% | **11 / 23 / 41 / 38%** | 17 / 26 / 39 / 47% |

- **Reading (who is right):**
  - **The options market still does not price our Bear.** It gives the World Bear 2027 (USD price ≈ −27%) about **7%** to
    Dec-27 (11% on 20 Nov at −23%), puts the Base (price ≈ +4%) at the **49th percentile** and the Bull (≈ +17%) at the 76th.
  - **Near-term protection is still paid for** (skew to Jun-27 +13.7 pp), but the VIX curve is no longer inverted.
  - **World Base fell because the price rose while earnings held** (value multiple 15.4 → 16.3 on CY27). World is now below the
    HY market Base before fees (6.3% vs 7.3%) and per unit of stress (E / R **0.065** against **0.254**).
  - The odds of a 20% fall by Dec-27 (11%) are below the 20% recalibration line. Market odds include the risk premium;
    25/50/25 stays a convention. Oslo has no index options.
- **Scorecard:** World multiple watch (18 Nov, 50 → 55% on 20 Nov): **closed, miss** (reversal signpost hit on 27 Nov). AI block
  (18 Nov): closed, applied 20 Nov. NOK flat: kept, re-anchored. Opened 28 Nov: credit-divergence watch (40%). Hit rate 0/1
  on closed watch calls; no Base error (no call moved Base).

**Earnings, multiple and NOK paths** (EPS: annual; P/E and FX: year-end; the 2029 year-end P/E is the exit multiple)

| Path, Bear / Base / Bull | Now (27 Nov) | 2027 | 2028 | 2029 | 2030 (normalised exit year) |
|---|---|---|---|---|---|
| **Oslo index EPS** (CY27 consensus of 28 Nov = 100, NOK at the 27 Nov fixings) | — | 85.3 / **103.7** / 103.2 | 72.0 / **91.0** / 92.7 | 74.5 / **88.8** / 91.7 | 76.9 / **86.8** / 90.3 |
| Oslo block E, energy (block CY27 consensus = 1.00, before FX) | — | 0.74 / **1.11** / 1.11 | 0.53 / **0.81** / 0.81 | 0.49 / **0.72** / 0.72 | 0.48 / **0.68** / 0.68 |
| — oil part (71.5% of E; Brent − 30 over B_cons 77.2 − 30) | — | 0.74 / **1.06** / 1.06 | 0.64 / **0.91** / 0.91 | 0.64 / **0.89** / 0.89 | 0.64 / **0.85** / 0.85 |
| — gas part (28.5% of E; TTF − 16 over G_cons 54.8 − 16) | — | 0.75 / **1.24** / 1.24 | 0.26 / **0.54** / 0.54 | 0.13 / **0.31** / 0.31 | 0.10 / **0.26** / 0.26 |
| Oslo block F, rates and credit (DNB, STB, GJF) | — | 0.85 / **0.98** / 1.00 | 0.80 / **0.97** / 1.03 | 0.88 / **0.97** / 1.05 | 0.90 / **0.93** / 1.02 |
| Oslo block O, other | — | 0.85 / **0.97** / 1.00 | 0.85 / **1.02** / 1.08 | 0.93 / **1.07** / 1.15 | 1.00 / **1.10** / 1.19 |
| **World index EPS** (CY27 consensus = 100, USD; sum of blocks) | — | 79.6 / **95.9** / 99.8 | 78.4 / **98.0** / 106.7 | 85.0 / **102.1** / 113.3 | 91.2 / **107.0** / 119.9 |
| — AI + companies (own CY27 consensus = 100; 24.8% of earnings) | — | 71.4 / **91.6** / 98.9 | 57.5 / **87.7** / 109.5 | 61.1 / **88.7** / 116.7 | 66.4 / **92.4** / 124.3 |
| — energy (4.9%; oil only) | — | 71.4 / **102.0** / 102.0 | 61.2 / **87.8** / 87.8 | 61.2 / **85.7** / 85.7 | 61.2 / **81.6** / 81.6 |
| — rest (70.4%) | — | 83 / **97.0** / 100 | 87 / **102.3** / 107 | 95 / **108.0** / 114 | 102 / **113.9** / 121 |
| Oslo forward P/E | 11.2 on CY27 | 10.5 / **11.7** / 12.0 | 10.5 / **11.6** / 12.3 | 10.5 / **11.5** / 12.5 | — |
| **World total value multiple** (V_t ÷ EPS_t+1, USD) | 16.3 on CY27 (MSCI basis ≈ 16.8) | 15.0 / **17.1** / 17.7 | 15.0 / **17.0** / 18.1 | 14.9 / **16.9** / 18.5 | — |
| World rest P/E | 17.0 on CY27 | 15.1 / **17.2** / 17.8 | 15.0 / **16.7** / 17.6 | 14.9 / **16.3** / 17.4 | — |
| **I-44** (Base = spot flat; Norges Bank MPR 3/26: 110.0) | 110.74 | ~119.6 (+8%) / **110.7** / ~108.5 (−2%) | ~117.4 (+6%) / **110.7** / ~108.5 | ~117.4 (+6%) / **110.7** / ~108.5 | — |
| **USD/NOK** | 9.75 | 10.92 (+12%) / **9.75** / 9.46 (−3%) | 10.63 (+9%) / **9.75** / 9.46 | 10.63 (+9%) / **9.75** / 9.46 | — |

**Hurdles, triggers, exit references and blocks**

| Item | Oslo (OSEBX) | World (MSCI World, NOK unhedged) |
|---|---|---|
| Level, 27 Nov 2026 | 2,073.15 `[F]`; MSCI Norway P/B ≈ 2.38, forward P/E ≈ 12.1 (30 Oct × OSEBX move since 30 Oct, −3.3%) | URTH 197.66 USD × 9.7518 = 1,927.5 NOK `[F]`; MSCI World forward P/E ≈ 16.8 (30 Oct 17.38 × URTH move since 30 Oct, −3.4%) |
| Base window IRR | **2.1%** | **6.3%** |
| P_k at k = 12% (hurdle level) / margin of safety | 1,594 / **−23.1% (fails)** | URTH 169.2 USD (1,651 NOK) / **−14.4% (fails)** |
| E: Base excess over NIBOR after 0.20% fee (NIBOR window 4.54%) | −2.64 pp | 1.53 pp |
| R: Base 2027 − Bear 2027 | 28.7 pp | 23.5 pp |
| **E / R** (HY market reference **0.254**) | **−0.092** | **0.065** |
| Bear: capital kept (ΣD + V_T vs P) | −14.2% | −1.6% |
| **Trigger 1:** E / R = 0.254 | **−28.5% → 1,483**; P/B ≈ 1.70, fwd P/E ≈ 8.6 | **−13.6% → URTH 170.8 USD** (1,667 NOK); fwd P/E ≈ 14.5 |
| Trigger 1, sensitivity: E / R = 0.216 (HY Bear read as a shock) | −25.0% → 1,555; P/B ≈ 1.78, fwd P/E ≈ 9.1 | −10.7% → 176.5 USD (1,722 NOK); fwd P/E ≈ 15.0 |
| **Trigger 2:** Base IRR = 12% (k) | −23.1% → 1,594; P/B ≈ 1.83, fwd P/E ≈ 9.3 | −14.4% → 169.2 USD (1,651 NOK); fwd P/E ≈ 14.4 |
| Pre-alert: Base IRR = HY market Base **7.3%** (28 Nov) | −13.2% → 1,799; P/B ≈ 2.06, fwd P/E ≈ 10.5 | −2.8% → **URTH 192.1 USD** (1,874 NOK); fwd P/E ≈ 16.3 |
| Trigger state | None crossed | **Pre-alert no longer crossed** (URTH 197.66 > 192.1; crossed 20 Nov at 187.43); trigger 1 is 13.6% lower |
| **Exit P/E** Bear / Base / Bull (World: mid-cycle P/E) | 10.5 / **11.5** / 12.5 | 15.0 / **17.0** / 18.5 |
| **Exit P/B** Bear / Base / Bull | 1.43 / **1.71** / 1.92 | 2.48 / **3.12** / 3.78 |
| **Mid-cycle return** Bear / Base / Bull | 8.0 / **8.9** / 9.2 | 7.1 / **8.2** / 8.7 |
| Blocks: share of CY27 earnings; P/E on CY27 | E 46.5% (oil 33.2, gas 13.3), F 21.2%, O 32.3% (28 Nov consensus; block P/Es at 27 Nov prices: 8.4, 12.7, 14.3) | Companies (MSFT, GOOGL, NVDA, AMZN, MU) 18.5%, 13.2 · AI layers 6.3%, 19.1 · energy 4.9%, 13.9 · rest 70.4%, 17.0 |
| Return split, Base (% a year) | d 4.76 · g −2.86 (EPS −4.46, re-rating +0.76, retained cash 0.91) · c 0.20; structural 1.47 | d 2.77 · g 3.51 (EPS 2.21, value multiple 1.27, FX 0) · c −0.01 |
| Sensitivities, Base | Brent −$10 / +$10: −0.9 / 5.0 · TTF −€10 / +€10: 0.7 / 3.5 · values ×0.9 / ×1.1: −1.1 / 5.1 · P/E ±1: −0.6 / 4.6 · NOK −10% / +10% by 2029: 4.0 / 0.1 | Brent ±$10: 6.0 / 6.5 · values ×0.9 / ×1.1: 2.9 / 9.5 · P/E ±1: 4.6 / 7.9 · NOK −10% / +10%: 9.6 / 2.7 · rest growth ±1 pp: 5.6 / 7.0 · rest CY27 −3%: 5.3 |
| Payout and cash conversion | Payout per block E 0.57, F 0.64, O 0.50 (0.56 weighted); energy cash conversion 0.80, (0.80 − 0.57) × EPS credited to V_t | Payout 0.46 plus retained cash credited (AI layers, companies, energy 0.57 with conversion 0.80; rest ~0.49) |
| Currency rule | USD/NOK on all of E (gas sold in EUR is translated at USD/NOK `[A]`); I-44 on the foreign half of O | 70% on USD/NOK, 30% on I-44 (Bear factor 1.108 / 1.081 / 1.081 against spot, Bull 0.973) |

- **Scenarios** (catalysts with signposts under "Scenario definitions"):
  - **Bear (25%):** oil Bear (Brent 65 / 60 / 60; mid-cycle 60) and gas Bear (TTF 45 / 26 / 21; mid-cycle 20; the same
    Iran–USA deal reopens Qatari LNG) with a global recession in H1 2027 (HY Bear macro: NB cuts to 3.50% by Q4-27, mainland
    GDP −0.5% in 2027, Nordic spread YE-27 850 bp), and the AI BBB Bear inside World; NOK weaker. Earliest Q1 2027.
  - **Base (50%):** oil Base (80 / 73 / 72; mid-cycle 70) and gas Base (TTF 64 / 37 / 28; mid-cycle 26: the strip); NIBOR on
    the market path (HY BBB 28 Nov: 4.79 / 4.49 / 4.31); mainland GDP ~1%; the AI earnings boom slows to trend, with the AI BBB
    18 Nov rows and NVIDIA's funding losses; P/E drifts to its mid-cycle level; NOK spot flat.
  - **Bull (25%):** oil and gas Base; soft landing (first NB cut Q3-27); earnings meet consensus; Oslo P/E to 12.5, World rest
    ~17.5; NOK firms. Earliest Q2 2027.
  - Oil side case (oil and gas Bull, not weighted): Oslo ≈ +24%, World ≈ −12% in 2027.
- **HY market reference** (`docs/hy-market-bbb.md`, 28 Nov): E / R **0.254** (0.216 with Bear read as a shock); HY market Base
  window **7.3%** before fees.
- **NOK anchor:** Base = spot flat while spot is within 3% of Norges Bank's I-44 projection (110.0). Spot 110.74 is 0.7% weaker,
  inside the tolerance. MPR 4/26 (17 Dec) gives a new projection. Bear and Bull are relative moves (USD/NOK +12% / +9% / +9% and
  −3%; I-44 +8% / +6% / +6% and −2%): readers apply them to the spot of their own analysis date.
- **Signpost states:** World pre-alert no longer crossed. VIX 23.8, back below 25 (the 20 Nov call's reversal). US HY OAS 3.77%
  (watch > 4.0%, Bear > 4.5%). MSCI Norway P/BV ≈ 2.38, inside 1.9–2.5. URTH +5.5% since 20 Nov.
- **Energy-block decision (register event ~6 Dec, taken 28 Nov):** split adopted (skill 2026-11-28.1); see "Oslo build".
- **Dated events:** OPEC+ (29 Nov; an oil note on 30 Nov if it moves 2027 supply > 0.5 mb/d); MSCI November month-end
  (30 Nov); FactSet Earnings Insight (4 Dec; none on 27 Nov); US FY27 stopgap (11 Dec); Micron FQ1-27 (16 Dec); MPR 4/26
  (17 Dec); Equinor Q4 (~4 Feb 2027: gas share of earnings).
- **Readers:**
  - Company analyses (iaf-valuation) read market context only: both Base IRRs are below k = 12%, and k is not changed. They
    also read the exit references above (Oslo exit P/B 1.78 → 1.71 with the gas split; exit P/E and mid-cycle returns unchanged).
  - ai-market-bbb reads World's paths, scenarios and NOK path (World EPS paths unchanged; returns moved on price).
  - hy-market-bbb takes no input to its paths. The equity Bear (−17% to −28% in 2027) is consistent with the HY Bear's spread path.

## Conclusion

- **Changed on 28 Nov: both Base window returns, the Oslo triggers and the Oslo exit P/B.**
  - **World: Base 8.2% → 6.3%**, price only: URTH +5.5% since 20 Nov at unchanged earnings (FactSet CY27 +16.4%), NIBOR window
    4.72 → 4.54%. Bear −0.5% (2027 −17.4% in NOK, −25.5% in USD); Bull 12.5%. E / R 0.137 → **0.065**. Triggers barely moved
    (trigger 1 URTH 171.1 → 170.8 USD; Base = k 168.9 → 169.2); the pre-alert (now 192.1) is no longer crossed.
  - **Oslo: Base 4.0% → 2.1%**; Bear −5.2%; Bull 5.9%; E / R −0.092. On the 20 Nov oil-only rule at today's inputs (refreshed
    consensus +2.3%, price +1.7%, NIBOR −0.3 pp in 2028–29) Base would be 3.9%: **the gas split takes 1.8 pp off.**
  - Oslo triggers: 1,559 / 1,647 / 1,853 → **1,483 / 1,594 / 1,799** (−4.9% / −3.2% / −2.9%).
  - Kept: scenarios, catalysts, P/E and rest paths, World EPS paths, the O block and the NOK path.
- **Energy-block decision: split adopted.** European gas is 28.5% of the block's CY27 consensus earnings. The TTF Base falls
  64 → 37 → 28 (mid-cycle 26) against Brent 80 → 73 → 72 (70). Energy earnings are now 11% above consensus in 2027 (both strips
  above the decks consensus implies: Brent 77, TTF 55) and 32% below it at the normalised exit year (oil-only rule: 21% below).
- **World:** the Base comes from the cash yield (2.8%), EPS growth (2.2%) and a value multiple that starts at 16.3 on CY27, below
  its exit of 17.0 (+1.3% a year).
- **Oslo:** the return is the cash yield (4.8%) against falling energy earnings (normalised EPS −4.5% a year from consensus),
  now steeper because gas normalises faster than oil.
- **Who is right:** the market has stopped pricing the short-term fear (VIX 23.8; SPY Dec-27 Bear odds 7%), but credit has not
  followed (US HY OAS 3.77%, wider). The 20 Nov multiple call is closed as a miss; a credit-divergence watch (40%) replaces it.
- **The opportunity versus HY:** HY wins on both rules for both indices. World trigger 1 is at **URTH 170.8 USD (−13.6%)**; Oslo
  trigger 1 at **1,483 (−28.5%)**. Both indices remain below k = 12%.
- **Main Bear catalyst:** the HY Bear, i.e. oil and gas Bear together with a global recession in H1 2027, with the AI BBB Bear
  inside World (financing break; also state siting policy and the NVIDIA SEC probe).
- **Main Bull catalyst:** soft landing, oil and gas on Base, AI earnings on the AI BBB Bull.

## Path and trigger notes, mid-cycle inputs and exit consistency

- **Stub:** one period (34 days, 27 Nov → 31 Dec), not annualised: price flat by convention, cash accrual only, identical in
  all scenarios `[A]`. The HY row is the HY BBB's own window (from 1 Oct, 3.24 years); the decision rule compares like with
  like (E and R), so the two windows are used as published.
- World hedged to NOK ≈ the USD row + NIBOR − USD short rate (≈ +0.9 pp a year, HY BBB 5 Nov) `[A]`: Base ≈ 7.2%, but Bear
  2027 ≈ −24.6% because the NOK cushion is lost.
- Oslo Bull EPS in 2027 (103.2) is below Base (103.7): Bull keeps oil and gas on Base and firms the NOK, so USD earnings are
  worth less in NOK.
- **Oslo Base 2027 return is only 1.0%:** the year-end 2027 value is the forward P/E on 2028 EPS, and 2028 Base EPS falls 12%
  as TTF halves (64 → 37). The 2027 cash yield (5.2%) carries the year.
- **World's value multiple** includes the retained cash credited in the blocks. It starts below its exit level (16.3 against
  17.0); part of the rise is Micron's P/E rising as its EPS falls (3.4 now, towards 10 on the AI BBB H2 path), not a market
  re-rating. The World exit reference (mid-cycle P/E) is 15.0 / 17.0 / 18.5; the value multiple at the 2029 year-end is 14.9 /
  16.9 / 18.5.
- World blocks' multiples on CY27: companies 13.2 (MSFT 22.3, GOOGL 18.4, NVDA 9.9, AMZN 23.8, MU 3.4), layers 19.1 (E 17.1,
  H1 18.5, H3 19.2, H4 24.5, T 22.1), energy 13.9. Exits: AI BBB layer exit P/E (E 21, H1 17, H3 18, H4 20, T 20 in Base) and
  the company analyses' V_t.
- **Triggers:** at unchanged earnings and future values; they move with consensus revisions, the oil, gas and AI paths, NIBOR
  and the HY reference.
  - Oslo's trigger 1 lies below k: Oslo's R is large (28.7 pp), so at k its E / R is only ≈ 0.20. World's E / R at k is ≈ 0.27.
  - **Brent and Oslo's trigger 1:** ±$10 on the Base and Bull paths only moves it −2.0% / +1.7% (1,453 / 1,507; R changes
    with Base 2027). ±$10 on all scenarios, the Bear included, moves it −10.8% / +10.7% (1,323 / 1,642; R unchanged): the
    "whole oil world shifts" case.
  - **Drift:** OSEBX is a gross index, so its levels drift up ~0.45% a month with reinvested dividends. At a fixed level P/B
    falls ~0.5% a month as book grows by retention. Only the P/E form at unchanged earnings stays put.
  - **A stronger NOK does not reach the World trigger while Base is spot flat:** the NOK price and the future NOK values fall
    together. It counts only if spot moves more than 3% from Norges Bank's projection, when Base follows the MPR path.
  - **Multiples at the triggers:** the MSCI month-end figure (30 Oct) × the index move since that month-end × the trigger's
    change `[A]`. The November month-end (30 Nov) replaces it at the next run.
- Sensitivities (multiples, NOK, Brent, TTF, rest growth) are in "Return split" below.

**Mid-cycle inputs** (cash yield at mid-cycle P/E + long-run nominal EPS growth, no re-rating; `[A]` except where tagged):

| Index | Scenario | Cash conversion | Mid-cycle P/E | Cash yield | Long-run EPS growth | Mid-cycle return |
|---|---|---|---|---|---|---|
| Oslo | Bear / **Base** / Bull | 0.63 / **0.64** / 0.64 | 10.5 / **11.5** / 12.5 | 6.0 / **5.6** / 5.1 | 2.0 / **3.4** / 4.2 | 8.0 / **8.9** / 9.2 |
| World | Bear / **Base** / Bull | 0.49 | 15.0 / **17.0** / 18.5 | 3.3 / **2.9** / 2.6 | 3.8 / **5.3** / 6.1 | 7.1 / **8.2** / 8.7 |

- **Base growth:** Oslo on block trends and normalised (2030) earnings shares: energy 2% (inflation, flat volumes) × 36%,
  F 3.5% (nominal mainland GDP) × 23%, O 4.5% × 41%; cash conversion on the same shares energy 0.80, F 0.64, O 0.50. The gas
  split lowers energy's normalised share (40% → 36%), which lifts growth 0.07 pp and lowers the cash yield as much: the
  mid-cycle return is 8.9% either way. World: the rest's 5.5% trend on all non-energy blocks, and energy 2% × 4.9%. Bear is
  1.5 pp lower and Bull 0.75 pp higher.
- **Implied return on retained earnings:** Oslo 3.4% ÷ 0.36 ≈ 9%, World 5.3% ÷ 0.51 ≈ 10%. Both are below ROE (14% and 19% at
  exit) and below k: dilution (new issues, share-based pay), field decline in Oslo energy, and low-return reinvestment.

**Exit consistency per block** (gap = EPS multiplier in 2029 ÷ normalised multiplier of 2030 − 1; material if |gap| > 10%):

| Block | Gap Bear / Base / Bull | Treatment |
|---|---|---|
| Oslo E (oil and gas parts) | +2% / +7% / +7% | Not material. The gas part alone is +20% (TTF 28 in 2029 vs mid-cycle 26); named reason in the oil BBB: the strip reaches the mid-cycle in 2030 (Cal-30 25.40) |
| World energy (Brent − 30, oil only) | 0 / +5% / +5% | Not material (Brent 72 in 2029 against mid-cycle 70) |
| Oslo F | −2% / +4% / +3% | Not material |
| Oslo O, World rest (P/E × EPS on trend) | — | No gap by construction |
| E rest (Meta, Oracle) | −8% / −8% / −10% | Not material; continuing growth priced on 2030 EPS |
| H1 compute | −7% / +3% / −4% | Not material |
| H3 foundry and equipment | −6% / −5% / −9% | Not material |
| H4 networking and DC infra | **−14%** / −4% / −6% | Bear material. Named reason in the AI BBB: revenue −20% in 2028, flat in 2029, and 2030 recovers part of the way. A 2-year tail would move World Bear by < 0.01 pp; not applied |
| T software | −7% / −7% / −8% | Not material |
| Microsoft | −7% / −8% / −10% | Carried from its analysis (growth; V_T on 2030 EPS) |
| Alphabet | **−11%** / −9% / **−11%** | Carried from its analysis: Bear is the recovery from the 2028 trough, Bull continuing growth |
| NVIDIA | −7% / +1% / −4% | Carried from its analysis |
| Amazon | **−14%** / −9% / **−13%** | Carried from its analysis: as Alphabet |
| Micron | 0 / **+14%** / **+22%** | Named reason in the AI BBB: the H2 memory path turns in 2028 and is normalised in 2030, the year after exit; V_T is on the 2030 normalised EPS. A tail would add < 0.01 pp |

- The tails would move every World IRR by less than 0.05 pp in total, so no tail is applied.

## Scenario definitions

Catalysts and mechanisms; the midterm timing is taken from the oil and AI baselines.

| Scenario | Weight (convention) | Oil BBB | HY BBB macro | Catalyst(s) | Mechanism | Earliest | Signposts |
|---|---|---|---|---|---|---|---|
| **Bear** | 25% | **Bear** (Brent 65 / 60 / 60, mid-cycle 60; TTF 45 / 26 / 21, mid-cycle 20) | Bear: NB cuts to 3.50% by Q4-27; mainland GDP −0.5% (2027); defaults peak 8.6% (2028); Nordic spread YE-27 850 bp | Durable Iran–USA deal + OPEC+ market-share quotas (a Democratic Congress presses to end the war from 3 Jan); Qatari LNG back plus the LNG wave; global recession H1 2027 after the energy shock; inside World the AI BBB Bear (financing break; state siting policy as a second route to the 2028 capex cut) | Oslo energy EPS −26% vs consensus 2027 in USD, −52% by 2030 (partly offset in NOK); bank losses; World EPS 0.80 of CY27 consensus in 2027 (AI + companies 0.71, rest 0.83); P/E to 10.5 (Oslo) and ~15 (World rest); NOK weakens (USD/NOK +12%, I-44 +8%) | Q1 2027 | Oil Bear signposts (Dec-27 Brent < $70, ceasefire > 60 days) · TTF Cal-28 < €30 · US HY OAS > 450 bp · S&P CY27 growth consensus < +8% · MSCI World fwd P/E < 15.5 · USD/NOK > 10.5 · Nordic HY spread > 550 bp · AI BBB Bear signposts |
| **Base** | 50% | **Base** (Brent 80 / 73 / 72, mid-cycle 70; TTF 64 / 37 / 28, mid-cycle 26) | Base: market NIBOR path (4.79 / 4.49 / 4.31); mainland GDP ~1% | Armed normalisation in oil; European gas deficit through the 2027 refill, then the LNG wave from 2028; higher-for-longer rates; the AI earnings boom slows to trend | Oslo normalised exit-year EPS 13% below the 2027 consensus (energy −32% vs consensus; the rest grows); World EPS = sum of blocks: AI + companies ~flat after 2027, rest −3% then +5.5% a year → 1.070 of CY27 consensus by 2030 (+2.2% a year); P/E drifts to its mid-cycle level | Ongoing | Brent and TTF within the oil BBB Base bands · MSCI World fwd P/E 16–19 · CY27 consensus revisions within ±5% · NB on path (17 Dec MPR 4/26) |
| **Bull** | 25% | **Base** | Bull: first NB cut Q3-27; soft landing | Inflation falls faster; earnings meet consensus; risk appetite holds | World EPS 1.00 → 1.20 (AI BBB Bull and the company Bulls; rest +6.6% a year); rest P/E ~17.5; Oslo P/E to 12.5; NOK firms (USD/NOK −3%, I-44 −2%) | Q2 2027 | S&P CY27 consensus holds ≥ +15% through the Q4 reports · US HY OAS < 300 bp · CPI-ATE < 2.5% by mid-2027 · Nordic HY spread < 400 bp |

- **Why the Bear is recession + oil Bear, not stagflation:** the oil Bull (renewed strikes with retaliation against Gulf
  energy infrastructure, Brent 118 and TTF 100 in 2027; window mainly to end-Q1 2027 per the oil BBB 28 Nov) lifts Oslo energy
  earnings ~95% above consensus 2027 and hits world equities. On the model: **Oslo ≈ +24%, World ≈ −12% in 2027** `[A]` (Oslo:
  O block −10%, P/E 11.0, NOK flat; World EPS −10% and value multiple 15.5). For an investor holding both, or holding Nordic HY
  with its oil-linked issuers, the recession + oil and gas collapse case is the worse one. Kept as the side case.
- 25/50/25 is a labelled convention; no scenario-weighted figure is computed.

## Valuation snapshot

MSCI figures are at month-end (30 Oct), scaled to 27 Nov where stated. The bottom-up P/B, ROE and yields are at the 27 Nov
close; the consensus is Yahoo's of 28 Nov.

| Measure | Oslo | Source / date | Reference |
|---|---|---|---|
| P/E trailing | 13.85 (30 Oct) | MSCI Norway `[F]`; bottom-up **11.27** (27 Nov) | Norway ~13.5 over the last 10 years (Affärsvärlden, c. 2023) `[E]`. The bottom-up trailing EPS holds Q3; MSCI's month-end figure lags it |
| P/E forward | 12.51 (30 Oct); ≈ 12.1 at 27 Nov | MSCI Norway `[F]`; bottom-up 11.46 (Yahoo forward); 10.2 on CY26, **11.2 on CY27** (80% of the OBX, Yahoo consensus 28 Nov) `[F/A]` | ~11–12 over the long run `[A]` |
| P/B | **2.46** (30 Oct); ≈ 2.38 at 27 Nov | MSCI Norway `[F]`. Bottom-up 27 Nov: **2.26** on OBX weights, 2.17 on MSCI weights, 2.35 on market cap; **2.03 without Kongsberg** | Band 1.5 (cheap) – 2.1 (expensive): OSEBX, 67 names, Bloomberg, 13 years to Apr 2023 (Nordnet blog) `[E]`. The same source: P/B 2.4–2.7 has often been followed by losses `[E]` |
| ROE | Trailing **17.8%** (MSCI: P/B ÷ trailing P/E); forward ~19.7% | Bottom-up 20.0% / 19.7%; Yahoo ROE book-weighted 20.2% (27 Nov) | Blocks (trailing): E 25.8%, F 15.4%, O 17.8%. "Normal" ~13% (1.8 ÷ 13.5) is a rule of thumb only `[E/A]` |
| Dividend yield, trailing | 4.54% | MSCI Norway, dividends paid over 12 months, 30 Oct `[F]` | |
| Dividend yield, forward | 4.94% (OBX weights); **4.53% without Frontline**; 4.95% on MSCI weights | Yahoo, latest declared dividend annualised, 27 Nov `[F]` | Frontline 19.8% is one strong quarter annualised. Vår (86%) and Subsea7 (79%) pay close to all trailing EPS |
| Model cash yield | Stub 6.0% a year; 5.2% in 2027 (Base, cash paid); window d 4.8% | Dividends at block payouts 0.57 / 0.64 / 0.50 plus energy's cash credit; no buybacks counted (no source) `[A]` | |
| Energy weight | 35% of the sample's cap (repriced OBX weights) | DNB OBX ETF 33.0%, NORW 32.9% (Yahoo look-through, 9 Oct) `[F]` | **52.5% of CY26 and 46.5% of CY27 consensus earnings** (bottom-up); European gas 13.3% of CY27 |
| Consensus EPS CY26 → CY27 | **−9.2%** (energy −19.7%, financials +10.8%, other −2.6%) | Yahoo `earningsTrend`, 28 Nov `[F]` | Equinor −17.6%, Aker BP −21.6%, Vår −17.2%, Frontline −39%, Telenor −19%, Kongsberg +57% |
| Consensus CY27 revision since 6 Nov | **+2.3%** (energy +5.2%, financials +0.8%, other −0.7%) | Same weights, 28 Nov vs 6 Nov `[F]` | Below the 5% recalibration trigger. Equinor +5.4%, Subsea7 +10.4%, Frontline +12.3% |
| Forward E/P − Norway 10-year | 8.3% − 4.17% = **+4.1 pp** | Norges Bank `GOVT_GENERIC_RATES/B.10Y.GBON`, 26 Nov `[F]` | On Base normalised (2030) EPS ~+3.6 pp (sample CY27 E/P 8.9% × 0.87) |

- **P/B and composition `[A]`:** Kongsberg (P/B 23.6, 8.8% of the sample, a much smaller weight in the band years) adds ~0.23
  to the sample's 2.26; Gjensidige (6.3) and Vår (7.7; Yahoo's book in USD, fixed) add more. Equinor's weight has fallen from
  about a third (2023) to 15–22%. On a mix like 2023's, Oslo is at ~2.0: the top of the band, not above it. The bottom-up P/B
  (2.26) is below MSCI's (≈ 2.38) because Yahoo's book values hold Q3 retention and the weights differ; the two are not
  averaged. The band is a rule of thumb from three named analysts, not a measured distribution.

| Measure | World | Source / date | Reference |
|---|---|---|---|
| P/E trailing / forward | 22.29 / **17.38** (30 Oct); forward ≈ 16.8 at 27 Nov | MSCI World `[F]`; URTH −3.4% since 30 Oct | ~16.5–17 forward over 10 years `[A]`. Model: 16.3 on calendarised CY27 consensus |
| P/B | 4.06 (30 Oct); ≈ 3.92 at 27 Nov | MSCI World `[F]` | No long series in this baseline `[?]` |
| ROE | Trailing **18.2%** (P/B ÷ trailing P/E); forward 23.4% | Derived | About the same trailing ROE as Oslo (17.8%); World's higher P/B is a P/E (growth) premium |
| Dividend yield, trailing | 1.54% | MSCI World, 30 Oct `[F]` | URTH distribution yield 1.39% (Yahoo) |
| Dividend yield, forward | — | Not fetched `[?]` | |
| Model cash yield | Stub 2.3% a year; window d 2.8% (Base) | Payout 0.46 plus 0.03 retained cash credited (AI layers, energy). Implies ~1% net buybacks `[A]` | |
| S&P 500 forward P/E | **17.1** on 19 Nov (5-y avg 19.8, 10-y avg 19.1); ≈ 17.4 at 27 Nov; trailing 22.9 (10-y avg 23.7) | FactSet Earnings Insight, 20 Nov `[F]`; S&P 500 +1.7% since 19 Nov | Below both averages |
| S&P 500 EPS growth | CY26 **+33.7%**, CY27 **+16.4%** (revenue +10.0%); Q3-26 +32.9% (93% reported); Q4-26 +28.9% | FactSet, 20 Nov `[E]` | "Magnificent 7" Q3 earnings 4.9% below estimates (GAAP); the other 493 +34.7%. CY27 EPS level +0.7% since 30 Oct (rest sensitivity: +0.2 pp, not applied) |
| S&P 500 bottom-up target | 9,099.54, +26.8% from 7,175.83 (19 Nov) | FactSet, 20 Nov `[E]` | +24.7% from the 27 Nov close |
| Concentration | Top 10 = 26.8%; information technology 29.1% (URTH holdings, 4 Nov) | MSCI 30 Oct; iShares `[F]` | |
| Forward E/P − US 10-year | 5.96% − **4.85%** = **+1.1 pp** | MSCI forward scaled to 27 Nov; FRED `DGS10`, 25 Nov `[F]` | |
| US HY OAS | **3.77%** (26 Nov); 3.52% (19 Nov) | FRED `BAMLH0A0HYM2` `[F]` | Bear signpost > 4.5% |

- **Reading:** Oslo is priced on cyclically high earnings, World on structurally high earnings expectations. Oslo's risk is
  earnings (oil, gas, banks); World's risk is the multiple. At equal shocks (±10%) the multiple moves World's Base by ±3.3 pp
  and Oslo's by ±3.1 pp.

## Oil and NOK linkage

Monthly log returns from month-end closes (Yahoo daily, fetched 6 Nov), Mar 2013–Oct 2026 `[F]`; derived. Windows end at the
October month-end (refreshed after the November month-end).

| Correlation (beta) | 13.6 years | 10 years | 5 years | 3 years |
|---|---|---|---|---|
| OSEBX ~ Brent (USD) | **0.58** (0.20) | **0.62** (0.21) | 0.40 (0.16) | 0.56 (0.17) |
| OSEBX ~ Brent (NOK) | 0.50 | 0.52 | 0.25 | 0.49 |
| OSEBX ~ World (USD) | 0.64 | 0.63 | 0.40 | −0.09 |
| OSEBX ~ World (NOK) | **0.32** (0.37) | 0.29 (0.34) | 0.03 (0.03) | −0.33 (−0.30) |
| **NOK (I-44) ~ Brent** | **0.55** (0.116) | **0.54** (0.113) | 0.43 (0.113) | **0.44** (0.087) |
| NOK (I-44) ~ World (USD) | 0.51 | 0.54 | 0.45 | 0.25 |
| NOK/USD ~ Brent | **0.51** (0.148) | 0.48 (0.138) | 0.32 (0.111) | **0.26** (0.075) |
| NOK/EUR ~ Brent | 0.59 (0.128) | 0.61 (0.129) | 0.47 (0.120) | 0.49 (0.103) |
| NOK/USD ~ World (USD) | **0.61** | 0.64 | 0.58 | 0.36 |
| World (USD) ~ Brent | 0.34 | 0.35 | −0.10 | −0.19 |

| Regression | 13.6 years | 10 years | 5 years | 3 years |
|---|---|---|---|---|
| OSEBX = b1·World(USD) + b2·Brent (R²) | 0.47 / 0.14 (0.55) | 0.44 / 0.16 (0.58) | 0.39 / 0.17 (0.35) | 0.02 / 0.18 (0.31) |
| NOK/USD = b1·World(USD) + b2·Brent (R²) | 0.39 / 0.099 (0.47) | 0.42 / 0.085 (0.49) | 0.49 / 0.133 (0.48) | 0.41 / 0.099 (0.24) |
| NOK (I-44) = b1·World(USD) + b2·Brent (R²) | 0.21 / 0.090 (0.42) | 0.23 / 0.084 (0.44) | 0.29 / 0.125 (0.42) | 0.22 / 0.101 (0.31) |

- NOK strength = −Δlog(I-44); I-44 from Norges Bank daily fixings (month-end). With Brent from Aug 2007 the I-44 ~ Brent
  correlation is **0.54** (230 months). No gas (TTF) correlation is measured yet `[?]`: the gas link enters through the
  earnings block, not the correlation tables.
- **Data note `[?]`:** the short windows are source-sensitive. Yahoo's `BZ=F` front month and FRED's Dated Brent
  (`DCOILBRENTEU`) diverged by up to $25 in 2026. On Dated Brent, Oct-23–Oct-26 gives I-44 ~ Brent 0.19 and NOK/USD ~ Brent
  −0.02; on the futures 0.44 and 0.22. The 10- and 13-year values differ by 0.01–0.04 only.

| Volatility, ann. (13.6 y) | OSEBX 13.2% | World USD 14.0% | **World NOK 11.4%** | Brent 38.4% | USD/NOK 11.2% | I-44 8.1% |
|---|---|---|---|---|---|---|

Rolling 36-month correlation (at September; the last column ends in October 2026):

| Year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Oct-26 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OSEBX ~ Brent | 0.42 | 0.49 | 0.50 | 0.71 | 0.78 | 0.79 | 0.64 | 0.43 | 0.15 | 0.32 | 0.56 | 0.56 |
| **NOK (I-44) ~ Brent** | 0.63 | 0.66 | 0.37 | 0.44 | 0.75 | 0.73 | 0.62 | 0.40 | 0.36 | 0.35 | 0.44 | 0.44 |
| NOK/USD ~ Brent | 0.67 | 0.62 | 0.22 | 0.31 | 0.70 | 0.74 | 0.66 | 0.48 | 0.28 | 0.08 | 0.26 | 0.26 |
| NOK/EUR ~ Brent | 0.57 | 0.63 | 0.40 | 0.45 | 0.79 | 0.81 | 0.72 | 0.48 | 0.37 | 0.39 | 0.48 | 0.49 |
| OSEBX ~ World (NOK) | 0.48 | 0.43 | 0.54 | 0.52 | 0.66 | 0.66 | 0.62 | 0.42 | 0.33 | 0.11 | −0.31 | −0.33 |

Episodes (month-end to month-end, %):

| Episode | OSEBX | Brent | USD/NOK | I-44 (+ = weaker NOK) | World USD | World NOK |
|---|---|---|---|---|---|---|
| GFC, Jul → Dec-08 | — | −63.3 | +36.2 | +18.3 | — | — |
| Oil crash, Jun-14 → Jan-16 | −9.2 | −69.1 | +40.5 | +14.5 | −7.5 | +30.0 |
| Q4-18 sell-off, Sep → Dec-18 | −14.8 | −36.7 | +6.9 | +5.5 | −13.3 | −7.3 |
| Covid, Dec-19 → Mar-20 | −24.1 | −62.5 | +18.1 | +13.8 | −21.1 | −6.8 |
| Rates shock, May → Sep-22 | −14.3 | −24.4 | +14.2 | +5.3 | −14.5 | −2.4 |
| 2026 to date, Dec-25 → Oct-26 | +27.1 | +93.3 | −8.0 | −11.0 | +10.9 | +2.0 |

USD/NOK in this table is Yahoo (as in the model; GFC row from Norges Bank fixings); I-44 is the Norges Bank fixing `[F]`.
Brent is the Yahoo front month. The October month-end Brent (117.64) is the expiring Z26 contract.

Annual total returns (%; 2026 to 30 Oct):

| Year | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 YTD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OSEBX | 5.0 | 5.9 | 12.1 | 19.1 | −1.8 | 16.5 | 4.6 | 23.4 | −1.0 | 9.9 | 9.1 | 18.4 | 27.1 |
| World NOK | 27.5 | 17.7 | 4.9 | 18.1 | −3.5 | 29.7 | 12.0 | 26.2 | −7.9 | 27.7 | 32.0 | 7.7 | 2.0 |
| Brent (price) | −48.3 | −35.0 | 50.6 | 18.7 | −19.2 | 22.7 | −21.5 | 50.2 | 10.5 | −10.3 | −3.1 | −18.5 | 93.3 |

CAGR Mar-13 → Oct-26: OSEBX 11.8%, World NOK 15.2% (World USD 11.4%, USD/NOK +3.4% a year) `[F]`. Max drawdown OSEBX: −24.6%
month-end, −32.8% daily (23 Mar 2020) `[F]`. Since 30 Oct: OSEBX −3.3%, URTH −3.4% in USD (+1.9% in NOK, Yahoo FX).

**User input assessed** (`[A]`; 11 Oct statements, checked on the current data):

| User statement | Check | Reading |
|---|---|---|
| Oslo correlates with the oil price (many oil companies) | Monthly correlation 0.40–0.62 across windows; beta 0.16–0.21; Brent explains about a third of OSEBX's monthly variance; 47–53% of index earnings are energy (13% European gas) | **Correct, and the earnings link is stronger than the price correlation.** The 3-year return moves ~2.9 pp a year per $10/bbl on the Brent path and ~1.4 pp per €10/MWh on TTF. Global equities still move OSEBX more than Brent over 10+ years (b1 0.4–0.5 vs b2 0.14–0.17); over 3 years the World link has gone (b1 0.02) |
| The NOK correlates with oil, for the same reason and through tax income from oil companies | I-44: 0.54–0.55 since 2007 and over 10–13.6 years, **0.43–0.44 over 3–5 years** on futures (0.19 over 3 years on Dated Brent). Against USD 0.26 (3 y), against EUR 0.49. Global risk explains about as much of the NOK as oil does. 2026: Brent +93% Dec–Oct, I-44 −11.0% | **Correct in the long run, weaker now, most clearly against USD.** The tax channel is largely sterilised: petroleum revenue saved in the GPFG is converted to foreign currency (Norges Bank buys FX worth **NOK 300m a day in Nov 2026**, net 176m after transfers) `[F]`, and SDFI cash never enters NOK |

**What follows for a NOK investor `[A]`:**
- The NOK weakens in risk-off, so **global equities held unhedged lose less in NOK** (World NOK volatility 11.4% vs 14.0% in
  USD; Covid −6.8% vs −21.1%; 2022 −2.4% vs −14.5%). Hedging adds ~0.9 pp a year of carry but removes the cushion.
- OSEBX vs World in NOK correlates only 0.29–0.32 over 10+ years (negative in the last 3): the two are good diversifiers. Oslo
  adds the same oil, gas and Norway risk that the Nordic HY market carries through its energy issuers.

### NOK level and flows (Norges Bank API)

| Measure | Value | Source / date |
|---|---|---|
| I-44 now | **110.74** (27 Nov); 110.74 (20 Nov); 107.76 (5 Nov); 106.66 (30 Oct) | `EXR/B.I44.NOK.SP` `[F]` |
| I-44 annual average | 2012 87.0 · 2016 105.4 · 2020 115.0 · 2022 110.0 · 2023 119.4 · 2024 120.3 · 2025 119.6 · 2026 YTD 112.7 (to 5 Nov) | `EXR/M` `[F]` |
| Average / range since 1990 | 101.1 / 85.0–123.3; at 107.76 (5 Nov) weaker than 81% of months, more so at 110.74 | derived (6 Nov series) |
| Average since 2016 | 111.6 (range 101.5–123.3); today 0.8% stronger than that average | derived |
| Norges Bank MPR 3/26 projection | 110.0 flat, Q4-26 to 2029; spot 0.7% weaker | MPR dataset Data D/E `[E]` |
| Norges Bank FX for the GPFG (NOK m per day) | 2025: buy 50–400 (Jan–Jun), sell 150 (Jul–Oct), buy 150 (Nov–Dec) · **2026: sell 650 / 600 / 600 (Jan–Mar), sell 50–400 (Apr–Aug), buy 300 (Sep, Oct, Nov)**; December amount due 30 Nov | `ANN_FX_SPU` `[F]` |
| Financial Conditions Index (positive = tighter) | **−1.68** (26 Nov); −1.65 (29 Oct); mean +0.5 since 2007; 2008 +7, Mar 2020 +4 | `FINANCIAL_INDICATORS/D.FCI_TOTAL` `[F]` |

- **Reading `[A]`:** the krone weakened 2.8% on I-44 from 5 to 20 Nov with risk-off and held there. Base follows spot while the
  gap to 110.0 is inside 3%. Financial conditions stay loose (FCI −1.68): no stress signal for equities or HY; a move above +2
  would be an early Bear signpost.

## Oslo build

- **Sample:** 14 largest names, 79.9% of the DNB OBX ETF weight (look-through of 9 Oct: EQNR 16.1, DNB 10.4, KOG 7.3, NHY 6.7,
  AKRBP 6.2, MOWI 5.1, STB 4.9, TEL 4.7, SUBC 4.3, YAR 4.2 `[F]`; ORK 3.5, GJF 2.5, FRO 2.5, VAR 1.5 `[A]`), repriced to 27 Nov by
  each name's price move since 9 Oct `[A]` (the look-through has not been refreshed). Consensus Yahoo 28 Nov (4–19 analysts per
  name), converted at the Norges Bank 27 Nov fixings. P/B, ROE and payout at the 27 Nov close.

| Block | Weight in sample | P/E CY26 | P/E CY27 | Consensus EPS CY27 vs CY26 | Share of CY27 earnings | Forward dividend yield | Dividend run rate ÷ trailing EPS | P/B / ROE trailing |
|---|---|---|---|---|---|---|---|---|
| E — Energy (EQNR, AKRBP, VAR, SUBC, FRO) | 35% | 6.7 | 8.4 | −19.7% | **46.5%** (gas 13.3) | 6.6% | 57% | 2.21 / 25.8% |
| F — Rates and credit (DNB, STB, GJF) | 24% | 14.1 | 12.7 | +10.8% | 21.2% | 4.5% | 64% | 2.21 / 15.4% |
| O — Other (KOG, NHY, MOWI, TEL, YAR, ORK) | 41% | 14.0 | 14.3 | −2.6% | 32.3% | 3.8% | 50% | 2.33 / 17.8% |
| **Index (sample)** | 100% | **10.2** | **11.2** | **−9.2%** | 100% | **4.9%** | **56%** | **2.26 / 20.0%** |

**Energy block: oil and gas (decision of 28 Nov; skill 2026-11-28.1)**

- **Why split:** the oil baseline now sets a TTF path (28 Nov). Gas falls much faster than oil: TTF Base 64 → 37 → 28 → 26
  (−59% from 2027 to mid-cycle) against Brent 80 → 73 → 72 → 70 (−13%). European gas is 28.5% of the block's CY27 consensus
  earnings, so an oil-only formula overstates energy earnings by 5% in 2028, 13% in 2029 and 14% at the normalised exit year.
- **Formula:** E = (1 − g)·(Brent − 30) / (B_cons − 30) + g·(TTF − 16) / (G_cons − 16), × USD/NOK. c = $30/boe for both
  (€16/MWh at 1.7 MWh/boe, EUR/USD 1.0957) `[A]`. Subsea7 and Frontline stay on the oil part (no own lag modelled).
- **Gas shares of CY27 consensus earnings `[A]`:** Equinor 0.44 (~half of output is gas, ~40% European-priced; NCS tax lifts
  the gas share of after-tax earnings), Aker BP 0.12, Vår 0.40 (32% gas standalone, ~50% for the COP Norway fields). Weighted on
  the block's CY27 earnings (Equinor 55.5%, Aker BP 17.2%, Vår 5.1%, Subsea7 11.1%, Frontline 11.1%): **g = 0.285**.
- **B_cons and G_cons (what consensus implies for 2027) `[A]`:** CY26 averages Brent $91.3 (Yahoo `BZ=F` Q1–Q3 78.8 / 96.9 /
  91.5 + oil BBB stub 98.0) and TTF €58.9 (`TTF=F` Q1–Q3 40.4 / 45.8 / 63.8 + stub 85.7). Consensus CY27/CY26: Aker BP 0.784,
  Equinor 0.824, Vår 0.828. Solved jointly with gas shares of CY26 earnings (Equinor 0.40, Aker BP 0.10): **B_cons $77.2,
  G_cons €54.8**; Vår check 0.817 against 0.828. With Equinor's gas share at 0.30 / 0.50: G_cons 57.4 / 53.5. Pure-oil reading
  (the 20 Nov rule): Equinor 80.5, Aker BP 78.0, Vår 80.8.
- **What it does:** Base 2027 energy earnings 11% above consensus (both strips above the consensus decks), then 0.81 / 0.72 /
  0.68 against the oil-only 0.85 / 0.83 / 0.79. Oslo Base 3.9% (oil-only at today's inputs) → **2.1%**; Bear −3.1 → −5.2%;
  Bull 7.6 → 5.9%; trigger 1 1,599 → 1,483.
- **Tests:** g 0.20 / 0.35: Base 3.0 / 1.4%; c_g €10 / €20: 2.6 / 1.7%; TTF ±€10 on every year and the mid-cycle: 0.7 / 3.5%.
- **World energy stays oil-only:** MSCI World energy is mostly US and European majors whose gas is priced on Henry Hub or
  oil-linked LNG contracts `[A]`.

- **Block paths** (EPS, block consensus CY27 = 1.00, before FX; values in the Interface). In NOK the USD/NOK path applies to all
  of E and the I-44 path to the foreign half of O. F: NIBOR 4.79 → 4.49 → 4.31 → mid-cycle 3.45; Base 2028–29 0.99 → **0.97**
  with the lower market path (~0.06 of block EPS per pp of NIBOR) `[A]`; Bear losses peak in 2028 with HY defaults. O: Base 3%
  Year-1 haircut, then ~4.5% nominal growth; half the block in foreign currency `[A]`.
- **Exit P/E 11.5 (Base mid-cycle)** `[A]`: forward P/E averages ~11–12 for Oslo (10-year trailing ~13.5 `[E]`), a little above
  today's 11.2 on CY27. Bear 10.5, Bull 12.5. The exit P/B (1.71; Bull 1.92) is inside the OSEBX band; the Bear's 1.43 is just below it.
- **Cash and payout (one rule with World):**
  - Payout per block = latest declared dividend annualised ÷ trailing EPS `[F]`: **E 0.57, F 0.64, O 0.50** (0.56 weighted on
    CY27 earnings shares). Cross-checks (6 Nov, not re-run): without Frontline E ~0.48, without Telenor O ~0.46. The rule's
    figures are used.
  - Energy has a cash conversion of 0.80, as World energy, so (0.80 − 0.57) × energy EPS is credited to V_t: 2.5% of the price
    by 2029. F and O are valued as P/E × EPS; their retention funds their growth. No buybacks are counted (no source) `[A]`.
    Stub cash yield 6.0% ≈ 0.67 × CY27 E/P 8.9% `[A]`.
- **Payout consistency (both directions):** retaining ~36% (after energy's credit) at ROE 14–22% would fund 5–8% growth; the
  Base EPS falls 4.5% a year instead (the normalisation): ROE goes from 21.8% (2027) to 14.4% (2030). The long-run growth of
  3.4% implies ~9% on retained earnings (field decline, dilution), below k, consistent with the exit P/B inside the band.

## World build

**Blocks at the 27 Nov close** (MSCI World weights from the URTH holdings of 4 Nov, repriced to 27 Nov; CY27 consensus
calendarised as in the AI BBB Update 6 of 1 Nov) `[F/A]`:

| Block | Names | Share of value | P/E on CY27 | Share of CY27 earnings | Path source |
|---|---|---|---|---|---|
| Company blocks | Microsoft, Alphabet (A+C), NVIDIA, Amazon, Micron | 15.1% | 13.2 (MSFT 22.3, GOOGL 18.4, NVDA 9.9, AMZN 23.8, MU 3.4) | 18.5% | `docs/msft-analysis.md` v3.3, `docs/googl-analysis.md` v2.3, `docs/nvda-analysis.md` v2.1, `docs/amzn-analysis.md` v2.1, `docs/mu-analysis.md` v4.1 (V_t, D_t, EPS per scenario) |
| AI layer blocks | E rest (Meta, Oracle), H1 (AMD, Broadcom, Marvell), H3 (ASML, Applied, Lam), H4 (Arista, Vertiv, Eaton), T (8 software names) | 7.3% | 19.1 (E 17.1, H1 18.5, H3 19.2, H4 24.5, T 22.1) | 6.3% | `docs/ai-market-bbb.md` layer paths (18 Nov rows), exit P/E, payout, cash conversion |
| Energy | MSCI World energy weight (4.15% on 4 Nov, repriced) | 4.2% | 13.9 | 4.9% | Oil BBB (Brent − 30) / 49 on the 9 Oct consensus basis, oil only; payout 0.57 (as Oslo energy); cash conversion 0.80 |
| **Rest** | everything else | **73.4%** | **17.0** | **70.4%** | Explicit path (below) `[A]` |
| **World** | | 100% | **16.3** | 100% | Sum |

- **Company blocks:** names with their own IAF analysis. Inputs: Microsoft v3.3 (20 Nov close $484.52: Base EPS 2027 20.77, V_T
  692.0), Alphabet v2.3 (20 Nov close $265.29: Base EPS 12.64, V_T 371.6), NVIDIA v2.1 ($167.01: V_t 173.1 / 184.2 / 196.4),
  Amazon v2.1 ($257.37: Base EPS 9.69, V_T 324.3; no dividend), Micron v4.1 ($594.51: D_t 158.3 / 61.1 / 29.8, V_T 589.3).
  Interim V_t of Base and Bull are re-glided to the 27 Nov price with the analyses' own rule (core P/E glides linearly from
  today's to the exit P/E; Bear at its exit P/E from end-2027); V_T, D_t and EPS are the analyses' figures.
- **AI layer blocks:** AI BBB 18 Nov rows (H1 .92 / .85 / .82 / .81, H4 .95 / .94 / .94 / .99, E cash conversion −.20 / .11 / .36).
  The E-layer Base 2027 (.92) comes from Microsoft's and Alphabet's own EPS, which the company blocks carry, so it is not stacked
  on the E rest row.
- **Rest paths** `[A]`: Base = CY27 consensus less 3% (Year-1 analyst optimism), then 5.5% a year (nominal trend). Bear =
  recession 0.83 / 0.87 / 0.95 / 1.02 (the HY Bear). Bull = 1.00 / 1.07 / 1.14 / 1.21. Rest P/E (paths in the Interface) and
  payout (~0.48–0.50) are the 11 Oct World view without its AI and energy part. The rest's CY27 earnings are the 18 Oct figure
  in today's value units, raised 0.6% (FactSet CY27 revision 9 → 30 Oct). FactSet's CY27 level rose a further ~0.7% to 19 Nov
  (CY26 33.7%, CY27 16.4%): +0.2 pp on Base, noted, not applied (below the minimum change).
- **Retained cash and payout (one rule with Oslo):** blocks with a cash conversion (AI layers, energy) credit (conversion −
  payout) × EPS to V_t at face value and get no extra growth for it. The company analyses carry their own net cash in V_t. The
  rest is valued as P/E × EPS, so its retention (~51%) funds its 5.5% growth.
- **Currency:** 70% of World on USD/NOK, 30% on I-44 `[A]`.
- **Market check:** FactSet's bottom-up 12-month S&P 500 target (20 Nov) is **+24.7%** from the 27 Nov close `[E]`; the Bull
  2027 in USD is +18.7%.

## Return split, structural run, P/B–ROE check and sensitivities

| Window, % a year | Oslo Bear / Base / Bull | World NOK Bear / Base / Bull |
|---|---|---|
| IRR_T | −5.2 / **2.1** / 5.9 | −0.5 / **6.3** / 12.5 |
| d (cash yield) | 3.9 / **4.8** / 4.8 | 2.6 / **2.8** / 3.0 |
| g (value growth, P → V_T) | −9.4 / **−2.9** / 0.9 | −3.2 / **3.5** / 9.6 |
| — normalised EPS growth (from CY27 consensus) | −8.2 / **−4.5** / −3.2 (NOK) | −2.9 / **2.2** / 6.0 (USD) |
| — re-rating | −2.2 / **+0.8** / 3.5 (P/E 11.2 → 10.5 / 11.5 / 12.5) | −2.7 / **+1.3** / 4.3 (value multiple 16.3 → 14.9 / 16.9 / 18.5) |
| — retained cash credited | 0.8 / **0.9** / 0.8 | inside the value multiple |
| — FX | inside EPS | 2.6 / **0.0** / −0.9 |
| c (timing) | 0.3 / **0.2** / 0.1 | 0.1 / **0.0** / −0.1 |
| ΣD / V_T (P = 100) | 12.1 / 73.7 · **14.7 / 91.4** · 14.9 / 102.9 | 7.9 / 90.5 · **8.6 / 111.3** · 9.3 / 132.9 |
| Structural IRR (EPS at the normalised level from 2027) | −5.3 / **1.5** / 5.4 | exempt: the blocks carry their own cyclical paths |
| Cyclical (IRR − structural, pp) | +0.1 / **+0.6** / +0.5 | — |

- Oslo's d (4.8%) and its retained cash (0.9) reflect energy paying 0.57 and crediting 0.23.
- World's Base re-rating is positive: the index starts at 16.3 on CY27, below the 17.0 exit. Part of it is Micron's P/E rising
  as its EPS falls (not a market re-rating) and the blocks' retained cash.

**P/B against ROE** (book_T = book now + Σ (EPS − cash paid); exit P/B = V_T ÷ book_T) `[A]`:

| Base (Bear / Bull) | Oslo | World |
|---|---|---|
| P/B at 27 Nov | 2.38 (MSCI 2.46 × OSEBX move since 30 Oct) | 3.92 (MSCI 4.06 × URTH move since 30 Oct) |
| ROE trailing / forward | 17.8% / ~19.7% (bottom-up 20.0% / 19.7%) | 18.2% / 23.4% |
| ROE 2027 / 2028 / 2029 (on opening book) | 21.8 / 17.4 / 15.8% | 22.9 / 20.9 / 19.5% |
| ROE 2030 (normalised) | **14.4%** (13.3 / 15.0) | **18.5%** (16.6 / 20.4) |
| Exit P/E (World: value multiple) | 11.5 (10.5 / 12.5) | 16.9 (14.9 / 18.5) |
| **Exit P/B** | **1.71** (1.43 / 1.92) | **3.12** (2.48 / 3.78) |
| Reading | Inside the OSEBX band 1.5–2.1 (Bear just below it): the exit P/E 11.5 is consistent with ROE normalising to ~14% | 3.1 assumes World keeps an ROE of ~18–19%; there is no P/B history in this baseline to test it `[?]` |

World takes CY26 EPS as CY27 ÷ 1.13 for the stub `[A]`; Oslo takes CY26 as CY27 ÷ (1 − 0.092), the sample's consensus step.

**Sensitivities (Base window IRR, %; the same shocks for both indices):**

| Shock | Oslo | World NOK |
|---|---|---|
| Base | 2.1 | 6.3 |
| All multiples −10% / +10% | −1.1 / 5.1 | 2.9 / 9.5 |
| All multiples −1 / +1 point | −0.6 / 4.6 | 4.6 / 7.9 |
| NOK 10% weaker / stronger by end-2029 (USD/NOK and I-44) | 4.0 / 0.1 | 9.6 / 2.7 |
| Brent path −$10 / +$10 (Base and Bull, every year and mid-cycle) | −0.9 / 5.0 | 6.0 / 6.5 |
| TTF path −€10 / +€10 (Base and Bull, every year and mid-cycle) | 0.7 / 3.5 | — (oil only) |
| Gas share g 0.20 / 0.35; gas break-even €10 / €20 | 3.0 / 1.4; 2.6 / 1.7 | — |
| Oil-only energy rule (20 Nov method, today's inputs) | 3.9 | — |
| Energy cash conversion = payout / 1.0 | 1.2 / 2.8 | not re-run (±0.1 pp on 6 Nov) |
| Rest growth 4.5% / 6.5% | — | 5.6 / 7.0 |
| Rest CY27 revision 0% / −3% / +1.3% (instead of +0.6%; +1.3% = FactSet 19 Nov level) | — | 6.1 / 5.3 / 6.5 |
| Amazon on the AI BBB E rest row and Micron on H2 (no company blocks for them) | — | 6.2 |

- **Oslo's low Base is the normalisation:** today's price capitalises energy earnings that the oil and gas paths expect to fall
  (−39% from 2027 Base to the 2030 normalised level), on a P/E (11.2 on CY27) a little below its mid-cycle 11.5. The gas part
  makes Oslo more sensitive to Brent than before only through the oil part (−0.9 / +5.0), and adds a TTF sensitivity of
  ±1.4 pp per €10.
- **World's Base is mostly the rest:** AI and company earnings add little after 2027 in Base (0.92 → 0.92 of their CY27
  consensus by 2030). For World the NOK is the largest single sensitivity (±3.5 pp for ±10% by 2029), about as large as the
  multiple (±3.3 pp); for Oslo it is ±1.9 pp.

## Against high yield

| Base window, NOK, before tax | Return | E (pp) | R (pp) | E / R | Bear 2027 |
|---|---|---|---|---|---|
| Nordic HY market (after 0.6% typical fee; HY BBB 28 Nov) | 6.7 | 2.15 | 8.47 | **0.254** | −0.4 |
| Oslo (OSEBX, after 0.20% fee) | 1.9 | −2.64 | 28.7 | −0.092 | −27.7 |
| World NOK unhedged (after 0.20% fee) | 6.1 | 1.53 | 23.5 | 0.065 | −17.4 |
| World NOK hedged (approx.) | ~7.0 | ~2.4 | ~31.5 | ~0.08 | ~−24.6 |

- **Reading `[A]`:**
  - On the 3-year window and the one-year stress, HY wins clearly: 0.254 per unit of stress against World's 0.065 and Oslo's
    negative excess. World unhedged sits 2.8% above its pre-alert (URTH 192.1 USD): below it its Base beats the HY market's
    7.3% before fees, but its stress (R ~24 pp) is about 3 times HY's, so E / R is only ~0.11 there.
  - **Tax (general, taxable accounts):** equity is taxed 37.84% on returns above the skjermingsrente, HY interest at 22%
    (formula in the skill). Tax does not change this baseline.
  - **Long horizons:** on mid-cycle returns equities beat HY (Oslo 8.9%, World 8.2% against the HY market's 6.3% before fees);
    Oslo's lead is its cash yield, and both assume ~9–10% on retained earnings. The Bear window is −0.5% a year for World in NOK
    and −5.2% for Oslo (HY 6.0%). The entry price decides the first three years; the horizon decides whether a one-year
    drawdown matters. The allocation is not set here.
  - **The HY trigger and the equity trigger together:** if Nordic spreads tighten and the HY reference falls to 0.196, the
    equity triggers move up to −9.2% (World, URTH 179.4 USD ≈ 1,750 NOK; fwd P/E 15.2) and −23.2% (Oslo ≈ 1,591; fwd P/E 9.3);
    at 0.17 to −7.3% (183.1 USD ≈ 1,787 NOK) and −21.0% (≈ 1,639). For World to qualify at today's price on HY alone, the HY
    reference would have to fall to 0.065. In practice the switch comes from equity prices falling, or from equity falling
    while HY spreads tighten.

## Signposts and monitoring

| Signpost | Threshold (Bear / Bull) | Now (27 Nov) | Direction |
|---|---|---|---|
| OSEBX level (trigger) | ≤ 1,483 (trigger 1) / ≥ 2,250 | 2,073.15; high 2,144.97 (30 Oct) | up (+1.7% since 20 Nov) |
| MSCI Norway P/BV | < 1.9 (de-rating under way) / > 2.5 (**valuation warning**, not Bull) | 2.46 (30 Oct); ≈ 2.38 (27 Nov) | flat |
| MSCI World forward P/E | < 15.5 / > 19.5 | 17.38 (30 Oct); ≈ 16.8 (27 Nov) | up from 15.9 (20 Nov) |
| URTH (World trigger, USD) | ≤ 170.8 (trigger 1); pre-alert 192.1 / ≥ 215 | 197.66 (1,927.5 NOK); high 211.51 (13 Aug) | **pre-alert no longer crossed**; −6.5% from the high |
| S&P 500 | correction −10% / new high | 7,297.49; −6.7% from 7,818.93 (6 Oct) | out of correction (−11.6% on 20 Nov) |
| VIX and term structure | > 30 for a week / < 18 | 23.8 (VIX3M 23.8, VIX6M 25.0: flat) | down from 35.9 (20 Nov) |
| SPY odds of ≤ −20% by Dec-27 | > 20% / < 8% | 11% (14% on 20 Nov) | down |
| S&P 500 CY27 EPS growth consensus | < +8% / ≥ +15% held | +16.4% (FactSet 20 Nov; next 4 Dec) | flat |
| Oslo CY27 consensus EPS (sample) | −10% / +10% vs this run | +2.3% since 6 Nov (Equinor CY27 $4.91, +5.4%) | up |
| Brent front month | < $70 / > $95 | 95.44 (27 Nov) | up from 92.6 (20 Nov) |
| TTF (Cal-28 strip; front month) | Cal-28 < €30 / front > €110 for two weeks | Cal-28 37.36; front 83.2 (27 Nov) | front down from 88.5 (20 Nov) |
| US HY OAS | > 4.5% / < 3.0% | 3.77% (26 Nov); 3.52% (19 Nov) | wider |
| US 10-year vs World forward E/P | gap < 0 / > 1.5 pp | +1.1 pp (5.96% − 4.85%) | narrower (equities dearer) |
| USD/NOK | > 10.5 / < 9.2 | 9.75 (Norges Bank 9.7518) | flat |
| I-44 (Norges Bank) | > 117 / < 107 | 110.74 | flat |
| Nordic HY spread | > 550 bp / < 400 bp | 490 bp (end-Oct, HY BBB; November anchor ~4 Dec) | — |
| AI + companies EPS vs the AI BBB Base (World block) | < 0.85 / > 1.05 of CY27 by 2028 | 0.88 (2028) | flat |

- **Crossed:** none. The World pre-alert, crossed on 20 Nov, is no longer crossed. The 20 Nov multiple call's reversal
  signpost (VIX < 25) was hit.
- **Not crossed:** the options-odds trigger (11% < 20%); MSCI World forward P/E is inside 15.5–19.5; USD/NOK flat since 20 Nov.

**Before the next update:** OPEC+ (29 Nov); MSCI November month-end fundamentals (30 Nov); Norges Bank FX purchases for
December (30 Nov); FactSet Earnings Insight (4 Dec); Nordic HY November anchor (~4 Dec); US FY27 stopgap (11 Dec); Micron
FQ1-27 (16 Dec); Norges Bank MPR 4/26 (17 Dec; new I-44 projection); the new US Congress (3 Jan 2027); Equinor Q4 (~4 Feb 2027).
Refresh the OBX ETF look-through weights (still 9 Oct) and the linkage tables after the November month-end.

## Change log

- **28 Nov 2026 — weekly update (skill 2026-11-28.1, method change), Base changed:** Oslo energy block split into oil and gas
  (TTF path of the oil BBB; g 0.285, B_cons 77.2, G_cons 54.8); Oslo consensus refreshed (+2.3%); Oslo Base 4.0 → **2.1%**
  (split −1.8 pp), triggers 1,559 / 1,647 / 1,853 → 1,483 / 1,594 / 1,799, exit P/B 1.78 → 1.71. World at the 27 Nov close Base
  8.2 → **6.3%**, E / R 0.137 → 0.065, pre-alert no longer crossed; HY 28 Nov NIBOR path; multiple watch closed (miss).
- **20 Nov 2026 — leading-view note after the AI sell-off (skill 2026-11-18.1), Base changed:** World Base 6.6 → 8.2%, E / R
  0.065 → 0.137, pre-alert crossed; Oslo 2.6 → 4.0% (price and krone); triggers re-solved.
- **18 Nov 2026 — leading-view note (skill 2026-11-18.1, method change), kept unchanged:** Oslo re-run at 3.2%, below the 1 pp
  minimum; SPY options odds added.

## Appendix: raw values and sources

### Prints (Yahoo, close 27 Nov 2026 unless stated) `[F]`

| Item | Value |
|---|---|
| OSEBX.OL / OBX.OL / URTH / ACWI / ^GSPC / IXC / SPY / RSP / NORW | 2,073.15 / 1,987.21 / 197.66 / 150.58 / 7,297.49 / 56.26 / 728.32 / 218.38 / 35.06 |
| 20 Nov closes: OSEBX / URTH / ^GSPC / NVDA | 2,037.68 / 187.43 / 6,910.39 / 125.53 |
| Month-end 30 Oct: OSEBX / URTH / ^GSPC / IXC | 2,144.97 / 204.64 / 7,580.07 / 64.19 |
| ^VIX / ^VIX3M / ^VIX6M / ^SOX / ^IXIC | 23.81 / 23.82 / 25.02 / 9,186.71 / 24,129.50 |
| BZ=F (front G27) / TTF=F (front) | 95.44 / 83.20 EUR/MWh |
| 2026 quarterly averages of daily closes: BZ=F / TTF=F | 78.77 / 96.94 / 91.50 / 102.06 (Q4 to 27 Nov) · 40.38 / 45.77 / 63.83 / 87.15 (Q4 to 27 Nov) |
| NOK=X / EURNOK=X / EURUSD=X | 9.7562 / 10.7021 / 1.09721 |
| Norges Bank fixings 27 Nov | USD/NOK 9.7518 · EUR/NOK 10.685 · I-44 110.74 (20 Nov: 9.7525 / 10.718 / 110.74) |
| FRED | DGS10 4.85% (25 Nov) · BAMLH0A0HYM2 3.77% (26 Nov; 3.76% 20 Nov, 3.52% 19 Nov) |
| Norges Bank | 10-year 4.165% (26 Nov) · FCI −1.68 (26 Nov) |
| Company names (USD) | MSFT 492.85 · GOOGL 274.96 · GOOG 272.44 · NVDA 150.49 · AMZN 254.12 · MU 646.95 |
| AI layer names (USD; SAP in EUR) | META 628.96 · ORCL 107.13 · AMD 424.54 · AVGO 312.34 · MRVL 140.54 · ASML 1,325.82 (ADR) · AMAT 322.04 · LRCX 192.69 · ANET 174.73 · VRT 178.71 · ETN 325.92 · NOW 92.80 · CRM 198.21 · ADBE 234.79 · PLTR 172.17 · SAP 195.64 EUR · INTU 271.94 · SNOW 276.29 · DDOG 165.75 |

**URTH holdings, 4 Nov 2026** (iShares CSV; 1,250 equity rows, weights summing to 99.92%, normalised; matched on ticker and
country) `[F]`: NVDA 5.06 · MSFT 4.31 · AMZN 2.83 · GOOGL 1.86 · AVGO 1.62 · META 1.52 · GOOG 1.47 · MU 0.99 · AMD 0.88 · ASML
0.64 · PLTR 0.41 · AMAT 0.32 · LRCX 0.30 · SAP 0.27 · ORCL 0.24 · ANET 0.21 · CRM 0.20 · MRVL 0.15 · ETN 0.15 · NOW 0.12 · ADBE
0.11 · INTU 0.11 · SNOW 0.10 · VRT 0.08 · DDOG 0.07. Energy 4.15%; information technology 29.06%; top 10 26.77%. Repriced to
27 Nov by each name's move against URTH's since 4 Nov. CY27 EPS of the layer names: AI BBB Update 6 (1 Nov, calendarised).
Company consensus CY27: Microsoft 22.11, Alphabet 14.91, NVIDIA 15.21, Amazon 10.66, Micron 191.80.

### Bottom-up valuation of the Oslo sample (Yahoo quoteSummary, close 27 Nov 2026) `[F]`

| Name | OBX wt % (repriced) | P/B | P/E trailing / fwd | ROE (Yahoo) | Fwd div. yield (latest declared, annualised) | Payout ratio, trailing (Yahoo) |
|---|---|---|---|---|---|---|
| Equinor | 14.6 | 2.14 | 8.1 / 8.3 | 27.6% | 4.01% | 31% |
| DNB | 11.2 | 1.79 | 12.0 / 11.4 | 14.4% | 5.51% | 66% |
| Kongsberg | 8.8 | **23.56** | 54.2 / 31.1 | 32.7% | 0.62% | 33% |
| Mowi | 5.7 | 2.61 | 14.9 / 14.8 | 16.9% | 3.68% | 49% |
| Norsk Hydro | 5.6 | 1.23 | 10.1 / 9.0 | 12.0% | 4.50% | 46% |
| Aker BP | 5.4 | 1.72 | 9.5 / 9.9 | 17.7% | 7.92% | 77% |
| Storebrand | 5.2 | 2.57 | 19.2 / 14.8 | 13.7% | 2.69% | 52% |
| Telenor | 5.0 | 2.56 | 7.9 / 14.6 | 32.9% | 7.23% | 57% |
| Subsea7 | 4.4 | 2.37 | 14.6 / 12.4 | 16.2% | 5.66% | **79%** |
| Orkla | 4.0 | 2.43 | 16.2 / 15.5 | 14.7% | 3.80% | 61% |
| Yara | 3.9 | 1.13 | 7.2 / 9.7 | 15.9% | 5.70% | 40% |
| Gjensidige | 2.8 | 6.30 | 20.7 / 16.3 | 27.2% | 3.50% | 72% |
| Frontline | 2.2 | 3.67 | 5.2 / 6.1 | 77.9% | **19.83%** | 57% |
| Vår Energi | 1.2 | 7.65 (Yahoo 74.6: book in USD) | 7.8 / 7.6 | 112% | 12.43% | 86% |

| Weighting | P/B | P/E trailing / fwd | ROE trailing / fwd | Fwd div. yield | Dividend run rate ÷ trailing EPS |
|---|---|---|---|---|---|
| OBX sample weights, repriced (model) | **2.26** | 11.27 / 11.46 | **20.0%** / 19.7% | 4.94% | 56% |
| MSCI Norway top-10 weights (30 Oct) | 2.17 | 10.75 / 11.06 | 20.2% / 19.6% | 4.95% | 53% |
| Market cap (14 names) | 2.35 | 10.44 / 10.68 | 22.5% / 22.0% | 5.23% | 55% |
| Without Frontline | 2.23 | 11.65 / 11.75 | 19.2% / 19.0% | 4.53% | 53% |
| Without Kongsberg | 2.03 | 10.26 / 10.63 | 19.8% / 19.1% | 5.47% | 56% |
| Without Kongsberg, Gjensidige, Vår | 1.95 | 10.11 / 10.56 | 19.3% / 18.5% | 5.43% | 55% |

Aggregates are harmonic: P/B = Σw ÷ Σ(w / P/B); ROE = earnings ÷ book; yields are weight-averaged. MSCI Norway top-10 weights
on 30 Oct: Equinor 21.62, DNB 18.71, Kongsberg 10.92, Aker BP 9.11, Mowi 6.96, Hydro 6.25, Telenor 5.96, Orkla 5.14, Yara 4.61,
Vår 4.07.

### Constituent consensus (Yahoo `earningsTrend`, 28 Nov 2026) `[F]`

| Ticker | Price NOK (27 Nov) | EPS CY26 | EPS CY27 | Ccy | Analysts (CY27) | Fwd div. yield | CY27 vs 6 Nov | Gas share of CY27 earnings `[A]` |
|---|---|---|---|---|---|---|---|---|
| EQNR | 379.9 | 5.957 | 4.907 | USD | 19 | 4.01% | +5.4% | 0.44 |
| AKRBP | 310.5 | 4.258 | 3.337 | USD | 16 | 7.92% | −1.3% | 0.12 |
| VAR | 44.01 | 0.749 | 0.620 | USD | 13 | 12.43% | +2.0% | 0.40 |
| SUBC | 344.8 | 2.858 | 2.971 | USD | 14 | 5.66% | +10.4% | — |
| FRO | 469.0 | 13.533 | 8.205 | USD | 4 | 19.83% | +12.3% | — |
| DNB | 326.4 | 26.66 | 28.75 | NOK | 16 | 5.51% | +1.1% | — |
| STB | 201.0 | 11.39 | 13.59 | NOK | 8 | 2.69% | +0.5% | — |
| GJF | 285.6 | 15.60 | 17.51 | NOK | 13 | 3.50% | +0.2% | — |
| KOG | 356.3 | 7.298 | 11.441 | NOK | 10 | 0.62% | +0.2% | — |
| NHY | 66.62 | 8.241 | 7.421 | NOK | 11 | 4.50% | −1.8% | — |
| MOWI | 228.0 | 1.192 | 1.461 | EUR | 11 | 3.68% | +1.6% | — |
| TEL | 134.2 | 11.29 | 9.172 | NOK | 14 | 7.23% | −0.2% | — |
| YAR | 385.7 | 48.03 | 39.65 | NOK (Yahoo labels USD) | 18 | 5.70% | −2.1% | — |
| ORK | 105.4 | 6.824 | 6.790 | NOK | 8 | 3.80% | −1.0% | — |

- Checks: Yara's EPS is in NOK (P/E 9.7 against the quote's forward P/E 9.7) although Yahoo now labels it USD. USD EPS converted
  at 9.7518, EUR at 10.685 (Norges Bank, 27 Nov). Vår's consensus may not yet hold the COP Norway deal (agreed 23 Nov) `[?]`.
  The OBX ETF look-through (Yahoo) still shows the 9 Oct weights and sectors (energy 33.0, financials 20.3).

### Sources

| # | Source | Content | Observed / published |
|---|---|---|---|
| S1 | Yahoo Finance chart API (daily) | OSEBX, URTH, ACWI, ^GSPC, IXC, SPY, VIX family, BZ=F, TTF=F, FX, block names; month-end series Jan 2013–Oct 2026 (6 Nov fetch); 2026 daily BZ=F and TTF=F | 28 Nov 2026 (closes 27 Nov) |
| S2 | Yahoo quote / quoteSummary API (crumb) | Constituent prices, consensus EPS (28 Nov), P/B, ROE, yields; ETF look-through (9 Oct) | 28 Nov 2026 |
| S3 | [MSCI Norway Index](https://www.msci.com/indexes/index/957800/msci-norway-index) | Div. yield 4.54%, P/E 13.85, fwd 12.51, P/BV 2.46; top-10 weights | 30 Oct 2026 (read 6 Nov) |
| S4 | [MSCI World Index](https://www.msci.com/indexes/index/990100/msci-world-index) | Div. yield 1.54%, P/E 22.29, fwd 17.38, P/BV 4.06; top 10 | 30 Oct 2026 (read 6 Nov) |
| S5 | [FactSet Earnings Insight](https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_112026.pdf) | S&P 500 fwd P/E 17.1 (5-y 19.8, 10-y 19.1), trailing 22.9; CY26 +33.7%, CY27 +16.4% (revenue +10.0%); Q3 +32.9%; target 9,099.54; no edition on 27 Nov, next 4 Dec | 20 Nov 2026 (data 19 Nov) |
| S6 | FRED `DGS10`, `BAMLH0A0HYM2`, `DCOILBRENTEU` | US 10-y 4.85% (25 Nov), US HY OAS 3.77% (26 Nov); Dated Brent month-ends (data note) | 28 Nov 2026 |
| S7 | Norges Bank API `ANN_FX_SPU` | FX purchases for the government NOK 300m/day in Nov (Sep and Oct also 300); net 176m/day | 30 Oct 2026 |
| S8 | [Nordnet blog, "Hva er pris/bok på Oslo Børs nå og historisk?"](https://www.nordnet.no/blogg/hva-er-pris-bok-pa-oslo-bors-na-og-historisk) | OSEBX (67 names), Bloomberg, 13 years: P/B 1.5 cheap, 2.1 expensive; buying at 2.4–2.7 has often been followed by losses | 4 Apr 2023 — old, rule of thumb `[E]` |
| S9 | [Affärsvärlden](https://www.affarsvarlden.se/artikel/genomgang-sa-dyr-och-billig-ar-stockholmsborsen-jamfort-med-andra-marknader) | Norway ~P/E 13.5 over the last 10 years | c. 2023, undated `[E]` |
| S10 | MSCI Norway factsheets (search summary) | 30 Apr: P/BV 2.24, fwd P/E 12.84; 30 Jun: P/BV 2.11, fwd 10.53 | Apr / Jun 2026 `[E]` |
| S11 | `docs/oil-market-bbb.md` (28 Nov, skill 2026-11-26.1: Brent and TTF paths), `docs/hy-market-bbb.md` (28 Nov, 2026-11-18.2), `docs/ai-market-bbb.md` (18 Nov rows; 20 Nov note), `docs/msft-analysis.md` v3.3, `docs/googl-analysis.md` v2.3, `docs/nvda-analysis.md` v2.1, `docs/amzn-analysis.md` v2.1, `docs/mu-analysis.md` v4.1, `docs/var-analysis.md` (Vår gas mix) | Upstream paths, the HY market reference and the company blocks | 18–28 Nov 2026 |
| S12 | Norges Bank API (`data.norges-bank.no/api`) | `EXR` daily fixings USD, EUR, I-44 (to 27 Nov); `GOVT_GENERIC_RATES` 10Y 4.165 (26 Nov); `FINANCIAL_INDICATORS` FCI −1.68 (26 Nov) | 28 Nov 2026 |
| S13 | [Norges Bank MPR 3/26 dataset](https://www.norges-bank.no/contentassets/1462461ecf6a423eb7bc3e89c1cb0d2b/data-mpr-3-26.xlsx) | Data D Table 3: I-44 119.6 / 112.3 / 110.0 / 110.0 / 110.0 (2025–29); Data E quarterly I-44 110 from Q4-26 | 24 Sep 2026 |
| S14 | iShares URTH holdings CSV | MSCI World weights of the block names, energy and sector weights | 4 Nov 2026 |
| S15 | SPY option chains (Yahoo, via `oil-market-bbb/references/futures.py`) | Jun-27, Dec-27, Dec-28 smiles | 27 Nov 2026 close |

- **Scripts** (scratchpad copies run with `py -I`; copied to `references/`, README section 28 Nov): `recent.py` →
  `dl2/recent_1127.json`; `ttfq.py`; `valq.py` → `data/val.json`; `bottomup3.py`; `valagg2.py`; `osl5.py` (Oslo; `OILONLY`
  switch); `mk4.py` → `world4.py` (World; imports `idxai3.py`, needs `dl2/urth_ai_nov.json`, `recent_1105.json`,
  `recent_1127.json`); `spy2.py`; `combo.py`. Linkage: `corr3.py`, `i44b.py`, `i44c.py`, `fetchlong.py` (6 Nov).
- **Not found `[?]`:** a long series of Oslo forward P/E or P/B (the historical anchors are secondary); MSCI World forward P/E
  10-year average (≈ 16.5–17 is an assumption); free-float weights below the OBX top 10, and a fresh OBX ETF look-through
  (still 9 Oct); a P/B history for MSCI World; reported gas shares of Equinor's and Vår's earnings (assumed); the CY27 consensus
  revision of World energy (its P/E is scaled by price only); a TTF–NOK or TTF–OSEBX correlation.
- **Quality notes:** URTH is a total-return proxy after its 0.24% fee and withholding tax. OSEBX starts Mar 2013 on Yahoo. The
  27 Nov US session was a half-day after Thanksgiving. Correlations of monthly returns say nothing about the level of earnings;
  the oil and gas link to the 3-year return runs through the energy earnings share.
