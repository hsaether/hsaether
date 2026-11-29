# Nordic HY funds — 29 November 2026

**Status:** Final (data provisional where marked) · fund-mode run of all five HY funds and the reference fund · skills `hy-market-bbb` **2026-11-28.1** (fund mode, with the fund-implied spread check), `iaf-valuation` **2026-11-27.1** (time grid only) · inputs read: **`docs/hy-market-bbb.md` of 28 Nov** (Interface and latest change-log entry) and **`docs/hy-issuers.md` of 28 Nov** (fund read-out, Norse valuation, Heimdal's November gap) · fund data: Nordnet NAVs and returns of **26 Nov**, October reports, Fondsfinans 31 Oct and Heimdal 30 Oct holdings · **stale after 5 Dec 2026** (Heimdal's November reports and the November anchor spread, ~4 Dec) · over target (877 lines, ceiling 1,000): six funds plus the new spread and beta tests.

## Summary

| Fund | Verdict (9 Nov → 29 Nov) | E / R (% of 0.254) | What drives it |
|---|---|---|---|
| Fondsfinans Kreditt B | Attractive → **Attractive** | **0.536 (211%)** | Smallest stress loss (R 4.95); named loss 0.09; November +0.43% to 26 Nov, close to carry |
| Fondsfinans High Yield B | Attractive → **Attractive** | **0.493 (194%)** | Granular book, 3.8% of NAV at risk; November +0.26%, ~0.4 pp below carry (the market move) |
| Sissener Corporate Bond R | Attractive → **Attractive** | **0.354 (140%)** | Named loss 1.11 on seven bonds; November +0.40%; the Q4 widening is earned back in 2027 |
| Heimdal Høyrente Pluss B | Attractive → **Attractive** | **0.284 (112%)** at spread beta 1.2 (0.319 at 1.0) | Norse costs 1.8 pp from par (1.0 in the NAV, 0.8 still to come); stub −1.1%; Marginal from beta ~1.4 |
| **Heimdal Høyrente N** | Attractive → **Attractive, on the line** | **0.270 (106%)** at spread beta 1.2 (0.304 at 1.0) | Stub −0.7% (Norse, a book-wide November fall); higher carry from wider spreads; Marginal from beta ~1.3 |
| *Arctic Return L (reference)* | Not graded | *0.107 (42%)* | NIBOR + 0.15 pp; flat through November (+0.40%) |

- **Market spread, fund-implied (new rule):** the three quality funds agree that the Nordic market
  widened **~+20 bp in November to 26 Nov** (range +7 to +34 bp, by fund and rate reading). The
  **stub spread is 510 bp** (490 at 30 Oct). That is below the 50 bp minimum change, so Base 2027
  stays at 490 and the paths earn the 20 bp back as MTM in 2027.
- **Heimdal's spread beta: 1.2 judged** (range 1.1–1.5) on four and a half years of monthly
  returns, the down months and March 2020. One month (November) alone would say 2–3.
- **What changed since 9 Nov:** each fund's realised November and the Norse mark enter the stub;
  the 20 bp pull-back adds 0.3–0.5 pp to every 2027 path; Base NIBOR 2028–29 is +0.10 / +0.45 pp
  (total returns up; excess and E / R not moved by it); Heimdal's carry starts from its 26 Nov NOK
  yield estimate (20 Nov yields less Norse and the 23–24 Nov recovery, averaged with the 30 Oct
  yield plus the implied November move); Heimdal's R rises with beta 1.2.
- **What could flip a verdict:** HH N falls to Marginal at beta ≥ 1.3, with HX at YTM, if the
  November own-book widening is not earned as carry, with the 2027 allowance, or with the named PDs
  doubled. HH+ needs beta ≥ 1.4, or the named PDs doubled. The Fondsfinans and Sissener verdicts
  hold in every sensitivity.

## How to read this

- **The decision rule** (skill, Standing parameters) judges yield against risk:
  - **E** = Base excess return over 3M NIBOR, window average (stub Q4-26 + 2027–29, 3.25 years),
    after fees and credit loss. The Base NIBOR window is **4.56%**.
  - **R** = stress loss = Base 2027 return − Bear 2027 return, in pp.
  - **Market reference** = the Nordic HY index's E / R after a typical 0.6% fee: 2.15 ÷ 8.47 =
    **0.254** (0.216 with Bear read as a shock).
  - **Attractive:** E / R ≥ 0.254 and E ≥ 1.0 pp. **Marginal:** E / R 0.191–0.254 (75–100%), or E
    0.5–1.0 pp. **Unattractive:** below that. "On the line" marks a fund within ~0.02 of 0.254.
  - **Step-up over the reference fund** = (E_fund − E_Arctic) ÷ (R_fund − R_Arctic). The market's
    step-up is (2.15 − 0.15) ÷ (8.47 − 1.41) = **0.283**.
- **The stub** is each fund's realised October and November (to 26 Nov), carry for 27 Nov–31 Dec at
  today's yield and, for Heimdal, the rest of the Norse mark. It carries no named loss (35 days pro
  rata would lower E by 0.01–0.06 pp).
- **NAV per unit** (Nordnet, 26 Nov) is shown next to each verdict; a fund has no hurdle price.
- **Tags:** `[F]` fact · `[E]` external or secondary · `[A]` own assumption · `[?]` unknown.

| Short | Meaning |
|---|---|
| FF, FF HY | Fondsfinans High Yield (class B) |
| FFK | Fondsfinans Kreditt (class B) |
| SIS | Sissener Corporate Bond (class NOK-R) |
| HH, HH N | Heimdal Høyrente (class N) |
| HH+, Pluss | Heimdal Høyrente Pluss (class B) |
| Arctic L | Arctic Return, class L: the reference fund |
| β | Spread beta: the fund's spread move ÷ the market's |
| PD | One-year default probability |
| Loss if default | (price − recovery) ÷ price + half a year of the bond's yield, % of today's value |
| q | Quality factor (fund default risk ÷ that of its sector mix); used only for the Bear catalyst loss |
| MTM / YTM | Mark-to-market / yield to maturity |
| SSSN | HX's 7% super senior bonds 2028 |
| pp / bp | Percentage point / basis point (0.01 pp) |

## Metadata

- **Analysis date:** Sun 29 Nov 2026 (Europe/Oslo). Last full run before this: 9 Nov (October
  reports). Cut-off: NAVs 26 Nov (27 Nov not yet published); rates 25–26 Nov; FRED to 26 Nov.
- **HY Market BBB used:** 28 Nov (Final). NIBOR Base 4.80 (stub) / 4.79 / 4.49 / 4.31; Bear 4.21 /
  3.55 / 3.50; Bull 4.65 / 4.15 / 3.65. Spread averages Base 490 / 490 / 495 (year-end 490 / 495 /
  500), Bear 680 / 720 / 570 (850 / 650 / 520), Bull 440 / 400 / 410 (390 / 400 / 420). FTD 3.0 /
  3.5 / 3.5%, LGD 55%. Market window 7.3%, reference 0.254. Watch call "wider ~+50 bp" at 50%.
- **Issuer inputs:** `docs/hy-issuers.md` 28 Nov: Norse In restructuring (mark 50, our recovery 10,
  range 0–25); named 2027 Base / Bear HH 2.14 / 5.30, HH+ 2.14 / 5.31, SIS 1.11 / 2.85, FF 0.34 /
  0.90, FFK 0.09 / 0.30; Heimdal weights from the 30 Oct holdings pages.
- **November reports are not out** (Heimdal ~4 Dec, Sissener and Fondsfinans ~8 Dec `[?]`); no
  manager post on Nordnet after Heimdal's Norse post of 27 Nov.
- **Class figures:** monthly reports quote class A (except Sissener). Heimdal N and Pluss B = A +
  0.15 pp; Fondsfinans B = A + 0.04 pp. **Heimdal's forum yields are read as class N/B** `[A]`:
  the 28 Oct post (9.77%) sat 0.17 pp above the 30 Oct report's class A NOK yield (9.60%) at the
  same NAV.
- **Oldest inputs:** Sissener holdings beyond the top 10 (~30 Sep); Shearwater, Tullow, W&T and
  Viaplay prices (stale, end-2025 to Feb 2026); Arctic holdings 30 Jun.
- **Method in short `[A]`** (skill fund mode F2–F7, F10):
  - **Credit loss** only on named at-risk bonds (watchlist Watch or worse), one price, PD and
    recovery per bond in every fund; 2027 full PD, 2028 half, 2029 none. Performing bonds: zero in
    Base. Residual for unseen defaults from the manager's record: 0 / half / full in 2027–29.
  - **Restructurings in progress** (HX old loan, Booster, Jøtul, Norse) are valued on their own.
  - **Carry** = NIBOR + the fund's carry spread at the stub, moved with the market path × β;
    MTM = credit duration × β × the change in the year-end spread, from the 510 bp stub level.
  - **Bear:** named bonds at Bear PD and recovery, restructurings at Bear, plus a catalyst loss on
    the performing book (q × (Bear − Base sector default rate) × Bear LGD).
  - **How the paths are built:** the 9 Nov paths plus the change in each component (stub start,
    NIBOR, carry, named loss, restructurings, β). On the 9 Nov inputs the component build
    reproduces the 9 Nov 2027 values to 0.01 pp.

## Fund-implied spread check (skill Leading view; returns to 26 Nov)

**Residual** = return − carry (yield after fee × days ÷ 365) − rate effect − named marks; **implied
spread move = −residual ÷ credit duration**. The rate effect is shown on two readings, because the
funds' fixed coupons sit mostly in USD and EUR bonds: **(a) the skill rule, the NOK 2-year rate**
(government 2Y zero as the swap proxy: −10 bp in the week, −27 bp in the month and month to date,
0 over 3 months) and **(b) a currency mix** of 60% USD, 25% EUR, 15% NOK 2-year rates `[A]` (−13 /
−8 / 0 / +32 bp). Kreditt's move is divided by its beta 0.85 to read the market.

