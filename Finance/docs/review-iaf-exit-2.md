# Review 2: IAF exit valuation after the Vår Energi finding — 3 Dec 2026

Skill revisions behind the documents reviewed: **iaf-valuation 2026-11-27.1**, **equity-market-bbb
2026-11-28.1**.

Sources:
- The "Model agent" session of 3 Dec: the Vår discussion from the 2028 cash flow to the v1.3 switch.
- `docs/var-analysis.md` v1.3 and its model (`references/models/var/var_model.py`, `results.json`).
- The exit sections and exit cross-check tables of every analysis in `docs/`.
- `docs/review-iaf-exit.md` (18 Oct).

Figures tagged `[A]` are my own calculations in this review; the Vår decomposition reruns
`var_model.run()` with the exit claims changed one at a time (scratch script, not stored).

**Question (user):** the Vår discussion found a serious fault in the exit valuation that degrades
the analysis. Review the exit criteria again, properly.

## Answer in brief

- **The fault is real, and it sits in the claims, not in the assets.** Vår v1.2 valued the exit equity as the asset value at 8% less every claim at face. That priced the Base equity at **3.5x its own free cash flow, a 28% yield**, for an investment-grade producer. Two errors in the formula cause most of it:
  - **Tax payable deducted as if it were debt** (+NOK 5.0 a share). In a running business the half-year tax payable rolls over like working capital.
  - **The interest tax shield left out** (+NOK 5.9). The assets were valued on unlevered after-tax cash, then the debt was deducted at face, although its interest is deductible at 22%.
- **Why the method let it through:**
  - The exit method follows the track ("Track B ⇒ NAV") rather than what the market buys.
  - The equity-market cross-check I added on 18 Oct is one-sided. It flags an exit that is too generous, never one that is too harsh, so Vår's 28% passed silently.
- **v1.3 (Oslo P/E × levered FCF) fixes the direction but lands at the upper end.**
  - The two formula errors explain NOK 10.9 of the NOK 15.0 gap.
  - The last NOK 4.1 comes from pricing an equity with 60% debt in its EV at the Oslo average yield. That is an unlevered 6.3% on the business, against the 8% the same document uses for the assets, NAV_0 and the ConocoPhillips deal.
  - **Verdict: Base fails on every method (−38% to −45%); Bull clears on both corrected methods.**
- **Across the book the fault is concentrated.** It needs three things together: high exit leverage, debt clearly cheaper than the asset rate after tax, and deductible interest or large rolling liabilities.
  - **Vår** shows it strongly.
  - **Scatec** shows it mildly: the buyer's equity yield is 11.4% against Oslo's 8.9%, so P_k is likely a few NOK low and the verdict (clears) stays.
  - **Not affected:** the ship, rig and OSV owners (DOF, Solstad, SED, ODL, Hafnia, CAPT), because their debt costs about the asset rate, tonnage tax gives no shield, and their equity yields sit at 8–9.5%.
  - **Borr** fails for another reason: its normalised FCF is itself negative.
  - **Not affected:** Track A, the banks and the funds, because interest is already inside EPS.
- **Proposal:** six skill changes (C1–C6).
  - Choose the exit by what the market buys.
  - Deduct claims on a going-concern basis.
  - Make the buyer's equity-yield test two-sided.
  - Show leverage at exit.
  - Use a comparable P/E line.
  - Add one aligning line in Equity BBB.
  - None has been applied. Vår would re-mark to P_k ~24.2, or keep 27.1 as the upper bound (your call). Scatec takes the test at its Q4 run.

## 1. What went wrong in Vår

The 3 Dec discussion first tested tax timing (0.43 against 0.52 a share a quarter in 2028). That proved
value-neutral: NOK 15.5–16.5 either way, because unpaid tax is a claim deducted at exit. The user's
next point, "a running business with dividend of more than 5 kr/y is valued to 16.5", led to the
exit. The 2027–29 dividends are partly debt-funded (net debt $2.5bn → $8.2bn), so they are not the
sustainable yield. But the exit equity of NOK 6.64 was 3.5x the sustainable free cash flow of NOK
1.88. That is the fault.

**Decomposition of the Base exit, one claim at a time** (P = NOK 44.01; NOK a share; `[A]` rerun of
`var_model.run()`)

