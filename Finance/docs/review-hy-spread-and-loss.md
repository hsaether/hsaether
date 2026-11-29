# Review: HY spread and credit loss for 2028–29: method, market information and literature (29 Nov 2026)

**Skill revisions used:** `hy-market-bbb` **2026-11-29.2** (the method under review), `iaf-valuation`
**2026-11-27.1** (time grid only), `update-chain` **2026-11-21.2** (register only).

**Question (user, 29 Nov):** review the method for spread and loss in 2028–29: how to combine it
with market information, the credit cycle, equity and the oil path; how to treat stressed bonds,
recovery and opportunity; how to use a manager's track record; what the literature offers; how
others do it.

**Inputs read:**
- The "Model agent" thread, 28–29 Nov: the fund-implied spread check, the "return should follow
  NIBOR" fix (29.1), and the user's loss principles (29.2).
- `docs/hy-market-bbb.md` (28 Nov), `docs/hy-funds-analysis.md` (29 Nov, skill 29.2),
  `docs/hy-issuers.md` (28 Nov) and the `hy-market-bbb` skill.
- The Interface of `docs/equity-market-bbb.md` (28 Nov).

**Method:**
- No new market data was fetched. Numbers come from those documents unless tagged `[A]` (my own
  arithmetic or assumption in this review).
- Literature was checked by web search on 29 Nov where a link is given. Sources tagged `[E, not
  re-read]` are cited from standard knowledge and should be read before a value from them is used.
- This review changes nothing. It is a static record; the user decides what to adopt.

## Answer in brief

1. **The framework is right, and it matches standard practice.** The parts are:
   - carry from today's yield;
   - the performing book charged at the market's default cycle;
   - stressed bonds judged one by one from today's mark;
   - spreads that lead and defaults that lag;
   - Bear and Bull tied to named catalysts.

   Rating agencies, capital-market-assumption houses and the credit literature build expected HY
   returns the same way: yield − expected default × loss given default, ± spread change. The 29.2
   rule (performing loss at the market rate, the record only as a cross-check, no carrying of
   today's named-loss level forward) is what the evidence supports. See §6: a 2.75-year record
   cannot statistically found a manager adjustment.
2. **One concrete defect: the skill contradicts itself.** Four older passages still say performing
   bonds carry **zero** loss in Base and that q "never sets a Base loss". They contradict the 29.2
   rule in F4 item 5. A future run could follow either. This should be fixed first (§1).
3. **The 2028–29 default path is on the benign side.** Base FTD is 3.5% in 2028 and 2029. Four
   readings point higher, toward ~3.7–4.0%:
   - the mid-cycle rate (4.0%);
   - the scenario skew (the convention-weighted mean is 4.5% in 2028 and 4.0% in 2029);
   - the market-implied rate at a normal risk premium (3.8% at 490 bp, 4.2% at 510 bp);
   - the issuance-quality literature, with record, increasingly international 2025–26 issuance
     and DNB's note that the 2023–24 cohorts default faster than average.

   A horizon blend from point-in-time toward through-the-cycle is the standard fix (§2).
   **No fund verdict changes on it.** The market reference moves with the funds (0.254 → ~0.243),
   because the verdicts are relative.
4. **What decides the verdicts is what differs from the market:**
   - the quality factor q;
   - the spread beta β;
   - the named list;
   - fees;
   - the start yield.

   Two of these are weak today. q is a linear spread ratio, but losses rise faster than spreads,
   so it compresses differences between books (§3). β is estimated on smoothed NAVs (§6).
5. **The 2027 weight of 0.5× is not tied to the market's own Year-1 build.** That build implies
   ~0.7× (§2.3). The effect is small (HH N ~−0.002 in E / R). It is a consistency point.
6. **R does not see the 2028 Bear default wave.** R is a 2027 drawdown measure, mostly
   mark-to-market, which is temporary. A second risk line, Base window − Bear window, measures the
   permanent loss. It ranks the funds the same way, so it is a check, not a new verdict (§4).
7. **Oil:** the HY E&P row does not read the new TTF gas path, although several held Norwegian E&P
   issuers are gas-heavy (§5).
8. **Equity has three uses** (§5):
   - the issuer's share price as an early status signal for listed issuers;
   - a daily spread nowcast beside the fund-implied check;
   - a cross-asset Bear check: the HY Bear 2027 excess is ~0.15–0.2 of the equity Bear's, at the
     mild end of history.
9. **Stressed bonds, recovery and opportunity:**
   - The user's "fresh start" principle (a stressed bond is a new hold-or-sell decision at today's
     mark) is the textbook treatment. The method applies it.
   - Missing: an explicit recovery value with timing for restructurings, instead of a flat
     0 / −25 / −40 / +25%.
   - Missing: a manager workout record kept separate from the performing-book record. The first
     measures workout skill, the second selection skill (§6).

