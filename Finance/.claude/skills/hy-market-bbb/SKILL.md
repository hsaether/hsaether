---
name: hy-market-bbb
description: Nordic HY Market BBB (HY BBB) — the Nordic high-yield bond market baseline and the method for judging Nordic high-yield funds. Produces Bear/Base/Bull paths on the IAF time grid (stub quarter(s) of the current year + 3 calendar years, now 2027–2029) for the NIBOR path, Nordic HY spreads, first-time default rates and loss given default (market and per sector, with oil service, E&P and shipping linked to the oil, rig, supply and tanker baselines), Nordic GDP, and the expected NOK total return of the market, plus mid-cycle values, a default and distress log, and named catalysts with signposts. Base is the decision case; Bear and Bull are catalyst-based stress tests; 25/50/25 is a labelled convention, never a probability. Fund mode applies the baseline to named funds (Heimdal Høyrente, Heimdal Høyrente Pluss, Sissener Corporate Bond, Fondsfinans High Yield, Fondsfinans Kreditt and others) to give the expected net return, loss and liquidity risk per fund. Reads docs/oil-market-bbb.md (and the rig, supply and tanker baselines for energy issuers) and never makes its own oil, rig, OSV or tanker forecast; it is the only place a NIBOR path or Nordic GDP view is set. ALWAYS use when the user mentions HY BBB / Nordic HY / høyrente / high yield, asks to create, run or update ("oppdater modul") the HY module, or asks about Nordic or Norwegian high-yield bonds, default rates, kredittpåslag or credit spreads, NIBOR-linked bonds, bond restructurings, Stamdata or Nordic Trustee statistics, Nordic GDP, the Norges Bank rate path, or high-yield funds such as Heimdal Høyrente, Høyrente Pluss, Sissener Corporate Bond, Fondsfinans High Yield or Fondsfinans Kreditt — even without naming the skill.
---

# Nordic HY Market BBB

**Revision:** 2026-11-29.3 — bump on every change (date.counter). This file is the master and the
only copy; Claude Code loads it from `.claude/skills/hy-market-bbb/` in the Finance folder.

Change note 2026-11-29.3 (user approved proposals of `docs/review-hy-spread-and-loss.md`, 29 Nov
2026; method text only, applied at the next market and fund-mode runs): P1 old "zero performing
loss" and "residual" passages rewritten to the 29.2 rule (Return model, F4, F5, F9, status scale,
output); P2 horizon blend of the non-energy Base FTD toward mid-cycle (Step 6); P3 2027
performing-loss weight from the market's Year-1 build (F4 item 5); P5 q from ratings, holding by
holding (F4 Quality); P6 permanent-loss line beside R; P7 E&P reads TTF, issuer Bear debt-service
test (Step 1, F4 item 6); P8 equity-drop Watch rule (status scale, F9); P9 cross-asset Bear check
(Step 10); P10 ultimate recovery for restructurings (F4 item 4); P11 credibility-weighted manager
adjustment (F4 item 5); P12 selection and workout records (F4 item 7); P13 Dimson beta against the
index (F5). P4 and P14 not implemented.