| Fund (yield after fee; credit / rate duration) | Return 1w / 1m / Nov / 3m (%) | Named marks in November | Implied move, Nov to 26 Nov: (a) / (b) | 1m: (a) / (b) | 3m: (a) / (b) | Reading |
|---|---|---|---|---|---|---|
| FFK B (7.84%; 2.0 / 0.9) | +0.01 / +0.44 / +0.43 / +0.96 | none | +23 / +9 bp | +27 / +18 | +54 / +37 | Market |
| SIS R (~7.2%; 1.9 / 1.2) | +0.24 / +0.56 / +0.40 / +0.91 | none (Oct: Intrum, Hofseth ~−0.4 in the 3m) | +23 / +7 bp | +19 / +8 | +24 / +4 | Market |
| FF HY B (8.84%; 2.1 / 1.2) | +0.16 / +0.47 / +0.26 / +0.93 | none | +34 / +19 bp | +29 / +18 | +52 / +33 | Market |
| HH N (9.75%; 2.17 / 1.13) | −0.22 / −1.31 / −0.93 / −2.32 | Norse bond −0.35, shares ~−0.15 (1m also the 27 Oct marks −0.62, swing +0.13) | +67 / +53 bp | +67 / +57 | ~+140 `[?]` | Own book: ~+40 bp beyond the market |
| HH+ B (10.43%; 2.14 / 1.19) | −0.96 / −1.65 / −1.20 / −2.09 | Norse bond −1.00 (1m also 27 Oct marks −0.47, swing −0.10) | +60 / +46 bp | +60 / +50 | ~+130 `[?]` | Own book: ~+30 bp beyond the market |
| *Arctic L (5.0% after fee; 1.3 / 0.24)* | +0.10 / +0.47 / +0.40 / +1.07 | none | ~0 bp | — | — | IG flat |

- **Market move:** the three quality funds agree within ±15 bp on each reading: +23 to +34 bp (a)
  and +7 to +19 bp (b). **Central +20 bp in November → stub spread 510 bp** (range 500–520) `[A]`.
  The last week adds ~+5–15 bp (16–20 Nov sell-off, partly back on 23–24 Nov).
- **Global context `[F]`** (FRED, 30 Oct → 26 Nov): Euro HY OAS 3.59 → 3.59%; US CCC OAS 13.27 →
  14.17% (+90 bp), most of it 16–25 Nov.
- **Heimdal's own book** widened ~+30–40 bp beyond the market after Norse, timed with the global CCC
  sell-off (`docs/hy-issuers.md`: −0.92 / −0.73 pp unexplained, no named default other than Norse).
  The 3-month figures also carry September and October marks (HX, Intrum, Borr) that are only
  partly named `[?]`.
- **The "wider" watch call in `docs/hy-market-bbb.md`:** it now has **two families**: L2 (global
  OAS plus this Nordic fund-implied reading) and L4 (~13 distress issuers in November). The Nordic
  reading confirms the direction but not the size: +20 bp, not +50, and below the 50 bp minimum
  change. So it moves only the stub spread used here, not Base 2027 (a call for the market file).
- **Rate reading:** the skill's NOK rule gives a larger rate gain in November and so a wider
  implied move; the currency mix gives a smaller one. Over 3 months the NOK reading matches the
  anchor's own move better (~+60–80 bp since end-September). The midpoint is used `[A]`.

## Heimdal's spread beta (test asked by `docs/hy-issuers.md`)