| Exit equity | V_T | IRR_T | P_k | Margin | Equity yield (FCF_norm ÷ V_T) |
|---|---|---|---|---|---|
| v1.2: asset EV at 8% − NIBD − hybrid − tax payable | 6.64 | −29.4% | 16.54 | −62.4% | 28.3% |
| + tax payable rolls over (not deducted; $1,532m) | 11.63 | −20.8% | 20.06 | −54.4% | 16.2% |
| + interest shield on exit NIBD (22% × $8,239m = $1,813m) | **17.53** | **−12.8%** | **24.22** | **−45.0%** | 10.7% |
| v1.3: Oslo P/E 11.5 × FCF_norm $577m | 21.62 | −8.2% | 27.10 | −38.4% | 8.7% |
| Oslo mid-cycle return (Equity BBB 28 Nov) | — | — | — | — | 8.9% |

| Same steps, Bear and Bull | Bear V_T / P_k | Bull V_T / IRR / P_k / margin |
|---|---|---|
| v1.2 asset NAV | −15.06 → 0 / 8.52 | 37.34 / 10.8% / 42.91 / −2.5% (fails) |
| + payable rolls over | −12.71 → 0 / 8.52 | 46.47 / 17.4% / 49.33 / +12.1% (clears) |
| + interest shield | −5.44 → 0 / 8.52 | 49.32 / 19.2% / 51.35 / +16.7% |
| v1.3 P/E | 2.29 / 10.14 | 51.15 / 20.4% / 52.63 / +19.6% |

- **The fault also flipped the Bull.** On the old claims the Bull failed; with the payable fix
  alone it clears.
- **Why the yield explodes.** Equity at an asset value less debt earns
  r_E = r_A + (r_A − r_D after tax) × D/E. Vår Base at exit: r_A 8%, debt 4.3% after tax, and claims
  5.6x the equity on the v1.2 basis, so 28%. The formula is fine. The inputs were the problem: claims
  that roll over were counted as debt, and the debt's tax saving was left out.
- **The shield's size depends on what the 8% is.** As an unlevered rate on post-tax cash, which is
  how `var_model` uses it, the shield is added (standard adjusted present value, NOK 5.9). If 8% is
  read as a WACC that already contains a normal shield, add none, and the corrected exit is
  NOK 11.6. The rule should say which (C2).

## 2. Why the method let it through (root causes in the skill)

| # | Cause | Where | Effect in Vår |
|---|---|---|---|
| R1 | **Exit method tied to the track.** "Asset-market marks (NAV) for finite-life asset owners (Track B)". Vår went to Track B for its cash flows (78% tax, lagged payments, capex) and inherited a NAV exit. But no secondhand market prices an E&P company's fields as it prices a ship, and the "marks" were the model's own DCF at an 8% convention | SKILL.md Step 3, exit principle; "prefer NAV over a perpetuity multiple" | A liquidation-style formula applied to a continuing producer |
| R2 | **Claims on a liquidation basis.** "NAV … less net debt" with no rule for liabilities that roll over (tax payable, normal working capital) or for the interest shield | Step 3, mid-cycle bullet | −NOK 10.9 a share |
| R3 | **One-sided cross-check.** Only a buyer's return *below* the index triggers a sensitivity; a return far *above* it triggers nothing. I added this on 18 Oct, testing only SED and ship owners, where the yield sits near 8% | Step 3, "Exit cross-check" last bullet | 28% against 8.9% passed with no flag |
| R4 | **No leverage view at exit.** Nothing shows the debt share of the exit EV or how fast a thin equity residual moves | — | Vår Bear: debt is 94% of the P/E-implied EV; FCF_norm is 11% of the unlevered flow |
| R5 | **Exit P/E cross-check not comparable.** Track B's P/E uses FCF_norm after a renewal charge, so asset owners read 15–77x against Oslo's 11.5x (DOF 17.1x, but 12.4x on accounting earnings; Hafnia 53x). A line that always reads "high" cannot flag anything | Step 3, exit P/E bullet | No signal from the P/E line |

## 3. Is v1.3 right?

- **Right in direction, upper end in level.** It removes both formula errors implicitly: the payable rolls in FCF_norm, and interest enters after its 22% shield. On top of that it prices the levered equity at the Oslo average yield (8.7% against 8.9%).
  - Implied unlevered yield: **6.3%** on the business, against the 8% the same document uses elsewhere.
  - The ConocoPhillips test shows the clash: at 8% the deal is worth 0.63x its cost, yet it "adds NOK 2.8 a share" at the exit P/E. The difference is the rate, not the deal.