## 1. The skill contradicts itself (fix first)

F4 item 5 (29.2) charges the performing book at **Σ performing weight × sector FTD × LGD × q**. These
older lines still say the opposite:

| Skill line | Text today | Conflict |
|---|---|---|
| Return model, ~l. 288–295 | Funds "never spread a market default rate over all holdings… Performing bonds carry **zero** loss in Base" | Direct contradiction of F4 item 5 |
| F4 Quality, ~l. 906 | "q is used only for the Bear catalyst loss… It never sets a Base loss" | q now scales the Base performing loss |
| F4, last bullet, ~l. 1020 | "**Never** add a market or sector default rate to the Base loss of a fund on top of the named bonds" | That is now the rule (on the performing weight only) |
| F5 dry powder, ~l. 1034 | "the **residual** and the Bear catalyst loss cover them" | "Residual" is the retired record method |
| F9 item 3, ~l. 1078 | Performing bonds: "**0 in Base**" | Right for a one-bond expected return only if stated; for consistency, a performing bond's Base EL should be its row FTD × q_bond × LGD |
| Output headings ~l. 1374, 1379, 1385, 1399 | "0.5 pp residual", "record → residual" | Old names |

**Proposal P1:** rewrite those lines to the 29.2 rule in one edit and bump the revision. This is
consistency only; no number moves.

## 2. The 2028–29 default and spread path

### 2.1 What the baseline holds (Base, 28 Nov)

| | 2027 | 2028 | 2029 | Mid-cycle |
|---|---|---|---|---|
| Spread, annual average / year-end (bp) | 490 / 490 | 490 / 495 | 495 / 500 | 500 |
| FTD Nordic HY (%) | 3.0 | 3.5 | 3.5 | 4.0 |
| LGD (%) | 55 | 55 | 55 | 55 |
| EL (% a year) | 1.65 | 1.93 | 1.93 | 2.2 |
| Risk premium, spread − EL (bp) | 325 | 297 | 302 | 280 |