| Evidence | HH against the peers | Reading |
|---|---|---|
| Monthly returns, Apr 2022–Nov 2026 (56 months; HH class A from Heimdal's daily NAV, FF HY A and SIS R from Yahoo) | Slope 1.19 on FF HY, 1.19 on the FF / SIS average, 0.82 on SIS alone | Includes the named marks; credit durations are equal (2.17 vs 2.1), so return beta ≈ spread beta |
| Before / after the Nov 2025 mandate change | 1.12 (43 months) / 1.42–1.92 (13 months) | The last 13 months carry Intrum, HX, Borr and Norse marks, which the named loss charges separately |
| The 13 down months (peers ≥ 0.3 pp below their mean) | 1.33× the peers; ~1.2× without the Oct–Nov 2026 named marks | Downside beta |
| March 2020 | HH −17.9% vs SIS −11.7% (1.5×), Arctic −3.5%; HH recovered by June (+9.0% in 2020) | A mainly Norwegian book before the mandate change |
| November 2026 | Own book ~+30–40 bp beyond the market's +20 (2–3×) | One month, timed with US CCC +90 bp |

- **Decision: β = 1.2 for HH N and HH+** (range 1.1–1.5) `[A]`. The long sample and the down
  months without named marks agree on ~1.2; March 2020 points higher (1.5) but on a different book;
  one month at 2–3 is weak evidence and partly reversed on 23–24 Nov. HH+ has no record before Oct
  2025, so it takes HH's beta (same team, style and names).
- **Verdict at β 1.0 and 1.2:**

| Fund | β | E | R | E / R (% of 0.254) | Verdict | Marginal from |
|---|---|---|---|---|---|---|
| HH N | 1.0 | 2.99 | 9.82 | 0.304 (120%) | Attractive | — |
| HH N | **1.2 (judged)** | **2.97** | **11.00** | **0.270 (106%)** | **Attractive, on the line** | **β ≈ 1.3** (1.4: 0.242) |
| HH+ B | 1.0 | 3.18 | 9.97 | 0.319 (126%) | Attractive | — |
| HH+ B | **1.2 (judged)** | **3.16** | **11.13** | **0.284 (112%)** | **Attractive** | **β ≈ 1.4** (1.5: 0.243) |

## Comparison (29 Nov run on the 28 Nov HY BBB; Base unless stated; % p.a., NOK, after the class fee)

### Decision

| Fund | NAV per unit, NOK (26 Nov; 1 month) | Base window return | E | R | E / R (% of 0.254) | Verdict |
|---|---|---|---|---|---|---|
| **FFK B** | 12,057.31 (+0.44%) | **7.2** | **2.66** | **4.95** | **0.536 (211%)** | **Attractive** |
| **FF HY B** | 11,441.17 (+0.47%) | **7.9** | **3.32** | **6.74** | **0.493 (194%)** | **Attractive** |
| **SIS NOK-R** | 178.85 (+0.56%) | **6.5** | **1.91** | **5.39** | **0.354 (140%)** | **Attractive** |
| **HH+ B** (β 1.2) | 107.08 (−1.65%) | **7.7** | **3.16** | **11.13** | **0.284 (112%)** | **Attractive** |
| **HH N** (β 1.2) | 121.63 (−1.31%) | **7.5** | **2.97** | **11.00** | **0.270 (106%)** | **Attractive, on the line** |
| *Arctic Return L* | *1,492.32 (+0.47%)* | *4.7* | *0.15* | *1.41* | *0.107 (42%)* | *Reference* |

- **Step-up over Arctic L (market 0.283):** FFK 0.71 · FF 0.59 · SIS 0.44 · HH+ 0.31 · HH N 0.29
  (β 1.0: HH+ 0.35, HH N 0.34). Every fund pays more per unit of extra risk than the index; HH N
  only just.
- **On 2027–29 alone** (without the realised Q4): HH N earns NIBOR + 3.9 pp and HH+ NIBOR + 4.3,
  against FF 3.6, FFK 2.85 and SIS 2.0. The Q4 losses (Norse, the November fall) are realised and
  sit in E once.

### Risk

| Fund | At-risk bonds (% of NAV) | Named loss 2027 Base | Credit loss 2027 Bear (named + restructurings + catalyst) | Bear window / worst year | Single-name stress | Oil exposure |
|---|---|---|---|---|---|---|
| FF HY B | 3.8 | 0.34 | 0.90 + 0 + 1.16 = **2.06** | 7.2 / +2.1 (2027) | ~−1.6 (Bulk Infrastructure or Kistefos) | ~36% |
| FFK B | 1.3 | 0.09 | 0.30 + 0 + 0.62 = **0.92** | 7.2 / +3.1 (2027) | ~−1.3 (Yinson or OKEA) `[A]` | ~32% |
| SIS NOK-R | 14.6 | 1.11 | 2.85 + 0 + 0.67 = **3.52** | 5.5 / +1.2 (2027) | −2.9 (Nynas) | ~40% |
| HH+ B | 30.1 + 1.57 restructurings | 2.14 | 5.31 + 0.43 + 1.18 = **6.92** | 5.7 / −2.5 (2027) | ~−4.2 (Archer, Floatel or Agilyx) | ~31% |
| HH N | 29.6 + 1.30 restructurings | 2.14 | 5.30 + 0.45 + 0.84 = **6.59** | 5.9 / −2.7 (2027) | −4.9 (Flora and Sigma) | ~32% |
| *Arctic L* | 0 | 0 | 0 + 0 + 0.37 = **0.37** | 4.1 / +3.6 (2027) | — | ~1% |

### Profile

| Fund | Style | Yield after fee (date, basis) | Credit / rate duration | Cash (read as) | Quality q | Liquidity |
|---|---|---|---|---|---|---|
| FF HY B | Balanced: selective, with real workouts | 8.84% B (30 Oct; NOK-hedged, each bond capped at 30%); ~9.0% at the stub `[A]` | 2.1 / 1.2 | 7% + liquid bonds → 2% dry powder | 0.80 (rating split) | Daily |
| FFK B | FF HY's team and bonds, higher quality | 7.84% B (30 Oct; capped at 30%) | 2.0 / 0.9 | 11% → 6% dry powder | 0.47 (rating split) | Daily |
| SIS NOK-R | Selective: avoids entering restructurings | 7.7% YTM (30 Oct; NOK class, hedged, before fees); carry spread ~303 bp | ~1.9 / 1.2 | ~10% + IG paper → dry powder | 0.75 (performing HY sleeve) | Daily; swing up to 2% |
| HH+ B | Workout | **~10.55% B** (26 Nov `[A]`: midpoint of 10.41%, the 20 Nov forum yield less Norse and the 23–24 Nov recovery, and 10.66%, the 30 Oct yield plus the implied move); 10.43% on 30 Oct | 2.08 / 1.12 (20 Nov) | ~1% → by design | 1.02 (spread) | Monthly, one month's notice |
| HH N | Workout | **~10.15% N** (26 Nov `[A]`: midpoint of 10.03%, the 20 Nov forum yield less Norse and the recovery, and 10.25%, the 30 Oct yield plus the implied move); 9.75% on 30 Oct | 2.1 / 1.08 (20 Nov) | ~9% "cash and IG" → liquidity buffer | 0.82 (spread) | Daily; swing pricing |
| *Arctic L* | Short-dated IG credit | 5.4% running yield (30 Oct; NOK-hedged); carry spread ~0.74 pp gross `[A]` | 1.3 / 0.24 | FRN-heavy liquidity fund | Internal score 95% IG | Daily |

- **Ranking by reward per unit of risk:** FFK (0.536), FF HY (0.493), SIS (0.354), HH+ (0.284),
  HH N (0.270), *Arctic L (0.107)*. **By expected return:** FF HY 7.9, HH+ 7.7, HH N 7.5, FFK 7.2,
  SIS 6.5, *Arctic 4.7*. **By stress loss, smallest first:** FFK 4.95, SIS 5.39, FF 6.74, HH N
  11.00, HH+ 11.13.
- **Held-to-maturity view:** the window ends at 500 bp, 10 bp below the 510 stub, so ~+0.02 pp a
  year of MTM gain remains in the paths.

## What would change the verdicts

| Fund (E / R) | Sensitivities (E / R; against 0.254 unless stated) |
|---|---|
| **HH N** (0.270, 106%; β 1.2) | **Five put it at Marginal:** named PDs doubled 0.217 (86%); HX at YTM 0.232 (91%); β 1.4 0.242 (95%); November own-book widening not earned as carry (start at the 30 Oct yield + the market's 20 bp) 0.244 (96%); 2027 allowance 0.68 pp 0.251 (99%). Above the line: class A 0.256; residual 0.5 pp 0.268; Norse mark in 2027 instead of the stub 0.270; start at the 20 Nov forum yield less Norse only (read as class A) 0.290; β 1.0 0.304; Bear as a shock 0.227 against 0.216 (105%) |
| **HH+** (0.284, 112%; β 1.2) | Named PDs doubled 0.236 (93%); β 1.5 0.243 (96%). Above the line: β 1.4 0.256; HX at YTM 0.256; 2027 allowance 0.84 pp 0.261; own-book widening not earned 0.265; class A 0.271; residual 0.5 pp 0.282; β 1.0 0.319; Bear as a shock 0.240 against 0.216 (111%) |
| **FF HY** (0.493, 194%) | 2027 allowance 0.66 pp 0.463; no dry powder ~0.48; class A 0.487; named PDs doubled 0.494; residual 0.5 pp 0.504; Bear as a shock 0.394 against 0.216 |
| **SIS** (0.354, 140%) | 2027 allowance 0.62 pp 0.319 (125%); residual 0.5 pp 0.320; named PDs doubled 0.331; Intrum 2028 at 75 (Distressed) ~0.34; Bear as a shock 0.286 against 0.216 |
| **FFK** (0.536, 211%) | Spread beta 1.0 instead of 0.85: ~0.465 (R ~5.74); 2027 allowance 0.39 pp 0.512; class A 0.528; named PDs doubled 0.538; residual 0.5 pp 0.551; Bear as a shock 0.421 against 0.216 |
| *Arctic L* (0.107) | Carry spread 0.5 / 0.9 pp: E −0.08 / 0.31; spread beta 0.40: ~0.08; class A ~0.25; class I ~0.32 |

- **How they are built `[A]`:**
  - **HX at YTM:** 0.47 (HH) / 0.36 (HH+) pp removed from carry instead of 0.02, in every year. The
    February 2027 coupon (cash, tap or PIK) decides the basis.
  - **Named PDs doubled:** each Base PD × 2 (2027, half in 2028); Bear named raised to at least 2.6
    × the Base named loss.
  - **Own-book widening not earned:** Heimdal's start yield = the 30 Oct NOK yield less Norse plus
    the market's 20 bp (HH 9.70%, HH+ 10.18% class A), i.e. the extra ~30–40 bp of November is a
    lasting rise in loss expectations, not carry.
  - **2027 allowance for unseen defaults** (skill F4 item 5) = 0.5 × market Base EL 2027 (1.65%) ×
    q, in 2027 Base and Bear (R does not move). Untested until the default log's "visible at 1 Jan"
    column covers a year or the NT report (Feb 2027).
  - **Bear as a shock:** +420 bp from the stub instead of +340, against the 0.216 reference.
- **Signposts (dated):**
  - **~30 Nov–4 Dec:** Heimdal's re-mark of Norse after the bankruptcy (our 10: HH −0.28, HH+ −0.80
    pp from 50) and the **November reports**: per-name contributions behind the −0.92 / −0.73 pp,
    and the yields.
  - **~4 Dec: the November anchor spread.** Near 510 confirms the stub; ≥ 540 tests the watch call;
    ≤ 470 means the funds' November fall was partly their own.
  - **~8 Dec:** Sissener and Fondsfinans November reports and holdings (Varel's exit, cash).
  - **17 Dec:** Norges Bank MPR 4/26. **28 Dec:** Booster's standstill ends. **31 Dec:** Hofseth's
    first covenant test (27.5%).
  - **12 Jan / Feb 2027:** HX top-up certificate, then the February coupon (HH N 0.270 → 0.232 at
    YTM). **15 Jan:** Borr's coupon. **4 Feb:** Intrum Q4. **Feb 2027:** the NT default report.

## Credit loss, bond by bond

### Bond inputs

From `docs/hy-issuers.md` (28 Nov); the same values in every fund holding the bond. Prices are
dirty and FX-adjusted from the Fondsfinans 31 Oct holdings where published; otherwise marks,
tenders or derived prices, with their age.

| Bond | Status | Price (date; basis) | Yield | PD 2027 Base / Bear | Recovery Base / Bear | Loss if default Base / Bear |
|---|---|---|---|---|---|---|
| Hofseth | Distressed | ~72 dirty, ~70 clean (31 Oct, FF) | ~21.3 | 26.9 / 52.0 | 60 / 45 | 27 / 48 |
| Sigma Holdco (Flora) | Distressed | 79.2 (31 Oct, FF) | 18.2 | 18.0 / 32.5 | 35 / 25 | 65 / 78 |
| Flora Food (opco, secured) | Watch | ~95 (assumed) | ~11 | 6.1 / 15 | 55 / 40 | 48 / 63 |
| Magnolia Bostad | Stressed | 88.0 (31 Oct, FF) | 25.7 | 24.9 / 51.7 | 55 / 40 | 50 / 67 |
| Heimstaden AB 6.75% hybrid | Stressed | 84.7 (31 Oct, FF) | ~14 `[A]` | 9.1 / 13.0 | 25 / 10 | 78 / 95 |
| Shearwater | Stressed | ~86 (Feb 2026; stale) | 18.4 | 16.8 / 30.6 | 55 / 40 | 45 / 63 |
| Tullow | Stressed | ~88 (Feb 2026; stale) | 19.4 | 17.9 / 33.5 | 55 / 40 | 47 / 64 |
| W&T Offshore | Watch | ~92 (end-2025; stale) | 14.6 | 10.0 / 19.5 | 55 / 40 | 48 / 64 |
| Viaplay | Stressed | 89.6 (end-2025; stale) | 16.0 | 11.3 / 19.5 | 35 / 25 | 69 / 80 |
| Foxway | Watch | 93.7 (31 Oct, FF) | 17.9 | 13.7 / 29.2 | 55 / 40 | 50 / 66 |
| Trustly FRN 2030 (senior secured) | Distressed (at the 80 edge) | 79 (~30 Oct, Heimdal mark) | 20.7 | 24.3 / 37.3 | 55 / 40 | 41 / 60 |
| Intrum 8.5% 2030 (HH, HH+) | Distressed | 68.0 (10 Nov tender) | 25.1 | 25.8 / 41.0 | 45 / 30 | 46 / 69 |
| Intrum 7.75% 2028 (SIS) | Stressed | ~84.3 (10 Nov; SEK 2028 tender proxy) | 20.2 | 16.3 / 29.4 | 45 / 30 | 57 / 75 |
| HX 7% super senior 2028 (SSSN) | Stressed | ~84 (30 Oct; derived, 79–88) | 24.6 | 33.1 / 73.0 | 70 / 50 | 29 / 53 |
| Borr 2032/2034 | Watch | ~93 (30 Oct; derived, 91–96) | 12.1 | 7.3 / 12.5 | 55 / 40 | 47 / 63 |
| Convene VRN 2029 | Watch | ~90 (assumed) | ~12 | 7.2 / 15 | 55 / 40 | 45 / 62 |

**Restructurings in progress** (valued on their own; pp of NAV in the fund sections):

| Restructuring | Price | Carry removed | 2027 return on today's value: Base / Bear / Bull |
|---|---|---|---|
| **Norse Atlantic 15% secured 2027** (issuer bankrupt 27 Nov) | 50 (Heimdal mark, 26 Nov NAV); our recovery **10** (0–25) | All (no coupon); the forum yields of 20 Nov still had it at par | Base −80% of today's value, placed in the **stub** (HH −0.28, HH+ −0.80 pp); Bear (recovery 0) a further −0.07 / −0.20 and Bull (25) +0.10 / +0.30 in 2027 |
| HX old 2030 loan (most likely the Senior SSN stub `[A]`) | 12.5 (~27 Oct) | 7% coupon basis: 0.02 pp (0.47 / 0.36 at YTM) | 0 / −40% / +25% |
| Booster Precision (missed interest since 28 May; standstill to 28 Dec) | `[?]` | Small, not removed | 0 / −40% / +25% |
| Jøtul (recapitalised) | `[?]` | Small, not removed | 0 / −40% / +25% |

### Weights by fund (% of NAV; Fondsfinans 31 Oct; Heimdal 30 Oct holdings pages; Sissener 30 Oct top 10, otherwise 30 Sep or earlier)

| Bond | FF HY | FFK | SIS | HH+ | HH |
|---|---|---|---|---|---|
| Hofseth | 0.91 | 0.75 | 2.6 | — | — |
| Sigma Holdco | 0.83 | — | — | 3.0 | 3.7 |
| Flora Food opco | — | — | — | 3.8 | 4.1 |
| Magnolia Bostad | 0.60 | — | — | — | — |
| Heimstaden hybrid | 0.40 | — | — | — | — |
| Shearwater | — | — | 2.24 | 3.8 | 3.3 |
| Tullow | — | — | 1.80 | — | — |
| W&T Offshore | — | — | 2.8 | — | — |
| Viaplay | — | — | ~1.6 `[A]` | 1.6 | 1.3 |
| Foxway | 1.05 | 0.58 | — | 2.9 | 2.5 |
| Trustly | — | — | 1.84 | 3.7 | 3.8 |
| Intrum 2030 notes | — | — | — | 3.1 | 3.0 |
| Intrum 2028 notes | — | — | 1.7 | — | — |
| Borr 2032/2034 | — | — | — | 4.4 | 5.6 |
| HX SSSN | — | — | — | ~0.83 `[A]` | ~1.05 `[A]` |
| Convene | — | — | — | 3.0 | 1.2 |
| **At-risk bonds** | **3.8** | **1.3** | **14.6** | **30.1** | **29.6** |
| Norse (at 50) | — | — | — | 1.00 | 0.35 |
| HX old 2030 loan | — | — | — | 0.27 | 0.35 |
| Booster Precision | — | — | — | 0.20 | 0.30 |
| Jøtul | — | — | — | 0.10 | 0.30 |
| **Restructurings** | — | — | — | **1.57** | **1.30** |

### Credit loss per fund (% of NAV)

| Fund | 2027 Base named | Largest contributions | Residual from 2028 (record) | 2027 Bear: named + restructurings + catalyst |
|---|---|---|---|---|
| FF HY B | **0.34** | Sigma 0.10, Magnolia 0.07, Foxway 0.07, Hofseth 0.07, Heimstaden 0.03 | 0.67 (2.7 years) | 0.90 + 0 + 1.16 = **2.06** |
| FFK B | **0.09** | Hofseth 0.05, Foxway 0.04 | 0.65 (the FF team's record) | 0.30 + 0 + 0.62 = **0.92** |
| SIS NOK-R | **1.11** | Hofseth 0.19, Trustly 0.18, Shearwater 0.17, Intrum 2028 0.16, Tullow 0.15, W&T 0.13, Viaplay 0.12 | 0 (record −0.91; 1.7 years) | 2.85 + 0 + 0.67 = **3.52** |
| HH+ B | **2.14** | Trustly 0.37, Intrum 0.37, Sigma 0.35, Shearwater 0.29, Foxway 0.20, Borr 0.15, Viaplay 0.12, Flora 0.11, Convene 0.10, HX SSSN 0.08 | 0.46 (the HH record, NOK basis) | 5.31 + 0.43 + 1.18 = **6.92** |
| HH N | **2.14** | Sigma 0.43, Trustly 0.38, Intrum 0.36, Shearwater 0.25, Borr 0.19, Foxway 0.17, Flora 0.12, Viaplay 0.10, HX SSSN 0.10, Convene 0.04 | 0.46 (2.75 years, NOK basis) | 5.30 + 0.45 + 0.84 = **6.59** |
| *Arctic L* | 0 | — (no bond below 94 on 30 Jun) | 0.10 (rating PD 0.19% × 55%) | 0 + 0 + 0.37 = **0.37** |

- **Later years:** 2028 = half the 2027 named loss + half the residual; 2029 = the full residual.
- **Price quality:** 52% of SIS's named loss, 24% of HH's and 29% of HH+'s rest on stale or assumed
  prices; FF and FFK none. All Heimdal prices predate the November re-pricing (in the NAV, not yet
  allocated to names; it moves the named loss by < 0.05 pp if it sits in the at-risk names).
- **Fund default record 2026:** Norse (27 Nov) is a first-time default in HH and HH+, after HX's
  2026 restructuring and Booster's missed interest (28 May); Convene's September recapitalisation
  is `[?]`. None in FF, FFK or SIS this year.
- **The Bear catalyst loss** (oil Bear, recession) falls on performing names: HH+ Archer 6.7,
  Floatel 5.9, Agilyx 6.1, Kistefos 4.1; HH Archer 6.0, Floatel 4.2, Kistefos 4.2, European Energy
  4.2; FF HY Yinson 2.0, NEO NEXT 1.6, Navios 1.4, DGOC 1.4, plus BlueNord, DNO, OKEA; SIS DGOC 3.0,
  Acerta 2.6, IPC (E&P), SFL 3.0, Golar 3.5 (shipping), Nynas 4.5, Kistefos 3.7.
- **Residuals:** FF's 0.67 includes 2024, the Nordic default peak; Heimdal's 0.46 is on the NOK
  yield basis; Sissener's record nets repricing gains. All records are short (1.7–2.75 years) and
  from good funds (appendix).

## Fondsfinans High Yield (class B)

### Facts

- UCITS, Fondsfinans Kapitalforvaltning; class A NO0010710452; start 30.04.2014; NOK 4,124m (30
  Oct). Mainly Norway (≥ 70%); rating floor B (value-weighted), below CCC ≤ 10%; hedged to NOK.
- **Limits conflict:** factsheet credit duration ≤ 4 and rate duration 0–2; web page ≤ 5 and 0–5
  `[?]` (prospectus not read).

### Snapshot (30 Oct; October report and 31 Oct holdings; November from the daily NAV)

- **Return:** October +0.2% (A), 7.2% YTD; **November +0.26% to 26 Nov** (B, Yahoo `[F]`), about
  0.4 pp below carry: the market's ~+20 bp. NAV B 11,441.17 (26 Nov).
- **Portfolio:** running yield 8.8% A after fee (8.84% B; NOK-hedged, each bond capped at 30%);
  credit duration 2.1, rate duration 1.2; average rating BB; 137 bonds / 100 issuers. Cash 7% after
  ~NOK 270m of October redemptions → 2% dry powder.
- **Ratings `[F]`** (credit committee where no official rating): A 13 · BBB 11 · BB+ 2 · BB 8 · BB−
  18 · B+ 17 · B 10 · B− 14 · CCC 2 · equity 1 (sums to 96 as printed); rating PD 2.23% → q 0.80.
- **Mapping to market rows `[A]`:** E&P 16 · Oil Service 10 · Shipping 10 · IG / bank capital 13 ·
  Real Estate 6 · Finance 13 · Consumer 8 · Other 17 · cash 7.
- **Top 10 = 15.5%:** Oslo kommune 2.2 · Yinson 2.0 · NEO NEXT+ 1.6 · Nordea (three lines) 1.5 each ·
  Navios 1.4 · DGOC 1.4 · GLX 1.3 · Attica 1.3.
- **Below 90 (31 Oct):** Hofseth 72.8, Sigma 79.2, Heimstaden 84.7, Magnolia 88.0: 2.7% of NAV;
  Foxway 93.7. Currency of the listed 82%: USD 34 · NOK 33 · EUR 11 · SEK 4, all hedged.
- **Company news (October report):** Hofseth "followed most closely" (bonds just under 70; Q3 on 16
  Nov: revenue −46%, processing contracts lost `[E]`); Andfjord refinanced at +830 bp; Cegal repays
  at its February 2027 maturity; DNO, Bonheur, OKEA and Forum beat in Q3; a small Heimstaden hybrid
  position bought at low prices; Varel no longer in the 31 Oct list (sold or below 0.39% `[A]`).

### Credit loss

- **At-risk 3.8% of NAV; 2027 Base loss 0.34%**; none of Intrum, Trustly, HX, Borr or Norse.
- Residual 0.67% from 2028; q 0.80 → Bear catalyst loss 1.16% (2027); **Bear 2027 credit loss
  2.06%**. Single-name stress: Bulk Infrastructure or Kistefos (~2.5% each) about −1.6% at Bear LGD.

### 2027 Base build

| Item | % |
|---|---|
| NIBOR | 4.79 |
| Spread carry (8.8% A + 0.45% A fee − 4.80% NIBOR − 0.15 `[?]`; +0.20 at the stub, −0.20 as Base returns to 490 bp) | +4.30 |
| Dry powder (1% redeployed in 2027 at 490 bp) | +0.05 |
| Fee (B) | −0.41 |
| Credit loss (named bonds) | −0.34 |
| Spread MTM (510 → 490 bp × 2.1) | +0.42 |
| **Total** | **8.81** (NIBOR + 4.0) |

### Return paths (% p.a., NOK, after the class B fee)

| Scenario | Stub | 2027 | 2028 | 2029 | Window (ann.) | Excess over NIBOR |
|---|---|---|---|---|---|---|
| Bear | 1.33 | 2.1 | 11.5 | 8.8 | 7.2 | 3.4 |
| **Base** | **1.33** | **8.8** | **7.9** | **7.55** | **7.9** | **3.32** |
| Bull | 1.33 | 10.7 | 7.1 | 6.1 | 7.8 | 3.55 |

- Stub: October +0.20 + November to 26 Nov +0.26 + 27 Nov–31 Dec at ~9.0% (+0.87).
- Bear recovers in 2028–29 as the spread falls from 850 to 520 bp and carry is earned at wide
  spreads; its window excess is above Base because Bear NIBOR is lower.

### Verdict

**Attractive** (E / R 0.493, 194% of 0.254; E 3.32, R 6.74; step-up over Arctic 0.59). **NAV per
unit, class B: NOK 11,441.17** (26 Nov; +0.47% over one month):
- a clean, granular book (3.8% of NAV at risk, top 10 15.5%, 13% bank capital) and a low fee;
- November behaved like the market (+19 to +34 bp implied), with no named mark;
- **main risks:** ~36% oil, little dry powder after the October redemptions, and the 2020 record
  (−4.7%), which hints at a harsher Bear than modelled (Bear 2027 +2.1%).

## Sissener Corporate Bond Fund (class NOK-R)

### Facts

- Luxembourg UCITS (Sissener SICAV; FundRock; SEB); NOK base, hedged. IG ≤ 30%, AT1 ≤ 20%,
  distressed ≤ 10%, equity ≤ 20%; duration < 5 years.
- **Performance fee:** 20% of the return above 3M NIBOR + 1%, high-water mark (~0.19 pp in Base
  2027). Daily dealing; redemptions above 10% of NAV can be spread over 3 days; swing up to 2%.

### Snapshot (30 Oct; Norwegian NOK-R October report; November from Nordnet)

- **Return:** October +0.19% (NAV 178.13), YTD 6.58%; **November +0.40% to 26 Nov** (NAV 178.85
  `[F]`), ~0.13 pp below carry: +7 to +23 bp implied. No November report or post yet.
- **Yield and spread:** YTM 7.7% in the NOK class (hedged, before fees; ~7.2% after TER and the
  performance fee `[A]`); credit spread ~349 bp ("omtrent 349 basispunkter", manager post 9 Nov
  `[F]`); rate duration 1.2; 2.3 years to maturity; credit duration ~1.9 `[A]` (the paths' MTM
  implies ~1.6). Positions in or near default are set to zero yield in the report.
- **Spread beta:** October +10 bp against the anchor's +60; November in line with the other two
  quality funds. β = 1 kept (open checkpoint).
- **Top 10 (30 Oct) = 31.1%:** Nynas 4.5 · Kistefos 3.7 · Golar 3.5 · DGOC 3.0 · SFL 3.0 · W&T 2.8 ·
  SpareBank 1 Sør-Norge 2.7 · DNB 2.7 · Hofseth 2.6 · Acerta 2.6 (12% USD secured 2031, Performing).
- **Mapping `[A]`** (2025 list adjusted to the latest top 25): E&P 10 · Oil Service 11 · Shipping 18 ·
  bank and IG 18 · Real Estate 1 · Finance 8 (Intrum 2028, Trustly) · Industry 12 · Consumer 9 ·
  Other 3 · cash ~10 (5.2% dry powder above the 5% buffer).
- **Manager (October):** "largely shielded"; Intrum 2028 offers "attractive risk/reward" after the
  buyback that prioritises 2028; Hofseth ~70, assets judged above the debt; dry powder in cash and
  IG bonds.

### Credit loss

- **Style:** selective rather than a pure avoider: holds post-restructuring paper (Intrum, McDermott,
  Viaplay) and stressed repricing cases (Tullow, Shearwater, Hofseth, Trustly bought at 75.5 in
  June), but runs no workouts itself. Bear catalyst LGD × 0.90 `[A]`.
- **At-risk 14.6% of NAV; 2027 Base loss 1.11%** on seven bonds (table above). If none defaults,
  they earn 15–21%; if Hofseth defaults, the fund loses 2.6% × 27% ≈ 0.7% of NAV.
- **Residual 0** (record −0.91% a year, 1.7 years; at 0.5 pp: 0.320). q 0.75 → catalyst 0.67%;
  **Bear 2027 credit loss 3.52%**. Single-name stress: Nynas (4.5%) −2.9% at Bear LGD.
- 52% of the named loss rests on stale prices (Shearwater, Tullow, W&T, Viaplay).

### 2027 Base build

| Item | % |
|---|---|
| NIBOR | 4.79 |
| Spread carry (~303 bp; +20 at the stub, back to the market path in 2027) | +3.03 |
| Dry powder (half of 5.2% at 490 bp) | +0.12 |
| TER | −0.41 |
| Credit loss (named bonds) | −1.11 |
| Spread MTM (510 → 490 bp × ~1.6) | +0.32 |
| Performance fee (20% above NIBOR + 1%) | −0.19 |
| **Total** | **6.55** (NIBOR + 1.76) |

### Return paths (% p.a., NOK, after all fees)

| Scenario | Stub | 2027 | 2028 | 2029 | Window (ann.) | Excess over NIBOR |
|---|---|---|---|---|---|---|
| Bear | 1.30 | 1.2 | 8.1 | 7.3 | 5.5 | 1.6 |
| **Base** | **1.30** | **6.55** | **6.4** | **6.75** | **6.5** | **1.91** |
| Bull | 1.30 | 7.95 | 6.0 | 5.3 | 6.3 | 2.1 |

- Stub: October +0.19 + November to 26 Nov +0.40 + 27 Nov–31 Dec at ~7.4% after fees (+0.71).

### Verdict

**Attractive** (E / R 0.354, 140% of 0.254; E 1.91, R 5.39; step-up over Arctic 0.44). **NAV per
unit, class NOK-R: NOK 178.85** (26 Nov; +0.56% over one month):
- above the line in every sensitivity (lowest 0.319 with the 2027 allowance);
- no negative calendar year in Bear (worst +1.2% in 2027; window +5.5%);
- the old absolute test (NIBOR + 2.0 pp) is not met (E 1.91); orientation only;
- **main risks:** the seven named bonds (13% of NAV), shipping ~18%, a zero residual on a short
  record, 52% of the named loss on stale prices, Hofseth's equity raise and 31 Dec covenant test.

## Heimdal Høyrente Pluss (class B)

### Facts

- **National fund (AIF), not UCITS;** start 30.09.2025; NOK 3,257m (30 Oct). Exempt from UCITS §§
  6-5, 6-6 and 6-9; ≥ 12 issuers; ≤ 25% outside the Nordics; modified duration 0–5; may hold equity
  from restructurings.
- **Dealing:** subscription daily; redemption monthly with notice by the end of the previous month.
  No cash buffer is needed and nothing is sold under pressure; the investor bears the cost (up to ~2
  months to exit, at a later NAV). That suits the workout style.

### Snapshot (30 Oct report; November from Heimdal's daily NAV and posts)

- **Yield:** 10.28% A in NOK at 30 Oct (box 9.42% before the hedge pickup); **10.91% on 20 Nov**
  (forum, read as class B), of which ~0.3 pp was Norse at par. **At 26 Nov ~10.55% B** (10.4% A)
  `[A]`: the midpoint of the forum yield less Norse and the 23–24 Nov recovery (10.41%) and the 30
  Oct yield plus the implied November move (10.66%). Credit duration 2.08, rate duration 1.12.
- **Return:** October −0.13% (B); **November −1.20% to 26 Nov**: Norse bond −1.00 (100 → 50 on the
  26 Nov NAV) and ~−0.7 pp of book-wide falls on 16–20 Nov, partly back on 23–24 Nov. NAV B 107.08
  (26 Nov; 1 month −1.65%).
- **Sectors (30 Oct):** Oil Service 24.3 · Finance 21.8 · Industry 18.1 · Consumer goods 7.5 ·
  Transport 5.6 · Telecom & IT 5.4 · Energy 3.6 · Shipping 3.3 · other ~10; **oil ~31%**.
- **Top 10 = 46.5%:** Archer 6.7 · Agilyx 6.1 · Floatel 5.9 · European Energy 4.6 · Borr 4.4 ·
  Kistefos 4.1 · Flora 3.8 · Shearwater 3.8 · Trustly 3.7 · Neo Bidco 3.4. Kustom, Aider, OP HoldCo,
  Tier, Ekornes and Performance Shipping (~15% together) have no watchlist line.

### Credit loss

- **At-risk 30.1% of NAV; 2027 Base loss 2.14%** (Trustly 0.37, Intrum 0.37, Sigma 0.35, Shearwater
  0.29, Foxway 0.20, Borr 0.15, the rest 0.08–0.12 each).
- **Restructurings 1.57%:** Norse 1.00 (at 50), HX old loan 0.27, Booster 0.20, Jøtul 0.10.
  - **Norse:** our recovery 10 → a further −0.80 pp, placed in the stub; the total cost from par is
    1.80 pp of NAV. Bear (recovery 0) −0.20 more, Bull (25) +0.30, in 2027.
  - Others: 2027 Base 0, Bear −40% (−0.23), Bull +25% (+0.14). HX carry 0.02 pp removed (0.36 at
    YTM).
- Carry spread at the stub **6.43 pp** (10.4% A + 0.85% A fee − 4.80% NIBOR − 0.02 HX). Residual
  0.46% from 2028. q 1.02 → Bear catalyst 1.18%. **Bear 2027 credit loss 6.92%.**
- **Single-name stress:** Archer, Floatel or Agilyx each about −4.2% at Bear LGD.

### 2027 Base build (β 1.2)

| Item | % |
|---|---|
| NIBOR | 4.79 |
| Spread carry (6.43 at the stub; − 0.24 as the market returns to 490 bp × 1.2) | +6.19 |
| Fee (B) | −0.70 |
| Credit loss (named bonds) | −2.14 |
| Spread MTM (510 → 490 bp × 2.14 × 1.2) | +0.51 |
| **Total** | **8.65** (NIBOR + 3.9) |

### Return paths (% p.a., NOK, after the class B fee; β 1.2)

| Scenario | Stub | 2027 | 2028 | 2029 | Window (ann.) | Excess over NIBOR |
|---|---|---|---|---|---|---|
| Bear | −1.12 | −2.5 | 11.9 | 10.9 | 5.7 | 1.85 |
| **Base** | **−1.12** | **8.65** | **8.5** | **9.2** | **7.7** | **3.16** |
| Bull | −1.12 | 12.3 | 7.9 | 7.4 | 8.1 | 3.9 |

- Stub: October −0.13 + November to 26 Nov −1.20 + 27 Nov–31 Dec at ~10.55% (+1.01) + Norse −0.80.
- At β 1.0: Base 2027 8.6, Bear −1.4; E 3.18, R 9.97.

### Verdict

**Attractive** (β 1.2: E / R 0.284, 112% of 0.254; E 3.16, R 11.13; β 1.0: 0.319, 126%; class A
0.271; step-up over Arctic 0.31). **NAV per unit, class B: NOK 107.08** (26 Nov; −1.65% over one
month):
- the highest carry of the five; on 2027–29 alone NIBOR + 4.3 pp;
- **Norse is the costliest single event so far:** 1.8 pp of NAV from par (1.0 in the NAV, 0.8 in
  the stub);
- Bear's worst year −2.5% (2027), recovered within the window (Bear +5.7% a year);
- **what flips it:** named PDs doubled (0.236) or β ≥ 1.4; above the line with HX at YTM, the 2027
  allowance or the November widening not earned.

## Heimdal Høyrente (class N)

### Facts

- UCITS; start 07.02.2017; NOK 7,554m (30 Oct, after ~NOK 760m of October redemptions); daily
  dealing, swing pricing. Mandate change 28.11.2025 (Norway → Nordic, ≤ 25% outside), same team.
  Prospectus limits not read `[?]`.

### Snapshot (30 Oct report and holdings; November from Heimdal's daily NAV and posts)

- **Yield:** 9.60% A in NOK at 30 Oct (box 8.78%); **10.33% on 20 Nov** (forum, read as class N), of
  which ~0.1 pp was Norse at par. **At 26 Nov ~10.15% N** (10.0% A) `[A]`: the midpoint of the forum
  yield less Norse and the 23–24 Nov recovery (10.03%) and the 30 Oct yield plus the implied
  November move (10.25%). Credit duration 2.1, rate duration 1.08 (20 Nov).
- **Return:** October −0.47% (N); **November −0.93% to 26 Nov** (class A daily NAV `[F]`): Norse bond
  −0.35 (0.7% → 0.35% of NAV), Norse shares ~−0.15 (sold 25 Nov), and −0.92 pp not explained by
  carry, rates, the market or a named mark, mostly on 16–20 Nov (−0.84% against FF HY B −0.15%),
  partly back on 23–24 Nov (+0.42%). NAV N 121.63 (26 Nov; 1 month −1.31%).
- **"Cash and IG" ~9%** (covered bonds and cash): the liquidity buffer of a daily-dealing UCITS,
  not dry powder.
- **Sectors (30 Oct):** Oil Service 23.0 · Finance 17.1 · Industry 12.2 · Consumer goods 10.9 · Cash
  & IG 8.8 · Bank 5.9 · Energy 5.0 · other ~17; **oil ~32%**.
- **Top 10 = 42.1%:** Archer 6.0 · Borr 5.6 · Floatel 4.2 · Kistefos 4.2 · European Energy 4.2 ·
  Flora 4.1 · Trustly 3.8 · Sigma 3.7 · Shearwater 3.3 · Intrum 3.0.

### Credit loss

- **At-risk 29.6% of NAV; 2027 Base loss 2.14%** (Sigma 0.43, Trustly 0.38, Intrum 0.36, Shearwater
  0.25, Borr 0.19, Foxway 0.17, the rest 0.04–0.12 each).
- **Restructurings 1.30%:** Norse 0.35 (at 50), HX old loan 0.35, Booster 0.30, Jøtul 0.30.
  - **Norse:** a further −0.28 pp at our recovery, in the stub (total from par −0.63 for the bond,
    plus ~−0.15 on the shares). Bear −0.07 more, Bull +0.10, in 2027.
  - Others: Base 0, Bear −0.38, Bull +0.24. HX carry 0.02 pp removed (0.47 at YTM). Heimdal sits in
    HX's bondholder group; HX needs new funding in Q2 2027.
- Carry spread at the stub **6.03 pp** (10.0% A + 0.85% A fee − 4.80% NIBOR − 0.02 HX). Residual
  0.46% from 2028. q 0.82 → Bear catalyst 0.84%. **Bear 2027 credit loss 6.59%.**
- **Single-name stress:** Flora and Sigma (7.8%) in default −4.9%; Intrum and Trustly together
  (6.8%) ~−4.4% at Bear loss if default; Archer −3.9%.

### 2027 Base build (β 1.2)

| Item | % |
|---|---|
| NIBOR | 4.79 |
| Spread carry (6.03 at the stub; − 0.24 as the market returns to 490 bp × 1.2) | +5.79 |
| Fee (N) | −0.70 |
| Credit loss (named bonds) | −2.14 |
| Spread MTM (510 → 490 bp × 2.17 × 1.2) | +0.52 |
| **Total** | **8.26** (NIBOR + 3.5) |

### Return paths (% p.a., NOK, after the class N fee; β 1.2)

| Scenario | Stub | 2027 | 2028 | 2029 | Window (ann.) | Excess over NIBOR |
|---|---|---|---|---|---|---|
| Bear | −0.71 | −2.7 | 12.3 | 11.1 | 5.9 | 2.05 |
| **Base** | **−0.71** | **8.3** | **8.1** | **8.9** | **7.5** | **2.97** |
| Bull | −0.71 | 11.8 | 7.5 | 7.0 | 7.8 | 3.6 |

- Stub: October −0.47 + November to 26 Nov −0.93 + 27 Nov–31 Dec at ~10.15% (+0.97) + Norse −0.28.
- At β 1.0: Base 2027 8.2, Bear −1.6; E 2.99, R 9.82.

### Verdict

**Attractive, on the line** (β 1.2: E / R 0.270, 106% of 0.254; E 2.97, R 11.00; β 1.0: 0.304,
120%; class A 0.256; step-up over Arctic 0.29, just above the market's 0.283). **NAV per unit, class
N: NOK 121.63** (26 Nov; −1.31% over one month):
- **why it fell from 0.340 (9 Nov):** the realised Q4 (October −0.47, November −0.93, Norse −0.28
  still to come) costs ~0.6 pp a year of E, and β 1.2 adds 1.2 pp to R. Wider spreads lift its carry
  from 2027 (on 2027–29 alone NIBOR + 3.9 pp);
- **Bear is harsh** (2027 −2.7%): 30% of NAV in at-risk names at Bear PDs plus restructurings;
- **five sensitivities put it at Marginal** (β ≥ 1.3, HX at YTM, the November widening not earned,
  the 2027 allowance, named PDs doubled). The November reports (name split of the −0.92 pp) and
  HX's February coupon are the next tests;
- **against Pluss:** the same team and names; an investor who accepts monthly liquidity gets more
  per unit of risk in Pluss B (0.284), though Pluss carried more Norse.

## Fondsfinans Kreditt (class B)

Tracked since 18 Oct 2026 (user). It adds a risk level between Arctic Return and the other HY funds,
not a new source of return.

### Facts

- Norwegian UCITS (Fondsfinans); start 30.04.2013; NOK 4,133m (30 Oct); daily dealing; risk class 2.
  The same managers and bond list as FF High Yield.
- **Mandate** (fondsfinans.no; prospectus not read `[?]`): weighted rating ≥ BB; nothing below B− at
  purchase; modified duration 0–2; ≥ 70% Norwegian; up to 60% foreign currency, hedged.

### Snapshot (30 Oct; October report and 31 Oct holdings; November from the daily NAV)

- **Return:** October +0.1% (A), 7.1% YTD; **November +0.43% to 26 Nov** (B `[F]`), close to carry:
  the cleanest market read (+9 to +23 bp implied at β 0.85). NAV B 12,057.31.
- **Portfolio:** running yield 7.8% A (7.84% B; capped at 30%); credit duration 2.0, rate duration
  0.9; average BB+; 124 bonds / 96 issuers. Cash 11% → 6% dry powder.
- **Ratings `[F]`:** AAA 1 · AA 2 · A 15 · BBB 13 · BBB− 3 · BB+ 2 · BB 12 · BB− 18 · B+ 16 · B 9 · B− 7
  · CCC 0 · equity 1; rating PD 1.23% → **q 0.47**.
- **Mapping `[A]`:** E&P 10 · Oil Service 10 · Shipping 12 · IG / bank capital 22 · Real Estate 3 ·
  Finance 10 · Industry 9 · Consumer 2 · Other 11 · cash 11; **oil ~32%**.
- **Holdings (31 Oct):** only Hofseth below 90 (72.8, 0.75%); Foxway 93.7 (0.58%); its HY names are
  FF HY's at smaller weights. **Top 10 = 16.0%:** Nordea 2.2 · Yinson 2.0 · Oslo kommune 1.7 · DNB
  1.7 · Nordea 1.5 · DNB 1.5 · Navios 1.4 · DGOC 1.4 · Swedbank 1.4 · NEO NEXT 1.3.

### Credit loss

- **At-risk 1.3% of NAV; 2027 Base loss 0.09%** (Hofseth 0.05, Foxway 0.04). Residual 0.65% (the FF
  team record; 0.39 if scaled for quality). Catalyst 0.62% → **Bear 2027 credit loss 0.92%**.
- **Spread beta 0.85** `[A]` (conservative: 2016–25 excess volatility 0.73 × FF HY's; 2020 ~0.55 ×).
- Single-name stress: Yinson or OKEA (~2.0% each) about −1.3% at Bear LGD `[A]`.

### 2027 Base build

| Item | % |
|---|---|
| NIBOR | 4.79 |
| Spread carry (7.8% + 0.35% A fee − 4.80% − 0.15 `[?]`; +0.17 at the stub, back in 2027) | +3.20 |
| Dry powder (3% at 490 bp) | +0.15 |
| Fee (B) | −0.31 |
| Credit loss (named bonds) | −0.09 |
| Spread MTM (510 → 490 bp × 2.0 × 0.85) | +0.34 |
| **Total** | **8.08** (NIBOR + 3.3) |

### Return paths (% p.a., NOK, after the class B fee)

| Scenario | Stub | 2027 | 2028 | 2029 | Window (ann.) | Excess over NIBOR |
|---|---|---|---|---|---|---|
| Bear | 1.30 | 3.1 | 11.0 | 8.2 | 7.2 | 3.4 |
| **Base** | **1.30** | **8.1** | **7.2** | **6.85** | **7.2** | **2.66** |
| Bull | 1.30 | 9.4 | 6.4 | 5.4 | 6.9 | 2.7 |

- Stub: October +0.10 + November to 26 Nov +0.43 + 27 Nov–31 Dec at ~8.0% (+0.77).

### Verdict

**Attractive** (E / R 0.536, 211% of 0.254; E 2.66, R 4.95; class A 0.528; step-up over Arctic
0.71, the best of the five). **NAV per unit, class B: NOK 12,057.31** (26 Nov; +0.44% over one
month):
- the smallest stress loss (R 4.95) and no negative Bear year (worst +3.1%);
- against FF HY it is the same bonds at a lower dose: ~0.65 pp a year less E for ~1.8 pp less R; the
  step from Kreditt up to FF HY pays ~0.37 per unit of risk, above the market's 0.283 but below
  Kreditt's own ratio;
- **main risks:** the spread beta (1.0 gives ~0.465), ~32% oil, and the shared Fondsfinans book.

## Reference fund: Arctic Return (class L)

### Facts and snapshot

- **Structure:** Irish UCITS (Arctic Funds plc; Waystone; Arctic Asset Management); start
  15.11.2010; AUM ~NOK 15.0bn; daily dealing (T+2 / T+3).
- **Mandate** (supplement 18 Jun 2026): ≥ 70% IG or IG-equivalent on Arctic's internal scale;
  crossover and short non-IG bonds add yield; modified duration 0–12 months; credit duration 0–3
  years (0–4 in older text `[?]`).
- **Snapshot (October report; holdings 30 Jun):** running yield 5.4% (NOK-hedged); credit duration
  1.3, rate duration 0.24; internal score AAA 15.0 · AA 19.5 · A 15.5 · BBB 45.1 · BB 2.0 · B 2.9
  (95% IG-equivalent; rating PD ~0.19%). Composition: corporates 35 · senior bank 33 · covered 16 ·
  subordinated bank 9 · municipalities 7. Norway 67%, Sweden 16%. No bond below 94 at 30 Jun; the
  HY-type lines are small and short.
- **November:** +0.40% to 26 Nov (Yahoo `[F]`), at carry: IG spreads flat.

### Track record vs NIBOR (class I NOK, after 0.20% costs)

| Year | Return | 3M NIBOR (FRED annual average) | Excess |
|---|---|---|---|
| 2019 | 3.86 | 1.55 | +2.31 |
| 2020 | 2.44 | 0.70 | +1.74 (March −3.46%, recovered by June) |
| 2021 | 2.57 | 0.50 | +2.07 |
| 2022 | 2.33 | 2.14 | +0.19 (worst year) |
| 2023 | 6.47 | 4.21 | +2.26 |
| 2024 | 6.21 | 4.72 | +1.49 |
| 2025 | 5.87 | 4.38 | +1.49 |
| 2026 Jan–Oct | 4.04 (4.87 annualised) | 4.50 | +0.37 annualised |

- An excellent record (+1.65 pp a year over NIBOR in 2019–25 after class I costs, ~+1.35 in class
  L; no negative year), but not the forward return: new IG bonds price at NIBOR + 57–75 bp.
- **Model inputs `[A]`:** carry spread 0.74 pp gross (midpoint of running yield − NIBOR 0.70 and the
  run-rate estimate 0.78); spread beta 0.25 × the HY path; residual 0.10; Bear default loss 0.37 /
  0.44 / 0.28.

### Return paths (class L, after 0.50%)

| Scenario | Stub | 2027 | 2028 | 2029 | Window (ann.) | Excess over NIBOR |
|---|---|---|---|---|---|---|
| Bear | 1.19 | 3.6 | 4.6 | 3.95 | 4.1 | 0.28 |
| **Base** | **1.19** | **5.05** | **4.65** | **4.4** | **4.7** | **0.15** |
| Bull | 1.19 | 5.2 | 4.15 | 3.55 | 4.3 | 0.12 |

- Stub: October +0.305 + November to 26 Nov +0.40 + 27 Nov–31 Dec at ~5.0% after fee (+0.48).
- 2027 Base: NIBOR 4.79 + spread 0.69 − fee 0.50 + MTM 0.07 = 5.05. **R = 5.05 − 3.63 = 1.41.**

### Reading

- **Arctic Return L ≈ NIBOR + 0.15 pp with ~1.4 pp of stress loss** (E / R 0.107, 42% of 0.254;
  not graded). Its job is capital stability with daily liquidity. **NAV per unit, class L: NOK
  1,492.32** (26 Nov; +0.47% over one month).
- **Step-ups (β 1.2 for Heimdal):** Kreditt 0.71, FF HY 0.59, Sissener 0.44, Pluss 0.31, Høyrente N
  0.29, against the market's 0.283.
- **The class decides almost everything** for a fund with this little spread: the 0.50% fee takes
  over two thirds of the gross carry spread; classes A and I need NOK 10m+ and are not on Nordnet.

## Open checkpoints

1. **Heimdal's November split** (reports ~4 Dec): which names carry the −0.92 (HH) / −0.73 (HH+) pp;
   whether the 30 Oct HH+ swing was reversed; the November yields (they set the carry and the
   "own-book widening earned" sensitivity, which decides HH N's verdict).
2. **Heimdal's spread beta:** 1.2 judged. Re-test with the November contributions (named vs
   book-wide) and each new stress month; at β ≥ 1.3 HH N is Marginal.
3. **Norse:** Heimdal's re-mark after the bankruptcy, the security package and the trustee's report
   (recovery 10, range 0–25); HH's exact ISIN `[?]`.
4. **HX:** the SSSN price, which bond is the old loan, and the February 2027 coupon (HH N 0.270 on
   the coupon basis, 0.232 at YTM).
5. **The stub spread (510 bp):** check against the November anchor (~4 Dec). The rate reading
   (NOK only vs currency mix) moves the implied market by ~15 bp; a skill refinement to use the
   fixed-rate sleeve's currency mix is proposed.
6. **The 2027 allowance for unseen defaults:** test with the default log's "visible at 1 Jan"
   column; decide at the NT report (Feb 2027). It would put HH N at the line (0.251).
7. **Stale and assumed prices:** SIS 52%, HH 24%, HH+ 29% of the named loss. Next: Sissener's 30
   Jun semi-annual report; quotes for Borr and the HX SSSNs; W&T and Tullow price pages.
8. **Sissener's spread beta** (October +10 bp vs +60; November in line) and its holdings beyond the
   top 10, cash share and sector labels; its 2024 and Dec 2025 NOK-class start yields.
9. **Varel's exit** from FF HY and Kreditt (inferred; confirm at the November holdings).
10. **The −0.15 pp** in the Fondsfinans spread-carry builds: its source was not recorded.
11. **Prospectus limits** for HH, FF HY and Kreditt; Heimdal's q (0.82 / 1.02) on full 30 Oct
    holdings (a rough re-estimate gives ~0.71 for HH).
12. **Monthly 2020 paths** for FF HY and Kreditt (FF HY's Bear and Kreditt's beta 0.85).
13. **Arctic:** whether the running yield is before fees (decides the 0.5–0.9 pp carry range).

## Appendix

### Share classes, fees and purchase route (the only place classes and fees are listed)

| Fund | Class analysed (ISIN) | Legal form, dealing | Class fee | Other fees | Direct buyer below the threshold | Through Nordnet (class + 0.19) |
|---|---|---|---|---|---|---|
| Heimdal Høyrente | **N** (NO0012948878) | UCITS, daily, swing pricing | **0.70%** | Up to 0.5% entry/exit allowed, not charged | **A** 0.85% (min NOK 100); N for distributors without retrocession only | 0.89% |
| Heimdal Høyrente Pluss | **B** (NO0013580654) | National fund (AIF); monthly dealing, one month's notice | **0.70%** | None | **A** 0.85% (min NOK 100); B direct from NOK 50m | 0.89% |
| Fondsfinans High Yield | **B** (NO0013168773) | UCITS, daily | **0.41%** | A: 0.5% entry and exit per Morningstar, none on the factsheet `[?]` | **A** 0.45% (min NOK 100,000); B direct from NOK 100m | 0.60% |
| Sissener Corporate Bond | **NOK-R** (LU1923202326) | Luxembourg UCITS, daily; swing up to 2% | **TER 0.41%** | 20% above 3M NIBOR + 1%, high-water mark (NOK-RF: 1.00% flat) | Not checked | 0.60% + performance fee |
| Fondsfinans Kreditt | **B** (NO0013168765) | UCITS, daily | **0.31%** | None | **A** 0.35% (NO0010676083, min NOK 10,000); B direct from NOK 100m | 0.50% |
| *Arctic Return* | **L NOK** (IE00BYT07T65) | Irish UCITS, daily | **0.50%** (KID) | None | I 0.20% (NOK 250m), B 0.25% (NOK 50m), A 0.30% (NOK 10m), R 0.30% + 10% above the T-bill index (NOK 1,000) | 0.49% (Nordnet total price; no platform fee on top) |

- **Class yields:** class yield = A yield + (A fee − class fee). **Nordnet platform fee** 0.19% a
  year on bond and HY funds, flat, charged quarterly; not in any fund row here. A direct purchase
  pays no platform fee but gets class A below the thresholds: 0.15 pp a year cheaper for the
  Fondsfinans funds, 0.04 pp for Heimdal. Pluss deals monthly through either route.

### Manager record (skill F4 item 7; used only for the residual)

**Market (DNB Carnegie Nordic HY index)** `[E]`:

| Year | Start yield (3M NIBOR + spread) | Index return | Market gap | Realised market EL (NT FTD × 55%) |
|---|---|---|---|---|
| 2024 | ~4.7 + 6.1 = 10.8 | 12.4 | +1.6 | 5.5% × 55% ≈ 3.0 |
| 2025 | ~4.7 + 4.2 = 8.9 | 8.4 | −0.5 | ~2.7% × 55% ≈ 1.5 |
| 2026 Jan–Sep (annualised) | ~4.17 + 4.85 = 9.0 | 6.1 YTD | −0.87 | 3.0% × 55% ≈ 1.65 `[A]` |

**Funds** (relative = fund gap − market gap; net credit cost = market EL − relative):

| Fund | Year | Start yield after fee | Return | Fund gap | Market gap | Relative | Net credit cost |
|---|---|---|---|---|---|---|---|
| HH | 2024 | 9.0 | 14.0 | +5.0 | +1.6 | +3.4 | −0.4 |
| HH | 2025 | 8.9 | 10.7 | +1.8 | −0.5 | +2.3 | −0.8 |
| HH | 2026 Jan–Sep | 8.5 `[A]` (NOK basis) | 4.5 | −2.5 | −0.87 | −1.63 | +3.3 |
| HH+ | 2026 Jan–Sep | 8.6 | 8.0 | +2.1 | −0.87 | +2.9 | −1.3 |
| FF | 2024 | 9.2 | 11.35 | +2.15 | +1.6 | +0.55 | +2.45 |
| FF | 2025 | 8.8 | 10.1 | +1.3 | −0.5 | +1.8 | −0.3 |
| FF | 2026 Jan–Aug | 8.3 | 6.7 | +1.7 | −0.45 | +2.2 | −0.55 |
| SIS | 2025 | ~7.1 `[A]` | 9.04 | +1.9 | −0.5 | +2.4 | −0.9 |
| SIS | 2026 Jan–Aug | ~7.0 `[A]` | 6.05 | +2.1 | −0.45 | +2.5 | −0.9 |

| Fund | Record (years) | Residual used (floor 0) |
|---|---|---|
| HH | 0.46 (2.75; NOK start yields) | **0.46** |
| HH+ | own 2026 −1.3 (0.75); uses the HH record | **0.46** |
| FF | 0.67 (2.67) | **0.67** |
| FFK | ~0.64 own `[A]`; uses the FF team record | **0.65** |
| SIS | −0.91 (1.67) | **0** |

- Why the index and not spread changes: the quoted Nordic spread widened in 2025 (4.2 → ~4.85%)
  while the index returned 8.4% (composition and the 2025 provider change).
- **Older annual returns:** HH 2018 4.7 · 2019 6.4 · 2020 9.0 · 2021 9.8 · 2022 5.0 · 2023 17.3. FF
  (Morningstar) 2016 7.96 · 2017 14.25 · 2018 6.66 · 2019 6.39 · **2020 −4.66** · 2021 13.03 · 2022
  8.87 · 2023 11.83 · 2024 11.35 · 2025 10.11. SIS 2020–23 8.0 · 7.8 · 2.9 · 10.3. In 2020 FF fell
  4.7% while HH (+9.0) and SIS (+8.0) recovered after deep March falls (HH −17.9%, SIS −11.7%).

**Kreditt against FF High Yield** (class A, calendar years, Morningstar): average excess over NIBOR
2016–25 +5.0 against +6.5 pp; volatility of the excess 3.5 against 4.8 (ratio 1.42 vs 1.35). 2020:
Kreditt −0.92%, FF HY −4.66%; Kreditt lagged ~5 pp in each of 2022 and 2023.

### Heimdal beta test data (29 Nov)

- HH class A daily NAV (heimdalfondene.no chart data, `get_chart_data`, instrument
  `NO0010782519NOK`, from 7 Feb 2017; early month-ends are weekly-dated); FF HY A `0P000131AW.IR` and
  SIS R `0P0001H34A.IR` monthly from Mar 2022 (Yahoo; FF's December distributions added back).
- Worst HH months since 2017: Mar 2020 −17.85 · Feb 2020 −1.94 · Oct 2022 −1.65 (FF −0.22, SIS +0.68) ·
  Apr 2025 −1.04 (FF −0.15, SIS −1.86) · Nov 2026 −0.94 (to 26 Nov; FF +0.26, SIS +0.40) · Dec 2018
  −0.87 · Sep 2026 −0.71 (FF +0.31, SIS +0.31) · Jun 2022 −0.71 (FF −0.46, SIS −2.74).

### Historical holdings evidence (style)

- **FF HY, year-end 2025 → 31 Aug 2026** (annual report and fundlist): below 80 at year-end 2.6%
  (Esmaeilzadeh, Foxway 74.65, Sunborn, stubs); 80–90 3.3%. By August Foxway 96.3 (weight raised
  0.4 → 1.0%), Floatel 104.9, Hofseth 77.0 (weight cut 2.2 → 1.0%), Sigma 81.6; Esmaeilzadeh,
  Sunborn, Caybon and Shearwater exited. Style: adds to stressed bonds it judges covered, exits
  others; real workouts in a granular book.
- **Sissener, 31 Dec 2025** (annual report; 51 lines, NOK 6.19bn): oil 38.7% (shipping 20.3, oil
  service 10.5, E&P 7.9); bank paper 15.6; IG corporates 4.8; Ellos equity 1.6; Tullow 73.5,
  Shearwater 83.0, Viaplay 89.6, W&T 91.8 at year-end. Top 10 issuers 43.6%.

### Change log (last 3 versions)

- **29 Nov 2026** (skill 2026-11-28.1): fund-implied spread check (market ~+20 bp in November →
  stub spread 510 bp); Heimdal β tested and set at 1.2; Norse in restructuring (stub); realised
  November in the stub; NIBOR 2028–29 to the market path. E / R: FFK 0.520 → 0.536, FF 0.491 →
  0.493, SIS 0.343 → 0.354, HH+ 0.422 → 0.284, HH N 0.340 → 0.270 (on the line); Arctic 0.109 →
  0.107. Compacted 1,466 → 877 lines.
- **9 Nov 2026** (skill 2026-11-08.1): full re-run on the October reports and the 5 Nov HY BBB;
  Heimdal carry on the NOK report yields; all five Attractive.
- **6 Nov 2026:** Sissener short update on the NOK-R October report (Intrum 2028 restored).

### Sources

| ID | Source | Content | Observed / published |
|---|---|---|---|
| F1 | Heimdal Høyrente and Pluss monthly reports (Norwegian, class A), to October 2026 | Yields (box and NOK), durations, contributions, top 10, sectors, NAV, size | to 30 Oct 2026 |
| F2 | Heimdal holdings pages (`/fondsportefolje-heimdal-hoyrente/`, `-pluss-2/`) | Full holdings with weights | 30 Oct 2026 |
| F3 | Heimdal daily NAV (heimdalfondene.no `admin-ajax` `get_chart_data`) | Class A from Feb 2017; N, Pluss B | to 26 Nov 2026 (read 29 Nov) |
| F4 | Heimdal managers' Nordnet posts `[E]` | Marks (Intrum, HX, Trustly, Norse 100 → 50), yields 28 Oct–20 Nov | to 27 Nov 2026 |
| F5 | Fondsfinans Markedsrapport October 2026 (pp. 24–27) and annual report 2025 | FF HY and Kreditt yields, ratings, sectors, top 10, cash, flows, news; year-end holdings | 30 Oct 2026; 31 Dec 2025 |
| F6 | fondsfinans.fundlist.com holdings (Morningstar `__NEXT_DATA__`) | 99 holdings each, prices at Norges Bank FX | 31 Oct 2026 |
| F7 | Sissener NOK-R *Månedsrapport* October 2026; SICAV annual report 2025; manager post 9 Nov | NAV, returns, YTM 7.7%, spread ~349 bp, top 10, Intrum 2028 1.7%; full 2025 holdings | 30 Oct 2026; 31 Dec 2025 |
| F8 | Arctic Funds plc Investment Manager Report October 2026; interim report 30 Jun 2026; supplement and KIDs | Running yield, durations, internal score, composition, top 10, class I returns; holdings | 30 Oct 2026; 30 Jun 2026 |
| F9 | Nordnet fund list API (`/api/2/instrument_search/query/fundlist`, public) | NAV and 1d / 1w / 1m / 3m returns for the six classes | NAV 26 Nov 2026 (read 28–29 Nov) |
| F10 | Yahoo daily and monthly NAV: FF HY B `0P0001SXZ4.IR`, FFK B `0P0001SXZ3.IR`, FF HY A `0P000131AW.IR`, SIS R `0P0001H34A.IR`, Arctic L `0P00016UQJ.IR` | Month-to-date returns; monthly series from Mar 2022 | to 26 Nov 2026 |
| F11 | Norges Bank `GOVT_ZEROCOUPON/B.2Y`; FRED `DGS2`, `BAMLH0A3HYC`, `BAMLHE00EHYIOAS`; ECB `YC/B.U2.EUR.4F.G_N_A.SV_C_YM.SR_2Y` | 2-year rates (NOK, USD, EUR) and HY OAS for the rate effect and context | to 25–26 Nov 2026 |
| F12 | `docs/hy-market-bbb.md` | Market paths, NIBOR, spreads, reference E / R 0.254, watch calls | 28 Nov 2026 |
| F13 | `docs/hy-issuers.md` | Watchlist, bond inputs, named loss per fund, Norse valuation, Heimdal's November gap | 28 Nov 2026 |
| F14 | Nordic Trustee 2025 report | Realised FTD 2024–25 for the market EL | Feb 2026 |
| F15 | User input (6 Oct, 11 Oct, 9 Nov 2026) | Yield vs risk; a bond defaults (loss) or not (no loss); Arctic as reference; Fondsfinans and Arctic yields NOK-hedged | Built into the skill |