- **An index P/E is not leverage-neutral.** The Oslo index carries index-average leverage. Applied to levered FCF at 60% debt, and in Bear 94%, it gives the residual equity an average company's yield.
  - In Bear, a 1% change in the unlevered flow moves FCF_norm by about 9%.
- **The verdict does not depend on the choice.**

  | Base | IRR_T | P_k | Margin |
  |---|---|---|---|
  | Corrected enterprise exit | −12.8% | 24.2 | −45.0% |
  | v1.3 P/E exit | −8.2% | 27.1 | −38.4% |

  - Both need a lasting price far above the futures and above our Bull.
  - Bull clears on both (19.2% / 20.4%).
- **Recommendation for Vår:** decide on the corrected enterprise exit and keep the P/E exit as the upper-bound cross-check.
  - **Corrected enterprise exit:** the unlevered flow at the asset rate, plus the shield on exit debt, less debt and hybrid; the tax payable rolls over.
  - **Why:** it uses one rate for the assets, NAV_0, the deal test and the exit, and the leverage effect is explicit.
  - **Alternative:** keep v1.3 as the decision and show the corrected exit as the lower bound. That is a defensible choice, since the market may price NCS producers below 8% unlevered. If so, the oil baseline or a peer check should evidence it, not the index P/E.

## 4. The test across all analyses (Base, from each document's own exit tables)

| Analysis | Exit method | Debt at exit | Debt cost vs asset rate | Buyer's equity yield vs Oslo | Finding |
|---|---|---|---|---|---|
| **Vår** v1.3 | Oslo P/E × levered FCF (was asset NAV) | 60% of implied EV; 85% of asset EV with payable | 4.3% after tax vs 8% | 8.7% vs 8.9% (v1.2: 28.3%) | **The case.** Section 3 |
| **Scatec** v2.1 | NAV: DCF marks at 9% / 11% less project and corporate debt | ~61% of EV (NOK 20.4bn of 33.3bn) `[A]` | 6.8% / 7.5% pre-tax vs 9% / 11% | **11.4% vs 8.9%** | **Same signature, mild.** Harsh by ~2.5 pp; P_k likely low by a few NOK (8% asset-rate sensitivity: P_k 110.6 against 100.8). Verdict (clears) stays |
| DOF | NAV, Supply BBB marks | 32% of assets | ~7.2% (tonnage tax, no shield) vs 8% | 8.4% vs 8.9% | Not affected |
| Solstad | NAV, look-through | SOFF net cash; SOMA moderate | — | 9.5% vs 8.9% | Not affected (slightly harsh, inside any sensible band) |
| SED | NAV, Rig BBB marks | net cash | — | ~8% vs 8.9% | Not affected |
| ODL | NAV, Rig BBB marks | net cash ($332m) | tax ~3% of revenue | 8.1% vs 9.1% | Not affected |
| Hafnia | NAV, Shipping BBB marks | low | ~5% vs 8% | 8.0% vs 8.9% | Not affected; the NAV exit flatters (P/E 53x) |
| CAPT | NAV, Shipping BBB marks | moderate | ~7.4% vs 8% | 8.3% vs 9.1% | Not affected |
| Borr | NAV, Rig BBB marks | NAV below debt in Base | bonds above 8% | n.m. | **Not this fault.** FCF_norm is itself negative (−$0.44 a share), so market pricing also gives ~0. Limited-liability option value is not modelled (already a stated caveat). On hold |
| PLSV (Paratus, not tracked) | NAV | 52% of assets | ~9% vs 8% | ~6.9% `[A]` vs 9.1% | Not affected; NAV generous |
| Track A: MSFT, GOOGL, AMZN, NVDA, TSM, MU, SK hynix, Samsung, Anthropic, Kongsberg, Rheinmetall | Exit P/E × EPS (+ net cash) | mostly net cash | — | — | Not affected: interest and its shield are inside EPS |
| DNB, Handelsbanken, Storebrand | P/B or P/E on equity | — | — | — | Not affected |
| Funds; Equity BBB | Index P/E | — | — | — | Not affected |

**Summary:** the fault degrades an analysis only where all three hold:
- equity is a thin slice of the exit EV;
- debt is clearly cheaper than the asset rate after tax;
- interest is deductible, or large liabilities roll over.

Among the current analyses, that is Vår (strong) and Scatec (mild). The NAV exit for asset owners in liquid secondhand markets stays sound: their equity yields are 8–9.5%, at Oslo's return.

## 5. Proposed skill changes (none applied)