**Coherence checks (passed):**
- The **forward premium** (year-end spread minus next year's EL) is 297 / 302 bp in Base.
- In Bear, the 850 bp year-end 2027 spread less the Bear 2028 EL of 5.59% gives **~290 bp, at
  normal**. That is how the literature says spreads behave: they price the coming year's losses,
  so the same-year premium can be thin in the peak-default year (Bear 2028: 161 bp) without
  being wrong.
- Bear LGD rises with defaults (55 → 65%), as the recovery literature finds (Altman, Brady,
  Resti and Sironi 2005: recoveries fall when default rates rise; supply and demand for
  distressed paper).

### 2.2 Why 2028–29 FTD looks light

| Reading | 2028 | 2029 | Source |
|---|---|---|---|
| Base FTD | 3.5 | 3.5 | hy-market-bbb 28 Nov |
| Mid-cycle FTD | 4.0 | 4.0 | hy-market-bbb (5.4% average since 2007 `[E]`, BNP AM) |
| Scenario mean on the 25/50/25 convention (skew check only, not a probability) | 4.5 | 4.0 | 0.25 × Bear + 0.5 × Base + 0.25 × Bull `[A]` |
| Market-implied at the normal premium: (spread − 280) ÷ 55% | 3.8 (at 490) | 4.2 (at the 510 stub) | `[A]` |
| Issuance quality | Higher | Higher | Record 2025–26 issuance, 56% international in 2026 `[E]`; DNB: 2023–24 cohorts progress toward default faster than the historical average |

- **Default rates are right-skewed.** The most likely year (the mode) sits below the expected
  year, and the gap widens with the horizon, because a recession can only add defaults.
  - A one-year point-in-time forecast can stay modal.
  - Three years out, the forecaster's information is weak. Rating agencies say their
    default-forecast skill fades beyond about 12 months.
  - The standard practice is to **blend toward the through-the-cycle rate as the horizon
    lengthens**.
- **Issuer quality predicts credit returns.** Greenwood and Hanson (2013) find that low issuer
  quality in a credit boom forecasts low excess returns on corporate bonds two to three years
  later. It adds to spreads and the term spread and beats the quantity of issuance.
  López-Salido, Stein and Zakrajšek (2017) find the same channel at the macro level `[E, not
  re-read]`. The Nordic 2025–26 pattern (record volume, international sponsor-backed issuers,
  sole-led deals) is exactly this signal, and it points at 2028–29.

**Proposal P2: horizon blend for the non-energy rows.**
- **The rule:** FTD_t = w_t × point-in-time path + (1 − w_t) × mid-cycle, with w = 1.0 / 0.6 /
  0.3 for 2027 / 2028 / 2029 `[A]`. That gives the market ~3.0 / 3.7 / 3.85%.
- **Energy rows keep the upstream translation:** the rig, supply and oil baselines already set
  their own long end.
- **A turn call can still hold a far year away from the blend.** It needs the usual two families
  and a named reason.

**Effect, approximate `[A]`** (uniform scaling of each fund's performing loss by 3.7 / 3.5 in
2028 and 3.85 / 3.5 in 2029; R unchanged; a row-by-row run would load the non-energy rows only):

| | E / R now (% of 0.254) | E / R with P2 (% of ~0.243) | Verdict |
|---|---|---|---|
| Market reference | 0.254 | **0.243** (E 2.15 → 2.06) | — |
| FFK B | 0.509 (200%) | 0.503 (207%) | Attractive (no change) |
| FF HY B | 0.409 (161%) | 0.401 (165%) | Attractive (no change) |
| SIS NOK-R | 0.244 (96%) | 0.234 (96%) | Marginal (no change) |
| HH N | 0.223 (88%) | 0.218 (90%) | Marginal (no change) |
| HH+ B | 0.208 (82%) | 0.202 (83%) | Marginal (no change) |

- **Why nothing flips:** the market reference carries the same default path. A level change in
  the market loss moves funds and reference together. Only fund-versus-market differences (q, β,
  named list, fees, start yield) move verdicts. That is also where method effort pays off.
- **Spreads under P2:** holding the forward premium at its 280 bp normal, the EL of 2.04 / 2.12%
  implies spreads of ~485–495 bp in 2028–29. That is the current Base path, so no spread change
  is needed.

### 2.3 The 2027 weight of the performing loss (0.5×)

- **The market's own Year-1 build** (28 Nov) prices the visible watchlist at status values: ~0.8%
  of the market out of a 3.0% FTD. Visible names are then ~27% of the year's defaults, and the
  invisible share is ~0.73.
- **The funds use 0.5×.** The skill already plans to test this against the default log's "visible
  at 1 Jan" column (February NT report).
- **Proposal P3:** until that test, take the 2027 weight from the same build (≈ 0.7×), keeping 0.5
  and 1.0 as sensitivities.
- **Effect:** HH N 0.223 → ~0.221, SIS 0.244 → ~0.240 `[A]`, interpolated between the documented
  0.5× and 1.0× values. Consistency, not a verdict issue.

### 2.4 Combining market information: which source for which horizon

| Horizon | Best market information | Use in the method |
|---|---|---|
| Days to weeks | Fund NAVs (fund-implied spread check), US / Euro HY OAS and CCC OAS, iTraxx Crossover, issuers' share prices, VIX | Stub spread and the L2 family. Common-factor evidence: Collin-Dufresne, Goldstein and Martin (2001) find credit-spread changes are driven mostly by one market-wide factor that firm data explain poorly `[E, not re-read]`. That supports reading spreads from market-wide daily data |
| 1–3 months | New-issue pricing against the secondary market, taps, pulled deals (Stamdata terms), the monthly anchor and the DNB Carnegie index | L1 family; Year-1 spread |
| 1–2 years | Watchlist and status values, maturity wall, issuance quality, the market NIBOR path, upstream turn calls | Year-1 FTD (point-in-time); 2028 FTD (blend) |
| 3+ years (2029, mid-cycle) | Long-run averages: Nordic Trustee FTD history, the DNB cohort study (~12% of 2015–22 bonds ended in hard default), recovery studies | Mid-cycle anchor and the blend target |

- **The Nordic market has no forward curve for spreads or defaults.** Beyond Year 1 the market
  gives only the start yield, so a 2029 forecast is mainly a cycle-average judgement.
- **The start yield is what matters for the window.** HY returns over three to five years are
  dominated by it. Spread MTM nets out over a cycle (the skill says so), and the open variable is
  the loss.
- **Proposal P4 (small):** the stub-to-Base spread return should follow a half-life (~1 year
  `[A]`), not snap back fully in 2027. Today the funds assume 510 → 490 in 2027, worth +0.34 pp
  for FFK. The window total barely changes, because the gain moves later inside the window. The
  2027 excess check reads cleaner. Apply it in the market file too once the November anchor
  confirms the level.

## 3. Quality factor q: losses are convex in spread

- **How q is set today:**
  - Heimdal and Sissener: the ratio of the HY sleeve's spread to the market's.
  - Fondsfinans: a rating split.
- **Why a spread ratio understates differences:** spread = EL + risk premium, and EL is the part
  that scales with defaults. Example with a 300 bp premium `[A]`:
  - a sleeve at 1.2× the market spread has ~1.5× its EL;
  - a sleeve at 0.8× has ~0.5×.

  So a spread ratio overcharges a safe book and undercharges a risky one.
- **The premium is not fixed either.** The credit-spread literature finds that the EL share of
  the spread rises as quality falls (Elton, Gruber, Agrawal and Mann 2001; Huang and Huang 2012:
  small for IG, about half or more for single-B `[E, not re-read]`). The truth lies between the
  two readings.
- **Proposal P5:** prefer rating-based q, as for Fondsfinans. Where no split is published,
  rate the largest performing holdings one by one, together ~70% of the performing book:
  - use the official rating where one exists (many of Heimdal's international names are rated);
  - otherwise map the bond's spread to a rating band;
  - then apply the skill's rating-PD table.
- This affects the verdicts more than anything in §2, because q is a fund-versus-market
  difference. The direction for Heimdal is not known in advance: HH's sleeve q of 0.82 excludes
  its named bonds.

## 4. The cycle: R misses the 2028 Bear default wave

- **What R measures:** R = Base 2027 − Bear 2027. It catches the spread shock and 2027 defaults.
- **What R misses:** the Bear default peak in 2028 (FTD 8.6%, EL 5.59%) falls outside R. Bear 2028
  even shows +10.8%, because the MTM recovers.
- **Why it matters:** a holder through the cycle keeps the MTM loss only if they sell, but keeps
  the default loss in every case. This is the user's point: "the loss is already in the price".

| Fund | Base window − Bear window (pp a year) | Relative to the market (1.3) |
|---|---|---|
| FFK B | 7.1 − 7.1 = 0.0 | 0.0× |
| FF HY B | 7.3 − 6.7 = 0.6 | 0.5× |
| SIS NOK-R | 5.9 − 4.9 = 1.0 | 0.8× |
| HH N | 7.0 − 5.4 = 1.6 | 1.2× |
| HH+ B | 6.9 − 4.9 = 2.0 | 1.5× |

- **Proposal P6:** show this "permanent loss" line beside R in the comparison table, as a check. It
  ranks the funds exactly as E / R does today, so no verdict needs it now. It would matter for a
  fund whose 2027 drawdown is small but whose book defaults late (long-dated, low quality).

## 5. Oil path and equity

### 5.1 Oil and gas

- **What is translated today:** the energy rows are translated from the upstream baselines, as
  the chain requires. Base E&P FTD is 3.0 / 3.5 / 4.0% and Oil Service 1.5% flat, with
  rig and supply firm through 2029. Bear takes the oil Bear with a one-year lag to the default peak
  (2027 shock, 2028 peak), inside the skill's 2–6 quarter rule and in line with the 2015–17
  oil-service wave.
- **Gap:** the oil baseline now sets a TTF gas path (Base €64 / 37 / 28 for 2027–29). The HY
  baseline states that "no HY row reads them".
  - Gas-weighted Nordic E&P issuers are held in the funds (BlueNord, OKEA and DNO in FF HY; the
    Bear catalyst-loss names in the fund file's "Credit loss per fund").
  - Vår's update showed the same gas path cutting its IRR by ~5.5 pp.
- **Proposal P7:** the E&P row reads the TTF path beside Brent, weighted by the gas share of the
  held E&P issuers, and the top energy holdings get an issuer-level debt-service test in Bear
  rather than the sector rate alone. Most E&P exposure is in FF HY and SIS, so the effect falls on
  their Bear catalyst loss.

### 5.2 Equity: three uses

1. **Issuer status (L4 / L5).**
   - The share prices of listed issuers lead their bonds in thin markets. This review saw Intrum's
     shares fall 21% from 30 Oct to 19 Nov and Borr's 21% to 17 Nov, before any bond print.
   - Structural models (Merton 1974; Moody's KMV distance to default `[E, not re-read]`) turn the
     equity cushion and its volatility into a PD.
   - **Proposal P8:** a listed issuer whose shares fall ≥ 30% in three months, or whose market
     value drops below ~0.5× its bond debt `[A]`, moves to **Watch** even with the bond at ≥ 90.
     Distance to default is a cross-check for the largest listed names.
2. **Daily spread nowcast.**
   - OSEBX and VIX beside the fund-implied check, with the beta estimated from the monthly DNB
     Carnegie index or fund NAV history since 2016. The anchor series starts only in Aug 2025.
   - It stays L5 (market pricing), which never moves Base alone.
3. **Cross-asset Bear check.**
   - Bear 2027 excess over NIBOR: HY −4.6 pp, Oslo −31.9 pp, World (NOK) −21.6 pp. HY is
     **~0.15 of Oslo and ~0.2 of World**.
   - In US calendar stress years the HY to equity loss ratio ran from ~0.1 (2002) to ~0.6–0.7
     (2008, 2022) `[E]`, so HY Bear sits at the mild end.
   - That is defensible: Bear here is a level path with carry, and a mainly FRN Nordic market with
     high carry loses less in a calendar year.
   - **Proposal P9:** state the ratio in both Bear definitions and check that the HY and equity
     Bears tell the same macro story (this review did not compare the narratives in full). The
     "Bear as a shock" sensitivity (2027 −1.9%, R 9.97) is the cross-asset-consistent reading if
     they diverge.

## 6. Stressed bonds, recovery, opportunity and the manager's record

### 6.1 Stressed bonds: the method is right; two refinements

- **The user's principle is the textbook one** (29 Nov: a stressed paper means the manager judged
  wrong; holding it further is a new judgement and becomes a recovery case and possibly an
  opportunity; holding to 100% loss is bad judgement):
  - sunk costs are ignored;
  - a stressed bond is valued forward from today's mark: its expected recovery against its price.
- **The method already does this:** status scale, Base PD = average of the status value and the
  market-implied PD, loss if default from today's price, and one price per bond across funds.
- **The literature supports averaging the two PDs.** Market-implied (risk-neutral) PDs exceed real
  default frequencies, because investors demand a premium for default risk, more so for illiquid
  distressed paper. Cici, Gibson and Merrick (2011) also find large differences in how funds mark
  the same illiquid bond, which supports the one-price rule `[E, not re-read]`.
- **Refinement P10: explicit recovery for restructurings.** Today restructurings return a flat 0%
  (Base), −25 / −40% (Bear) and +25% (Bull) on today's value.
  - **Market and ultimate recovery differ.** Prices 30–45 days after default (market recovery) and
    the value finally received (ultimate recovery, with new bonds and equity) can be far apart.
    Moody's keeps both series. A workout manager earns or loses the gap.
  - **Base should be the expected ultimate recovery,** discounted over the expected resolution time
    at a distressed rate (~15% `[A]`), against the mark:
    - Norse: 10 against a mark of 50 → −80%, already done one by one.
    - HX old loan at 12.5: an option, not a 0.
    - Booster and Jøtul: `[?]` until the terms are public.
  - **The flat ±25 / −40 rule stays** for Bull and Bear, and for Base until the terms are known.
- **Nordic recovery evidence:**
  - NHH theses find Nordic recoveries comparable to international levels.
  - The 2005–10 Norwegian sample found **higher** average recovery for senior unsecured than for
    senior secured bonds.
  - The 2014–16 sample of 78 defaults found bond features (issue size, covenants) explain more of
    the recovery than macro variables.
  - For the performing book, this does **not** support a fund-specific LGD (55% stays). For named
    bonds, bond-level recovery (security, size, covenants, asset cover) is the right input, as the
    method does.

### 6.2 Manager record: why it cannot found an adjustment yet, and how it could

- **The record is noise-dominated.** Annual net credit cost:
  - HH: −0.4 / −0.8 / +3.3 (2024 / 2025 / 2026 YTD);
  - FF HY: +2.45 / −0.3 / −0.55;
  - the spread is about **2 pp a year** around the mean `[A]`.

  HH's record of 0.46 has a standard error of ~1.4 pp over 2.75 years, so its 95% range of about
  −2.2 to +3.2 contains the market rate (0.8–1.2).
- **It was earned in a tightening market.** Brooks, Gould and Richardson (2020) show that most
  apparent excess returns of active bond managers are exposure to credit risk, not skill.
  - A β-1.2 fund beats the index in a rally without any skill: in 2024 (anchor 6.1 → 4.2%) about
    0.2 × 2.1 × 1.9 ≈ **0.8 pp** of HH's +3.4 pp relative return is beta `[A]`.
  - **The relative record should be β-adjusted** before it is read as credit cost.
- **Proposal P11: a credibility-weighted adjustment instead of yes or no.**
  - The founded judgement the user asks for can be made quantitative with insurance credibility
    theory (Bühlmann 1967 `[E, not re-read]`), the standard way to combine a short own record with
    a market rate.
  - **Weight on the record:** w = n ÷ (n + k), where n is years of record and k = (noise ÷ spread of
    true manager skill)².
  - With noise 2 pp and skill spread 0.4 pp `[A]`, k ≈ 25 years: HH w ≈ 0.10, SIS ≈ 0.06.
  - **Adjustment** = w × (β-adjusted record − market rate). For HH 2029 that is 0.10 × (0.46 −
    1.22) ≈ −0.08 pp, and E / R 0.223 → ~0.226.
  - Even with a generous skill spread of 0.8 pp (k ≈ 6, w ≈ 0.3), HH reaches only ~0.233: still
    Marginal.
  - So 29.2's "no adjustment" is the right answer today, and the rule says how much a longer record
    would earn.
- **Proposal P12: two records, two skills.**
  - **Selection** (avoiding defaults among performing bonds): the market-relative record above. It
    adjusts the performing loss, through P11.
  - **Workout** (what stressed names returned from the mark at which they entered the watchlist):
    from the outcome record already kept in `docs/hy-issuers.md`, per manager: entry mark, exit
    value or recovery, sold early or held to loss. It adjusts the **recovery** on that manager's
    named bonds, and it is where "held to 100% loss" shows up.
  - Fondsfinans' Foxway (74.65 → 96.3) and Heimdal's Norse (par → 50 → ~10) are the first entries.
    This separates the user's two judgements: did the manager buy well, and did it handle the
    stress well?
- **Proposal P13: beta on smoothed NAVs.** Heimdal marks illiquid bonds from broker indications
  (Norse was at par until the day before the filing). Smoothed NAVs understate volatility and beta
  (Getmansky, Lo and Makarov 2004 `[E, not re-read]`).
  - Estimate β with one lagged market term (Dimson 1979) against the DNB Carnegie index rather than
    against another fund.
  - The 1.2 used today may be low. Check P13 before the 1.3–1.5 range is ruled out.

## 7. How others do it

| Approach | Who / source | What it uses | What we take |
|---|---|---|---|
| Default-rate forecasting | Moody's and S&P speculative-grade default forecasts `[E, not re-read]` | Rating mix plus a few macro and market drivers (HY spread or distress ratio, unemployment, financial conditions); skill fades beyond ~12 months | Point-in-time Year 1, blend beyond (P2); the distress ratio as an L2 input when a source exists |
| Expected HY return for strategic allocation | J.P. Morgan LTCMA 2026: US HY 6.1% at a fair-value spread of 475 bp | Start yield, long-run default and recovery, spread reverting to fair value; for 10–15 years, explicitly not tactical | Our mid-cycle and the 2029 blend target are the same idea on a 3-year grid |
| Spread decomposition | Elton et al. (2001); Huang and Huang (2012) `[E, not re-read]` | Spread = EL + tax / liquidity + risk premium; the EL share rises as quality falls | Premium checks (§2.1); convex q (P5) |
| Recovery and the cycle | Altman, Brady, Resti and Sironi (2005) | Recovery falls when defaults rise (supply of distressed paper) | Bear LGD 65% is consistent; keep |
| Issuer quality, sentiment | Greenwood and Hanson (2013); López-Salido, Stein and Zakrajšek (2017) | Low-quality issuance in booms predicts low excess returns 2–3 years later | An L1 reading for 2028–29 (P2) |
| Excess bond premium | Gilchrist and Zakrajšek (2012) `[E, not re-read]` | The part of spreads above expected default predicts recessions and defaults | The premium over 280 bp as a leading signal: high premium = stress ahead |
| Structural (equity) | Merton (1974); Moody's KMV EDF | Equity value and volatility → distance to default | Status signal for listed issuers (P8) |
| Portfolio credit risk | CreditMetrics (J.P. Morgan 1997) `[E, not re-read]` | Rating migration matrices, multi-year cumulative PDs | Later: a Nordic status-migration matrix from the outcome record to replace the fixed 1.0 / 0.5 / 0 named-PD timing (P14) |
| Manager evaluation | Brooks, Gould and Richardson (2020); Bühlmann credibility | Separate credit beta from skill; shrink short records to the market | P11, P12, P13 |
| Nordic evidence | NHH theses (2010: Norwegian defaults 2005–10; 2016: 78 defaults 2014–16); DNB HY vintages | Recovery comparable to international; bond features matter; ~12% of 2015–22 bonds hard-defaulted; 2023–24 cohorts faster | Recovery inputs (§6.1); mid-cycle cross-check |

## 8. Proposals, ranked

| # | Change | Where | Effect on verdicts | Priority |
|---|---|---|---|---|
| P1 | Remove the four "zero performing loss" passages and the old "residual" names | Skill | None (consistency) | **High** |
| P2 | Horizon blend for non-energy FTD 2028–29 toward mid-cycle (w 1.0 / 0.6 / 0.3) | Skill Step 6; market baseline | None; reference 0.254 → ~0.243 | **High** |
| P5 | q from ratings, or issuer-by-issuer for the largest holdings; not a spread ratio | Skill F4; fund runs | Possibly (Heimdal and Sissener: fund-versus-market) | **High** |
| P11 | Credibility-weighted manager adjustment on a β-adjusted record | Skill F4 item 5 / 7 | None today (HH ~+0.003) | Medium |
| P12 | A workout record per manager from the outcome record; it adjusts named-bond recovery | Skill F4 / F9; hy-issuers | None today | Medium |
| P13 | Spread beta with a lag term, against the index | Fund runs | Possibly (HH, HH+ if β ≥ 1.3) | Medium |
| P7 | The E&P row reads TTF; issuer-level Bear test for the top energy names | Skill Step 1 / 6 | Small (FF HY, SIS Bear) | Medium |
| P3 | 2027 performing weight from the market Year-1 build (~0.7×) | Skill F4 item 5 | ~−0.002 to −0.004 E / R | Low |
| P6 | "Permanent loss" line (Base − Bear window) beside R | Fund output | None (check) | Low |
| P8 | Equity-drop status rule for listed issuers | Skill status scale / F9 | Small | Low |
| P9 | Cross-asset Bear ratio check with equity | Skill Step 10 | None (check) | Low |
| P10 | Expected ultimate recovery for restructurings, when terms are known | Skill F4 item 4 | Case by case | Low |
| P4 | Half-life for stub-to-Base spread reversion | Skill F5; market stub | None (timing) | Low |
| P14 | Status-migration matrix from the outcome record | Skill F4 / F9 | — | Later (needs 1–2 years of outcomes) |

## 9. What this review does not change, and its limits

- **Nothing was applied.** No skill, baseline or fund value has changed.
- **Approximate effects:** the P2 table scales each fund's performing loss uniformly, and the P3
  and P11 figures interpolate documented sensitivities. A run gives the exact values.
- **Uncertain inputs:**
  - the US stress-year ratios in §5.2 are from memory `[E]`;
  - the 2 pp record noise rests on three years per fund;
  - the credibility constants are `[A]`.
- **Sources not re-read:** the literature tagged `[E, not re-read]` should be read before any
  constant is taken from it. The direction of each finding is well established; the magnitudes
  quoted here are not used in any proposal.

## Sources

- Thread "Model agent", 28–29 Nov 2026 (user messages and run reports); `docs/hy-market-bbb.md` (28
  Nov); `docs/hy-funds-analysis.md` (29 Nov); `docs/hy-issuers.md` (28 Nov);
  `docs/equity-market-bbb.md` Interface (28 Nov); `.claude/skills/hy-market-bbb/SKILL.md` 2026-11-29.2.
- Altman, Brady, Resti and Sironi (2005), "The Link between Default and Recovery Rates", *Journal of
  Business* 78(6): [IDEAS](https://ideas.repec.org/a/ucp/jnlbus/v78y2005i6p2203-2228.html), [NYU
  working paper](https://archive.nyu.edu/handle/2451/26732); [Kansas City Fed, "What Determines
  Creditor Recovery Rates?" (2012)](https://www.kansascityfed.org/documents/1381/2012-What%20Determines%20Creditor%20Recovery%20Rates%3F.pdf).
- Greenwood and Hanson (2013), "Issuer Quality and Corporate Bond Returns", *Review of Financial
  Studies* 26(6): [RePEc](https://econpapers.repec.org/RePEc:oup:rfinst:v:26:y:2013:i:6:p:1483-1525),
  [NBER w17197](https://www.nber.org/papers/w17197).
- Brooks, Gould and Richardson (2020), "Active Fixed Income Illusions", *Journal of Fixed Income*
  29(4): [AQR](https://www.aqr.com/Insights/Research/Journal-Article/Active-Fixed-Income-Illusions),
  [LBS](https://www.london.edu/faculty-and-research/academic-research/a/active-fixed-income-illusions).
- J.P. Morgan Asset Management, [2026 Long-Term Capital Market Assumptions](https://am.jpmorgan.com/us/en/asset-management/institutional/about-us/media/press-releases/jp-morgan-releases-2026-long-term-capital-market-assumptions/).
- Recovery definitions (market vs ultimate): [Empirical Evidence for the Structural Recovery Model
  (arXiv 1203.3188)](https://arxiv.org/pdf/1203.3188); [BIS Papers 58](https://www.bis.org/publ/bppdf/bispap58k.pdf).
- Nordic: [NHH, Recovery rates in the Norwegian HY bond market 2005–2010](https://openaccess.nhh.no/nhh-xmlui/handle/11250/169383);
  [NHH, market-based recovery, 78 Nordic defaults 2014–2016](https://openaccess.nhh.no/nhh-xmlui/handle/11250/2432162);
  [NHH, Default in the Nordic HY bond market](https://openaccess.nhh.no/nhh-xmlui/handle/11250/2403788);
  [DNB, "Uncovering the dark side of high-yield vintages"](https://www.dnb.no/dnbnyheter/no/bors-og-marked/uncovering-the-dark-side-of-high-yield-vintages).
- Cited from standard knowledge, not re-read for this review `[E]`: Merton (1974); Bühlmann (1967);
  Dimson (1979); Elton, Gruber, Agrawal and Mann (2001); Collin-Dufresne, Goldstein and Martin (2001);
  Getmansky, Lo and Makarov (2004); Cici, Gibson and Merrick (2011); Gilchrist and Zakrajšek (2012);
  Huang and Huang (2012); López-Salido, Stein and Zakrajšek (2017); CreditMetrics (1997); Moody's
  and S&P default-forecast methodology.