Change note 2026-11-29.2 (user, 29 Nov 2026: "The loss-level should reflect market segment and
expectation of cycle and fundamentals of economy … These needs to be individual judged."). Fund
credit loss on the **performing book** now follows the market's default path for the fund's
segment (FTD × LGD from this baseline, sector-mapped, × the fund's quality q), not the manager's
own record; the record is a cross-check, and departing from the market needs a founded judgement
of the manager (quantified in 29.3 by a credibility weight). Stressed bonds stay individually judged from today's mark (a further loss or a
recovery opportunity). Holding today's named-loss level as a rule for future years is not used.

Change note 2026-11-29.1 (user, 29 Nov 2026: "If spread is not widening, why is not return following
NIBOR"). Fund credit loss: the allowance for defaults not visible today now applies in **every
year, 2027 included**, so with flat spreads and steady defaults the excess over NIBOR is a steady
margin and the return follows NIBOR. The one-off spread MTM from today's stub spread back to the
Base path is shown on its own line and named as one-off.

A Bear/Base/Bull baseline for the Nordic high-yield bond market. It answers two questions:

1. **Market:** what NOK total return should a Nordic HY investor expect, year by year, which
   default and loss rates sit behind it, and what named events would move it?
2. **Funds:** for a named Nordic HY fund, what net return can it deliver on that baseline, how
   much of its yield is compensation for losses, and how does it behave in Bear?

It is a testable hypothesis with explicit risks, not a news summary or a fund recommendation.

**Position in the chain.** It sits beside the sector BBBs and below [[oil-market-bbb]]. Energy is
the largest risk block in Nordic HY (Norwegian corporate HY at year-end 2025: Oil Service 15%,
O&G E&P 10%, Shipping 10% of NOK 499bn outstanding `[F]`, Nordic Trustee 2025 report), so energy
issuers are translated from the existing baselines, never re-forecast:

**Oil path ([[oil-market-bbb]]) → E&P cash flow; rig activity ([[rig-market-bbb]]) → drillers;
OSV market ([[supply-market-bbb]]) → OSV and subsea owners; tanker market ([[oil-shipping-bbb]]) →
tanker issuers → sector default and loss rates → market loss rate.** The non-energy part runs on
the skill's own macro block: **Nordic GDP, unemployment and the NIBOR path → refinancing cost and
cash flow of leveraged issuers → default and loss rates.** Spreads and the NIBOR path then give
carry and mark-to-market.

**Scope:** Nordic corporate HY bonds (NO, SE, DK, FI ISINs, plus XS bonds from Nordic issuers
when a fund holds them), all currencies (NOK, SEK, EUR, USD), FRN and fixed; NIBOR and the
Norges Bank policy rate path; STIBOR, EURIBOR and SOFR only as hedge-carry inputs; Nordic GDP,
unemployment and inflation as default drivers; defaults, restructurings and recoveries; Nordic HY
funds in fund mode. **Out of scope:** oil price (→ [[oil-market-bbb]]; read only); rig, OSV and
tanker markets (→ sector BBBs; read only); equity valuation of an issuer (→ [[iaf-valuation]]);
investment-grade corporates, covered bonds and government bonds except as the secondary
"IG / bank capital" row used when a fund holds them; personal tax and suitability advice.

## Standing parameters

- **Time grid = IAF grid:** stub (remaining quarters of the current year) + 3 full calendar years,
  now Q4 2026 + 2027–2029. Roll forward with the first run each January: the first year becomes
  "realised" (forecast vs actual) and a new end year is added. Rolling is not a reset.
- **Year-1 by quarter for the rate block only** (policy rate and 3M NIBOR): FRN coupons reset
  quarterly, so the quarterly path drives Year-1 carry. Spreads, defaults and returns are annual.
- **Return basis:** total return in **NOK**, foreign-currency bonds **hedged to NOK** (the hedge
  swaps the foreign base rate for NIBOR, see Return model). Nominal, calendar-year, before tax.
  Market rows are **before fees**; fund rows are **after the fund's ongoing fees**.
- **Rates in % p.a., spreads in bp, default rates in % of outstanding volume, LGD in %.**
- **Point value + range** for every scenario figure. Fund analyses use the point value; the range
  shows uncertainty inside the scenario.
- **Base = the decision case, and it is a forecast** set on the turn calls (Leading view), not on
  the last monthly print. Bear and Bull are stress tests tied to named catalysts. **25/50/25** is a
  labelled convention for optional weighted figures — never a probability; turn-call probabilities
  are our own stated estimates.
- **Stub has no scenario spread** (IAF rule): the same value in all three scenarios. Stub return =
  quarter-to-date actual index return + carry for the rest of the quarter at today's yield less
  the Base loss rate pro rata. Stub NIBOR = fixings to date + the Norges Bank path for the rest.
  Scenarios diverge from Year 1.
- **Yield is a promise, not an expectation.** Expected return always deducts expected credit loss
  and shows mark-to-market separately. A quoted yield is never used as an expected return.
- **Minimum change (convention):** a point value moves only if the evidence moves it by at least
  25 bp (policy rate, NIBOR annual average), 50 bp (spread), 1.0 pp (market default rate; 2.0 pp
  for a sector row), 10 pp (LGD), 0.5 pp (GDP growth) or 1.0 pp (annual expected return).
  Smaller moves are noted, not applied. The threshold governs the **size** of a move, not its
  **timing**: a move called on leading indicators is applied now if it clears it.
- **Staleness:** the baseline is stale after 30 days, after a Norges Bank rate decision or
  Monetary Policy Report, or when `docs/oil-market-bbb.md` (or a sector BBB used for an energy
  row) gets a newer baseline date whose downstream section flags a change. Fund analyses treat a
  stale baseline as provisional.
- **Fund decision rule: yield versus risk** (revised 2026-10-06 on user input; the conventions
  below may be changed by the user). High yield is not equity: there is no fixed required return
  like IAF's k. A fund is judged on **how much excess return it earns per unit of risk**, compared
  with the market.
  - **E (reward)** = Base expected net excess return over 3M NIBOR, window average, after fees and
    expected loss.
  - **R (risk)** = stress loss = Base 2027 return − Bear 2027 return, in pp. It captures credit
    duration, credit quality, sector tilt (oil) and spread beta in one number. Single-name
    concentration is shown separately as the single-name stress.
  - **Permanent loss** (check beside R, not a verdict input; 29.3) = Base window − Bear window, pp
    a year, and its ratio to the market's. R is mostly temporary 2027 MTM and misses the Bear
    default peak in 2028; this line catches a fund that defaults late (long-dated, low quality).
    If it ranks a fund differently from E / R, say why in the verdict.
  - **Reward-to-risk ratio** E / R. The **market reference** is the Nordic HY index's own ratio
    after a typical fund fee of 0.6% (convention): E_mkt = market Base window excess − 0.6.
  - **Verdict:**
    - **Attractive:** E / R ≥ the market reference ratio and E ≥ 1.0 pp.
    - **Marginal:** E / R between 75% and 100% of the market reference, or E between 0.5 and
      1.0 pp.
    - **Unattractive:** E / R below 75% of the reference, or E < 0.5 pp (a money-market fund does
      as well).
  - Also report the old absolute test (NIBOR + 2.0 pp) for orientation only, whether the fund
    **preserves capital in Bear** (cumulative Bear window ≥ 0), and the worst Bear calendar year.
  - A low yield is not a fault in itself. Funds holding better-rated paper, IG or bank capital earn
    less and lose less; the ratio, not the yield, decides.
  - **Reference fund: Arctic Return** (added 2026-10-11 on user input: "a reference point with an
    excellent track record"). It is short-dated, internally rated investment-grade Nordic credit:
    the low-risk alternative to the HY funds.
    - It is run through the same model (fund mode, Step F10) and shown as its own row. It is not
      graded on the HY verdict, since E ≥ 1.0 pp is a HY hurdle.
    - **Step-up ratio** for every HY fund = (E_fund − E_ref) ÷ (R_fund − R_ref): the extra excess
      return per unit of extra stress loss for moving from the reference to the fund.
    - Compare it with the **market step-up** = (E_mkt − E_ref) ÷ (R_mkt − R_ref), where E_mkt is
      after the 0.6% fee convention.
    - A fund whose step-up is below the market's is paid less for the extra risk than the index
      would pay. Report it beside E / R; it informs the verdict, it does not replace it.
- Rows, series and definitions below are fixed. Changing one is a method change and goes in the
  change log.

## Files

- Skill: `.claude/skills/hy-market-bbb/SKILL.md` (this file only, no reference files).
- Inputs (read only): `docs/oil-market-bbb.md`; for energy rows `docs/rig-market-bbb.md`,
  `docs/supply-market-bbb.md`, `docs/oil-shipping-bbb.md`; the Interface of
  `docs/equity-market-bbb.md` for the cross-asset Bear check only (Step 10); company analyses `docs/*-analysis.md`
  for issuers already analysed (e.g. DOF: Bear balance-sheet survival); the IAF skill
  `.claude/skills/iaf-valuation/SKILL.md` for the time grid and scenario convention.
- Outputs:
  - `docs/hy-market-bbb.md` — one running market baseline. Baseline date in the H1.
  - `docs/hy-issuers.md` — the **master watchlist** (every held name with a status on the one
    status scale, its entry and its outcome record), the company bond assessment (expected return
    and risk per bond) and the Stamdata distress screen (Step F9). The market file and the fund
    file read their at-risk names from it (revised 2026-10-18).
  - `docs/hy-funds-analysis.md` — one running fund file: comparison table plus one section per
    fund. Funds are compared side by side, so they share one file. **Fund facts, performance and
    verdicts only** (user instruction, 2026-10-11.8): no allocation splits or proposals, no
    portfolio or pension views and no user holdings. Those belong in `docs/portfolio-overview.md`.
- Git holds the history, so the previous version is read from the file before it is overwritten.
- Write with Write/Edit, then **read the file back** and check every table and number. An answer
  in the conversation alone is not delivery.

## Universe, rows and series

**Universe:** Nordic corporate HY as classified by Nordic Trustee / Stamdata / Nordic Bond Pricing
(NT report "Definitions"): official rating where it exists; for unrated bonds, a bond is HY when
its spread is above the IG threshold set from comparable rated IG bonds (± 1 year duration, same
seniority and segment, two-week average prices; reclassification needs 3 months of prices). This
is a statistical split, not a credit view. Non-Nordic issuers in the Norwegian market (48% of
Norwegian corporate HY in 2025 `[F]`) are inside the universe.

| Row | Definition | Default series | Spread / return series | Role |
|---|---|---|---|---|
| **Nordic HY — total** | Nordic corporate HY, NO/SE/DK/FI ISIN | NT first-time default rate (FTD), LTM, Nordic corporate HY | Spread: Nordic HY credit spread (anchor series below); return: NBP Nordic HY aggregated benchmark index (NOK) | Core BBB |
| **Norway HY** | NO ISIN corporate HY | NT FTD, Norwegian corporate HY | NBP Norwegian HY aggregated index; Norway HY credit spread | Core BBB |
| **Sweden HY** | SE ISIN corporate HY (real-estate heavy) | NT FTD, Swedish corporate HY | NBP Swedish HY index | Core BBB (Base + range; Bear/Bull when a fund needs it) |
| **O&G E&P** | NT sector "O&G E&P" | NT sector FTD | Sector spread from fund reports / new-issue spreads | Core BBB, linked to [[oil-market-bbb]] |
| **Oil Service** | NT sector "Oil Service": drillers, OSV, subsea, seismic, FPSO/accommodation | NT sector FTD | As above | Core BBB, linked to [[rig-market-bbb]] and [[supply-market-bbb]] |
| **Shipping** | NT sector "Shipping": tankers, dry bulk, containers, car carriers, other | NT sector FTD | As above | Core BBB; tanker part linked to [[oil-shipping-bbb]], rest judged here |
| **Real Estate** | NT sector "Real Estate" (mostly Swedish) | NT sector FTD | As above | Core BBB |
| Finance (non-bank) | Consumer lenders, debt collectors, payment and investment companies | NT sector FTD | — | Secondary |
| Industry | NT sector "Industry" | NT sector FTD | — | Secondary |
| Consumer | NT "Convenience Goods" + "Consumer Services" | NT sector FTD | — | Secondary |
| Seafood, Transportation, Telecom/IT, Utilities, Other | NT sectors | NT sector FTD | — | Secondary (Base only) |
| IG / bank capital | Nordic IG corporates, bank T2 and AT1 held by funds | — (not a default row) | Spread context only | Secondary, used only for fund mapping |

- **Core rows** get full Bear/Base/Bull for default rate, LGD and spread, with ranges and
  mid-cycle. **Secondary rows** get a Base point + range; Bear and Bull only when a fund analysis
  needs the row. Confidence is stated on each.
- Sector rows follow **Nordic Trustee's sector labels** so the default series stays on one
  definition. A fund's own sector labels are mapped to these rows in fund mode, with the mapping
  shown.
- Add a row when a fund analysis needs it and records the gap. Log it as a method change.

**Fixed series:**

| Series | Definition | Unit | Role |
|---|---|---|---|
| Policy rate | Norges Bank key policy rate (Norges Bank API `IR/B.KPRA.SD.R`) | % | Rate block anchor |
| 3M NIBOR | NIBOR 3 months, administrator Norske Finansielle Referanser (NoRe) | % | FRN base rate; carry |
| NIBOR proxy (daily) | Norges Bank 3M Treasury bill (`GOVT_GENERIC_RATES/B.3M.TBIL`) and NOWA (`SHORT_RATES/B.NOWA.ON.R`) | % | Daily check when NIBOR fixings are not at hand; never relabelled as NIBOR |
| NIBOR–policy spread | 3M NIBOR − policy rate, same date | bp | Bank funding premium; normally positive and small |
| Swap rate | NOK swap rate at the market's fixed-rate duration (press/bank data) | % | MTM of fixed-rate bonds |
| Hedge carry | Base-rate differential: 3M NIBOR − 3M SOFR / EURIBOR / STIBOR | pp | Converts foreign-currency yields to NOK hedged |
| **Credit spread (anchor)** | "Kredittpåslag Norge / Norden" as quoted monthly in the Heimdal Høyrente report (underlying index provider to be confirmed and recorded) | bp | Spread path and mark-to-market |
| New-issue spread | NT average issue spread: FRN margin; fixed = coupon − swap | bp | Pricing of new risk; per sector in the NT report |
| **Market return (annual)** | NBP Nordic HY aggregated benchmark index, NOK base (SE+NO ISIN, issue ≥ 300m, market-cap weighted, total return) | % | Forecast vs actual |
| Market return (monthly) | DNB Carnegie Nordic HY and Norwegian HY index returns as quoted in fund reports | % | Tracking between NT reports; tagged `[E]`, never mixed with NBP in one comparison |
| **FTD rate** | NT: new first-time defaults over the last four quarters ÷ total outstanding (volume), quarterly LTM | % | Default anchor |
| Global context | ICE BofA Euro HY OAS `BAMLHE00EHYIOAS`, US HY OAS `BAMLH0A0HYM2` (FRED) | % | Context only; never a Nordic series |

## Definitions and units

| Term | Definition |
|---|---|
| **Default (NT)** | "Any non-payment or change to bond terms where investors are not adequately compensated." Includes missed coupon or principal, bankruptcy, and distressed amendments (interest deferral or PIK without compensation, maturity extension, haircut, debt-to-equity conversion) |
| **First-time default (FTD)** | The first time a bond defaults; a re-default of the same bond is not counted again. FTD rate = FTD volume in the last 4 quarters ÷ total outstanding volume (NT) |
| Distressed exchange | A restructuring by bondholder vote or written resolution that leaves holders with less than the original claim in value or time. Counts as default |
| Routine amendment | A bondholder vote on a waiver, tap, security change or call that compensates holders (fee, higher coupon). Not a default; logged as a warning sign only when it relaxes a covenant to avoid a breach |
| Recovery | Value received per 100 of claim. **Market recovery** = bond price about 30 days after the default event `[A convention]`; **ultimate recovery** = value of cash, new bonds and equity received at the end of the restructuring. State which one |
| LGD | 1 − recovery (on the same basis) |
| **Expected loss (EL)** | Default rate × LGD, % of the portfolio per year |
| Credit duration | Spread duration: price sensitivity to the credit spread (≈ time to maturity or call for FRNs) |
| Rate duration | Price sensitivity to the swap rate. ≈ 0.1–0.25 years for an FRN; the fixed-rate share drives it |
| Yield after fees | Fund-reported running yield after the management fee. Check whether distressed bonds are capped (Fondsfinans caps each bond at 30%) |
| Running spread | Yield − base rate of the same currency; for a fund, implied as (yield after fee + fee) − 3M NIBOR on NOK-hedged portfolios |
| Distress ratio | Share of outstanding volume priced below 80 or above 1,000 bp spread. Leading indicator of defaults |
| Maturity wall | HY volume maturing per year in the window (NT/Stamdata) |
| Watchlist | Every bond with a status other than Performing on the status scale below. One master list in `docs/hy-issuers.md` (held names); the market file adds only names that are not held, on the same scale |
| Outcome record | For every name that enters the watchlist: entry date, entry price and status; for every exit or status change: date, new status or outcome (defaulted, cured, repaid, sold, matured). Names never just disappear from the list. It calibrates the status values |

**Rating → one-year default probability** (long-run global corporate averages, approximate, S&P
Global annual default studies `[E]`; confirm the exact values when the study is read). Used for
fund quality (Step F4). Applied to manager-internal ratings with that caveat.

| Rating | A or better / deposits | BBB | BB+ | BB | BB− | B+ | B | B− | CCC/C | Equity |
|---|---|---|---|---|---|---|---|---|---|---|
| PD % p.a. | 0.05 | 0.15 | 0.3 | 0.5 | 0.9 | 1.9 | 3.0 | 5.5 | 26 | n/a (price risk) |

**Status scale** (one scale for the market watchlist, the company bond assessment and the funds;
revised 2026-10-18, replacing the separate Step 5 buckets and the F9 statuses). The status value is
the one-year Base default probability of the status `[A]`, recalibrated from the outcome record:

| Status | Rule (the most severe status that applies) | Status value (1-year PD) |
|---|---|---|
| Performing | None of the below | Its row's FTD path × q_bond (the performing-book rate, F4 item 5; F9 item 3); the market uses a background rate |
| Watch | Price ≥ 90 with a named warning: weak results, owner support needed, recapitalised or post-restructuring, a recent price fall, or a non-routine notice whose purpose is not yet read; or, for a **listed issuer**, shares down ≥ 30% in three months or equity market value below ~0.5× its bond debt `[A]` (29.3: equity leads the bond in a thin market) | 5% |
| Stressed | Price 80 to below 90 | 10% |
| Distressed | Price 60 to below 80 | 20% |
| Deep distress | Price below 60 | 50% |
| Vote or standstill | A non-routine bondholder vote, a standstill, events of default, or a payment inside its grace period | 50% |
| Maturity flag | Maturity inside 12 months without announced refinancing (combines with a price status: use the higher value) | 30% |
| In restructuring | A distressed amendment or exchange adopted, or a payment default: an FTD under the NT definition | In default; valued on its own (F4 item 4) |

- The price is the latest observed price, with its date. A price older than one month is
  **stale**: the status still follows it, but the bond is listed in Data gaps with the share of
  each fund's named loss it carries.
- A price exactly on a band edge belongs to the band above it in price (80.0 is Stressed, not
  Distressed). Show the PD at the neighbouring band as a sensitivity when a bond sits within one
  point of an edge.

- **Default rates are volume-weighted** (NT basis). An issuer-count rate is a cross-check and is
  labelled as such.
- **FTD, not total defaults, drives EL.** A re-default hits bonds already marked down; counting it
  again would double count the loss.
- Never mix rates from different bases in one comparison: NBP vs DNB Carnegie index returns, NT
  FTD vs a bank's issuer-count default rate, BofA OAS vs Nordic FRN margins.

## Return model

Per row (or fund), scenario s and year t, all in NOK hedged:

```
B_t     = average 3M NIBOR in year t (scenario rate path)
S_t     = average running spread in year t (start-of-year spread, moved with the scenario path)
Carry_t = B_t + S_t                                   (− fees for a fund)
EL_t    = DR_t × LGD_t                                (FTD rate × loss given default)
MTM_t   = − D_credit × (S_end − S_start) − D_rate × (swap_end − swap_start)
R_t     = Carry_t − EL_t + MTM_t                      expected total return, NOK
Excess_t = R_t − B_t                                  return above money market
```

- **Hedging:** a USD bond hedged to NOK earns its USD yield + (NIBOR − SOFR) over the hedge
  period; EUR and SEK likewise with EURIBOR and STIBOR. A fund that reports a NOK yield has done
  this conversion; check that it has.
- **FRN vs fixed:** FRN carry follows the NIBOR path; fixed-rate carry is locked until maturity
  and carries swap MTM. Use the fixed-rate share or the reported rate duration — never assume an
  all-FRN portfolio.
- **Spread MTM is mostly a timing effect.** A spread widening in Bear Year 1 is earned back as
  higher carry and pull-to-par later, unless it is realised through a default. Show MTM per year
  so the path is visible; the 3-year total nets most of it out.
- **Calls and pull-to-par:** Nordic HY bonds are mostly callable at a premium. Yield-to-maturity
  overstates carry on bonds trading above the call price; use yield-to-worst where the source
  gives it, and say which yield a figure is.
- **Distressed bonds:** a bond trading at 50 shows a yield of 30%+; most of that is expected loss.
  Either the source caps it (state the cap) or the fund analysis removes it and prices the bond on
  its recovery case. Never put an uncapped distressed yield into carry and a market EL on top
  without stating the overlap.
- **Mid-cycle return** = neutral NIBOR + normal spread − normal EL, with no MTM.
- **Index vs fund: who carries the credit loss** (added 2026-10-06 on user input). A bond either
  defaults or it does not. A bond that does not default loses nothing: it earns its yield and
  pulls to par. A bond that defaults loses its price minus the recovery.
  - **Market rows** (an index of every bond, including those that will default, unnamed) use DR ×
    LGD, as above.
  - **Funds and single bonds** carry two parts (29.2 rule): **named bonds judged at risk** are
    valued one by one from today's price (F4 items 1–4, Step F9); the **performing book** carries
    the market's expected loss for its segment, Σ performing weight × row FTD path × LGD × q (F4
    item 5), because some of today's performing bonds will default and they cannot be named. A
    single performing bond's Base EL = its row FTD × q_bond × LGD (F9 item 3). The named bonds are
    never charged the row rate as well.
- The formula is linear: convexity, reinvestment timing, swing pricing and transaction costs are
  ignored and named as such.

## Data sources

Primary data beats commentary. Every figure states source, definition, unit and both observation
and publication date. If a connector or page fails, say so and use the next source. Never fill a
gap with an invented number.

| Need | First choice | Fallback / cross-check |
|---|---|---|
| Brent path, long end, mid-cycle, disruptions | **`docs/oil-market-bbb.md`** | — never a connector or own estimate |
| Rig, OSV and tanker market paths for energy issuers | **`docs/rig-market-bbb.md`, `docs/supply-market-bbb.md`, `docs/oil-shipping-bbb.md`** | — never an own sector forecast |
| Market size, sector shares, issuance, FTD rates (total, Energy, sector), issue spreads, index returns, covenant mix, definitions | **Nordic Trustee "Nordic Corporate Bond Market Report"** (annual, published ~February; 2025 edition: `nordictrustee.com/app/uploads/2026/02/Nordic-Corporate-Bond-Market-Report-2025.pdf`) | Ocorian knowledge hub (Nordic Trustee is an Ocorian company; older reports have moved to `ocorian.com`) |
| Bond master data, outstanding volumes, notices, defaults, bondholder meetings, written resolutions | **Stamdata** (`stamdata.com`: News with tags, Statistics, Calendar) — one bond or issuer at a time in the in-app browser | Nordic Trustee "Ongoing" page (initiated voting procedures, notices) |
| Issuer announcements: results, refinancing, bondholder meetings, standstills | **Nordic Financial** `search_filings` with `source="newsweb"` + `ticker` + `fiscal_year` (Oslo-listed issuers and Nordic ABM bonds) | FinancialFilings `filings_list`; issuer IR; Swedish issuers via MFN / Cision |
| Issuer financials (leverage, liquidity, maturities) for watchlist names | **Nordic Financial** `company_research` / `parse_pdf_to_text` on the IR PDF | FinancialFilings `companies_financials_retrieve` |
| Policy rate, NOWA, T-bill and government yields | **Norges Bank API** `https://data.norges-bank.no/api/data/<flow>/<key>?format=csv&lastNObservations=N&locale=en` (`IR/B.KPRA.SD.R`, `SHORT_RATES/B.NOWA.ON.R`, `GOVT_GENERIC_RATES/B.3M.TBIL`, `B.10Y.GBON`) | FRED `IR3TIB01NOM156N` (3M interbank, OECD monthly), `IRLTLT01NOM156N` |
| **Market NIBOR path (the Base NIBOR path, 18 Nov rule)** | **NOK swaps against 6M NIBOR**, 1Y–5Y (bluegamma.io `nok-swap-rates`, live, tested 18 Nov 2026; Cbonds IRS pages mask the values): year-k forward ≈ k × S(k) − (k−1) × S(k−1); shift to calendar years by weight; 3M = 6M − the 3M/6M basis (~0.10 pp `[A]` until a basis quote is read) | **Norges Bank API** `GOVT_ZEROCOUPON/B.<tenor>` (6M–10Y, daily): 1-year forwards between calendar year-ends + the NIBOR–T-bill spread (3M) `[A]`. Use the average of the two routes when they differ by < 0.15 pp; otherwise explain |
| Financial conditions (signpost) | **Norges Bank API** `FINANCIAL_INDICATORS/D.FCI_TOTAL` and subcomponents (`FCI_STOCK`, `FCI_FEX`, `FCI_LENDINGRATES`, `FCI_HOUSING`); positive = tighter (2008 +7, Mar 2020 +4, mean +0.5 since 2007) | — |
| Norwegian activity by sector (signpost for energy and non-energy issuers) | **Norges Bank API** `REGNET` (Regional Network, quarterly: output, employment plans, capacity, by sector incl. `OLJE_TOT` oil services) | Regional Network report |
| Fiscal policy: SOBU (NOK bn, % of mainland trend GDP), withdrawal rate vs 3%, budget indicator, fund share of state spending | **Nasjonalbudsjettet** chapter 3 figure data on regjeringen.no: `…/kap_3_nb_<year>-filer/sheet002.htm` (SOBU % of trend GDP, 2001–), `sheet003.htm` (budget indicator), `sheet004.htm` (withdrawal rate vs expected real return), `sheet005.htm` (fund share of state spending), `sheet006.htm` (GPFG value, weekly). HTML tables, Windows-1252, decimal comma; read with `py` | Revidert nasjonalbudsjett (May); Prop. 1 S; NBIM for the live fund value |
| Drivers of changes in the Norges Bank path | MPR dataset sheet **Data K** (cumulative contributions: output gap, exchange rate, inflation, wage costs, foreign rates, smoothing) | MPR text |
| Policy rate path (Base anchor), Norwegian macro projections, neutral rate | **Norges Bank Monetary Policy Report** (March, June, September, December) and rate decisions; MPR dataset sheet **Data D** = Table 3 (annual CPI, policy rate, **I-44**, GDP …) | Norges Bank Expectations Survey; Regional Network |
| 3M NIBOR fixings | NoRe (administrator; check the publication delay) | Bank rate pages, press; FRED `IR3TIB01NOM156N` (monthly, lagged) |
| STIBOR, EURIBOR, SOFR (hedge carry) | Riksbank / SFBF (STIBOR), EMMI (EURIBOR), FRED `SOFR` | AllRatesToday `get_official_rates` for central-bank tables |
| Swedish, Danish, Finnish policy rates and projections | Riksbank MPR, Danmarks Nationalbank, ECB (Finland) | FRED |
| Norway GDP (mainland and total), unemployment, bankruptcies | **SSB API** `https://data.ssb.no/api/v0/no/table/09190` (quarterly national accounts) and `09189` (annual); SSB bankruptcy statistics | FRED Eurostat series `CLVMNACSCAB1GQNO` (total GDP, chained euros) |
| Sweden, Denmark, Finland GDP | Statistics Sweden (SCB), Statistics Denmark, Statistics Finland | FRED Eurostat series (`CLVMNACSCAB1GQSE`, `…DK`, `…FI` — check the id with `fred-search-series`) |
| Norway inflation (CPI, CPI-ATE; monthly 12-month rate, published ~10th of the next month) | **SSB API v2** table **14706** (derived series incl. CPI-ATE, 2025 = 100, from 1995): `https://data.ssb.no/api/pxwebapi/v2/tables/14706/data?lang=en&valueCodes[KPIavledetSerie]=KPI,KPI-JAE&valueCodes[ContentsCode]=Tolvmanedersendring&valueCodes[Tid]=from(2015M01)` | SSB table 14700 (CPI by group) |
| Wages, CPI, CPI-ATE, money-market rate, I-44: annual actuals and SSB forecasts (real wages = wages − CPI) | **SSB API v2** table **12880** ("Main economic indicators. Accounts and forecasts", codes `Aarslonn`, `KPI`, `KPIJAE`, `PengemRente`, `ImpVKroneKurs`; updated with each Economic Survey) | Norges Bank MPR Table 3 (Data D) |
| GDP forecasts (Base anchor `[E]`) | Norges Bank MPR, SSB forecasts, Riksbank, Finance ministries' budgets | IMF WEO (April, October), OECD Economic Outlook (June, December), European Commission (spring, autumn) |
| Monthly index returns, spreads, market colour, fund metrics | **Fund monthly reports**: Heimdal (`heimdalfondene.no` → Markedsrapporter), Fondsfinans (`fondsfinans.no/nyheter/rapporter/`, monthly "Markedsrapport", HY pages near the end), Sissener (`sissener.no` → monthly reports) | Morningstar factsheets; Nordnet; Finansportalen (fees) |
| **Full fund holdings** (weights; prices where available) | **Fondsfinans:** `fondsfinans.fundlist.com/details/holdings/<ISIN>`; the page embeds Morningstar data in `__NEXT_DATA__` (each holding's weight, market value in NOK, nominal, currency, maturity; credit-quality breakdown; calendar-year returns since 2016). **Heimdal:** `heimdalfondene.no/fondsportefolje-heimdal-hoyrente/` and `/fondsportefolje-heimdal-hoyrente-pluss-2/` (HTML table of all holdings with weights, no prices) | Top 10 in monthly reports; annual reports (full holdings, semi-annual) |
| **Sissener holdings** | **Annual / semi-annual report** of Sissener SICAV (`irp.cdn-website.com/411e317f/files/uploaded/Sissener+SICAV_Annual+Report_<date>…pdf`): full statement of investments (nominal, cost, market value, % of NAV) and industrial and geographical classification. Use `pdftotext -raw` on the statement pages; `-layout` scrambles the columns. **Nordnet** fund page ("Største eierandeler" via "Se alle"): top ~25 holdings at month-end (Morningstar), read in the in-app browser | Monthly report (top 10) |
| Fund rules: mandate, limits, fees, liquidity terms, share classes | **Prospectus, vedtekter and PRIIPs KID** from the manager's site | Finanstilsynet register; annual and half-year reports (holdings) |
| Global HY context | **FRED** `BAMLHE00EHYIOAS`, `BAMLH0A0HYM2`, `BAMLH0A3HYC` (CCC) | Moody's / S&P default outlooks via press `[E]` |
| FX for hedge and conversion | **Yahoo** spot; **AllRatesToday** `get_rates_authenticated` with `time` | — |
| Research and press | DNB Carnegie, Pareto, Arctic, SEB credit research via press; Finansavisen, DN, E24, HedgeNordic | `[E]`, grade C, never sole evidence for a default rate |
| Recovery history | Own default log (Procedure Step 5); NHH studies of Norwegian HY recoveries (e.g. 112 defaulted bonds; market-based recoveries on 78 Nordic defaults 2014–2016) | Manager commentary on restructurings `[E]` |

Quirks (observed in the 2026-10-05 build):

- **Nordic Trustee report PDF:** downloads with `curl -sL -A "Mozilla/5.0"`; WebFetch does not
  read it. Each PDF page holds two printed pages. `pdftotext -layout` mixes the two columns; plain
  `pdftotext -f N -l N` (no flag) gives clean text per spread. Charts come out as number lists
  with labels in a separate order: map values to labels from the legend before using them. FTD
  by sector: "Defaults vs. issue spreads" lists sector, FTD rate, average issue spread and volume
  share in that order. Definitions are on the last spread. `pdfinfo` and `pdftoppm` are not
  installed.
- **Stamdata public access** (tested 2026-10-06):
  - the news feed and notice PDFs work;
  - **Nordic Bond Pricing prices** on `/issues/<ISIN>/prices` are licensed (table empty without a
    login);
  - `/issues/<ISIN>/documents` and `/issuers/<id>/news` come back empty when logged out;
  - `/prices/trade-reporting` (Swedish SSMA trade reports) showed no trades for the HY bonds
    tested.
  - So prices come from fund holdings (Fondsfinans/Morningstar), annual reports and press.
- **Stamdata** is a JavaScript app; `curl` gets only the shell. Public content is free for
  non-systematic, non-commercial use; **scraping or systematic download is prohibited**. Read one
  issuer, bond or news filter at a time in the in-app browser and cite what was read. Never bulk-
  download.
- **Nordic Trustee "Ongoing"** (voting procedures, bondholder notices) loads through an API:
  `curl` shows "API error". Use the in-app browser.
- **Norges Bank API** works without a key (tested 2026-10-05: policy rate 4.50 on 2026-10-02,
  NOWA 4.50, 3M T-bill 4.46, 10Y 4.59). **NIBOR is not in the API.** Retested 2026-10-11: 24
  dataflows (`/api/dataflow/all/all/latest`); the useful ones are listed in the table above and in
  the iaf-valuation skill (Norges Bank paragraph). Zero-coupon curve 7 Oct 2026: 12M 4.736, 2Y
  4.781, 3Y 4.733, 4Y 4.679 → 1-year forwards ≈ 4.83 / 4.64 / 4.52 for 2027–29 (government basis).
  FCI 8 Oct 2026: −1.50 (loose). `UNIT_MULT` = 2 in `EXR` means per 100 units.
- **MCP connector `norges-bank`** (installed 2026-10-11): `get_series` reads every flow above
  (policy rate, NOWA, T-bills, government bonds, zero-coupon, FCI) with the same values as the
  direct API; good for the daily checks. It drops series attributes (per-100 multipliers, the
  buy/sell direction in `ANN_FX_SPU`); details in the iaf-valuation skill.
- **Norges Bank MPR dataset** (first run 2026-10-05): the meeting page
  (`norges-bank.no/en/topics/monetary-policy/Monetary-policy-meetings/<year>/<month>-<year>/`)
  links `data-mpr-<n>-<yy>.xlsx`. Sheet **Data A** = quarterly policy-rate path (current and
  previous MPR); sheet **Data E** = quarterly **3-month money-market rate (the NIBOR path)** and
  the money-market premium. Read with `openpyxl` in the Finance `.venv` (see Python in CLAUDE.md). The MPR PDF's
  Tabell 3 gives annual macro projections; use plain `pdftotext -f N -l N` (the `-layout` mode
  shifts the row labels).
- **Riksbank MPR PDF** (`riksbank.se/.../penningpolitisk-rapport-<month>-<year>.pdf`):
  `pdftotext -layout` reads Tabell 2 (GDP, unemployment), Tabell 4 (policy path) and Tabell 10
  cleanly. The decision page also links the xlsx data ("Sifferunderlag").
- **Stamdata news** shows about one week per page of 25 (544 pages in Oct 2026); a quiet stretch
  can fill a page with ten days (page 1 on 24 Oct 2026 covered 13–23 Oct), so read by date, not by
  page count. Read the most
  recent pages and filter rows on distress words (default, deferral, standstill, written
  procedure/resolution, waiver, bankruptcy) in the in-app browser. Individual notice PDFs at
  `stamdata.com/news/api/pdf/<id>` download with `curl` and parse with `pdftotext`. Decline
  optional cookies.
- **Nordic Trustee FTD on two bases:** the quarterly LTM chart (Nordic 2.6% at Q4-25) and the
  annual sector table on average outstanding (Nordic 2.9% for 2025). The LTM chart is the anchor;
  sector rates stay on the table basis. The Nordic sector table omits Oil Service and Shipping;
  the Norwegian table has Oil Service and Finance.
- **cbonds** (NIBOR, NOK swap pages) returns 403. FRED `IR3TIB01EZM156N` (euro 3M) stopped in Jan
  2026; use EMMI or the ECB for EURIBOR.
- **SSB API** v0 answers on table metadata (`09190`, `09189`); query with a JSON POST for values.
- **SSB CPI tables changed in 2026** (tested 2026-10-15): the old v0 tables `03013` (CPI) and
  `05327` (CPI-ATE) stop at Dec 2025. Use the v2 API (`/api/pxwebapi/v2/tables/<id>/data`):
  `14706` (CPI and CPI-ATE monthly), `12880` (annual actuals and forecasts). Find tables with
  `/api/pxwebapi/v2/tables?query=<text>`. The v2 API returns JSON-stat even when `format=csv` is
  asked; parse `value` against the `Tid` index. In `curl`, use `-g` because of the `[ ]` in the
  query.
- **FRED ICE BofA series** keep only 3 years of history since April 2026. Use them for the current
  level and recent trend, not for long-run averages.
- **Fund report metrics are not comparable as printed.** Check per fund: yield before or after
  fee; YTM or yield-to-worst; distressed cap (Fondsfinans: 30% per bond); share-class currency
  (Sissener quotes class-currency yields, e.g. SEK).
  - **Multi-currency funds may quote a local-currency yield blend:** USD, EUR and SEK bonds at
    their own base rates (SOFR, EURIBOR, STIBOR), not NOK-hedged. Sissener, Aug 2026: yield
    7.3% but credit spread ~340 bp.
  - In that case carry = NIBOR + the manager's credit spread × the invested share, not yield −
    NIBOR. The wrong basis understated Sissener's carry by ~0.4 pp a year in the first run.
  - Also check whether cash and short bonds count as cash (Fondsfinans: bonds < 92 days are
    "cash").
- **Heimdal report file names are irregular and not all are linked from the fund pages.** For
  example, Høyrente Pluss Aug/Sep 2026 are `wp-content/uploads/2026/09/Manedsrapport-august-10.pdf`
  and `.../2026/10/Manedsrapport-september-20.pdf`; Høyrente Sep 2026 is
  `Heimdal-Hoyrente-September-2026-3.pdf`. Do not conclude a report is missing because a guessed
  URL returns 404. Check the uploads folder for the publication month, the news page, or ask the
  user for the link.
- **Fund yields can include distressed bonds.** A fund yield that rises while the market spread
  falls (Høyrente Pluss: 8.19% → 9.4% from Jul to Sep 2026 as the market tightened 30 bp) signals
  distressed holdings. Strip the estimated distressed part from carry and show the full-yield case
  as an upside sensitivity.
- **The quoted Nordic spread is not a clean MTM series.** In 2025 the Heimdal-quoted Nordic spread
  widened from 4.2% to ~4.85%, yet the DNB Carnegie Nordic HY index returned +8.4%. Composition
  (record non-Nordic issuance) and the DNB Markets → DNB Carnegie change in Jan 2025 move the
  number.
  - Use spread changes for scenario MTM (forward), but measure a manager's record on index
    returns (relative method, F4 item 7).
  - Year-end anchor values: 2023 6.1% (Norway 5.6%), 2024 4.2% (4.3%), 2025 ~4.85% (~5.2%).
- **Heimdal yield rule:** Heimdal uses the **coupon rate instead of YTM for bonds priced below 70**
  if the issuer pays its coupon (report footnote). Its yields therefore understate distressed
  YTM. A non-paying distressed bond may still be at YTM `[?]`.
- **Heimdal contributions → prices of unpriced bonds** (added 2026-10-06.12). Heimdal publishes
  weights but no prices. Two estimates from the monthly reports:
  - **monthly price move ≈ contribution (p.p.) ÷ the position's weight at the start of the month**
    (the text names the largest positive and negative contributors);
  - **position value = weight × fund size (NOK m)**, tracked from report to report. A fall with
    no news of a sale is a price fall (trades and coupons blur it).
  - Example, HX (Oct 2026): Pluss −0.56 p.p. in August at ~2.2% weight → about −26%; Høyrente's
    HX value fell from NOK ~240m (Jan) to ~153m (Sep), −36%. So the price is roughly 50–60 if it
    started 2026 near 85–90 `[E]`.
  - Use the same method for Trustly, Intrum, Convene, Norse and other Heimdal-only names before
    falling back to an assumed price.
- **Holdings pages (first read 2026-10-06):**
  - **fundlist (Fondsfinans):** Morningstar lists ~99 lines = ~78% of NAV (cash and the smallest
    positions are left out). **Price** = market value (NOK) ÷ (nominal × FX at the portfolio
    date) × 100. That price includes accrued interest; use AllRatesToday `time` for the FX.
    Fondsfinans 31 Aug 2026: only Hofseth (77) below 80; 3.6% of NAV below 90.
  - **Heimdal:** a plain HTML table with names and weights (no prices); updated around month-end.
    Group lines by issuer (several ISINs per issuer) and by type: boligkreditt = covered bonds,
    "Kontanter" = cash, "Valutaterminer" = FX forwards.
- **Fondsfinans annual report** (`fondsfinans.no/wp-content/uploads/<yyyy>/03/Arsrapport-<yyyy>-SFDR*.pdf`):
  - the HY portfolio statement (~3 pages) lists each holding with ISIN, currency, nominal, cost,
    **market price**, market value and % of the fund, plus bank deposits and FX hedges by
    currency;
  - parse with `pdftotext -raw` (`-layout` shifts the name and ISIN columns);
  - comparing year-end prices with the latest fundlist prices shows which names were added,
    trimmed or exited as prices moved: evidence of the manager's style and workout record.
- **Always convert a price before reading it:** price = market value (NOK) ÷ (nominal × FX) × 100.
  Reading the raw MV ÷ nominal column without FX produced a false "104.5" for Foxway (true 96.3).
- **Morningstar documents** (`global.morningstar.com/.../funds/<id>/documents`) list annual and
  semi-annual reports, but the downloads need a login. Check the fund ID: 0P0000VE1L is Sissener
  Canopus, not Corporate Bond.
- **Arctic Return sources** (first read 2026-10-11):
  - **Monthly Investment Manager Report** (all Arctic funds):
    `cdn.arctic.com/documents/AAM-Documents/InvestmentManagerReport_ArcticFunds_<MMYY>.pdf`, with
    the September issue around mid-October. The fund-information page (top 10, internal credit
    score, composition, monthly returns of class I) is an image: render it with PyMuPDF
    (in the Finance `.venv`; `pymupdf.open(f)[page].get_pixmap(dpi=110).save(...)`) and read
    the picture.
  - Semi-annual and annual reports with every holding, its fair value and % of NAV: from the
    "arctic-funds-plc" documents page. Use `pdftotext -raw`. Price = fair value ÷ quantity; for
    non-NOK lines, divide by the FX rate as well.
  - KIDs per class: `.../AR/PRIIP_Arctic-Return_<class>-Acct.-<ccy>_<ISIN>_EN_<date>.pdf`.
    Supplement: `.../AR/Combined-Supplement-Annex-Arctic-Return-<date>.pdf`.
  - The PRIIP "transaction costs" (0.37%) is an estimate that is already inside returns; do not
    deduct it again.
- **Report locations, Oct 2026:**
  - Sissener: the list at `sissener.no/rapporter`. Files are
    `irp.cdn-website.com/411e317f/files/uploaded/<MM>-<YYYY>+Månedsrapport+Sissener+Corporate+Bond+Fund+NOK-R+Norsk.pdf`
    (from May 2026; earlier "CBF" names).
  - Fondsfinans: `fondsfinans.no/markedsrapport-<month>-<year>/` → PDF
    `wp-content/uploads/<yyyy>/<mm>/Markedsrapport-<month>.pdf`. The HY page is ~p. 26; its
    sector and rating charts are images (render them).
- **NIBOR for a month-end fund yield:** Heimdal states that its yield uses money-market rates at
  month end. Use the same month-end 3M NIBOR for every fund on that date, so their spreads stay
  comparable.
- **Daily fund NAVs between monthly reports** (added 2026-10-24): Yahoo `get_chart` has
  Fondsfinans High Yield B as `0P0001SXZ4.IR` (A: `0P000131AW.IR`), daily NAV in NOK. On fundlist,
  the `DayEnd` NAV block gives `ClosePrice`, `M0` (= year to date) and `M1` (= trailing month, not
  month to date). Month-to-date = NAV today ÷ NAV at the last month-end − 1. It is a fund proxy for
  the index month (`[E]`), never the index itself. Heimdal funds are not on Yahoo.
- **FRED `fredgraph.csv` can hang** in `curl` without output: always pass `-m 25` (and a
  `timeout`), and retry once; it answered on the second try on 2026-10-24.
- **Morningstar return series on fundlist** (`HistoricalPerformanceSeries` in `__NEXT_DATA__`):
  - `Frequency: "Q"` series are **12-month returns to each 30 Sep**;
  - `Frequency: "Y"` series are **calendar-year returns**.
  - Use the Y series for calendar-year records, and check the dates before labelling a number with
    a year.
  - `CreditQualityBreakdown` codes: 2 AAA, 3 AA, 4 A, 5 BBB, 6 BB, 7 B, 8 below B, 9 not rated.
- **Fondsfinans sister funds** (High Yield and Kreditt) are run by the same managers from the same
  bond list. Kreditt holds smaller weights of the same HY names, plus bank capital (AT1/T2) and IG.
  - Both share one manager record (F4 item 7).
  - Spread beta of Kreditt to the HY path is 0.85 `[A]`. That is conservative: 2016–25 excess
    volatility was 0.73 × High Yield's, and the 2020 shock was ~0.55 × High Yield's.
  - Fundlist holdings pages can be newer than the monthly report: Kreditt was at 30 Sep when read on
    11 Oct.
- **Prospectus beats factsheet:** the Fondsfinans HY web page states rate duration 0–5 years and
  credit duration ≤ 5, while the Morningstar factsheet states ≤ 4 and 0–2 (2026-09). Record the
  conflict and use the prospectus/vedtekter.
- **Mandate changes break track records:** Heimdal Høyrente changed from mainly Norwegian to
  mainly Nordic (up to 25% outside the Nordics) on 2025-11-28. Returns before such a date are a
  different product.
- **Press telegrams** (Placera, MFN) on fund months can carry the wrong year in search snippets;
  check the date in the article itself.
- Paid databases (Bloomberg, Stamdata licence, NBP index data, DNB Carnegie index history) are not
  available. Monthly spread and index history is built from fund reports, so keep one source per
  series and record its first observation.

## Data discipline

- Tag every number: `[F]` reported fact · `[E]` external forecast or secondary claim · `[A]` own
  assumption · `[?]` unknown. Missing news of defaults is not evidence of no defaults: Nordic
  restructurings often run as written resolutions with little press.
- For each finding: (1) the fact, (2) what it means for loss (volume affected, likely recovery,
  sector), (3) whether it changes the model. One default does not move the market rate unless it
  is large relative to the market; a cluster in one sector moves that sector row.
- **One series = one source.** If a source changes, document it and show both values for one
  overlapping date.
- **Never double count:** a bond defaults once in the FTD rate; a distressed yield and an EL
  allowance for the same bond are not both added; a fund's sector exposure is mapped to one row
  each; an energy issuer's stress comes from its sector BBB, not also from the macro block.
- **Managers talk their book.** Fund commentary on "attractive yields" and "limited default
  risk" is `[E]`; Base comes from the default log, the watchlist, the sector baselines and macro.
- **Sample size:** the Nordic market is small; one large issuer moves a sector FTD rate by
  several points. Report the volume and number of defaults behind every sector rate, and give
  rows with fewer than 3 defaults over 3 years a range and "low confidence".
- Known weak data: recovery rates (few published outcomes), sector spreads (no public series),
  monthly default counts between NT reports (own log only), unrated credit quality (fund-internal
  ratings), fund holdings beyond the top 10.
- **User input is input, not a reference.** Links, numbers and drafts are assessed critically
  (what it measures, how fresh, which definition); use what holds, reject the rest, and note the
  assessment in the source appendix.
- **Provenance on every fetched value.** Record the source (connector or publisher plus series,
  ticker or document), the **as-of date** (observation or report date, not the fetch date) and the
  unit and currency. A value without an as-of date is `[?]`. Show the as-of date in every table
  that carries market data, and the oldest input date in the Metadata section.
- **Raw → checked → derived.** Keep the value as fetched in the source appendix before it is
  converted, averaged or adjusted. A derived value names its conversion. A correction never
  overwrites the raw value: record both and say why.
- **Validate before use.** Run these checks on every fetched value. A failed check is flagged in
  the text ("stale", "unverified", "unit check failed"), never silently fixed or dropped:
  - *Units and scale:* % vs bp, price vs yield, NOK vs NOKm vs NOKbn, fund return in % vs NAV level.
  - *Basis and period:* clean vs dirty price, yield to maturity vs to call vs to worst, NOK-hedged
    vs local currency, gross vs net of fees, FRN margin vs all-in coupon.
  - *Staleness:* bond prices and spreads older than 1 week; NIBOR and the policy-rate path older
    than 1 trading day at the time of a run; fund holdings and factsheets older than the last
    month-end report. Older inputs are used only with the flag and their age.
  - *Plausibility:* a bond price move of more than 10 points, a spread move of more than 100 bp vs
    the current document, or a fund return far outside its yield-implied range. Such a jump is
    confirmed in a second source or the primary document before it moves the model. Otherwise it is
    held as `[?]`.
  - *Cross-source:* where two sources cover the same item, compare them. A gap beyond normal noise
    is explained, never averaged away.

## Scenarios

There is no statistical distribution behind defaults waves, oil shocks or rate cycles, so Bear and
Bull are not percentiles.

- **Base:** the most likely path and the decision case for fund analyses.
- **Bear / Bull:** the worst and best reasonably foreseeable paths for Nordic HY returns, each
  tied to **named catalysts** with mechanism, earliest timing and **signposts**.
- **Three drivers, not one.** Each scenario states its **rate path**, its **macro path** (GDP,
  unemployment) and the **[[oil-market-bbb]] scenario** it uses, plus the sector BBB scenarios for
  the energy rows. The mapping is not one-to-one:
  - **Higher NIBOR is not simply Bear.** For an FRN market, higher NIBOR raises carry; it hurts
    through refinancing cost, interest cover and real estate values. Bear is the combination that
    lowers return most, after the carry gain.
  - **High oil is not good for all of HY.** An oil price spike helps E&P and oil service but feeds
    inflation and rates, hitting real estate, consumer and leveraged industry. An oil collapse
    reverses it. Test both directions against the sector weights.
  - **Lags:** defaults follow stress by 2–6 quarters (liquidity runs out, maturities arrive).
    Year 1 is mostly set by the watchlist and the maturity wall; later years by macro, oil and
    refinancing conditions.
  - **Spreads lead, defaults lag.** Spreads widen first (MTM in the shock year), defaults peak a
    year or more later, and the carry earned on wider spreads repays much of the MTM. Show this
    sequence in Bear.
- Consider for each tail a **rates/macro** catalyst (Norges Bank higher for longer or cuts, Nordic
  recession, Swedish property stress), an **energy** catalyst (oil collapse or spike from the oil
  baseline; offshore cycle from the rig and supply baselines) and a **market** catalyst (fund
  outflows, closed new-issue window, global HY repricing). Choose the combination with the most
  relevant stress for return and say why.
- **Historical analogues** for calibration (state the numbers when used): the 2015–2017 oil
  service default wave, the 2020 COVID shock (spreads spiked, defaults limited), the 2022 rate
  shock, the 2023–2024 Swedish real estate stress.
- If a scenario needs an oil, rig, OSV or tanker path the input baselines do not have, flag it for
  the relevant skill — never invent one here.

## Leading view (turn calls)

Spreads lead defaults, but the monthly anchor spread lags the market by up to a month, and the
default log lags the stress by 2–6 quarters. Every run forms a forward view from indicators that
lead the rows, and Base follows it.

| Family | Examples | Typical lead |
|---|---|---|
| L1 Primary market | New-issue volume and pricing vs secondary, taps, pulled or failed deals, sole-led share, covenant terms, refinancing of the next 12 months' maturities | 1–6 months on spreads; 2–6 quarters on defaults |
| L2 Secondary and global credit | Daily or weekly Nordic prices where available, distress ratio, price drift of watchlist names; US and Euro HY OAS, iTraxx Crossover, leveraged-loan prices | weeks to 3 months on the Nordic anchor |
| L3 Rates and macro surprises | Market rate path vs Norges Bank (zero curve), CPI and CPI-ATE surprises, NAV registered unemployment and layoffs notices, bankruptcies, PMI, house prices, Swedish property | 1–4 quarters on NIBOR and defaults |
| L4 Issuer behaviour | Written procedures, standstills, waivers, distressed exchanges, rescue equity, rating actions, insider and owner dealings at stressed issuers | 1–4 quarters on defaults |
| L5 Market pricing | Listed issuers' equity (energy, real estate), HY fund flows (VFF), Oslo energy index, global risk appetite | the market's own forecast |
| L6 Upstream turn calls | The oil, rig, supply, shipping and equity baselines' turn calls for the energy rows and the macro scenario | as the upstream call |

**Fund-implied spread check (every run; user rule 28 Nov 2026).** The anchor spread is monthly and lags;
the funds' daily NAVs do not. Before the turn calls, for each tracked fund (Heimdal Høyrente N,
Høyrente Pluss B, Sissener Corporate Bond R, Fondsfinans High Yield B, Fondsfinans Kreditt B):
1. Read the 1-week, 1-month and 3-month returns from Nordnet's public fund list API
   (`/api/2/instrument_search/query/fundlist?free_text_search=<name>`, `historical_returns_info`;
   in the in-app browser, no login). Fondsfinans classes also on Yahoo (`0P0001SXZ4.IR` FF HY B,
   `0P0001SXZ3.IR` FFK B).
2. Residual = return − carry (yield after fee × months / 12) − rate effect (rate duration × the
   fall in the 2-year NOK swap, with sign) + named losses (published marks of named bonds, e.g. a
   manager's forum post).
3. **Implied spread move = −residual ÷ credit duration.** Show a table per fund.
4. Read it: funds that agree (± 15 bp) give the **market** move; a fund far outside the others
   points to its **own names** (find them in `docs/hy-issuers.md` or the manager's posts). The
   higher-quality funds (FFK, Sissener) are the cleanest market read.
5. The market move is an **L2 Nordic** family reading (independent of the US / Euro OAS, which are
   L2 global context). With a second family it can move the Base spread stub and Year 1 now; it
   always sets the stub spread used for the funds' current-quarter mark-to-market.

**Turn call per core row** (spread, FTD market and energy rows, NIBOR path, GDP): direction vs
Base, size, timing, a **stated probability**, the families behind it, and a **dated reversal
signpost**.

**Rule to move Base:** two or more independent families point the same way (L5 alone never moves
it) and the call's probability is ≥ 60%, and the move clears the minimum change. One family, or
50–60%, is a **watch call**: logged, Base unchanged. The NIBOR path defaults to the market path (Step 2, 18 Nov
rule); a turn call can hold Base away from it only with two families and a named reason. A call against L5 needs a named reason the market is missing.

**Scorecard:** every call gets a dated line; each run marks open calls hit / miss / open against
the realised series (anchor spread, NT FTD, index return, NIBOR fixings) and keeps the hit rate.
Two misses in a row on one family halve its weight in the next call (state it).

## Procedure — market baseline

Two modes, one procedure:

- **Initiate** — "create HY BBB", "new HY baseline", or automatically when `docs/hy-market-bbb.md`
  does not exist. Full research on every step; status "Initial baseline"; no change log values.
- **Update** — "update HY BBB", "oppdater modul" in an HY context, or a recalibration trigger.
  Run every step in order; it is not a menu.

> Updating does not mean "summarise the latest bond news". It means new, thorough research that
> tests whether the current baseline is still right. Start from the last baseline but do not
> anchor on it: every run actively tries to falsify Base. If the evidence is not strong enough to
> change the model, say so explicitly: **HY Market BBB kept unchanged.**

**Step 0 — Setup.** State the revision of this skill and of [[iaf-valuation]]. Note analysis date
(Europe/Oslo), information cut-off, previous baseline date and days since. Roll the window if this
is the first run in a new year. Read the previous `docs/hy-market-bbb.md` and record its point
values, catalysts, signposts, watchlist and open checkpoints — they become the "previous" column
in the change log, and every open checkpoint is closed or carried with a new status.

**Step 1 — Upstream input.** Read `docs/oil-market-bbb.md` and, for the energy rows,
`docs/rig-market-bbb.md`, `docs/supply-market-bbb.md` and `docs/oil-shipping-bbb.md`: baseline
dates, status, "stale after" dates, Interface tables, scenario definitions. If one is stale or older
than the latest material event, say so, mark this baseline **Provisional**, and get it updated
first when the HY conclusion depends on it. Translate, do not re-analyse:

| Input | HY effect |
|---|---|
| Brent path per scenario and mid-cycle vs E&P breakevens, hedge books and reserve-based lending limits | E&P cash flow, borrowing base, default rate |
| TTF gas path per scenario (29.3) | E&P row read on Brent and TTF together, weighted by the gas share of production of the held E&P issuers (state the shares and their source); many Norwegian E&P issuers are gas-heavy |
| Rig dayrates, utilization and contract cover | Driller EBITDA, refinancing ability, default rate |
| OSV and subsea rates, utilization, vessel values | OSV owner cash flow, asset cover (recovery), default rate |
| Tanker TCE and asset values | Tanker issuer cash flow and asset cover |
| Disruptions (e.g. Hormuz) | Inflation and rate channel (non-energy rows) as well as the energy rows |

**Step 2 — Rates block.** Policy rate and 3M NIBOR now (dated); the latest Norges Bank decision,
MPR path and its date; NIBOR–policy spread; NOK swap rates at the market's fixed-rate duration;
STIBOR, EURIBOR and SOFR for hedge carry. **Base NIBOR path = the market path** (Data sources: NOK
swaps vs NIBOR, cross-checked with the government curve), per calendar year; move a window year only
when the gap is ≥ 25 bp; keep a gap only through a qualifying turn call (Leading view) with the
reason the market is wrong. No term premium is deducted unless measured; show Base at −0.1 and
−0.2 pp as a sensitivity. **Policy-rate Base = NIBOR − the money-market premium** (0.25 pp, Norges
Bank's assumption). Norges Bank's published path is the reference: show its gap to Base per year.
Bear and Bull rate paths follow the scenario catalysts. Year-1 by quarter for policy rate and NIBOR; annual averages
for the rest of the window; neutral nominal rate for mid-cycle (Norges Bank's estimate + 2%
inflation target; state it).

**Step 3 — Macro block.** Norway mainland GDP growth, Norwegian unemployment (NAV registered and
LFS), CPI-ATE, bankruptcies; Sweden, Denmark, Finland GDP and unemployment; house prices and
commercial property values (Sweden for real estate). Latest actuals with dates, then forecasts from
Norges Bank, SSB, Riksbank, IMF, OECD, EU Commission `[E]` with report dates. Base GDP path = the
central institutional view, stated; Bear/Bull from the catalysts. This block is the workspace's
only Nordic macro view: other skills read it here.

**Step 3b — Fiscal block (oil-fund spending) and the rate-path test.** Fiscal policy is a driver
of demand, inflation and therefore of the Norges Bank path; it is tracked here and used to *test*
the Base rate path, never to build an own rate forecast.
- Show the inflation record next to it: CPI, CPI-ATE, wages and real wages per year (last ten
  years plus SSB and Norges Bank forecasts), the latest monthly CPI and CPI-ATE, and the I-44
  change, so imported and domestic inflation can be told apart.
- Track from the latest **Nasjonalbudsjett** (October) or **Revidert nasjonalbudsjett** (May):
  - structural non-oil deficit (SOBU), NOK bn and **% of mainland trend GDP** (the measure of how
    much fund money the economy absorbs);
  - **withdrawal rate** = SOBU ÷ GPFG at the start of the year, against the 3% fiscal rule;
  - **budget indicator** (change in SOBU, pp of trend GDP = the fiscal impulse; long-run average
    +0.4);
  - share of state spending financed by the fund;
  - GPFG value in NOK (latest) and the **fiscal-rule room**: 3% × fund value. Show the
    withdrawal rate if the fund falls 20% (equity Bear) or the NOK strengthens 10%, at unchanged
    spending: the rule is tied to a fund that moves with global equities and the krone.
- Read **Norges Bank's rate-path decomposition** (MPR dataset, sheet **Data K**: contributions
  from output gap, exchange rate, inflation, wage costs, foreign rates) to see what moved the
  path, and the **market path** (Norges Bank API zero-coupon curve, 1-year forwards + NIBOR–T-bill
  spread; Step 2).
- **Test (18 Nov rule):** Base is the market path. If the fiscal impulse for Year 1 is above
  +0.5 pp, or Norges Bank's published path sits more than 0.3 pp from the market path in a window
  year, state the reading ("higher for longer" or "cuts sooner") and whether a turn call should
  hold Base away from the market (≥ 2 families, ≥ 60%), with the reason. Fiscal expansion with rising rates is the stagflation side case's mechanism; keep
  the two consistent.
- User views on fiscal policy are input, not a reference: test them against the series above.

**Step 4 — Market observation.** Latest complete month as anchor:
- Spread (anchor series), new-issue spreads by sector (NT), global HY OAS for context; spread
  percentile against its own history (state the window).
- Index returns: month, YTD, last 12 months (one series per comparison).
- Primary market: new issue volume (month, YTD vs last year), taps, share of sole-led deals,
  covenant mix; whether weaker issuers can refinance.
- Maturity wall: HY volume maturing in the stub and each window year, by sector where available.
- Fund flows where published (VFF statistics) — outflows force selling in a thin market.

**Step 4b — Leading indicators and turn calls (every run, before Steps 5–9 set paths).** Read
families L1–L6 for every core row, score them, set or update each turn call, mark the open
scorecard calls, and state whether the market (L2, L5) sits above or below Base. Steps 5–9 then
test the calls; Step 10 applies those that meet the rule.

**Step 5 — Default and distress log** (tracking revised 2026-10-18). Update the log (appendix)
from Stamdata news, Nordic Trustee notices and voting procedures, Newsweb and press since the last
baseline. For each event: issuer, ISIN(s), sector row, country, currency, outstanding (NOK
equivalent at the event-date FX), event type (missed payment, bankruptcy, distressed amendment,
distressed exchange, standstill), date, **FTD under the NT definition yes/no**, price before and
~30 days after, restructuring outcome and recovery when known, **visible at 1 Jan of the event
year** (yes if it was priced below 90 or on the watchlist then; `[?]` if unknown), source, and
which tracked funds hold it. Then:
- **Scan coverage, stated once** in the market file Metadata and repeated by reference in the
  issuer file: the market-wide news-feed window (all issuers) and the held-company window (issuer
  by issuer). They can differ; never state one as the other.
- **Monthly tracking table** (market file, section "Default tracking"), one row per month: the
  window and pages read, distress notices (issuers), new FTDs (number and NOKm), pending cases
  (number and NOKm), routine or technical notices, and the pace annualised over the market-wide
  window, with and without the pending and uncertain cases `[A]`. It is the time series behind the
  distress-notice signpost and the FTD trigger.
- **Running FTD rate** for the current year: logged FTD volume ÷ outstanding (latest NT figure,
  adjusted for net issuance), labelled "NT-definition replica `[A]`" until NT publishes the
  official figure; reconcile with NT when it does and log the gap. State the months the log
  covers. **A pace measured over less than three months is reported but never fires the FTD
  trigger**; the trigger uses the replica over at least a full quarter.
- **Fund default record** (held universe): per tracked fund, the FTD events among its holdings in
  the current year, with weight and price at the event. It is complete because the holdings are
  known, and it checks the funds' named PDs against what happened.
- **Watchlist** on the status scale (Definitions), with volume per status and a distress ratio
  where data allows. The held names live in the master watchlist in `docs/hy-issuers.md`; the
  market file lists only the names that are not held, and points to the master list.
- Recoveries realised in the log so far (market and ultimate), per sector, with n.

**Step 6 — Default rates per row.** Per core row, scenario and year:
- **Year 1:** watchlist volume × the status value per status (Definitions: Watch 5, Stressed 10,
  Distressed 20, Deep distress 50, Vote or standstill 50, Maturity flag 30%) + a background rate on
  the rest. The status values are `[A]` conventions, recalibrated from the outcome record as
  outcomes arrive; record each recalibration.
- **Years 2–3:** background rate driven by the macro path (non-energy rows), the sector BBB paths
  (energy rows: compare scenario cash flow with debt service and maturities of the sector's main
  issuers) and refinancing conditions (spread level, new-issue window).
- **Horizon blend, non-energy rows, Base (29.3):** forecast skill fades beyond about a year and
  default rates are right-skewed, so FTD_t = w_t × point-in-time path + (1 − w_t) × mid-cycle, with
  w = 1.0 / 0.6 / 0.3 for Year 1 / 2 / 3 (now 2027 / 2028 / 2029) `[A]`. Show the point-in-time path
  beside the blended one. Energy rows keep the upstream translation (their baselines set their own
  long end). A turn call that meets the Leading-view rule can hold a far year away from the blend,
  with a named reason. Bear and Bull stay catalyst paths.
- **Market rate** = Σ sector rate × sector volume share (NT shares, stated year), reconciled with
  the bottom-up total; explain any gap.
- Cross-check with history: NT FTD history (2025: Nordic 2.6% at year-end, Energy 3.0%, Real
  Estate 2.2% `[F]`), the cohort evidence (around 12% of 2015–2022 Nordic HY bonds ended in hard
  default over their life; about 40% of defaults came 1.5–2.5 years after issue; sole-led deals
  ~35% of volume but ~55% of hard defaults — seen in search summaries 2026-10-05, attributed to
  DNB credit research "Uncovering the dark side of high-yield vintages"; the page did not load, so
  confirm the source before relying on it `[E]`), and the analogues in Scenarios.

**Step 7 — Recovery and LGD.** Per core row and scenario: LGD from the log, the NHH studies and
asset cover (sector BBB asset values for energy issuers: vessel and rig values at the scenario's
mid-cycle marks; property values for real estate). Secured asset-backed bonds and unsecured holdco
bonds differ; state the mix assumed. Bear LGD is higher (asset values fall when defaults cluster).

**Step 8 — Spread path.** Per scenario: start spread, annual averages and year-end levels, set
from the default and loss outlook (spread ≥ EL + a liquidity and risk premium), the rate and
macro path, primary-market conditions and the global HY context. State the implied risk premium
(spread − EL) per year and compare it with its own history; a path where the premium goes to zero
or turns very high must be explained.

**Step 9 — Returns.** Apply the Return model per core row and scenario: carry, EL, MTM, total and
excess return for the stub, each year, the window (geometric) and mid-cycle, as point + range.
Duration inputs: credit and rate duration of the index (from fund reports or NT tenor data) `[A]`
where not published. Show the return decomposition table.

**Step 10 — Test BBB.**
- **Base:** what would have to be true for Base to be wrong, and do we see it? Search actively for
  exactly that (pre-mortem): defaults in the log above the Base pace, spreads moving against the
  path, a sector baseline turning.
- **Bear / Bull:** are the catalysts still the right ones? Has one come closer, been triggered, or
  become irrelevant? Has a signpost been crossed? Is a catalyst missing?
- **Cross-asset Bear check (29.3):** state the ratio of the HY Bear Year-1 excess over NIBOR to the
  equity Bear's (Oslo and World, from the Interface of `docs/equity-market-bbb.md`), and check that
  the two Bears tell the same macro story (rates, GDP, oil). If they diverge, show the "Bear as a
  shock" sensitivity as the cross-asset-consistent reading and say which story Base risk rests on.
- **Forecast vs actual:** compare the realised index return, FTD rate and spread for elapsed
  periods with the previous baseline, and decompose the miss (carry, loss, MTM).
- **Evidence threshold:** change a scenario, catalyst or path when several independent data
  points point the same way, or one event materially changes defaults, rates or spreads — and only
  by more than the minimum change. **Leading indicators count as data points:** a turn call that
  meets the Leading-view rule moves Base now; "no monthly print yet" is not a reason to keep it.

**Step 11 — Mid-cycle.** Set separately from the annual path: neutral NIBOR, normal spread (long-
run average of the anchor series; state the years, with and without 2016 and 2020), normal FTD
rate (cycle average from NT history and the cohort evidence), normal LGD, and the resulting
normal return and excess return. A recent calm year does not establish a normal level.

**Step 12 — Write, log and check.** Write the document in the output format, with a complete
change log (new / unchanged / changed with previous → new value, reason and source; forecast vs
actual; weights kept or changed; whether fund analyses should update). Read it back and run the
checks below.

## Procedure — fund mode

Run when the user asks about a named HY fund, after (or together with) the market baseline. The
baseline must be current or the fund analysis is **Provisional**. Default fund set: **Heimdal
Høyrente, Heimdal Høyrente Pluss, Sissener Corporate Bond, Fondsfinans High Yield, Fondsfinans
Kreditt** (Kreditt added 2026-10-18 on user instruction; first evaluated 2026-10-11), plus the
reference fund **Arctic Return** (Step F10); add others on request. Every tracked fund gets the
full fund-mode treatment and the same six-part section. Write to `docs/hy-funds-analysis.md`.

**Share classes (the classes sold on Nordnet; use these unless told otherwise):**

| Fund | Class | ISIN | Ongoing fee | Note |
|---|---|---|---|---|
| Heimdal Høyrente | N | NO0012948878 | 0.70% | A: 0.85% |
| Heimdal Høyrente Pluss | B | NO0013580654 | 0.70% | A: 0.85%. Minimum NOK 50m direct, or NOK 100 via distributors without retrocession |
| Fondsfinans High Yield | B | NO0013168773 | 0.41% | A: 0.45% + 0.5% entry and 0.5% exit charge (Morningstar). B minimum NOK 100m direct |
| Sissener Corporate Bond | NOK-R | LU1923202326 | TER 0.41% + 20% above 3M NIBOR + 1% (high-water mark) | NOK-RF: 1.00% flat |
| Fondsfinans Kreditt (tracked from 2026-10-18) | B | NO0013168765 | 0.31% (DNB listing) | A NO0010676083 0.35%. Same team as Fondsfinans High Yield; weighted rating ≥ BB, nothing below B− at purchase, modified duration 0–2 years |
| **Arctic Return** (reference) | **L NOK** (the class on Nordnet, 2026-10-11) | IE00BYT07T65 | 0.50% ongoing (KID), no performance fee | The class on Nordnet. I IE00B40J7B48 0.20% (min NOK 250m); B IE00BVV23V37 0.25% (min NOK 50m); A IE00B4PM2R92 0.30%; R IE00BZ3C8C56 0.30% + 10% above the Norwegian T-bill index (~0.11%; min NOK 1,000). Its published track record is class I: subtract 0.30 pp a year for class L |

- Monthly reports quote **class A** yields after the A fee. **Class yield = A yield + (A fee − class
  fee).** Track-record gaps need no adjustment (the fee is in both the yield and the return).
- Fees from the PRIIPs KID (Heimdal: `heimdalfondene.no/wp-content/uploads/.../<date>-Priips-<fund>-<class>.pdf`),
  or Morningstar `OngoingCharge` on fundlist (Fondsfinans).
- **Cost by purchase route (added 2026-10-11.4):** the classes above are the Nordnet classes. Fund
  rows are after the class fee only and never include a platform fee.
  - **Nordnet** charges a **0.19% a year platform fee** on bond and HY funds ("andre rentefond").
    It is flat, with no size tiers, and charged quarterly. Nordnet's "total price" = class fee +
    0.19.
  - **A direct purchase** from the fund company pays no platform fee, but below the size
    thresholds it gets **class A**:
    - Høyrente and Pluss 0.85%, min NOK 100. Høyrente N is for distributors only; Pluss B needs
      NOK 50m;
    - FF HY 0.45%, min NOK 100k. Morningstar lists a 0.5% entry and exit charge, but the
      Fondsfinans factsheet shows none `[?]`;
    - Kreditt 0.35%, min NOK 10k. The Fondsfinans B classes need NOK 100m.
  - Net effect: direct is 0.15 pp a year cheaper for the Fondsfinans funds and 0.04 pp for
    Heimdal.
  - Record these as fund cost facts in the fund file. An allocation is not made here; when one is
    made in `docs/portfolio-overview.md`, it states the route (Nordnet or direct) and deducts its
    cost.

**Step F0 — Setup.** State this skill's revision and the HY baseline date used. Read the previous
`docs/hy-funds-analysis.md` and record the previous figures per fund.

**Step F1 — Fund facts** (from prospectus, vedtekter, KID; factsheets only as cross-check):
legal form (UCITS, national fund/AIF), domicile, share class used and its currency and hedging,
fees (management, performance fee with hurdle and high-water mark, entry/exit, swing pricing),
mandate (geography, rating floor, duration limits, issuer and concentration limits, equity and IG/
AT1 limits, leverage), liquidity terms (dealing frequency, notice, gates, suspension rules), size,
manager, inception, and mandate changes with dates.

**Step F2 — Portfolio snapshot** (latest monthly report, dated): yield after fee (and its basis:
YTM or YTW, distressed cap), rate duration, credit duration, time to maturity, cash, number of
bonds and issuers, **rating mix** (official or manager-internal — say which; use it whenever it is
published, e.g. Fondsfinans shows the split from CCC upwards), sector weights, top 10 and their
weights, currency and hedging, equity from restructurings.
- **Read cash in context, never as a fault by default:**
  - A **notice-period fund** (e.g. Høyrente Pluss: monthly dealing, one month's notice) knows its
    redemptions in advance, so it does not need a cash buffer. Near-zero cash is design, not risk.
  - A **daily-dealing UCITS** that holds its buffer in **covered bonds or short IG** (e.g. Heimdal
    Høyrente: ~11% boligkreditt) keeps a standing **liquidity buffer**. It earns about NIBOR, is
    not redeployed in the model, and dilutes carry permanently. Only cash clearly above the
    fund's usual buffer is dry powder.
  - A **daily-dealing UCITS** holding cash well above its liquidity needs (~5%) has usually
    **chosen** to wait for better entry points: dry powder (e.g. Sissener "a lot of dry powder",
    Fondsfinans 17% cash and short bonds). Model it as dry powder (Step F5), not as permanent
    dilution.

**Step F3 — Map to market rows.** Map every reported sector to one market row (table with the
fund's label → row → weight). IG and AT1 go to the "IG / bank capital" row, cash to NIBOR.
Compute the fund's oil exposure (E&P + Oil Service + oil shipping) and compare with the market.

**Step F4 — Fund credit loss, bond by bond** (revised 2026-10-06.11 on user input: "if a bond is
judged to default it is a loss; if it does not default there is no loss"; since 29.2 the
performing book also carries the market's expected loss, item 5, because which performing bonds
will default cannot be named). Quality, manager style and concentration are recorded, with stated
reasons:
- **Quality q** (revised 29.3; q scales the Base performing loss, item 5, and the Bear catalyst
  loss, item 6). q = PD_fund ÷ PD_sector-mapped, both at mid-cycle; PD_fund = Σ rating weight × the
  one-year PD in the rating table (Definitions); PD_sector-mapped = Σ sector weight × the mid-cycle
  sector FTD. Both over the performing book (no cash, IG and bank capital at the HY rate, no named
  at-risk bonds). Ratings in this order; state which route each fund uses:
  1. **Published rating split** (e.g. Fondsfinans).
  2. **Holding by holding:** rate the largest performing holdings one by one until they cover
     ≈ 70% of the performing book `[A]`: the official rating where one exists, otherwise map the
     bond's spread to the band of rated bonds at a similar tenor (rated holdings, or the ICE BofA
     BB / B / CCC OAS on FRED, `BAMLH0A1HYBB`, `BAMLH0A2HYB`, `BAMLH0A3HYC`, with the Nordic basis
     stated) `[A]`. The rest of the book takes the weighted average of the rated part.
  3. **Fallback only, stated as such:** q = HY-sleeve spread ÷ market spread (sleeve excludes cash,
     IG, bank capital and the named at-risk bonds) `[A]`.
  - **Losses are convex in spread:** spread = EL + a risk premium, so EL rises faster than spread.
    A spread ratio overcharges a safe book and undercharges a risky one; that is why it is the
    fallback.
  - **Most Nordic bonds have no public rating** (user input, 2026-10-11). Managers' internal
    ratings are the best available quality measure: Arctic's "internal credit score", Fondsfinans'
    credit committee where no official rating exists. Use them with three caveats:
    - they are the manager's own view (managers talk their book);
    - an unrated "IG-equivalent" bond pays a spread pickup over rated IG for that uncertainty and
      for lower liquidity;
    - in a liquidity shock it behaves more like crossover than like rated IG (Arctic Return −3.46%
      in March 2020). The reference model's spread beta carries this.
  - **A yield below "NIBOR + market spread" is expected** when a fund holds better-rated paper. It
    is a quality signal and is scored through q and R, never as underperformance.
- **Manager style** (record it per fund with evidence; it shows up in which bonds are held, their
  recoveries, the restructuring outcomes and the record, not in a separate factor):
  - **Avoider** (e.g. Sissener: sells or avoids names heading for restructuring):
    - fewer named at-risk bonds and lower carry;
    - losses taken at the market price on exit (LGD on market recovery, often early and smaller);
    - no workout upside; shorter effective horizon.
  - **Workout / active** (e.g. Heimdal: stays in, or buys into, restructurings where the yield
    pays, as in DOF 2022–23, where converting bondholders got ~53% of the equity):
    - higher carry, including distressed yield;
    - LGD on ultimate recovery, which can beat the market price at default (new money, equity
      upside);
    - a longer horizon, which needs a liquidity structure that supports it (notice periods,
      AIF).
- **Use full holdings when published** (they beat the manager's sector chart):
  - map each issuer to a row;
  - aggregate by issuer for concentration (top-10 issuers, not top-10 lines);
  - list positions priced below 80 and 80–90 (distress ratio) and the hard restructurings;
  - show the currency split.
- **Bond inputs must be consistent across funds holding the same names.** One price, yield, PD
  and recovery per bond, with the price from any fund that publishes prices (e.g. the Fondsfinans
  holdings give Sigma at 81.6). The yield removed from carry for a restructuring in progress =
  weight × that bond's yield (Oct 2026: HX at an estimated price of 50–60, YTM ~28% hedged → HH
  0.51, HH+ 0.45 pp; on Heimdal's coupon basis 0.21 / 0.18 `[A]`).
- **Concentration:** the top-10 share and the largest position. Show a single-name stress: loss if
  the largest position defaults at the row's Bear LGD.
- **Watchlist overlap:** fund holdings that are on the market watchlist, with weights.
- **Sanity check against IG:** a forward excess over NIBOR near IG levels (≤ ~1.2 pp) for a HY
  fund needs an explicit explanation: quality, cash share, fees, yield basis. Decompose the first
  window year line by line (NIBOR, spread carry, dry powder, fees, named-bond loss,
  restructurings, performing-book loss, MTM, performance fee).
- **Credit loss per scenario and year** (replaces the market-rate EL, the overlay and the
  credit-cost calibration of revisions .4–.10):
  1. **Named at-risk bonds** = every holding on the master watchlist with a status of Watch or
     worse (status scale, Definitions), with its weight. Price, yield, PD and recovery come from
     Step F9, **the same values for every fund holding the bond**.
  2. **Loss if default**, % of today's value = (price − recovery) ÷ price + half a year of the
     bond's yield. The carry counts the full year's yield, and a default forfeits on average half
     of it, pull-to-par included.
  3. **Named loss** = Σ weight × PD × loss if default.
     - **2027:** the full one-year PD.
     - **2028:** 0.5 × that PD: the names still at risk if they survive 2027 `[A]`.
     - **2029:** 0. By then, any loss comes from names that are not visible today (item 5).
     - **Bear:** Bear PD and Bear recovery. **Bull:** 0.5 × Base PD.
  4. **Restructurings in progress** (e.g. HX, Booster, Jøtul in Oct 2026):
     - the loss is already in the price, so the bond's yield is removed from carry: weight × the
       bond's yield **on the basis the manager uses** (Heimdal: coupon below a price of 70 if the
       coupon is paid, otherwise YTM). When the basis is unknown, use YTM at the estimated price
       (conservative) and show the coupon basis as a sensitivity;
     - **until the terms are known:** return on today's value in 2027 Base 0, Bull +25% `[A]`, and
       **Bear by collateral** `[A]`:
       - **−25%** when the bond is secured on identifiable, modern, saleable assets (ships,
         rigs) and the price has already absorbed the restructuring terms (e.g. HX: two modern
         expedition ships, −26% in the month the resolutions were adopted);
       - **−40%** otherwise (operating companies, unsecured, or security of unclear value);
     - **once the terms are known (29.3):** Base = the expected **ultimate** recovery (cash, new
       bonds, equity) discounted over the expected resolution time at a distressed rate of ~15%
       `[A]`, against today's mark: return = PV ÷ mark − 1 (e.g. Norse ~10 against a mark of 50:
       −80%; an old loan at 12.5 with an upside is an option, not a 0). Bear and Bull keep the
       flat rule. Adjust for the manager's workout record (item 7).
  5. **Performing book: defaults not visible today** (revised 2026-11-29.2, user: the loss level
     reflects the market segment, the cycle and the economy, not one manager's history):
     - **Expected loss = Σ performing weight per sector row × that row's FTD path × LGD × q**
       (this baseline's Base / Bear / Bull paths; q = the fund's quality factor relative to the
       market; the performing weight excludes the named at-risk bonds and restructurings, which are
       valued on their own). Where the fund's sector split is not known, use the market row.
     - **Timing (29.3): the 2027 weight = the invisible share from the market's own Year-1 build**
       (Step 6) = 1 − visible-watchlist defaults ÷ Year-1 FTD (≈ 0.7 on 28 Nov), since the visible
       names are in item 3; **2028 and later 1.0 ×.** The loss then follows the cycle, and the fund
       is charged on the same basis as the market reference.
     - **Manager adjustment by credibility weight (29.3; replaces a yes / no judgement).** The
       record (item 7, selection record, β-adjusted) is shrunk to the market rate:
       - weight w = n ÷ (n + k), n = years of record, k = (record noise ÷ spread of true skill)²;
         defaults noise 2 pp and skill spread 0.4 pp `[A]` → k ≈ 25; show the generous case
         0.8 pp → k ≈ 6;
       - performing loss_t = market loss_t + w × (β-adjusted record − market loss_t);
       - the written judgement states the inputs (n, record, β, w, the adjustment in both cases)
         and how the stressed names were handled (workout record).
     - **Never** carry today's named-loss level forward as a rule for later years: that assumes an
       incompetent manager without showing it.
     - Check per fund: with flat Base spreads, the excess over NIBOR moves only with the default
       cycle (the FTD path) and the one-off spread MTM; explain any other step above ~0.3 pp.
     - Keep the sensitivities "2027 at 0.5 ×" and "2027 at 1.0 ×" in "What would change the
       verdicts", and test the 2027 weight against the default log's "visible at 1 Jan" column
       (February NT report).
     - **Stressed bonds are judged one by one** (items 1–4) from today's mark: the expected outcome
       is a further loss or a recovery opportunity. A bond a manager holds all the way to a 100% loss
       is flagged as a judgement issue for that manager (item 7).
  6. **Bear catalyst loss on the performing book:**
     - The Bear catalysts (oil Bear path, recession) make names default that look healthy today.
       Which ones cannot be named, so the stress is q × Σ performing weight per row × (Bear − Base
       sector DR) × Bear LGD;
     - plus dry powder deployed in Bear × (Bear − Base market DR) × Bear LGD.
     - **Name the largest performing positions in the rows that carry it** (e.g. drillers and
       E&P in an oil Bear).
     - **Largest energy holdings (29.3):** an issuer-level Bear debt-service test (Bear oil, gas,
       rig or OSV path from the upstream baselines against interest, amortisation and maturities)
       for the top energy names, instead of the sector rate alone; the result replaces the sector
       rate for that weight.
  7. **The manager's records** (29.3: two records, two skills), per manager:
     - **Selection record** (avoiding defaults among performing bonds; adjusts the performing loss
       through the credibility weight in item 5), per year (or year to date, annualised), from the
       monthly reports:
       - fund gap = calendar-year return − start-of-year yield after fee, NOK-hedged (see the
         yield-basis quirk);
       - market gap = DNB Carnegie Nordic HY index return − start-of-year index yield (3M NIBOR +
         the anchor spread at the start of the year);
       - relative = fund gap − market gap (this removes most of the common spread MTM and NIBOR
         drift; never use changes in the quoted spread);
       - **β-adjusted relative** = relative − (β − 1) × credit duration × (start − end anchor
         spread): a high-beta fund beats the index in a rally without skill (β from F5);
       - **net credit cost = market realised EL (NT FTD at year-end × 55%) − β-adjusted
         relative.** It nets defaults, workout recoveries, repricing, premium calls and equity
         windfalls;
       - record = the time-weighted average over the available years, with the length n stated.
         Young funds use the sister fund's record (Høyrente Pluss uses Heimdal Høyrente).
       - **Caveats:** the record is short, from 2024–26, earned in a tightening market, and from
         funds chosen because they are good (selection bias). It also includes losses on names
         already stressed at the start. Mandate changes: keep pre-change years only with the same
         team and style.
     - **Workout record** (handling stressed names; kept in the outcome record of
       `docs/hy-issuers.md`): per stressed name and manager, the entry mark when it entered the
       watchlist, the exit value or recovery, and whether it was sold early or held to the loss.
       It adjusts the Base recovery on that manager's named bonds (items 2, 4), stated with the
       number of closed cases; a name held to a 100% loss shows here. First entries: Fondsfinans
       Foxway (74.65 → 96.3), Heimdal Norse (par → 50 → ~10 est.).
- **Track record table** in each fund section: year, start yield, return, fund gap, market gap,
  relative, β-adjusted relative, net credit cost, plus annual returns further back as context.
- **No double count:** the performing-book loss (item 5) is charged on the performing weight only,
  never on the named bonds or restructurings, which carry their own loss (items 1–4).

**Step F5 — Return paths.** Per scenario and year: carry = NIBOR path + the fund's implied running
spread (moved with the market spread path, β = 1 unless evidence says otherwise `[A]`) − fees;
credit loss from F4; MTM from the fund's credit and rate duration and the scenario spread and swap paths;
total and excess return; window total. For non-NOK share classes, report in the class currency
and in NOK-equivalent terms (base-rate differential), never mixed.
- **Spread beta (29.3):** estimate β from monthly fund excess returns against the DNB Carnegie
  Nordic HY index (or the anchor series), never against another fund. Smoothed NAVs (broker-marked
  illiquid bonds) understate it, so add one lagged market term (Dimson 1979): β = b₀ + b₁ in
  r_fund,t = a + b₀ r_mkt,t + b₁ r_mkt,t−1. Report both (simple and Dimson), with the window and n.
- **Carry includes the full yield of the named at-risk bonds.** If they do not default they pay
  it, pull to par included. Their default risk is charged once, in the named loss (F4). Only the
  yield of **restructurings in progress** is removed from carry (estimate: weight × that bond's
  excess yield, consistent across sister funds).
- **Dry powder:** cash above ~5% of NAV in a daily-dealing fund is redeployed at the scenario's
  market spread: half in 2027, all from 2028 `[A]`. The new bonds are performing (no named loss);
  the performing-book loss (F4 item 5) and the Bear catalyst loss cover them. In Bear this is a benefit (entry at wide
  spreads), and the R measure shows it.
- **Manager style** enters through the named list (what the manager holds), the recoveries
  (secured vs unsecured), the restructuring outcomes and the record. There is no separate
  realisation factor ρ (removed in revision .11).

**Step F6 — Liquidity and structure.** Dealing terms vs the liquidity of the holdings; swing
pricing.
- For **notice-period funds and AIFs** (e.g. Heimdal Høyrente Pluss: not UCITS, monthly dealing,
  one month's notice, exempt from the UCITS liquidity, placement and issuer-ownership rules):
  - The cost falls on the **investor** (an exit takes up to ~2 months and is paid at a later
    NAV), not on the fund. The structure protects the fund from forced selling and lets it run
    workout cases and stay fully invested.
  - State whether the extra yield pays for the investor's lost liquidity.
- For **daily UCITS**: swing pricing and gates are the exit costs; a cash buffer is their
  insurance.

**Step F7 — Verdict per fund** on the fund decision rule (yield versus risk): E, R, E / R against
the market reference, then attractive / marginal / unattractive. Also report:
- Bear capital preservation and worst year; the permanent loss (Base − Bear window, × market) as
  the check beside R;
- Bull upside;
- the old absolute test (NIBOR + 2 pp, for orientation);
- the assumptions that would flip the verdict;
- the fund's main differentiators (manager style, quality, oil exposure, concentration,
  liquidity, fees).

**Step F8 — Comparison and write.** Comparison table across funds (same date, same baseline),
then the per-fund sections. Read the file back and run the fund checks.

**Step F9 — Company bond assessment** (revised 2026-10-06 on user input: the analysis is about
**expected bond performance and risk per company**, not portfolio allocation, overlap or
covariance; never ask for the user's amounts per fund). Write to `docs/hy-issuers.md`.
1. **Select companies:** the largest positions in the analysed funds, plus every company flagged
   by the Stamdata routine or by price (< 90). List the funds only as "held by".
2. **Per company:**
   - **bond:** coupon, maturity, currency, security, call;
   - **price:** FX-adjusted dirty price from holdings or annual reports; clean ≈ dirty − 0.25 ×
     coupon `[A]`; record the date and mark it **stale** when it is older than one month, or
     **assumed** when no price is published;
   - **yield:** NOK-hedged (+ NIBOR − local base), to maturity, or to an assumed call (102 within
     1.5 years) when the clean price is above 102;
   - **status** on the status scale (Definitions): Performing / Watch / Stressed / Distressed /
     Deep distress / Vote or standstill / Maturity flag / In restructuring. **Listed issuers
     (29.3):** check the share price (≥ 30% fall in three months, or market value below ~0.5× bond
     debt `[A]`: at least Watch); for the largest listed names, distance to default (Merton / KMV
     style: equity value and volatility against debt) as a cross-check, stated, never the PD alone.
3. **Default probability, 1 year** (wording revised 2026-10-18; the status values are unchanged):
   - Performing: **Base EL = the row's Base FTD for the year × q_bond × the row LGD** (29.3; the
     same rate the fund's performing book carries, F4 item 5; q_bond = the PD of its rating or
     spread band ÷ the row's mid-cycle FTD, F4 Quality). Bear: the market baseline's Bear 2027 sector rate (the catalyst stress).
   - Every other status except In restructuring:
     - **market-implied PD** = (yield − NIBOR − 3 pp) ÷ (1 − the bond's own Base recovery);
     - **Base PD = (status value + market-implied PD) ÷ 2;**
     - **Bear PD = 1.3 × the higher of the two.**
   - **Overrides:** a Bear PD may be set above the rule when there is a stated reason (for
     example an assumed price, or a judgement on the business). The table shows the rule value
     next to the override and the reason. A Base PD is never set below the rule.
   - **Assumed prices** (no published price) follow the same rule at the assumed price and yield.
   - Never let a status value alone make a stressed bond look like a bargain.
4. **Recovery (% of par):** secured 55 / 40, senior unsecured 35 / 25, hybrid 25 / 10 (Base /
   Bear), adjusted for known asset cover (Hofseth, Oct 2026: 60 / 45). **Loss if default**, % of
   today's value = (price − recovery) ÷ price + half a year of the bond's yield. **EL** = PD ×
   loss if default.
5. **Expected 1-year return:** Base = yield − EL. Bear = yield − Bear EL − credit duration × Bear
   spread shock (energy +5.5 pp, others +4.2 pp, stressed and watch +4.0–5.0 pp). Restructurings in
   progress: loss priced in, outcome `[?]` until the terms are public.
6. **Use in fund mode:** the named bonds and their PD, price, yield and recovery **are** the
   fund's credit loss (F4). Update this table first, then run the funds.
7. **Rank** bonds by Base return against Bear loss: carriers (performing, 8–11%), workout bets
   (high yield, large Bear loss) and expensive bonds (low yield to call, Bear loss).
8. **Master watchlist and outcome record** (added 2026-10-18). The issuer file holds the one
   watchlist for every held name:
   - **open entries:** issuer, row, status now, on the list since (date, price, status), price
     now (date, and stale or assumed), next decisive event, held by (weight), outstanding;
   - **outcome record:** every exit or status change (date, from → to, outcome: defaulted, cured,
     repaid, sold, matured). A name that leaves the list stays in the record. Year-end holdings
     with prices (annual reports) give a transition from one year-end to the latest price; record
     it once a year;
   - **stale-price share:** per fund, the share of the named loss that rests on stale or assumed
     prices, in Data gaps.

**Step F10 — Reference fund (Arctic Return)** (added 2026-10-11). Same engine, own inputs:
1. **Facts:** Irish UCITS (Arctic Funds plc), daily dealing. Mandate (supplement 18 Jun 2026):
   - ≥ 70% IG or IG-equivalent on the manager's internal scale at purchase; it may add crossover
     and short non-IG bonds;
   - modified duration 0–12 months; credit duration limit 0–3 years on the web page (0–4 in older
     text: record the conflict).
2. **Snapshot** from the monthly Investment Manager Report: running yield, credit duration,
   internal credit score split, composition, country split, top 10, monthly returns. Full holdings
   with fair values come from the semi-annual and annual reports.
3. **Carry spread** (gross of fees). Two estimates; record both and use the midpoint `[A]`:
   - (a) running yield − the 3M NIBOR the coupons were set at (it is not stated whether the yield
     is before fees or NOK-hedged);
   - (b) the recent run-rate: the last 2–3 months' return in months with stable spreads,
     annualised, + the class fee − NIBOR.
4. **Credit loss:**
   - **named at-risk bonds** from the latest holdings (none priced below 94 on 30 Jun 2026);
   - **performing-book loss = rating-table PD × 55% LGD** on the internal split (the HY
     selection-record method does not apply to an IG book);
   - **Bear catalyst loss = 3 × rating-table PD × 65%** per year `[A]`, defaults lagging (Oct 2026:
     0.33 / 0.40 / 0.25 pp).
5. **Spread MTM:** credit duration × **β 0.25** × the HY spread path `[A]`. That is calibrated on:
   - 2020: −3.46% in March at ~1.5 years' credit duration, i.e. ~0.45 × the HY move at the trough,
     with the year still +1.7 pp over NIBOR;
   - 2022: excess +0.2 pp, against ~1.5 pp in normal years.
   Rate MTM uses the modified duration (~0.2 years).
6. **Track record vs NIBOR:** yearly return − the FRED 3M interbank annual average
   (`IR3TIB01NOM156N`); worst month, worst year, recovery time. Explain any gap between the record
   and the forward excess (spread level then vs now, tightening gains).
7. **Output:** a reference row in the comparison, the step-up ratio for each HY fund (decision
   rule), and its own section (facts, snapshot, record, return paths, class table with fees).

**Stamdata distress routine** (each update and on request):
- Read `stamdata.com/news` page by page (`?page=N`, about one week per page, ~25 notices; wait
  about 4 s for the table to render in the in-app browser) back to the previous scan date.
- Filter rows on: default, deferral, standstill, written resolution or procedure, summons,
  bondholders' meeting, waiver, amendment, recapitalisation, bankruptcy or estates.
- For each hit on a **held company** (or a large issuer for the market log), download the notice
  PDF (`/news/api/pdf/<id>`, free via curl) and classify it:
  - default / distressed amendment (deferral, PIK, extension without compensation, haircut,
    equity conversion) / recapitalisation;
  - **routine** (fee-compensated alignment, change of owner, waiver with a fee).
  - Older summonses may lack a public PDF; record what the notice says.
- Add the hits to the default and distress log (market baseline) and to `docs/hy-issuers.md`.
  Record the scan coverage: the market-wide feed window and the held-company window, separately
  (Step 5). Update the monthly tracking table in the same run, so the three files never show
  different windows.

## Recalibration triggers

A full update is due when any of these occurs:

- Norges Bank changes the policy rate, or publishes an MPR path that differs ≥ 25 bp from Base in
  any window year
- The anchor spread moves > 100 bp within a month, or the monthly index return is below −2%
- A default or distressed exchange of an issuer ≥ 1% of the Nordic HY market, or ≥ 3 defaults in
  one sector row within a quarter
- The running FTD rate (NT-definition replica over at least a full quarter, Step 5) deviates
  > 1.5 pp from the Base path for the current year
- The new-issue market shuts (monthly issuance < 25% of the same month last year) or reopens
- Nordic Trustee publishes a new annual report, or NT/Stamdata publish new default statistics
- `docs/oil-market-bbb.md` or a sector BBB used for an energy row gets a new baseline whose
  downstream section flags a change
- A GDP or unemployment forecast for Norway or Sweden changes ≥ 0.5 pp at Norges Bank, SSB or the
  Riksbank
- A national budget or revised budget changes the fiscal impulse for a window year by ≥ 0.5 pp of
  trend GDP, or the market rate path (zero curve) moves ≥ 0.3 pp away from Base in a window year
- A tracked fund changes mandate, fees or liquidity terms (fund mode)
- A Bear or Bull catalyst is triggered or a signpost is crossed
- A turn call's reversal signpost is hit, or a watch call gains its second family
- US or Euro HY OAS moves ≥ 75 bp within a month, or an upstream baseline makes a turn call for an
  energy row or the macro scenario (run Step 4b at least)
- The baseline is older than 30 days

## Output: `docs/hy-market-bbb.md`

Keep the main part short per heading; the default log, watchlist and source details go to the
appendix.

```markdown
# Nordic HY Market BBB — [baseline date]

## Metadata
- Analysis date (Europe/Oslo), information cut-off, status (Initial / Final / Provisional and why)
- Skill revisions used (hy-market-bbb, iaf-valuation)
- Previous baseline (date, days), window (stub + 2027–2029), stale after [date]
- Upstream baselines used (oil, rig, supply, shipping: baseline date, status, stale-after date)
- Series used per row; any series change since last baseline
- FX and base rates used for hedge carry (pair, rate, source, time)

## Conclusion
- BBB changed / kept unchanged — explicit
- Turn calls (in the Interface block): row, call vs Base, probability, families, Base moved?,
  market above/below Base, reversal signpost (date); scorecard
- Base in two sentences (return and its drivers; default outlook)
- Row ranking by risk premium (spread − EL), with the main reason
- Main Bear catalyst and main Bull catalyst

## Interface — rates and macro (point values; ranges below)
| Series Bear / Base / Bull | Stub Q4-26 | 2027 | 2028 | 2029 | Mid-cycle |
|---|---|---|---|---|---|
| Policy rate, annual avg (%) | | | | | |
| 3M NIBOR, annual avg (%) | | | | | |
| Norway mainland GDP growth (%) | | | | | |
| Sweden GDP growth (%) | | | | | |
| Norway unemployment, registered NAV (%) | | | | | |
| Sweden unemployment, LFS (%) | | | | | |
| Fiscal (government budget, Base only): SOBU % of mainland trend GDP / withdrawal % of GPFG / budget indicator (pp) | | | | | — |
| Market path check: 1-year forwards from the zero curve + NIBOR–T-bill spread (%) | — | | | | — |

## Year 1 by quarter — policy rate and 3M NIBOR (%)
| Scenario | Q1-27 | Q2-27 | Q3-27 | Q4-27 | Year avg |
|---|---|---|---|---|---|

## Interface — credit (point values; ranges below)
| Row Bear / Base / Bull | Stub Q4-26 | 2027 | 2028 | 2029 | Mid-cycle |
|---|---|---|---|---|---|
| Nordic HY spread, annual avg (bp) | | | | | |
| FTD rate Nordic HY (%) | | | | | |
| Nordic HY spread, year-end (bp) | | | | | — |
| FTD O&G E&P (%) | | | | | |
| FTD Oil Service (%) | | | | | |
| FTD Shipping (%) | | | | | |
| FTD Real Estate (%) | | | | | |
| LGD Nordic HY (%) | | | | | |
| Expected loss Nordic HY (%) | | | | | |

## Interface — expected return, NOK hedged, before fees (%)
| Row Bear / Base / Bull | Stub Q4-26 | 2027 | 2028 | 2029 | Window (ann.) | Mid-cycle |
|---|---|---|---|---|---|---|
| Nordic HY total return | | | | | | |
| Nordic HY excess return over NIBOR | | | | | | |
| Norway HY total return | | | | | | |

## Scenario definitions
| Scenario | Weight (convention) | Rate path | Macro path | Oil BBB scenario (and sector BBBs) | Catalyst(s) | Mechanism | Earliest | Signposts |
|---|---|---|---|---|---|---|---|---|
| Bear | 25% | | | | | | | |
| Base | 50% | | | | | | | |
| Bull | 25% | | | | | | | |

## Return decomposition — Nordic HY, per scenario (%)
| Scenario | Year | NIBOR | Spread carry | Expected loss | Spread MTM | Rate MTM | Total | Excess |
|---|---|---|---|---|---|---|---|---|

## Defaults and losses per row — point (range)
| Scenario | Row | 2027 | 2028 | 2029 | Mid-cycle | Volume share | n defaults (3 yrs) | Confidence |
|---|---|---|---|---|---|---|---|---|
- Year-1 build from the watchlist (volume per status × status value) plus background rate; the
  invisible share (1 − visible ÷ Year-1 FTD) that funds read as their 2027 weight
- Non-energy Base FTD: point-in-time path beside the horizon-blended path (Step 6)
- LGD per row and the security mix assumed

## Market check
| Measure | Latest (date, source) | Previous baseline | 12 months ago | Long-run (years) |
|---|---|---|---|---|
| Spread, new-issue spread, index return YTD, running FTD rate, issuance YTD, distress ratio, maturity wall | | | | |

## Default tracking
- Scan coverage (market-wide feed window; held-company window)
| Month | Window and pages read | Distress notices (issuers) | New FTDs (n / NOKm) | Pending (n / NOKm) | Routine or technical | Pace, annualised `[A]` |
|---|---|---|---|---|---|---|
- Running FTD replica (logged volume ÷ outstanding, months covered); trigger status
- Fund default record (per tracked fund: FTD events among holdings this year, weight, price)
- Pointer to the master watchlist in `docs/hy-issuers.md`

## Drivers
### Rates (Norges Bank path, NIBOR–policy spread, hedge carry)
### Nordic macro (GDP, unemployment, inflation, property)
### Energy issuers (translation from oil / rig / supply / shipping baselines)
### Non-energy sectors (real estate, finance, industry, consumer)
### Primary market and refinancing (issuance, maturity wall, covenants)
### Recovery and restructuring practice

## Signposts and monitoring
| Signpost | Threshold (Bear / Bull) | Now | Previous | Direction |
|---|---|---|---|---|
- Open checkpoints and data gaps (carried / closed) and the next decisive observation

## For fund analyses and IAF
- What changed that fund analyses must take in, or "no material change"
- Rate path and refinancing conditions for [[iaf-valuation]] (leveraged issuers' debt service)
- Issuers on the watchlist that are also IAF companies

## Change log
- New / unchanged / changed (previous → new, reason, source)
- Forecast vs actual for the realised or partly observed year (return, FTD, spread), decomposed
- Weights kept or changed — explicit
- New baseline date

## Appendix
### Default and distress log (issuer, ISIN, row, currency, outstanding NOKm, event, date, FTD y/n, visible at 1 Jan, price before/after, recovery, source, funds holding)
### Watchlist — names not held (issuer, ISIN, status, outstanding NOKm, price/spread, maturity, trigger); held names: pointer to `docs/hy-issuers.md`
### Maturity wall (year × sector, NOKbn)
### Sources
| ID | Source | Content | Definition / universe | Observed / published |
|---|---|---|---|---|
```

## Output: `docs/hy-issuers.md`

(Template added 2026-10-18.)

```markdown
# Nordic HY — master watchlist and company bond assessment — [date]

## Metadata
- Date, skill revision, HY Market BBB baseline date, price dates, scan coverage (by reference to
  the market file), method in short (status scale and PD rule: pointer to the skill)

## Conclusion
- Performing carriers; at-risk bonds (yield, PD, loss if default, Base and Bear return);
  expensive bonds; restructurings

## Master watchlist — open entries
| Issuer | Row | Status now | On list since (date: price, status) | Price now (date; stale / assumed) | Next decisive event | Held by (% of NAV) | Outstanding NOKm |
|---|---|---|---|---|---|---|---|

## Outcome record (exits and status changes; names never just disappear)
| Issuer | From (date: price, status) | To (date: price, status or outcome) | Outcome | Workout per manager (entry mark → exit or recovery; sold early / held to loss) | Note |
|---|---|---|---|---|---|

## Company bond table
| Company | Row | Bond | Price (date) | Yield, NOK-hedged | Status | PD 1y Base / Bear (implied; Bear rule if overridden, reason) | Recovery Base / Bear | Loss if default Base / Bear | EL Base / Bear | Exp. 1y return Base / Bear | Held by |
|---|---|---|---|---|---|---|---|---|---|---|---|

## Price history
## Stamdata and news screen (scan coverage; held companies)
## Data gaps (incl. the stale-price share of each fund's named loss)
```

## Output: `docs/hy-funds-analysis.md`

(Structure revised 2026-10-18 for readability: summary first, short tables, reference material in
the appendix, change log capped. User instruction 2026-10-17 still holds: classes and fees are
listed only in the share-class appendix.)

```markdown
# Nordic HY funds — [date of the latest update]

## Summary (6–10 lines)
| Fund | Verdict | E / R (% of market) | What drives it |
|---|---|---|---|
- What changed in this update; the open items that could flip a verdict

## How to read this
- The decision rule (E, R, E / R, market reference, verdict thresholds, step-up), the tags, and a
  table of the abbreviations used in the file

## Metadata
- Dates of the last full run and of any partial update; status; skill revision; HY Market BBB
  baseline date and status; report dates per fund; NIBOR used; the method in short

## Comparison (state the run the values come from)
### Decision
| Fund | Base window return | E: excess over NIBOR | R: stress loss (permanent loss: Base − Bear window, × market) | E / R (% of market) | Step-up over reference (market) | Verdict |
|---|---|---|---|---|---|---|
### Risk
| Fund | At-risk bonds (% of NAV) | Named loss 2027 Base | Credit loss 2027 Bear | Bear window / worst year | Single-name stress | Oil exposure |
|---|---|---|---|---|---|---|
### Profile
| Fund | Style | Yield after fee (date, basis) | Credit / rate duration; β simple / Dimson | Cash (read as) | Quality q (route: split / holdings / spread fallback) | Liquidity |
|---|---|---|---|---|---|---|
- Ranking; what the reference adds; the **held-to-maturity view** (any spread MTM still open at
  the window end reverses by maturity if nothing defaults: show the per-year size)

## What would change the verdicts (per fund; incl. the 2027 performing-loss weight at 0.5× and 1.0×, and the generous credibility case, F4 item 5)

## Credit loss, bond by bond
### Bond inputs (from `docs/hy-issuers.md`: status, price and its date, yield, PD, recovery, loss if default)
### Weights by fund (bond × fund, % of NAV)
### Credit loss per fund (2027 Base named, largest contributions, performing-book loss with its 2027 weight and manager adjustment w, 2027 Bear; when a partial update is not rerun, show both the current value and the value in the paths)
- Bear catalyst loss and the performing names behind it

## [Fund name] (the same six parts for every fund)
### Facts (legal form, mandate, liquidity terms, mandate changes; fees only where a fund-specific mechanism needs explaining)
### Snapshot (date; yield basis; durations; rating mix; sectors and the mapping to market rows; top 10; cash; issuers)
### Credit loss (named bonds and contribution; restructurings; performing-book loss (q, w); Bear catalyst loss; single-name stress)
### 2027 Base build (NIBOR, spread carry, dry powder, fee, named loss, MTM, performance fee, total)
### Return paths
| Scenario | Stub | 2027 | 2028 | 2029 | Window (ann.) | Excess over NIBOR |
|---|---|---|---|---|---|---|
### Verdict (attractive / marginal / unattractive; Bear capital preservation; liquidity; main risks)

## Reference fund: Arctic Return
### Facts and share classes · Snapshot · Track record vs NIBOR · Return paths · Reading

## Open checkpoints (numbered; what each would change)

## Appendix
### Share classes, fees and purchase route (the only place classes and fees are listed)
### Manager records (selection: market gap, β-adjusted relative, n, w and the adjustment; workout: per stressed name entry mark, exit or recovery, sold early or held to loss)
### Historical portfolios and holdings evidence (year-end holdings, price moves, style evidence)
### Change log (the latest run in full; one line per older run; git holds the rest)
### Sources
```

## Interface to IAF and other skills

Every baseline delivers, in the fixed Interface tables and the sections behind them:

- Policy rate and 3M NIBOR paths per scenario (Year 1 by quarter), Nordic GDP and unemployment
  paths — the workspace's only Nordic rate and macro view.
- Nordic HY spread, FTD rates, LGD and expected return per row and scenario, with mid-cycle values.
- The default and distress log and the watchlist.

Use by skill:

- **Fund mode** (this skill): as in the fund procedure.
- **[[iaf-valuation]]:** NIBOR path for floating-rate debt service in the Track B build (NOK debt;
  USD debt keeps SOFR from its own source), the HY spread path and new-issue spreads for
  refinancing assumptions in Bear balance-sheet survival, and the watchlist as a distress signal
  for analysed issuers. Spreads can support raising k for a leveraged company; they never lower it
  (IAF rule).
- **Sector BBBs** do not read this baseline for their market paths; it reaches energy companies
  only through IAF financing assumptions.

## Checks before finishing

- Skill revisions stated; window and stub correct for today's date; upstream baselines' dates and
  status stated and not stale (or this baseline marked Provisional).
- No own oil, rig, OSV or tanker forecast: every energy-row driver traces to its baseline; the
  E&P row reads Brent and TTF with the gas share stated.
- Non-energy Base FTD horizon-blended toward mid-cycle (w 1.0 / 0.6 / 0.3), point-in-time path
  shown beside it; any year held away from the blend names its turn call.
- Cross-asset Bear check: HY / equity Bear Year-1 excess ratio (Oslo, World) stated and the two
  macro stories compared.
- Every core row has a turn call (probability, families, dated reversal signpost); Base follows
  every call that meets the rule; the scorecard is marked.
- Every number tagged and sourced with dates; one source per series; NT-definition replica
  labelled until NT confirms.
- Stub identical across scenarios; Year-1 rate quarters average to the annual value.
- Point value and range for every core-row scenario figure; mid-cycle set and anchored separately.
- Return built as carry − EL + MTM; no quoted yield used as an expected return; no double counting
  of distressed yield and EL; FRN/fixed split and hedging stated.
- Market default rate reconciles with Σ sector rates × volume shares; sector rates show n and
  volume.
- Bear and Bull each tied to named catalysts with rate, macro and oil scenarios and signposts; no
  probability language.
- Fund file holds no allocation, proposal, portfolio or pension content.
- Fund mode: prospectus used for rules; yield basis, share class currency and fee stated; sector
  mapping shown; single-name stress shown; rating split used where published; cash read in
  context (notice period vs dry powder); manager style stated; verdict on yield versus risk (E / R
  against the market reference).
- Reference fund: Arctic Return run on the same date and baseline; class and fee stated; carry
  spread from both estimates; step-up ratios against the market step-up shown for every HY fund.
- Fund credit loss: named bonds individually from today's mark; the performing book at the market
  FTD × LGD × q (2027 at the market's invisible share, sensitivities 0.5× and 1.0×; then 1.0×);
  q route stated (rating split / holding by holding / spread fallback); manager adjustment only by
  the credibility weight on the β-adjusted selection record (n, w, both k cases shown); workout
  record per manager current; restructurings at ultimate recovery once terms are known; the same
  price, PD and recovery for a bond in every fund; excess over NIBOR follows the default cycle,
  one-off spread MTM on its own line; Bear catalyst loss named by row, issuer test for the top
  energy names.
- Fund risk: permanent loss (Base − Bear window, × market) beside R; β simple and Dimson against
  the index, never against another fund.
- Status: listed issuers checked on the equity-drop rule.
- Change log complete (previous → new) or explicit "kept unchanged".
- Every fetched value has source, as-of date and unit; raw kept beside derived; validation
  checks run and failures flagged in the text.
- Default tracking (added 2026-10-18): every named fund bond is on the master watchlist with one
  status on the status scale; every exit is in the outcome record; the monthly tracking table and
  the fund default record are current; every new log entry has "visible at 1 Jan" filled in or
  `[?]`; Bear overrides show the rule value and a reason; the stale-price share is shown per fund;
  the 2027 unseen-default sensitivity is shown for every fund.
- Consistency across files: the market, issuer and fund files state the same skill revision for
  their last update, the same HY baseline date and the same scan coverage.
- A partial update (prices only, one file only) labels every table it did not rerun and says which
  run its values come from.
- Fund file: summary first; comparison tables of at most 7 columns; abbreviations explained;
  change log capped (latest run in full, one line per older run).
- File written, read back, tables render.