**C1. Exit method by what the market buys, not by track** (iaf-valuation Step 3, exit principle and
the "prefer NAV" bullet).
- **Asset owners with a liquid secondhand market** (ships, rigs, OSVs; the sector BBB gives marks): NAV at the sector marks, as today.
- **Other continuing businesses on Track B** (E&P, power producers and developers, services, industrials): an enterprise exit.
  - EV_T = unlevered FCF_norm ÷ (asset rate − long-run growth), at a stated and sourced asset rate, or the sector BBB's EV multiple where one exists.
  - Equity = EV_T less the claims in C2.
  - Track B is the cash-flow build; it no longer chooses the exit.
- **Equity-level index P/E × levered FCF:** allowed as the decision only when debt and hybrids are ≤ 40% of the exit EV (about index leverage). Above that it is the upper-bound cross-check.

**C2. Claims at exit on a going-concern basis** (Step 3, new bullet; applies to NAV and enterprise
exits).
- **Interest-bearing debt and hybrids:** deduct at face. Use market value where the coupon is far from market or the issuer is distressed.
- **Liabilities that roll over in a running business** (tax payable, normal working capital): deduct only the excess over their steady-state level at mid-cycle. Vår: the half-year payable rolls; a peak-year payable above the mid-cycle level is a claim.
- **Interest tax shield:** where interest is tax-deductible, add tax rate × exit net debt when the asset rate is an unlevered rate on post-tax cash. Add nothing when it is a WACC; state which. Tonnage-tax owners: none.

**C3. Two-sided buyer's equity-yield test** (Step 3, replaces the last bullet of the exit
cross-check).
- **Equity yield at exit** = levered FCF_norm (after interest net of its shield, the hybrid coupon and the renewal or replacement charge) ÷ V_T, in every scenario where V_T > 0.
- **Band:** Oslo (or World) mid-cycle return −1 pp to +3 pp. The +3 pp allows for leverage above the index's.
- **Outside the band:** name the reason (contract cover, quality, leverage), or show IRR_T and P_k at the other bound as a sensitivity. The other bound is the index-priced exit when too harsh, and the marks re-discounted at the index return when too generous.
- **More than 5 pp outside:** treat it as a method error and re-price as the decision. Vår v1.2's 28.3% would have been caught.

**C4. Leverage at exit, shown** (Step 3 and the Step 7 decision table).
- One line per scenario: debt and hybrid share of the exit EV, and V_T at EV ±10%.
- **Above 70%:** label the equity a thin residual. The per-scenario floor at zero understates it (option value not modelled); an equity-level P/E overstates its stability. Cases: Vår Bear 94%, Borr.

**C5. Comparable exit P/E line** (Step 3, exit P/E bullet). Report the exit P/E on mid-cycle
**accounting earnings** first, comparable with Oslo's P/E. The FCF_norm-based P/E goes second, labelled
"after renewal charge". DOF, Solstad and Hafnia already show both.

**C6. Equity BBB, one aligning line** (equity-market-bbb Step C, exit principle). Add: "Company exits
read the index P/E at index leverage; a company far above it is priced at enterprise level (IAF
C1–C3)." No change to any index path.

**What does not change:**
- k = 12%.
- Track A's dated IRR to an independent exit P/E.
- Backlog at exit with the 2-year cap.
- The exit-consistency test and tail.
- Holdco G&A outside NAV.
- The asset-market NAV for ship, rig and OSV owners.

## 6. Effects if applied

| Document | Change | Expected result |
|---|---|---|
| Vår | Decision on the corrected enterprise exit (C1–C2); v1.3 P/E as upper bound | Base −12.8%, P_k 24.2, −45.0% (from −8.2%, 27.1, −38.4%); Bull 19.2% clears; fails either way. Or keep v1.3 as decision with 24.2 as the lower bound |
| Scatec | C2–C3 at its Q4 run (29 Jan) | Equity yield 11.4% inside the +3 pp band, so no forced change; the shield and project-debt terms get stated; P_k likely up a few NOK; clears either way |
| DOF, Solstad, SED, ODL, Hafnia, CAPT | C3–C5 lines at their next run | No decision change expected (yields 8.0–9.5%) |
| Borr (hold) | C4 label | No change ($0 Base stands on negative FCF_norm) |
| Track A, banks, funds | — | None |

Applying C1–C6 is one iaf-valuation revision and one equity-market-bbb revision. Vår is the only
document I would re-run now; the rest take the new lines at their own next run (no cascade).
