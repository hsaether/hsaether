# Update register

The bookkeeping for the update chain: which document reads which, which version of each
input it was built on, when it goes stale, and which planned events should trigger a re-run.
Kept by the `update-chain` skill; checked by
`.claude/skills/update-chain/references/update_check.py`.

- **First fill:** 24 Oct 2026, from the metadata of each document. The dates are as each header
  states them. Where a header was unclear, the note column says so.
- **Rules:**
  - Dates are ISO (YYYY-MM-DD). `-` means none. `?` means not recorded.
  - Update the Documents and Inputs rows with the script's `record` command, not by hand.
  - Edit the Events table by hand (add new events; mark done with `event-done`).

## How to read the columns

- **as of:** the date of the latest run of the document, including a run that kept everything
  unchanged.
- **last change:** the date of the latest run that moved a value other documents read (a path,
  a scenario, a mid-cycle value, a verdict, a stub). A run that kept the document unchanged
  leaves this date alone. Downstream documents are flagged for update only when this date is
  newer than the version they read; a newer "as of" alone only asks for a header note.
- **affects** (from 7 Nov 2026): the downstream documents for which the last change moved a
  value they read materially (the trigger rule in the `update-chain` skill), set by `record
  --affects`. Only these are flagged; `none` flags no one; `all` is the old behaviour (every
  downstream). Others see the change under "no action" and read it at their own next update.
- **note:** a note starting `HOLD (user` keeps the document out of the run list until the date
  it names, or until the user lifts it.
- **stale after:** from the document's own header. Company analyses and funds without one get
  30 days after "as of".
- **rev used:** the skill revision of the latest run. The script compares it with the current
  `**Revision:**` line in the skill.
- **link** (Inputs): `main` sets the update order. `loop` marks a back-reference: for example,
  Equity BBB reads the AI baseline and three company blocks, while those read Equity BBB. A loop
  input is checked once and never restarts the chain.

## Documents

| id | file | skill | type | as of | last change | affects | stale after | rev used | note |
|---|---|---|---|---|---|---|---|---|---|
| oil | docs/oil-market-bbb.md | oil-market-bbb | market | 2026-11-28 | 2026-11-28 | shipping, var | 2026-12-28 | 2026-11-26.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** 18 Nov futures update (skill 2026-11-18.2: futures default + options odds): Base Brent 2027 84 → 80, 2028 77 → 73, crack 2027 70 → 64, jet 60 → 54; options: late-2027 Bear (65) ~37%, Bull (118) ~7%; 2029, mid-cycle, Bear, Bull kept |
| shipping | docs/oil-shipping-bbb.md | oil-shipping-bbb | market | 2026-11-28 | 2026-11-28 | capt | 2026-12-28 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** 18 Nov leading-view note (skill 2026-11-18.1): kept; traded FFA and shares (−15 to −25%) override the assessed TC premium; LR1 watch (retest rule). 13 Nov update |
| rig | docs/rig-market-bbb.md | rig-market-bbb | market | 2026-11-28 | 2026-11-28 | none | 2026-12-28 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** 18 Nov leading-view note (skill 2026-11-18.1): kept; fixtures-as-forwards within the minimum; watch UDW 2028–29 and jackups (driller shares −20 to −34%). 12 Nov full update |
| supply | docs/supply-market-bbb.md | supply-market-bbb | market | 2026-12-05 | 2026-11-18 | dof | 2026-12-28 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** 21 Nov small update (kept unchanged): Equinor AHTS term tender, no award by 21 Nov (turn call £52k holds; reversal by 31 Jan); Subsea7 Q3 utilisation 84%, book-to-bill 0.5, NS CSV watch call flat. 18 Nov leading-view update: NS AHTS spot Base 2027 £60k → £52k on the turn call; watch calls Brazil PSV, NS CSV, NS PSV |
| hy | docs/hy-market-bbb.md | hy-market-bbb | market | 2026-12-05 | 2026-12-05 | dnbtek, equity, hy-funds | 2026-12-17 | 2026-11-29.3 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** 18 Nov (skill 2026-11-18.2): Base NIBOR = market path (NOK swaps, gov curve): 2028–29 4.39 / 3.86 → 4.78 / 4.58; NIBOR window 4.38 → 4.72; Base window return 7.2 → 7.5; excess and E / R 0.254 unchanged; credit watch calls lean Bear. Credit values of 5 Nov |
| equity | docs/equity-market-bbb.md | equity-market-bbb | market | 2026-11-28 | 2026-11-28 | ai, dnb, stb | 2026-12-17 | 2026-11-28.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** 20 Nov leading-view note after the AI sell-off: World re-run (company analyses 19–20 Nov, AI BBB 18 Nov rows) Base 6.6 → 8.2%, E / R 0.065 → 0.137, pre-alert crossed (URTH 187.43 < 190.9 USD); Oslo 2.6 → 4.0% (price and krone); multiple watch 55%; SPY Dec-27 odds of ≤ −20% 14%. Full update with refreshed consensus by 6 Dec |
| ai | docs/ai-market-bbb.md | ai-market-bbb | market | 2026-11-28 | 2026-11-28 | kospi, nvda | 2026-12-16 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** 20 Nov leading-view note (kept unchanged): re-mark after the AI sell-off: all six 12.7%, compute 14.1% (clears), memory 17.2%; price below Base for compute (k at 0.94×) and memory (0.85×); order-cut watch 45% (only L5 new); Anthropic IPO above range (Bull-side); NVIDIA SEC probe signpost. 19 Nov note (kept unchanged): watch call H1 2028–30 order cut by funded buyers ×0.9 (45%; L4 new, L3/L5 spent on 18 Nov, L1/L2 against). 18 Nov leading-view update (skill 2026-11-18.1): re-mark 18 Nov; turn calls H2 2028–30 EPS .60/.40/.35 → .50/.32/.28 and H1 2028–30 .91/.88/.87 → .85/.82/.81; all six 9.2% → 8.8%, memory 21.6% → 13.7% (k at 0.95× new Base), compute 7.5%. Watch: H1 2027 up, K1 2028, T, H3. 11 Nov: K1 Base 1,170 / 1,170 |
| defense | docs/defense-market-bbb.md | defense-market-bbb | market | 2026-10-31 | 2026-10-07 | all | 2027-01-04 | 2026-10-10.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** **HOLD (user): no update until the user lifts it.** Initial baseline |
| hy-issuers | docs/hy-issuers.md | hy-market-bbb | book | 2026-11-30 | 2026-11-30 | hy-funds! | 2026-12-05 | 2026-11-29.3 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** 26 Nov event update: Norse Atlantic Watch → Deep distress (~40 assumed; HH ~−0.46, HH+ ~−1.22 pp expected mark); Heimdal weights to 30 Oct; named 2027 Base HH 2.26, HH+ 2.44; Trustly Q3 read (Distressed kept). Last full refresh 19 Nov. Next: Heimdal November reports ~4 Dec, Norse Q3 30 Nov |
| hy-funds | docs/hy-funds-analysis.md | hy-market-bbb | book | 2026-11-29 | 2026-11-29 | dnbtek | 2026-12-05 | 2026-11-29.2 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** 9 Nov full re-run on the October reports and 5 Nov HY BBB: all five Attractive; E / R FFK 0.520, FF 0.491, HH+ 0.422, SIS 0.343, HH N 0.340 (134% of 0.254; rests on the NOK report yield, 0.267 on the box yield); 6 Nov Marginal reading withdrawn; oil follow-up pending; Arctic Return L rerun (October report): E / R 0.119 → 0.109, 43% of 0.254, not graded |
| dof | docs/DOF-analysis.md | iaf-valuation | company | 2026-11-27 | 2026-11-27 | none | 2026-12-18 | 2026-11-26.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v 25 Nov news update and re-mark (Skandi Forza sale and 2-year charterback, 24 Nov; NOK 126.00, USD/NOK 9.792): Base 13.1% → 12.6%, P_k NOK 127.8, margin +1.4%, clears → marginal (flipped, price mostly; Forza −0.09 pp); clears ≤ NOK 125.3, fails > 130.4. Step 6b with the market (signals +3) |
| solstad | docs/solstad-analysis.md | iaf-valuation | company | 2026-12-03 | 2026-12-03 | none | 2027-02-11 | 2026-11-27.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v1.0 3 Dec (new; user): Track B, 27.27% of Solstad Maritime look-through + Normand Maximus (purchase option, delivery Oct 2027) + own vessels and JVs; at NOK 72.50 marginal: Base 11.6%, P_k 71.9, −0.8%; Bear −13.4%, Bull 31.5%; `models/solstad/`. Stale earlier if Supply moves NS AHTS or CSV, Maximus financing, or SOMA ±15% |
| plsv | docs/PLSV-analysis.md | - | static | - | - | - | - | - | No longer tracked (user, 25 Oct 2026). Last version 19 Oct; kept as a source (Fontis seller credit, Seagems fleet data cited by borr, rig and supply) |
| sed | docs/SED-analysis.md | iaf-valuation | company | 2026-11-27 | 2026-11-27 | none | 2027-02-18 | 2026-11-27.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v3.1 27 Nov: Base = SED + Ventura combined (pending-deal rule, iaf-valuation 2026-11-27.1); at NOK 6.58: combined Base 13.0%, P_k 6.73, +2.2%: clears narrowly; Bear −30.7%, Bull 38.0%; deal fails (standalone v3.0 build) 8.6%, 6.10, −7.3%. Hinges on Ventura opex (break-even ×1.02) and Victoria's day-910 option. Models sed/sed_model.py, sed_run.py, sed_vtura.py. Next: Catarina Eni tender (Dec), Brazil starts (Jan), definitive agreement, Q4 17 Feb |
| borr | docs/borr-analysis.md | iaf-valuation | company | 2026-11-20 | 2026-11-20 | none | 2027-02-18 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** **HOLD (user, 7 Nov): only on request. Not interesting as an equity; its value is the credit read for the Borr bonds in hy-issuers.** v4 21 Nov (on request): Q3, insurance $200m to debt, four awards; Base still zero (exit equity −$354m; no funding gap in the window), Bull 22.3% (P_k $4.49) at $3.41; break-even mid-cycle ~$135k; Step 6b; compacted 724 → 246 lines; `borr/v4.py` |
| odl | docs/odl-analysis.md | iaf-valuation | company | 2026-11-13 | 2026-11-13 | none | 2026-12-13 | 2026-11-12.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v2.1 13 Nov (ex-dividend re-mark, compacted 721 → 450 lines): Base 8.1% → 9.0%, P_k $9.97 (NOK 95.5) vs $10.74 (NOK 102.80), margin −7%, fails; Deepsea Bergen contract signed 10 Nov (already firm in the model) |
| scatec | docs/scatec-analysis.md | iaf-valuation | company | 2026-11-20 | 2026-11-20 | none | 2027-02-28 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v2.1 21 Nov: re-mark at NOK 82.40 and 20 Nov FX (basket ×1.048) on the v2 build: clears, Base 16.4% → 19.5%, P_k NOK 100.8, +22.3%; Bear −16.2%, Bull 37.5%; price implies Philippines ~NOK 320m; Step 6b (ahead, positive); compacted 727 → lean; `scatec/v21.py`. Next: Q4 report 29 Jan 2027 |
| var | docs/var-analysis.md | iaf-valuation | company | 2026-12-03 | 2026-12-03 | none | 2027-02-10 | 2026-11-27.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v1.0 25 Nov (new, user): NOK 44.65 (24 Nov); fails, Base −22.1%, P_k NOK 19.8, −55.6%; Bear −50.5%, Bull 13.3% (+2.9%); ConocoPhillips Norway ($3.9bn), placement 249m at NOK 42, BlueNord 248.4m in the window; price needs mid-cycle Brent ~$94 with TTF €37.5; gas Base = TTF strip [E] (no gas path in Oil BBB); var/var_run.py. Next: BlueNord closing ~year-end; Q4 report 9 Feb 2027 |
| capt | docs/capt-analysis.md | iaf-valuation | company | 2026-11-08 | 2026-10-24 | all | 2026-11-23 | 2026-10-18.2 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** HOLD (user, 9 Nov): only on request. Position sold. 8 Nov news note: Amor 15-month TC (~$160–180k/day, $73.1–82.2m), ~+$14m in Base (+NOK 1/share), not modelled, verdict unchanged (fails); model on the 24 Oct inputs |
| hafnia | docs/hafnia-analysis.md | iaf-valuation | company | 2026-11-18 | 2026-11-18 | none | 2026-12-04 | 2026-11-12.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v6 exit check on the v5 model of 17 Oct |
| kog | docs/kongsberg-analysis.md | iaf-valuation | company | 2026-10-29 | 2026-10-29 | all | 2026-11-28 | 2026-10-18.2 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** **HOLD (user): no update until the user lifts it.** Version 2 (29 Oct, Q3 report, method 2026-10-18.2): Base −19.9% → −16.2%, fails; record backlog NOK 174bn |
| rhm | docs/rheinmetall-analysis.md | iaf-valuation | company | 2026-10-07 | 2026-10-07 | all | 2026-11-06 | 2026-10-07.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** **HOLD (user): no update until the user lifts it.** |
| amzn | docs/amzn-analysis.md | iaf-valuation | company | 2026-11-20 | 2026-11-20 | none | 2026-12-16 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** Version 2 (30 Oct, Q3 report): Base 6.8% → 9.2%, P_k $221.5 vs $240.35, fails; OpenAI $50bn preferred added (missing in v1) |
| dnb | docs/dnb-analysis.md | iaf-valuation | company | 2026-11-30 | 2026-11-30 | none | 2026-12-18 | 2026-11-27.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** Update 1 after Q3, amended 22 Oct; 10 Nov note: CMD targets (ROE > 15% and C/I < 38% towards end-2028; payout and CET1 unchanged), ~0.5 pp above Base ROE 2028, verdict unchanged |
| googl | docs/googl-analysis.md | iaf-valuation | company | 2026-11-20 | 2026-11-20 | none | 2026-12-18 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v2.3 20 Nov (re-mark at the 20 Nov close $265.29; SPCX $127.79, ANT $88.91; `googl_n20.py`): Base 10.9% → 11.8%, P_k $263.7, −0.6%: fails → marginal; Bear −8.0%, Bull 24.2%; E / R 0.161. Next: Q4 report (~2 Feb) |
| shb | docs/handelsbanken-analysis.md | iaf-valuation | company | 2026-10-24 | 2026-10-24 | all | 2026-11-23 | 2026-10-18.2 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** HOLD (user, 12 Nov): no update until 3 Feb 2027 (year-end report). Version 2 |
| msft | docs/msft-analysis.md | iaf-valuation | company | 2026-12-03 | 2026-12-03 | none | 2026-12-18 | 2026-11-27.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v3.4 3 Dec (user files: Microsoft FY26 Q4 and FY27 Q1 call transcripts, Q2 outlook slides, 10-Q; re-mark at the 2 Dec close $476.54): Base 13.8%, P_k $499.9, +4.9%, clears (≤ $490.1; fails ≥ $510.2); pre-IPO Anthropic holding ~97m shares `[A]` (+ 12.05m placement: $1.64 a share at $111.78); Q2 FY27 Anthropic IPO gain (~$5.5bn pre-tax) kept out of core EPS; third-party GPU capacity delayed to H2 FY27 |
| mu | docs/mu-analysis.md | iaf-valuation | company | 2026-11-20 | 2026-11-20 | none | 2026-12-18 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v4.1 20 Nov (price re-mark at $594.51 after the chip sell-off; no model input moved): Base 7.2% → 15.2%, P_k $635.0, +6.8%: fails → clears; Bear 2.2%, Bull 38.4%; price implies k at 0.92× the Base (1.14× on 18 Nov). Next: FQ1-27 (16 / 23 Dec) |
| nvda | docs/nvda-analysis.md | iaf-valuation | company | 2026-11-23 | 2026-11-20 | dnbtek, equity, global-index | 2026-12-18 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v2.1 23 Nov (news: Huang reinstated by the board 22–23 Nov; re-mark at $167.01 intraday, +33% on 20 Nov): Base 20.7% → 9.4%, P_k $156.1 unchanged, margin −6.6%, **clears → fails (flipped, price only)**; funding-regime case ($100bn a year: 7.7%); cascade −19.1%; no input moved |
| anthropic | docs/anthropic-analysis.md | iaf-valuation | company | 2026-11-20 | 2026-11-20 | amzn, googl, msft | 2026-12-15 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v1.0 13 Nov (IPO, Bafin EU prospectus 11 Nov): range $70–78; Base IRR 5.5 / 3.8 / 2.2%, P_k $58.4, margin −21.1% at $74, fails (clears ≈ $57.5); Bear −38%, Bull +31%; fully diluted 18.14bn shares; 58% of E1; re-mark at the final price |
| skh | docs/skhynix-analysis.md | iaf-valuation | company | 2026-11-23 | 2026-11-23 | kospi | 2026-12-18 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v4.1 23 Nov (price re-mark at the first Seoul close after the 20 Nov US AI/chip sell-off; KRW 1,085,000; paths as v4, AI BBB 18 Nov H2 .50 / .32 / .28; 20 Nov AI / equity notes and nvda v2.0 not yet read): Base 37.3%, P_k 1,815,513, +67.3%, clears; Bear 22.6%, capped −3.6%; ADR $103.57 P_k $150.59 (+45.4%); price implies k at 0.47× the Base 2028–30. Model V41 (skh_run41.py, skh_extra41.py) |
| smsn | docs/samsung-analysis.md | iaf-valuation | company | 2026-11-23 | 2026-11-23 | kospi | 2026-12-18 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v4.1 23 Nov (price re-mark at the first Seoul close after the 20 Nov US AI/chip sell-off; 177,500 / 140,900; paths and consensus as v4; 20 Nov AI / equity notes and nvda v2.0 not yet read): Base 32.8%, P_k 283,832, +59.9%, clears; preference 35.8% (+67.7%); Bear 18.9%, capped −2.8%; price implies k at 0.44× the Base 2028–30. Model V41 (smsn_run41.py) |
| kospi | docs/kospi-analysis.md | iaf-valuation | fund | 2026-11-16 | 2026-11-16 | none | 2026-11-30 | 2026-11-12.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** Version 1.8 (6 Nov): price re-mark on the 6 Nov Seoul close after the 5–6 Nov chip sell-off (look-through −10.5% in KRW; IQQK EUR 99.2 → 88.6); paths and company blocks unchanged; HY reference now from HY BBB (0.254); price implies 0.61× Base 2028–30 for k (0.80×); Base ~21% (16%), P_k ~EUR 110 (unchanged), margin +25% (+11%); capped Bear −8%/yr, 2027 −39%; E / R 0.249 vs 0.254 (reference only); neither reads nor writes the portfolio |
| stb | docs/storebrand-analysis.md | iaf-valuation | company | 2026-11-30 | 2026-11-30 | none | 2027-02-10 | 2026-11-27.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** Date from the file |
| tsm | docs/tsm-analysis.md | iaf-valuation | company | 2026-11-20 | 2026-11-20 | none | 2026-12-11 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v1.3 20 Nov (26–27 Nov text notes: In plain terms box, return source reworded, implied payout at exit; no figure; price re-mark at $318.71 after the chip sell-off; no path moved; compacted 1,393 → 300 lines; model rebuilt as tsm/v13.py): Base 9.5% → 17.5%, P_k $369.2, +15.8%: fails → clears; Bear −5.7%, Bull 30.4%; price implies k at 0.84× Base 2030. Next: November revenue (~10 Dec), Q4 report (~14 Jan) |
| global-index | docs/global-index-funds-analysis.md | iaf-valuation | fund | 2026-11-21 | 2026-11-21 | none | 2026-12-06 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v7 21 Nov (DNB Global Indeks A only; Nordnet Global Indeks dropped, user 1 Nov): NAV 835.76 (19 Nov), Base 6.66% after cost, P_k NAV 723, margin −13.5%, fails; E / R 0.081; pre-alert NAV 830, E / R trigger 728; compacted 808 → 405 |
| dnbtek | docs/dnb-teknologi-analysis.md | iaf-valuation | fund | 2026-11-20 | 2026-11-20 | none | 2026-12-15 | 2026-11-18.1 | **HOLD (user, 5 Dec 2026): all analyses on hold; no run, re-mark or news update until the user lifts it (method under review).** v9 19 Nov (NAV 17 Nov 7,282.87; NVIDIA v1.8, SK hynix v4 and Samsung v4 on the 18 Nov H2 path, AI BBB 18 Nov H1, market NIBOR): Base 10.3%, P_k 6,950, −4.6%, fails; E / R 0.158; Bear 2027 −23.4%. Model v9 (fundmodel.py; data v9) |
| iaf-notes | docs/iaf-reference-notes.md | - | static | - | - | - | - | - | Background, not updated |
| review-2029 | docs/review-2029-step-down.md | - | static | - | - | - | - | - | Review, not updated |
| overview | docs/company-overview.md | - | static | - | - | - | - | - | Index: one row of key figures per company and fund; each company or fund run updates its own row when it records (CLAUDE.md, 21 Nov 2026); not a cascade target |
| review-equity | docs/review-equity-market-bbb.md | - | static | - | - | - | - | - | Review, not updated |
| review-hy | docs/review-hy-funds-and-defaults.md | - | static | - | - | - | - | - | Review, not updated |
| review-iaf-exit | docs/review-iaf-exit.md | - | static | - | - | - | - | - | Review, not updated |
| review-kospi | docs/review-kospi-analysis.md | - | static | - | - | - | - | - | Review, not updated (1 Nov 2026: quality and risk of kospi-analysis v1.6 for an IQQK position) |
| review-ai-debt | docs/review-ai-debt-and-market-power.md | - | static | - | - | - | - | - | Review, not updated (5 Nov 2026: debt-funded AI expansion, data-centre multiples and market power). Not adopted (user, 6 Nov): its skill additions (2026-11-05.1) and baseline changes reverted; a dated record, not an input |
| review-ai-h1 | docs/review-ai-h1-non-k1-funding.md | - | static | - | - | - | - | - | Review, not updated (11 Nov 2026: AI BBB checkpoint 10, H1 compute bought outside K1 and its funding; Option A+ adopted by the user and applied 11 Nov (ai-market-bbb 2026-11-11.1)) |
| review-ai-k1 | docs/review-ai-k1-sustainability.md | - | static | - | - | - | - | - | Review, not updated (11 Nov 2026: is K1 Base the most likely path or the companies' plan; return gap; recommends Option D, a cycle-first K1 section with K1 Base 790 / 1,120 / 1,170 / 1,170; Option D adopted by the user and applied 11 Nov (ai-market-bbb 2026-11-11.2)) |
| review-nvda-comp | docs/review-nvda-competition.md | - | static | - | - | - | - | - | Review, not updated (23 Nov 2026: NVIDIA against custom silicon and AMD for LLMs; margin and share risk from 2028, Rubin not a deal-breaker; competition sensitivity in nvda declined for now (user)) |
| review-hy-loss | docs/review-hy-spread-and-loss.md | - | static | - | - | - | - | - | Review, not updated (29 Nov 2026: HY spread and credit loss method for 2028–29 on hy-market-bbb 2026-11-29.2: market info, cycle, equity, oil, stressed bonds, recovery, manager record, literature; proposals P1–P14, none applied) |
| review-iaf-exit-2 | docs/review-iaf-exit-2.md | - | static | - | - | - | - | - | Review, not updated (3 Dec 2026: exit valuation after the Vår finding: claims on a liquidation basis (tax payable, no interest shield) and a one-sided equity-yield check; Vår strong, Scatec mild, asset owners not affected; proposals C1–C6, none applied) |
| proposal-method-change | docs/proposal-method-change-process.md | - | static | - | - | - | - | - | Proposal, not updated (4 Dec 2026: how the method is changed; skills used read-only by runs, changes only in a user-approved change step, method-issues list, deep-analysis order, permission guard; nothing applied, awaiting the user's decision) |
| weekly | docs/weekly-update.md | update-chain | static | - | - | - | - | - | Running report of the weekly run and the midweek check; read by no document |

## Inputs

| document | reads | input as of | link | reads what |
|---|---|---|---|---|
| shipping | oil | 2026-11-28 | main | Crude and product prices, volumes, disruptions |
| rig | oil | 2026-11-28 | main | Brent path, long end, mid-cycle |
| supply | oil | 2026-11-28 | main | Oil path (FID and tender logic) |
| supply | rig | 2026-11-28 | main | Rig activity for OSV demand |
| hy | oil | 2026-11-28 | main | E&P row; scenario mapping |
| hy | rig | 2026-11-28 | main | Oil Service row (drillers) |
| hy | supply | 2026-12-05 | main | Oil Service row (OSV, subsea) |
| hy | shipping | 2026-11-28 | main | Shipping row (tankers) |
| equity | oil | 2026-11-28 | main | Oslo and World energy |
| equity | hy | 2026-11-28 | main | NIBOR path, Bear macro, HY return, reference E / R |
| equity | ai | 2026-11-20 | loop | AI layer paths in World (18 Nov rows; World re-run 20 Nov) |
| equity | msft | 2026-11-20 | loop | Company block in World |
| equity | googl | 2026-11-20 | loop | Company block in World |
| equity | nvda | 2026-11-23 | loop | Company block in World (v2.0 from 20 Nov) |
| equity | amzn | 2026-11-20 | loop | Company block in World (from 6 Nov) |
| equity | mu | 2026-11-20 | loop | Company block in World (from 6 Nov) |
| ai | equity | 2026-11-28 | main | Scenarios, NOK path, World |
| ai | hy | 2026-11-28 | main | NIBOR, HY reference E / R |
| ai | mu | 2026-11-20 | loop | Company check |
| ai | amzn | 2026-11-20 | loop | Company check |
| ai | nvda | 2026-11-23 | loop | Company check |
| ai | tsm | 2026-11-20 | loop | Company check |
| ai | msft | 2026-11-20 | loop | Company check |
| ai | googl | 2026-11-20 | loop | Company check |
| ai | skh | 2026-11-23 | loop | Company check (layer method only until 24 Oct; not yet read) |
| ai | smsn | 2026-11-23 | loop | Company check (layer method only until 24 Oct; not yet read) |
| defense | hy | 2026-10-24 | main | Nordic GDP |
| defense | oil | 2026-10-24 | main | Gulf export row |
| hy-issuers | hy | 2026-11-28 | main | Bear default rates, status scale |
| hy-funds | hy | 2026-11-28 | main | Market paths, NIBOR, reference E / R |
| hy-funds | hy-issuers | 2026-11-28 | main | Named bond losses per fund |
| hy-funds | scatec | 2026-11-20 | loop | Scatec bond holdings (Sissener Corporate Bond, Fondsfinans High Yield): issuer credit check (Bear corporate NIBD, 2028 refinancing); not yet read |
| dof | supply | 2026-11-21 | main | NS and Brazil rows, anchors, economic life |
| dof | equity | 2026-11-20 | main | Exit cross-check, NOK path |
| dof | hy | 2026-11-18 | main | Bear HY spread (2030 refinancing) |
| solstad | supply | 2026-11-28 | main | NS and Brazil rows (PSV, AHTS, CSV), mid-cycle values, life table, scenario map |
| solstad | equity | 2026-11-28 | main | Exit cross-check (Oslo P/B, P/E), NOK path |
| solstad | hy | 2026-11-28 | main | NIBOR, Bear refinancing spread, E / R reference |
| sed | rig | 2026-11-12 | main | Tender-assist row, rig values; UDW drillship and benign-semi mid-cycle (Ventura exit marks, v3.1) |
| sed | oil | 2026-11-18 | main | Background |
| sed | equity | 2026-11-20 | main | Exit cross-check, NOK path |
| borr | rig | 2026-11-12 | main | Jackup rates, MCU, rig values |
| borr | oil | 2026-11-18 | main | Background via rig scenarios |
| borr | equity | 2026-11-20 | main | Exit cross-check, NOK path |
| odl | rig | 2026-11-12 | main | HE semis (NCS) row: rates, MCU, mid-cycle, asset convention, fixtures |
| odl | oil | 2026-11-11 | main | Background via rig scenarios |
| odl | equity | 2026-11-06 | main | Exit cross-check, NOK path |
| scatec | equity | 2026-11-20 | main | Exit cross-check, NOK path |
| scatec | hy | 2026-11-18 | main | Bear refinancing spread (corporate bonds from 2028) |
| var | oil | 2026-11-28 | main | Brent and (from the next oil run) TTF gas paths and mid-cycle (Bear / Base / Bull); v1.0 used the TTF strip [E] and its own gas Bear/Bull [A] |
| var | equity | 2026-11-28 | main | Exit cross-check, NOK path |
| var | hy | 2026-11-28 | main | Refinancing spread in Bear |
| capt | shipping | 2026-10-24 | main | VLCC, Suezmax and Aframax/LR2 rows, stub, values (open days are Suezmax and Aframax/LR2; VLCCs on TC) |
| capt | oil | 2026-10-24 | main | Background |
| capt | equity | 2026-10-18 | main | Exit cross-check, NOK path |
| capt | hy | 2026-10-24 | main | NIBOR, reference E / R (via equity) |
| hafnia | shipping | 2026-11-13 | main | LR2, LR1, MR rows, stub, values |
| hafnia | oil | 2026-11-11 | main | Background |
| hafnia | equity | 2026-11-06 | main | Exit cross-check, NOK path |
| kog | defense | 2026-10-07 | main | Segment order and revenue paths |
| kog | hy | 2026-10-24 | main | NIBOR on cash |
| kog | equity | 2026-10-18 | main | Exit references (Oslo exit P/E, P/B, mid-cycle return) |
| rhm | defense | 2026-10-07 | main | Segment order and revenue paths |
| amzn | ai | 2026-11-19 | main | E2 cloud row, K1 capex, E-layer EPS and exit P/E |
| amzn | equity | 2026-11-06 | main | Macro scenarios, NOK path |
| amzn | hy | 2026-11-18 | main | NIBOR (E / R) |
| dnb | equity | 2026-11-28 | main | Scenarios, Oslo financials block |
| dnb | hy | 2026-11-28 | main | NIBOR path |
| dnbtek | ai | 2026-11-20 | main | Layer EPS paths, exit P/Es |
| dnbtek | equity | 2026-11-18 | main | World scenarios, NOK path |
| dnbtek | amzn | 2026-11-20 | main | Company block CA |
| dnbtek | nvda | 2026-11-20 | main | Company block CN |
| dnbtek | tsm | 2026-11-11 | main | Company block CT |
| dnbtek | msft | 2026-11-20 | main | Company block CM |
| dnbtek | googl | 2026-11-20 | main | Company block CG |
| dnbtek | mu | 2026-11-19 | loop | Memory evidence (the fund holds no Micron) |
| dnbtek | skh | 2026-11-19 | main | SK hynix company block (from 31 Oct; layer path only until 22 Oct) |
| dnbtek | smsn | 2026-11-19 | main | Samsung company blocks, common and preference (from 31 Oct; layer path only until 22 Oct) |
| googl | ai | 2026-11-20 | main | E2 cloud row, K1 capex, E-layer EPS |
| googl | equity | 2026-11-20 | main | Macro scenarios, NOK path |
| googl | hy | 2026-11-18 | main | NIBOR (E / R) |
| shb | equity | 2026-10-18 | main | Scenarios, Oslo financials block, NOK path |
| shb | hy | 2026-10-24 | main | Sweden GDP, Riksbank, NIBOR |
| msft | ai | 2026-11-28 | main | E2, T1, T3 rows, K1 capex |
| msft | equity | 2026-11-28 | main | Macro scenarios, NOK path |
| mu | ai | 2026-11-20 | main | H2 memory layer |
| mu | equity | 2026-11-20 | main | Scenarios, exit cross-check |
| mu | hy | 2026-11-18 | main | NIBOR (E / R) |
| mu | skh | 2026-11-19 | loop | Peer comparison (from the SK hynix analysis, not only market multiples; not yet read) |
| mu | smsn | 2026-11-19 | loop | Peer comparison (from the Samsung analysis, not only market multiples; not yet read) |
| nvda | ai | 2026-11-20 | main | H1 compute layer (11 Nov re-run held to the 17 Nov run, deferral rule) |
| nvda | equity | 2026-11-20 | main | Scenarios, NOK path |
| nvda | hy | 2026-11-18 | main | NIBOR (E / R) |
| nvda | anthropic | 2026-11-20 | main | Value of the $10bn Class N placement (shares at the IPO price, value at P_k); not yet read |
| anthropic | ai | 2026-11-19 | main | E1 frontier-lab revenue paths (Anthropic share set in the analysis), scenarios, lab-financing signposts |
| anthropic | equity | 2026-11-18 | main | Scenarios, NOK path, exit cross-check |
| anthropic | hy | 2026-11-18 | main | Rates context (NIBOR) |
| ai | anthropic | 2026-11-20 | loop | Company check: Anthropic revenue and E1 share, contracted compute 2027–29, placement split; not yet read |
| amzn | anthropic | 2026-11-20 | main | Anthropic stake (Class N plus rolled-over notes) at the IPO price and at P_k; not yet read |
| googl | anthropic | 2026-11-20 | main | Anthropic stake at the IPO price and at P_k; not yet read |
| msft | anthropic | 2026-11-20 | main | Anthropic Azure commitment (≥ $47.2–49.2bn, Nov 2026–Jun 2033) and the $1bn placement; not yet read |
| skh | ai | 2026-11-18 | main | H2 memory layer: EPS path, exit P/E, scenarios |
| skh | equity | 2026-11-18 | main | Scenarios, I-44 path (NOK memo), exit cross-check |
| skh | hy | 2026-11-18 | main | NIBOR (E / R), HY reference E / R |
| skh | nvda | 2026-11-19 | main | NVIDIA as main HBM customer, supply commitments |
| skh | mu | 2026-11-19 | main | Peer on the same H2 path |
| skh | smsn | 2026-11-23 | loop | Peer comparison (Samsung analysis; v4.1 peer line read 23 Nov) |
| smsn | ai | 2026-11-18 | main | H2 memory layer: EPS path, exit P/E, revenue index, scenarios |
| smsn | equity | 2026-11-18 | main | Scenarios, I-44 path (NOK memo), exit cross-check |
| smsn | hy | 2026-11-18 | main | NIBOR (E / R), HY reference E / R |
| smsn | nvda | 2026-11-19 | main | NVIDIA as main HBM customer, supply commitments |
| smsn | mu | 2026-11-19 | main | Peer on the same H2 path |
| smsn | skh | 2026-11-23 | main | Peer on the same H2 path; template for the build |
| kospi | smsn | 2026-11-16 | main | Company blocks: Samsung common and preference (D_t, V_t, capped Bear) |
| kospi | skh | 2026-11-16 | main | Company block: SK hynix, also driving the SK holdcos block |
| kospi | ai | 2026-11-16 | main | H2 memory scenarios and catalysts, capped-Bear diagnostic, memory basket row |
| kospi | equity | 2026-11-06 | main | I-44 path for KRW, World return and exit references |
| kospi | hy | 2026-11-11 | main | NIBOR window (E / R), HY market reference E / R (0.254 from 6 Nov) |
| kospi | hy-funds | 2026-11-09 | main | HY Base after fee, Bear 2027 (the HY market reference comes from hy from 6 Nov) |
| kospi | nvda | 2026-11-13 | loop | Memory evidence only (HBM demand; no company block) |
| kospi | mu | 2026-11-05 | loop | Memory evidence only (no company block) |
| kospi | global-index | 2026-11-01 | main | World index-fund comparison row |
| kospi | dnbtek | 2026-11-16 | main | DNB Teknologi comparison row |
| stb | equity | 2026-11-28 | main | Scenarios, Oslo block F, exit references |
| stb | hy | 2026-11-28 | main | NIBOR path, GDP, HY return |
| tsm | ai | 2026-11-20 | main | H3 foundry layer |
| tsm | nvda | 2026-11-20 | main | NVIDIA as TSMC's main customer |
| tsm | equity | 2026-11-20 | main | Scenarios, NOK path |
| tsm | hy | 2026-11-18 | main | NIBOR (E / R) |
| global-index | equity | 2026-11-20 | main | World blocks, scenarios, NOK path |
| global-index | ai | 2026-11-20 | main | Layer paths |
| global-index | msft | 2026-11-20 | main | Company block |
| global-index | googl | 2026-11-20 | main | Company block |
| global-index | nvda | 2026-11-20 | main | Company block |
| global-index | oil | 2026-11-18 | main | Energy block |
| global-index | hy | 2026-11-18 | main | NIBOR (E / R) |
| global-index | amzn | 2026-11-20 | main | Company block CA (via the Equity BBB World build; from v7) |
| global-index | mu | 2026-11-20 | main | Company block CU (via the Equity BBB World build; from v7) |
| dnbtek | hy | 2026-11-18 | main | NIBOR (Base window 4.72%, market path from 18 Nov), HY market reference E / R (0.254 from 6 Nov) |
| dnbtek | hy-funds | 2026-11-09 | main | Sissener R and E / R (the HY market reference comes from hy from 6 Nov) |
| dnbtek | global-index | 2026-11-01 | main | DNB Global Indeks A as the World index-fund row |
| global-index | hy-funds | 2026-11-09 | main | HY market reference E / R 0.196 |
| hy | hy-issuers | 2026-11-30 | loop | Held-company news screen behind the default log |
| hy | equity | 2026-11-28 | loop | Cross-asset Bear check only (HY Bear Year-1 excess vs Oslo and World Bear; hy-market-bbb 2026-11-29.3 P9); moves no HY value |
| msft | hy | 2026-11-28 | main | NIBOR (E / R) |

## Not links

Pairs where a document's header names another document, but it is not an input. The lint
(`update_check.py lint`) skips these. Add a row here only after judging that the reference is
not an input; otherwise add an Inputs row.

| document | names | why |
|---|---|---|
| ai | dnbtek | Update 6 cites DNB Teknologi's E-layer blend (≈ .91) only as a cross-check; dnbtek reads ai, not the reverse |
| dof | oil | Used only through Supply BBB (scenario mapping) |
| dof | rig | Used only through Supply BBB (scenario mapping) |
| solstad | oil | Used only through Supply BBB (scenario mapping) |
| solstad | rig | Used only through Supply BBB (scenario mapping) |
| supply | solstad | Supply names Solstad in "Other owners" and as a market-pricing signal; company data go to Supply through the analysis' "For other modules" section at Supply's own run, not as an input link |
| global-index | tsm | TSMC is not in MSCI World or the Climate Change index |
| hy | hy-funds | Context only: the 11 Nov note cites the October spread read from Fondsfinans' report in hy-funds; hy-funds reads hy |
| hy-issuers | hy-funds | Downstream: hy-funds charges the watchlist's losses (hy-funds reads hy-issuers) |
| defense | kog | Downstream: kog reads defense; defense quotes Kongsberg's reported orders only as evidence via the Kongsberg report events (weekly run 31 Oct) |
| odl | hy | Header states HY BBB is not used: fixed-rate USD bond, no maturity inside the horizon |
| borr | hy-issuers | Credit signal only (Watch status, derived ~93): no figure in the IAF build reads it (7 Nov, weekly run) |
| msft | googl | Method precedent for the re-mark layout only, no value read (7 Nov, weekly run) |
| anthropic | amzn | Cross-check of the stake figures only (grep), no value read |
| anthropic | googl | Cross-check of the stake figures only (grep), no value read |
| anthropic | nvda | Cross-check only; USD/NOK 9.5610 taken from its 12 Nov header as the FX point |
| anthropic | msft | Cross-check only, no value read |
| tsm | anthropic | Placement stake ($0.5bn) immaterial to TSMC |
| mu | anthropic | Placement stake ($1.0bn) immaterial to Micron |

## Events

Planned events that should trigger a re-run. "firm" is `yes` for an announced date, `approx`
when the header gives only a period.

- **status `open`:** a re-run trigger. Once it has passed and is still `open`, the check flags its
  documents for update.
- **status `watch`:** a data release or a decision where no change is expected. It shows in the
  upcoming events and is read at the documents' next run, but it never flags an update on its own.
- **`done` / `dropped`:** dealt with, or no longer relevant.

If a `watch` event surprises (for example, a central bank moves when a hold was expected), change
it to `open`.

| date | firm | event | affects | status |
|---|---|---|---|---|
| 2026-10-21 | yes | Handelsbanken Q3 report | shb | done |
| 2026-10-21 | yes | Storebrand Q3 report | stb | done |
| 2026-10-23 | yes | DOF sells Skandi Implementer (2018 CSV), delivery Q2 2027, price not disclosed; "material reduction" in net debt (Newsweb 23 Oct; daily news 26 Oct) | dof | done |
| 2026-11-05 | yes | DOF: Petrobras extends DOFCON PLSV Skandi Olinda 304 days, Apr 2027 → Jan 2028 (rate undisclosed); Buzios, Olinda and Recife now all end Jan 2028 (dof news note 6 Nov) | dof | done |
| 2026-11-09 | yes | DOF: option declared on the AHTS Skandi Mariner, firm from Q2 2027 to Q3 2028, value Significant ($15–25m) (dof news note 9 Nov; place in the model at Q3) | dof | done |
| 2026-11-09 | yes | Petrobras PLSV tender final results (Fearnley via TDN, 9 Nov): DOFCON Buzios $305k, Recife and Olinda $295k/day; Paratus Sapura Jade $309k; 4 years from 1 Jan 2028; signatures remain (dof news note 10 Nov) | dof | done |
| 2026-11-09 | yes | Brazil PLSV data point for the supply BBB's next run: four vessels at $295–309k/day from 2028 (Base row 2028 295, 2029 300) | supply | done |
| 2026-11-08 | yes | NVIDIA board opens an independent probe into the CEO (reported intelligence link); no timeline; stock −4.3% 9 Nov, −6.1% 10 Nov. Read at the Q3 run (17 Nov) Outcome: Huang resigned 11–12 Nov (8-K); read in nvda v1.7–v2.0 | nvda, ai | done |
| 2026-11-10 | approx | Possible new US export controls on NVIDIA AI chips to China (The Information, 10 Nov) and congressional briefing requests; China already excluded from NVIDIA Base Outcome: BIS remote-access rule issued 16 Nov; read in nvda v1.7 | nvda, ai | done |
| 2026-11-06 | yes | CAPT: 15-month TC for the Suezmax Amor from Nov 2026, revenue $73.1–82.2m (~$160–180k/day gross), subject to vetting (capt news note 8 Nov) | capt | done |
| 2026-11-06 | yes | Period-market data point: CAPT Amor (2026 dual-fuel Suezmax) 15-month TC at ~$160–180k/day gross; read at the shipping BBB's next run | shipping | done |
| 2026-10-23 | yes | Intrum Q3 report: net loss SEK 1.49bn incl. SEK 1.52bn goodwill impairment (Germany); shares −39% intraday; servicing leverage 4.5x; bond price not found (daily news 26 Oct) (hy-issuers read 31 Oct) | hy-funds | done |
| 2026-10-25 | yes | Brazil presidential runoff | supply | done |
| 2026-10-26 | yes | Westwood weekly rig count, first after the Gulf escalation (not public by 28 Oct; the 2 Nov count covers it) | rig, borr | done |
| 2026-10-26 | yes | First Borr bond (2032/2034) and share prices after the Prospector 5 loss; Borr's own statement (insurance, BW Energy) | hy-issuers, borr | done |
| 2026-10-27 | yes | Heimdal Høyrente N NAV for 26 Oct: indirect signal for Borr's 2032/2034 notes (no bond price found on 26 Oct). Outcome: superseded by the manager's mark decomposition read into hy-issuers 31 Oct; Borr signal now the October report (~6 Nov) (weekly run 31 Oct) | hy-issuers | done |
| 2026-10-27 | yes | SED (Energy Holdings): CPOC letter of award for T-16, Phase 7, 30 months firm from early Q3 2027 + up to 15 months options, ~USD 87m firm incl. mobilisation; Phase 6 ends Q1 2027, rig idle in Singapore at reduced cost until Phase 7 (mfn 27 Oct; daily news 27 Oct). Tender-assist market print | rig | done |
| 2026-10-28 | yes | Microsoft Q3 report (FY27 Q1) (msft read 28 Oct, v3; Azure +48%, guided 49–50%; RPO flat q/q) | ai | done |
| 2026-10-28 | yes | FOMC decision (DNB Carnegie: hold at 3.75–4.00%, hike in Dec; hawkish dissents possible). Outcome: hold at 3.75–4.00%, 10–2 vote; Dec hike priced (weekly run 31 Oct) [E] | equity, ai | done |
| 2026-10-28 | yes | UK Budget (Chancellor) — UK defence spending | defense | done |
| 2026-10-28 | yes | Norway retail sales Sep (DNB Carnegie: +0.5% M/M) | hy | watch |
| 2026-10-28 | yes | Alphabet Q3 report (googl read 28 Oct, v2; Cloud +103%, far above E2) | ai | done |
| 2026-10-28 | yes | SK hynix Q3 report and further shareholder returns (skh read 28 Oct, v2; kospi read v2 28 Oct) | ai, smsn | done |
| 2026-10-29 | approx | Alphabet Q3 call transcript re-check: 2026/2027 capex guide, Cloud backlog, TPU, buybacks (call not read in v2) | googl | done |
| 2026-10-29 | yes | Amazon Q3 report (amzn read 30 Oct, v2; AWS +39%, 'over 40%' in 2027–28 per Jassy; backlog $578bn) | ai | done |
| 2026-10-29 | yes | BW Energy Q3 report (Dussafu campaign and the Prospector 5 contract) | borr | done |
| 2026-10-29 | yes | ECB decision (DNB Carnegie: hold at 2.50%; hikes in Dec and Mar). Outcome: hold at 2.50%; Sep HICP 3.8%; Dec hike still priced; Lagarde to step down in Feb 2027 (weekly run 31 Oct) [E] | equity, hy | done |
| 2026-10-29 | yes | US Q3 GDP (DNB Carnegie 3.2% ann.) and Sep PCE (core +0.3% M/M). Outcome: GDP +3.4% ann. (BEA advance), Q3 PCE prices +2.1% ann.; no surprise (weekly run 31 Oct) [F] | equity | done |
| 2026-10-29 | yes | Sweden GDP indicator Q3 (DNB Carnegie +0.5% Q/Q) | hy, shb | watch |
| 2026-10-30 | yes | Norway registered unemployment Oct (DNB Carnegie 2.1%); Norges Bank FX purchases for Nov (a clearly larger daily NOK sale than Oct = the oil-tax tailwind to NOK fades from Nov) | hy, equity | watch |
| 2026-10-30 | yes | Euro-area and France Q3 GDP (advance), France Oct CPI | equity, defense | watch |
| 2026-10-30 | yes | Scatec Q3 report (Philippine reserve-market impact on Q4 and 2027, net debt at 30 Sep, EBRD Egypt platform terms) | scatec | done |
| 2026-10-29 | yes | Samsung Electronics Q3 report (HBM4, 2027 memory pricing, DX loss, 2027 capex) and the board's Q3 dividend (~KRW 30tn, late Oct) (smsn read 29 Oct, v2); ai read 29 Oct (Update 5) | kospi | done |
| 2026-10-29 | yes | Kongsberg Q3 report (kog read 29 Oct, v2) | defense | done |
| 2026-10-29 | yes | Heimdal Høyrente NAV −1.4% over the week to 29 Oct (user). 27 Oct −0.74%, decomposed by the manager (Nordnet forum, Heimdal Erik, 28 Oct; user paste) [E]: Intrum bond marked 80 → 73.75 after Q3 (trades 75–77), −0.26%, now 2.87% of NAV (Heimdal added); HX old 2030 loan 25 → 12.5 after a small trade, −0.36%, now 0.34% of NAV, the rest of the HX exposure is in debt moved up the capital structure; swing pricing triggered (technical, normally temporary). Fund yield 8.73% local / 9.77% in NOK after fee. Trustly (TRUSTLY 001, NO0013646943; HH ~3.3%, HH+ 3.36%, SIS 1.84%): fund prices it at 79 (manager, forum ~30 Oct [E]); bid of size 76/77 not filled, one offer 400k at 80.375; watchlist assumed ~95, so a mark-down of ~16 points (~−0.5% of HH NAV) is the likely rest of the week. Heimdal Martin (~30 Oct [E]): yield 9.6% in NOK (8.9% end-Aug); bought more Intrum; EUR/USD bonds are fixed-rate (gain if rates fall), NOK bonds floating. October report (~6 Nov) (hy-issuers read 31 Oct) | hy-funds | done |
| 2026-10-31 | approx | France PLF 2027 (October) | defense | done |
| 2026-10-31 | approx | Westwood September rig dashboard (late Oct) | rig | done |
| 2026-11-01 | yes | OPEC+ meeting | oil | done |
| 2026-11-02 | yes | Transocean Q3 report and fleet status | rig, odl | done |
| 2026-11-02 | yes | Westwood weekly rig count; Valaris Q3 (after close) | rig, borr | done |
| 2026-11-03 | yes | US midterm elections (Democrats won House and Senate; oil read 4 Nov, kept; equity read 6 Nov) | defense | open |
| 2026-11-20 | approx | Equinor AHTS term tender: bids were due 3 Nov, no award announced by 18 Nov (supply checkpoint 13); an award of ≥ 2 vessels by 31 Jan 2027 reverses the AHTS turn call (restore £60k) | supply, dof | done |
| 2026-11-03 | yes | Odfjell Drilling Q3 report and Q3 dividend (insurance and tax-refund cash, net debt) | odl | done |
| 2026-11-04 | yes | Riksbank rate decision: hiked to 2.00% from 11 Nov, more hikes likely (hy read 5 Nov) | shb | done |
| 2026-11-05 | yes | Norges Bank rate decision | hy | done |
| 2026-11-05 | yes | Rheinmetall Q3 report (also Hensoldt and Renk Q3) | rhm, defense | open |
| 2026-11-04 | yes | TORM Q3 report (signpost and stake for Hafnia) | hafnia | done |
| 2026-11-05 | approx | Valaris, Noble, Seadrill and Borr Q3 reports and fleet status (to early Nov) (rig read Valaris, Noble, Seadrill 4 Nov; Borr ~18 Nov) | borr | done |
| 2026-11-05 | approx | Alphabet Q3 10-Q (early Nov): Cloud backlog, equity-securities split | googl | done |
| 2026-11-06 | approx | October Nordic HY anchor spread (early Nov) | hy | done |
| 2026-11-06 | approx | Seabreeze October report (early Nov) | supply | done |
| 2026-11-06 | approx | Heimdal October monthly reports: Borr's contribution (first price signal for the 2032/2034 notes after the Prospector 5 loss); also confirms the Intrum (73.75), Trustly (79) and HX (12.5 old loan) marks and gives the HH+ figures; and gives the October yield in NOK (basis settled 1 Nov: report yields are NOK) and the size of October's rise | hy-issuers, hy-funds | done |
| 2026-11-06 | yes | Pentagon Europe force-posture recommendation to Hegseth (date firm per defense 31 Oct; NDAA floor 76,000 US troops in Europe) | defense | open |
| 2026-11-09 | yes | Tidewater Q3 report (after the US close; call 10 Nov) | supply | done |
| 2026-11-07 | yes | Hofseth: value-adjusted equity ratio covenant on the EUR 300m bond tightens 25% → 27.5% (26.5% at 30 Jun); bond ~72 (Finansavisen via Salmon Business, 12 Oct [E]); NOK 600m equity raise still not closed (daily news 28 Oct) | hy-issuers, hy-funds | done |
| 2026-11-09 | yes | USTR/China port-fee deadline (9–10 Nov) | shipping | done |
| 2026-11-09 | yes | Taptravel bondholder vote: both procedures approved; effective only when a SEK 50m share issue closes (hy and hy-issuers notes 11 Nov) | hy-issuers, hy | done |
| 2026-11-10 | yes | DNB Capital Markets Day (London): update on financial targets (Newsweb 23 Oct) | dnb | done |
| 2026-11-10 | approx | Fondsfinans October reports (Sissener's read 6 Nov): trigger for the full hy-funds re-run, with Heimdal's NOK report yields | hy-funds, hy-issuers | done |
| 2026-11-26 | yes | DOF holder build-up: A.P. Møller Maritime keeps buying (notices 18, 19, 20, 24 and 25 Nov; held 25% = 61.57m before); Fredriksen (Geveran) just below 15% (user 27 Nov; ~10% earlier; no flagging notice, consistent with staying under the 15% line). Market talk of a fight for control [E]. At DOF's next run: update the Step 6b holder row and add signposts: Norwegian mandatory-offer threshold above 1/3 of votes (APMM ~17m shares, ~NOK 2.1bn below it), the offer-price floor (highest price paid in the prior 6 months, ~NOK 129), flagging at 15 / 20 / 25 / 1/3%; a bid premium stays out of Base (Bull-side optionality, state the NAV_0 comparison, NOK 145.6) | dof | done |
| 2026-11-26 | yes | Scatec South Africa (release 26 Nov): Lyra (50/50 with STANLIB, corporate PPAs) reaches financial close on **Noko 126 MW**; Scatec equity ~$13m (~NOK 0.13bn), D&C revenue ~$100m (~NOK 1.0bn, ~10% of the 10.5bn book), Standard Bank non-recourse debt, COD H1 2028. **Mercury 288 MW** withdrawn from REIPPP and sold to Lyra, construction start H1 2027 (a further D&C contract then). Triage 26 Nov: inside Base (D&C 480 / 580 / 500 and growth equity 1.5bn a year assume this kind of intake); Noko D&C cash ≈ NOK 0.6 a share, equity value created ≈ NOK 0.1 a share; no re-mark. Step 6b order-intake signal +1 (kept). **At the Q4 run (29 Jan):** check Noko is in the D&C book and the 2027–28 D&C path; Mercury as Lyra 50% (less equity than a REIPPP stake, D&C kept) | scatec | done |
| 2026-11-29 | yes | Oil BBB run after OPEC+: add the TTF gas path (oil-market-bbb 2026-11-26.1: Base = TTF strip, Bear/Bull on named catalysts, mid-cycle build, Interface rows; user 26 Nov). Record --affects var (gas replaces Vår's own gas assumptions) and equity if the gas Interface moves the Oslo energy block | oil | done |
| 2026-12-06 | approx | Equity BBB Oslo full update: decide whether to split the Oslo energy block into oil and gas on the new TTF path (Equinor ~half gas; TTF strip €70 in 2027 → €29 in 2029); a skill change if adopted (user 26 Nov) | equity | done |
| 2026-12-04 | approx | FactSet Earnings Insight (CY27 growth; no 27 Nov edition) (equity 28 Nov) | equity | watch |
| 2027-02-04 | approx | Equinor Q4 2026: check the assumed 0.44 European gas share of earnings and realised gas vs TTF (equity 28 Nov energy split) | equity | watch |
| 2026-12-08 | approx | Sissener November monthly report | hy-funds | open |
| 2026-12-08 | approx | Fondsfinans November report and holdings: confirms whether Varel has left FF HY and Kreditt | hy-issuers, hy-funds | watch |
| 2026-12-31 | approx | Vår–BlueNord combination closing (248.4m new Vår shares + NOK 1,964m; approvals outstanding on 25 Nov; var v1.0 assumes closing 31 Dec) | var | open |
| 2027-02-09 | yes | Vår Energi Q4 2026 report (company calendar; Q4 dividend $450m: ex and pay dates to be announced) | var | open |
| 2027-02-15 | approx | Cegal bond repaid from new NOK 1.8bn bank financing (FF HY position) | hy-issuers | watch |
| 2026-11-10 | yes | SSB October CPI (Norway): CPI 3.6%, CPI-ATE 2.7% vs MPR 3.8 / 2.7 (hy 11 Nov) | hy | done |
| 2026-11-10 | yes | CoreWeave Q3 report and call (5 pm ET): neocloud-funding signpost | ai | done |
| 2026-11-10 | approx | Anthropic roadshow launch; amended S-1 with price range expected first (googl 7 Nov [E]) | googl, ai, amzn | done |
| 2026-11-19 | yes | MSFT ex-dividend $0.98 (paid 10 Dec): re-mark point | msft | done |
| 2026-11-10 | yes | Riksbank minutes (4 Nov decision): unanimous, ~2 more hikes expected (hy read 11 Nov, path kept) | shb | done |
| 2026-11-10 | approx | TSMC October revenue (monthly 6-K, ~10th; date not confirmed): signpost y/y < +25% / > +45% (Sep +54.6%) | tsm, ai | done |
| 2026-11-12 | yes | Bundestag budget committee final session on the 2027 budget (Bereinigungssitzung) | defense, rhm | open |
| 2026-11-16 | approx | US-brokered Russia–Ukraine talks (mid-Nov) | defense | open |
| 2026-11-30 | yes | MSCI November index review takes effect at the close (announced 11 Nov): IQQK re-capped (Samsung ~31%, SK hynix ~19%; cap levels assumed, Korea list not read) | kospi | watch |
| 2026-11-12 | yes | DOF Q3 report (supply read it 12 Nov) | dof | done |
| 2026-11-16 | approx | SK hynix Q3 business report (6-K/DART): tax payable and bonus accrual at 30 Sep | skh, ai, kospi | done |
| 2026-11-14 | approx | Samsung Q3 quarterly report on DART: LTA price ranges or floors | smsn, ai, kospi | done |
| 2026-11-17 | yes | NVIDIA Q3 FY27 report. The full re-run also restructures the report to the iaf-valuation 2026-11-10.1 layout (structure review 10 Nov: scenario table, Bear driver breakdown, Base return bridge, history to the change log; fix the 30 Oct multiples left in the exit-anchor text and in For other modules). Also check (WSJ via BusinessToday 13 Nov [E]): financing deals paused after Aug and put under executive and board review; a guarantee framework ("chip sales generated"); credit support offered by Huang's son-in-law Nico Caprez (related-party disclosure?); new Q3 guarantees, buy-backs and equity commitments in the 10-Q against the inventory ($164.5bn contingent, $25bn committed) and the AI BBB vendor-financing flow signpost (> $50bn a quarter). Refresh the cascade stress test (built in v1.6, 13 Nov; −20.8% at exit 13) with the Q3 figures and new guarantees, reported next to Base and Bear, not in Base: NVIDIA stops new discretionary funding (from 2028; no recession needed) → funded neoclouds fail: capacity buy-backs ($36bn), land/power/shell guarantees ($3.5bn) and leases ($20bn) called or stranded → neocloud stakes to zero, OpenAI stake marked down, SB Energy guaranty phases called if OpenAI cannot raise its 2028 round (wrong-way) → the whole funded share of data-center demand (30–45%, not only NVIDIA's ~5% pro-rata) lost from 2028 with K1 backfill only where supply-limited → price and margin (user, 13 Nov): funded buyers are the marginal bidders in a supply-limited market, so losing them turns shortage into surplus and lowers the clearing price on all sales, hyperscalers included; failed neoclouds' GPUs flood the used and rental market; supply commitments ($279bn) turn into excess-purchase charges. Test gross margin well below the Bear's 68–72% (e.g. 60–65%, with the 2018–19 and 2001 down-cycles as reference) on the reduced revenue, and show price × volume × operating leverage separately → exit P/E de-rated as the book comes into view (Bear's 13 or lower). Report IRR, P_k, capital preserved at the run's price, which step does the damage, how it differs from the Bear, and the cost of the alternative (the funding NVIDIA must keep providing each year to avoid the cascade) | nvda, ai, skh, smsn, kospi | done |
| 2026-11-17 | yes | AI BBB: add a signpost "Funded-customer credit stress" (user, 13 Nov): NVIDIA-backed neocloud debt yields or spreads (CoreWeave and peers), defaults, covenant waivers or missed payments, any NVIDIA guarantee called or capacity buy-back exercised, OpenAI's 2028 round. First reading and thresholds at the next AI BBB run; links to the financing-break Bear and the NVIDIA cascade test. Read it together with the GPU rental-index signpost (last reading B200 $5.62 on 1 Sep: stale, refresh) and add used-GPU resale prices: falling rental and resale prices are the price leg of the cascade (user, 13 Nov: financing raises demand and prices, so a stop hits price as well as volume) | ai | done |
| 2026-11-16 | approx | NVIDIA Q3 13F (public stakes at 30 Sep) Outcome: read in nvda v1.7 (stakes re-marked on the 30 Sep counts) | nvda, ai | done |
| 2026-11-18 | approx | Anthropic IPO pricing: marks NVIDIA's stake and its $10bn placement (outcome: $83, above range; NVIDIA 120.5m Class N, $11.7bn at the $97.17 first close; immaterial for nvda) | nvda, ai | done |
| 2026-12-15 | approx | NDAA final text (AI Overwatch, Chip Security, MATCH Acts) | nvda, ai | watch |
| 2027-02-17 | approx | Borr Q4 2026 report (Rig BBB; date not confirmed by Borr): FY2027 guidance, 2027 cover, rates; jackup watch call checkpoint | borr, rig, hy-issuers | open |
| 2027-02-28 | approx | NVIDIA permanent CEO named (3–4-month search). Outcome: Huang reinstated by the board 22–23 Nov (8-K), search ended | nvda, ai | done |
| 2026-11-18 | yes | House closed briefing on NVIDIA requested for 18 Nov (committee chairs Mast, Moolenaar, Crawford; letter 4 Nov); 11 Nov: House Republicans press Huang to testify, subpoena floated (daily news 12 Nov) Outcome (weekly 21 Nov): Huang agreed to testify behind closed doors per Moolenaar, no date set (BGov [E]); no new finding | nvda, ai | done |
| 2026-11-12 | approx | NVIDIA board decision on CEO: Huang resigned as CEO and director (8-K 12 Nov, effective 11 Nov); Colette Kress interim CEO and CFO; Harvey Jones first Chair; internal and external search | nvda, ai | done |
| 2026-11-30 | approx | BIS rule blocking Chinese remote access to advanced AI chips via data centres abroad, seven more countries incl. Malaysia, Singapore, Thailand (The Information 11 Nov [E]; "could be announced this month") | nvda, ai | done |
| 2026-11-18 | approx | Trump–Xi meeting (18–19 Nov, APEC Shenzhen): export policy for AI chips; port-fee talks (USTR/China suspensions run to 9/10 Jan 2027) Outcome (weekly 21 Nov): no readout found with a chip or port-fee agreement; US "does not negotiate export controls"; no change | nvda, ai, shipping | done |
| 2027-02-25 | approx | CoreWeave Q4 2026 report (date not announced): ~$9bn of prepayments received, financing; neocloud-funding signpost | ai | open |
| 2026-11-20 | yes | DOF Q3 dividend $0.40 goes ex (paid 30 Nov); duplicate of the open row "DOF Q3 dividend USD 0.40 goes ex" (13 Nov) | dof | dropped |
| 2027-02-18 | yes | DOF Q4 2026 report and Q4 dividend (paid ~5 Mar) | dof, supply | open |
| 2026-12-31 | approx | Seagems decision to buy the PLSV Safira (Petrobras lot 5, 4 years from Q4-28 at ~$281k) (supply 28 Nov) | supply, dof | watch |
| 2027-02-11 | yes | Solstad Offshore and Solstad Maritime Q4 2026 reports, Q4 dividends (SOFF ~$0.196 assumed, paid ~late Feb) | solstad, supply | open |
| 2027-01-31 | yes | Solstad Offshore incentive buyback ends; Normand Maximus class renewal Jan–Feb 2027 (Saipem start Mar 2027) | solstad | watch |
| 2027-02-28 | approx | Normand Superior comes off contract (Solstad Offshore; re-let rate vs the CSV row) | solstad | open |
| 2027-10-31 | approx | Normand Maximus delivered to Solstad Offshore: $125m purchase and its debt financing; SOFF term loan matures Nov 2027 | solstad | open |
| 2029-01-16 | yes | Solstad Maritime bank debt matures (Bear covenant breach 2029 in solstad v1.0) | solstad | watch |
| 2027-03-31 | approx | Vår–ConocoPhillips Norway completion (consideration $3.9bn: ~$2.5bn cash at completion + ~$1.4bn of 2026 tax paid H1 2027; Ministry of Energy approval) | var | open |
| 2027-04-07 | yes | DOF annual report, with new broker fleet values | dof | open |
| 2027-02-25 | approx | Tidewater Q4 2026 report (day rates, utilisation by region) | supply | open |
| 2026-12-01 | approx | Silicon Data GPU rental indices (H100, B200), monthly: K1 capex cycle signpost (B200 −20% from its 2026 high for three months, or rising with the curve in contango) | ai | watch |
| 2027-01-31 | approx | AI BBB January roll-forward: re-run the K1 return gauge (k1ret.py) and the K1 cycle judgement on the hyperscalers' first 2027 capex figures; re-set K1 2025 / 2026 to filings (~450 / ~815) | ai | open |
| 2027-01-15 | approx | New Senate: Warren chairs Senate Banking; possible subpoena on NVIDIA's China exposure | nvda | watch |
| 2027-03-15 | approx | Trial of the Supermicro co-founder (chip diversion case) | nvda | watch |
| 2026-11-07 | approx | DNB Teknologi 5 Nov NAV published (first NAV with the 5 Nov sell-off; estimate ≈ 7,145): check against the estimate Outcome: superseded; dnbtek v8–v10 (16–20 Nov) run on later NAVs | dnbtek | done |
| 2026-11-15 | approx | DNB AM October monthly report for DNB Teknologi with 31 Oct holdings | dnbtek | done |
| 2026-11-19 | yes | SK hynix buyback window ends (24.07m shares for cancellation); finished early on 21 Oct (23.69m shares, KRW 40.0tn; Q3 report) | skh | done |
| 2026-11-18 | yes | Hafnia Q3 report | hafnia | done |
| 2026-11-16 | yes | TORM Q3 dividend USD 1.35 goes ex (Copenhagen 16 Nov, New York 17 Nov; paid 2 Dec) | hafnia | done |
| 2026-11-17 | yes | Petrobras PSV 4500 (5 lots) and PSV 3000 (2 lots) tender proposals open: 4-year firm from Jun–Oct 2027 (opened 17 Nov; ranking not public by 18 Nov 08:00, read at the supply run; PSV 3000 bareboat tender bids due 25 Nov). Read 18 Nov: ceilings TDA $35.45k / CDE $43.59k (PSV 4500); ranking event below | supply, dof | done |
| 2026-11-17 | yes | DOF: Skandi Africa (high-end flexlay CSV) "Very Large" award ($100–200m) from TechnipFMC in direct continuation of its current contract (Cision 17 Nov 07:13; user input 18 Nov; missed by the daily runs). Term, rate and start not given: read at the dof run (CSV open share 2027–29, premium on contracts firm today; verdict marginal +0.6%) | dof, supply | done |
| 2026-11-18 | yes | DOF ownership: A.P. Møller Maritime (largest holder's group) buys 950,000 shares at NOK 128.01 (NOK 121.6m; insider notice 18 Nov), after John Fredriksen's buying of ~NOK 900m (Finansavisen 18 Nov, user input `[E]`; dates and stake not given). Signal, not a value input; note at the dof run (two large holders adding at ~P_k NOK 127.8; control or consolidation as a Bull thread; Geveran is already the related-party SALT seller) | dof | done |
| 2026-11-23 | yes | User request (21 Nov): re-mark SK hynix (v4) and Samsung (v4) at the 23 Nov Seoul close, the first session after the 20 Nov US AI sell-off (SKHY ADR −13% after Seoul closed on 20 Nov). Run by the one-off scheduled task remark-skh-smsn-23nov (Mon 23 Nov 10:00; the check flags passed events only from the next day): price re-mark on the v4 blocks (skh_run4.py, smsn_run4.py), cascade per the change gate | skh, smsn | done |
| 2026-11-24 | yes | DOF sells Skandi Forza (2008 CSV, West Africa) with a 2-year bareboat charterback and a retained minority stake; delivery Q4 2026; gain ~$35m over book; net cash ~$30m after debt repayment, the stake and tax; gross price and buyer not disclosed (Splash247, via the user [E]; DOF release to be read). Triage 24 Nov: small (net cash ≈ 1% of market cap), roughly NAV-neutral unless the price is well above our mark; Step 6b asset-sale signal +1. At DOF's next run: replace Forza's fleet mark and exit value with the sale proceeds and the retained stake; bareboat hire 2027–28 in opex; earnings to the charter end; NIBD down by the debt repaid plus the net cash | dof | done |
| 2026-11-27 | yes | SED Q3 report (company calendar, user 19 Nov; moved from 18 Nov) | sed, rig | done |
| 2026-11-12 | yes | SeaBird (SED) Fulmar Explorer OBN source contract, West Africa, ~6 months from Dec 2026 (supports the SeaBird Base 2027 contribution; read at the SED Q3 run). Read in sed v3.0, 27 Nov | sed | done |
| 2026-11-18 | yes | Borr Q3 report (Borr release 13 Nov: after the NYSE close 18 Nov, call 19 Nov 15:00 CET): first figures after the Prospector 5 loss, insurance position | borr, hy-issuers, rig | done |
| 2026-11-18 | approx | Anthropic IPO pricing (S-1/A of 10 Nov: range $70–78; pricing 18 Nov and first trade ~19 Nov press-reported [E]); the $26bn Class N placement closes right after (Google, NVIDIA, AMD, Broadcom, Micron, Microsoft, TSMC): value of Amazon's and Alphabet's stakes, E1 lab revenue; re-mark only if priced outside the range; first trade 19 Nov as "ANT", closing and placement 20 Nov | anthropic, ai, amzn, googl, msft | done |
| 2026-11-18 | yes | Oil Market BBB leading-view run (skill rollout): kept unchanged; the late-October Brent fall was already in the 11 Nov Base, so the HY energy watch call was dropped | oil, hy | done |
| 2027-01-06 | approx | TrendForce Q1-27 DRAM contract prices: AI BBB H2 turn-call reversal test (≥ +10% q/q with spot above contract restores Base 2028–30 .60 / .40 / .35); mark the AI scorecard | ai, mu, smsn, skh, kospi | open |
| 2027-02-25 | approx | NVIDIA Q4 FY27 and neocloud Q4 reports: AI BBB H1 2028–30 turn-call reversal test (neocloud yields < 10%, no stress event) and H1 2027 watch call | ai, nvda | open |
| 2026-11-10 | yes | TSMC November board (6-K 10 Nov): 3Q26 dividend NT$9.0 (model NT$8.0), capital appropriations $40.93bn, up to $0.5bn each of Anthropic common (IPO price) and OpenAI preferred | tsm, ai | done |
| 2026-12-10 | approx | TSMC November revenue (monthly 6-K, ~10th; date not confirmed): signpost y/y < +25% / > +45% (Oct +59.7%) | tsm, ai | open |
| 2026-12-10 | yes | TSMC 2Q26 dividend NT$7.0 goes ex (paid 7 Jan 2027) | tsm | watch |
| 2027-03-11 | yes | TSMC 3Q26 dividend NT$9.0 goes ex (paid 8 Apr 2027) | tsm | watch |
| 2026-11-27 | yes | Paratus Q3 report | plsv | dropped |
| 2026-11-27 | yes | German 2027 budget adopted (Bundestag plenary 24–27 Nov; draft defence EUR 139.6bn, procurement > EUR 60bn) | defense, rhm | open |
| 2026-11-27 | approx | Petrobras business plan 2027–31 (late Nov; date not announced). The decisive Brazil signpost after Lula's re-election (E&P vs refining split) | supply | done |
| 2026-11-25 | yes | Trustly Q3 report (and the >USD 40m equity injection closing in November) **Outcome (26 Nov):** Q3 adjusted EBITDA SEK 86.9m (doubled q/q), cash SEK 103.5m; equity raise closed at ~USD 60m; unqualified going concern: Distressed kept at 79 | hy-issuers, hy-funds | done |
| 2026-11-30 | yes | Norse Atlantic Q3 report (moved from 25 Nov) and the financing or insolvency outcome. **Outcome:** superseded by the bankruptcy of 27 Nov (In restructuring, hy-issuers 28 Nov); no Q3 report (daily news 30 Nov) | hy-issuers, hy-funds | done |
| 2026-11-30 | approx | DRAM/NAND monthly contract price print (November) — memory cycle signpost Outcome (daily news 2 Dec): DDR4 8Gb contract $28.0, +1.8% m/m (8th rise, smallest); NAND 128Gb MLC −8.0% m/m, first fall in 23 months; TrendForce: DRAM to hold steady, Q4 NAND cut to +8–13%, Q1-27 NAND up to −5% (DRAMeXchange via Seoul Economic Daily `[F]`/`[E]`). In line with the AI BBB turn call (L2 slowing); Q1-27 reversal signpost (early Jan) not touched; no document run | ai, skh, smsn, kospi | done |
| 2026-11-13 | yes | IEA Oil Market Report (open the oil update if 2027 demand is revised by more than 0.5 mb/d) Outcome (weekly 21 Nov): 2027 demand +2.0 mb/d, unchanged; 2026 −2.7 mb/d (−90 kb/d vs Oct); 2027 surplus larger; below the 0.5 mb/d trigger, read at the next oil run | oil | done |
| 2026-12-10 | approx | Brent front ±15% trigger re-armed on the 10 Nov settlement 91.49: F27 ≤ 77.8 or ≥ 105.2 (then G27 ≤ 76.0 or ≥ 102.9), to 10 Dec | oil | watch |
| 2026-11-27 | approx | Westwood October rig dashboard: re-run Rig BBB early if drillship MCU is outside 90–96% or backlog below 150 rig-years. **Outcome (rig 28 Nov):** drillship MCU 95% (82/87), backlog 159.3 (1 Oct restated +12.5): not triggered | rig | done |
| 2026-12-23 | approx | Westwood November rig dashboard: re-run Rig BBB early if drillship MCU is outside 91–97% or backlog below 150 rig-years (rig 28 Nov) | rig | watch |
| 2026-12-31 | approx | Venus FID deadline ("before 2027"); a slip is a rig Bear signpost (rig 28 Nov) | rig | watch |
| 2027-02-10 | yes | Noble Q4 2026 report (rig 28 Nov) | rig | watch |
| 2027-02-18 | approx | Transocean Q4 2026 with combined Transocean–Valaris guidance (rig 28 Nov) | rig | watch |
| 2026-11-30 | approx | Finder KTJ FID for Hakuryu-5 (rig demand) Outcome: FID taken 27 Nov with TIMOR GAP; Hakuryu-5 drilling from Dec 2027, 3 firm wells (~$42m) `[E]` (World Oil); in line, small (weekly run 5 Dec) | rig | done |
| 2026-11-30 | yes | Russian jet fuel export ban ends Outcome: extended 1 Dec 2026 – 31 Mar 2027 (government resolution 27 Nov, Interfax/S&P `[F]`); gasoline, diesel and gasoil bans to 31 Jan 2027; consistent with the oil 28 Nov crack call (Russian runs halved) (weekly run 5 Dec) | oil | done |
| 2026-12-08 | yes | EIA STEO (December) | oil | watch |
| 2026-12-15 | approx | Signatures of the 2028 Petrobras PLSV round (Buzios, Recife, Olinda, Jade; 4 years from 1 Jan 2028) | supply, dof | watch |
| 2026-12-10 | yes | SSB November CPI (Norway) | hy | watch |
| 2027-03-31 | yes | Taptravel longstop: SEK 50m share issue (Ridge Capital) must close, or event of default | hy, hy-issuers | open |
| 2026-11-29 | yes | OPEC+ meeting (2027 quotas expected). **Outcome (29 Nov `[E]`):** targets unchanged; the 2027 baselines deferred to 6 Jun 2027 (Iraq disputes its capacity audit; assessor consultations to end-March). No 2027 supply change → oil re-run rule not met; Brent front ~88 on 30 Nov (−3%; trigger 77.2 / 104.5 not crossed). Oil kept; note at the next oil run | oil | done |
| 2026-12-11 | approx | OPEC monthly report and IEA Oil Market Report (December): a 2027 demand revision > 0.5 mb/d means a full oil update (oil 28 Nov) | oil | watch |
| 2026-12-31 | approx | Qatar LNG force majeure ends (TTF Bear/Base read; oil 28 Nov) | oil, var | watch |
| 2027-01-01 | yes | EU ban on Russian LNG under long-term contracts starts `[E]` (TTF; oil 28 Nov) | oil, var | watch |
| 2027-01-15 | approx | US–Iran: Trump inclined to resume strikes after New Year without a deal (the oil Bull catalyst window; oil 28 Nov) | oil, shipping, equity | watch |
| 2027-04-01 | approx | EU gas storage end-of-winter reading (TTF Bull below 15%, Bear above 35%; oil 28 Nov) | oil, var | watch |
| 2026-11-30 | approx | Brent F27 15% front-month trigger: a settlement ≤ 96.42 by 30 Nov makes the oil follow-up a full update | oil | done |
| 2026-11-27 | approx | Westwood October rig dashboard (late Nov); duplicate of the watch row with the re-run test (MCU 90–96%, backlog 150 rig-years) (13 Nov) | rig | dropped |
| 2026-11-30 | yes | CAPT Q3 report. **Outcome `[F]`:** net income $110.7m (EPS $0.83); dividend NOK 3.50 (ex 9 Dec, paid ~17 Dec); all 13 newbuild options exercised plus a Suezmax resale (fleet 33 → 47, VLCCs 15 → 26, deliveries Q3-27 to Q3-28; $351.7m due, from cash); $150m standby RCF from Capital Maritime; Q4 72% booked at $294k. Not run (hold: on request) | capt | done |
| 2026-11-30 | yes | Odfjell Drilling: Equinor exercises a priced option (one well) for Deepsea Atlantic: firm to mid-Q1 2028 at contract pricing; one priced option left, unpriced to Q1 2031 `[F]`. Small (model had Atlantic open from mid-Dec 2027): read at the next odl run | odl | watch |
| 2026-12-01 | yes | Huang closed-door interview with a House committee; NVIDIA new compliance chief reports to Huang (Reuters, governance) Outcome: ~12-hour closed interview (House Foreign Affairs, 1 Dec); chair Mast: "willful blindness"; Meeks: Huang acknowledged some diversions to China; follow-up event 3 Dec `[E]` | nvda, ai | done |
| 2026-12-07 | approx | McDermott Q3 accounts (delayed; due by 7 Dec) | hy-issuers | watch |
| 2026-12-09 | yes | CAPT Q3 dividend NOK 3.50 goes ex (paid ~17 Dec) | capt | watch |
| 2026-12-21 | yes | OKEA extraordinary general meeting (chair change) | hy-issuers | watch |
| 2026-12-31 | yes | Shearwater equity-ratio covenant test (33% vs 30% at Q3; ~$45m of losses headroom) (hy-issuers 30 Nov) | hy-issuers, hy-funds | watch |
| 2027-02-15 | yes | HX SSSN standstill expires (extendable; >50% of holders; creditor talks are an event of default, Q3 note 14) (hy-issuers 30 Nov) | hy-issuers, hy-funds | open |
| 2027-06-15 | yes | HX Spitsbergen loan due (~EUR 66m with the EUR 50m facility due 30 Jun) (hy-issuers 30 Nov) | hy-issuers, hy-funds | watch |
| 2027-03-31 | approx | HX Hold Co "Potential Transaction" with creditors, target completion Q1 2027 (going concern material uncertainty, Q3 30 Nov) | hy-issuers, hy-funds | open |
| 2027-06-06 | yes | OPEC+ ministerial: 2027 quota baselines (deferred from 29 Nov) | oil | open |
| 2026-11-30 | yes | SK hynix Q3 dividend record date (KRW 20,000: 10,000 regular + 10,000 special). Passed (ex 27 Nov); price re-mark only, not material (daily news 30 Nov) | skh, kospi | done |
| 2026-12-11 | approx | FTSE December review (effective mid/late Dec): FLXK re-capped; FLXK no longer followed (no KID at Nordnet, 29 Oct) | kospi | dropped |
| 2026-12-04 | approx | Seabreeze November report: completes the Q4 North Sea spot test (AHTS month 2 on the anchor series); ≥ £75k restores Base 2027 £75k (now £52k on the 18 Nov turn call); also the PSV Q4 test Outcome: no stand-alone November issue; Seabrokers publishes a combined November–December issue (~16 Dec, as in 2025); Clarksons via Finansavisen 30 Nov: AHTS rates "shot up" in the last week of November, level unknown `[E]`; supply kept unchanged 5 Dec; moved to ~16 Dec | supply, dof | done |
| 2026-12-16 | approx | Combined November–December Seabreeze (November averages; 16 Dec in 2025): AHTS month 2 on the anchor series (≥ £75k restores Base 2027 £75k, now £52k on the 18 Nov turn call); replaces the November stub estimates; PSV Q4 test (supply 5 Dec) | supply, dof | open |
| 2027-02-05 | approx | January Seabreeze (December averages; Jan issue uploaded in Feb in 2026, supply 5 Dec): AHTS Bear signpost month 3 (below £50k crosses it → full update testing AHTS 2028–29 and Bear) and the AHTS turn-call reversal test (≥ £50k restores Base 2027 £60k); mark the supply scorecard | supply, dof | open |
| 2026-12-01 | approx | Petrobras PSV 4500 / PSV 3000 bid ranking (ordenamento; date `[?]`): charter bids ≤ $34k → Brazil PSV Base 2028–29 to ~$35k; confirm the row basis (TDA vs CDE). Supply watch call Outcome: ranking not public by 5 Dec; basis evidence leans to CDE (judged on CDE, ceiling $43.59k; TDA cap $35.45k); moved to ~12 Dec (supply 5 Dec) | supply | done |
| 2026-12-12 | approx | Petrobras PSV 4500 / PSV 3000 ranking, look again: charter bids ≤ $34k → Brazil PSV Base 2028–29 from $38–40k to ~$35k; confirms TDA vs CDE (supply 5 Dec) | supply | open |
| 2026-11-19 | yes | Subsea7 Q3 report (15:20 CET release time per Yahoo): vessel utilisation, order intake, 2027 outlook; NS CSV watch call | supply, dof | done |
| 2026-12-04 | approx | Heimdal November reports and holdings: second price signal for Borr and the HX super senior bonds; weights after the October outflow; check against the forum post of ~21 Nov (Heimdal Erik `[E]`: effective yield HH N 10.33%, HH+ 10.91% in NOK; rate duration 1.08 / 1.12, credit duration 2.1 / 2.08; 30 Oct basis 9.75% N, 10.43% B) | hy-issuers, hy-funds, hy | open |
| 2026-12-10 | approx | Oracle Q2 FY27 report (backlog, cloud infrastructure, capex) (mid-Dec) | ai | open |
| 2026-12-04 | yes | Polish Sejm third reading of the 2027 budget (second reading 2 Dec, Senate 8 Dec) | defense | open |
| 2026-12-09 | approx | Bundestag decision on Arminius (Boxer order, ~EUR 12.4bn for Rheinmetall; secondary source) | rhm, defense | open |
| 2026-12-15 | approx | Storting adopts Norway's 2027 defence budget | defense, kog | open |
| 2026-12-31 | approx | SAFE round 2 allocations (EUR 21.3bn opened 29 Oct; within the existing envelope) and the French 2027 budget final vote | defense | open |
| 2026-12-17 | yes | Micron Q1 FY27 report (after the US close 17 Dec; Yahoo, confirmed 2 Dec) | mu, ai, skh, smsn, kospi | open |
| 2026-12-31 | yes | Hofseth: first test of the 27.5% value-adjusted equity ratio covenant (EUR 300m bond); breach likely without the NOK 600m equity raise `[E]` | hy-issuers, hy-funds | open |
| 2026-12-31 | approx | Deepsea Nordkapp 2028 rate set by two independent brokers (Aker BP; by end-2026): NCS HE market print for 2028 | odl, rig | open |
| 2026-11-12 | yes | ODL Q3 dividend USD 0.27 goes ex (paid 25 Nov) | odl | done |
| 2026-11-20 | yes | DOF Q3 dividend USD 0.40 goes ex (paid 30 Nov; Q3 report 12 Nov, daily news 12 Nov) | dof | done |
| 2026-11-26 | yes | SSB Q3 national accounts (Norway mainland GDP) | hy | done |
| 2026-11-30 | yes | Dooba and Point Properties deadlines (neither held by a tracked fund). Outcome not found by the daily search 30 Nov; read at the next hy run (open → watch, daily news 30 Nov) | hy-issuers, hy | watch |
| 2026-11-30 | approx | MSCI November month-end fundamentals: MSCI Norway P/BV against the 2.5 warning (2.46 on 30 Oct), MSCI World forward P/E | equity | watch |
| 2026-11-30 | approx | Norges Bank FX purchases for December (November NOK sale unchanged at NOK 176m a day) | hy, equity | done |
| 2026-12-01 | yes | Transocean–Valaris closing expected (all approvals in hand) Outcome: closed 1 Dec (8-K); fleet 68 units (33 UDW drillships, 7 harsh-environment semis, 28 jackups; 73 at announcement); EV ~$16.5bn; leverage target ~1.5x in 24 months `[F]`. Read at the rig run (stale after 28 Dec) | rig | done |
| 2026-12-01 | yes | Booster standstill ends (hy 28 Nov: first default re-dated to 28 May; standstill and technical maturity 28 Dec) Outcome: superseded by the standstill to 28 Dec (event of 28 Dec); no new notice found (daily news 2 Dec) | hy-issuers, hy | done |
| 2026-11-28 | yes | Norse Atlantic: Norse Atlantic Airways AS filed for bankruptcy; Nordic Trustee notice 27 Nov declares an event of default on the parent's USD 30m convertible (hy 28 Nov [F]). At the next hy-issuers run: Deep distress → In restructuring, recovery mark; Heimdal Høyrente 0.80%, Pluss 2.10% (30 Oct). Heimdal (Erik, Nordnet forum, 27 Nov [E]): the loan marked 100 → 50 in the 26 Nov NAV on broker indications (NAV −0.35%); weight 0.7% → 0.35% of Høyrente; Pluss NAV −1.0%, weight 2.0% → 1.0% (same post, 27 Nov [E]). The mark predates the 27 Nov bankruptcy filing; recovery view ~0–20 (leased fleet, user 28 Nov) → a further −0.2 to −0.35 pp for Høyrente and −0.6 to −1.0 pp for Pluss | hy-issuers, hy-funds | done |
| 2026-12-07 | yes | EHAB written procedure vote: swap of all SEK 1.65bn bonds for 90% of a new holding company (notice 18 Nov; hy 28 Nov) → Vote / standstill | hy, hy-issuers | open |
| 2026-12-28 | yes | Booster standstill and technical maturity date (hy 28 Nov) | hy, hy-issuers, hy-funds | open |
| 2026-12-04 | approx | Fondsfinans November report and 30 Nov holdings (hy-issuers 28 Nov) | hy-issuers, hy-funds | open |
| 2026-11-30 | yes | Heimdal re-marks Norse after the bankruptcy (from 50; our recovery 10). **Outcome (Heimdal Erik, Nordnet forum 30 Nov `[E]`):** written down to near expected recovery; Norse now HH 0.22%, HH+ 0.6% of NAV (from 0.35 / 1.0 at 50) → implied mark ~30; recoveries named: blocked account, tools, spare parts. hy-issuers 30 Nov raised our recovery 10 → 25 nominal (PV 22); hy-funds re-tested (daily news 30 Nov) | hy-funds, hy-issuers | done |
| 2026-12-04 | approx | Heimdal November reports: per-name split of the unexplained −0.92 / −0.73 pp, yields; test Heimdal spread beta 1.2 (HH N flips to Marginal at ≥ ~1.3) (hy-funds 29 Nov). **Heimdal Erik, Nordnet 1–2 Dec `[E]`:** YTD to 1 Dec HH +3.1%, HH+ +6.0% vs DNB Carnegie Nordic HY +5.6% (Euro CCC −9.0%, US CCC −7.9%, US and Euro HY ~0%); Heimdal blames forced CCC selling by a UK hedge fund (−32% YTD at 31 Oct); Jøtul and Foxway turned positive. Read at the fund run: HH −2.5 pp vs the index YTD (selection record, P11/P12), the CCC link supports β > 1 (P13), the index YTD as a Nordic L2 reading. Norse workout thesis (P12): bought as a bridge in a sale process (high call price, equity kicker), fallback lease hand-back for consideration; now 0.22% of HH; collateral blocked account, tools, spares; "other tracks" followed. **Fund run applies hy-market-bbb 2026-11-29.3:** P3 Year-1 weight from the market build, P5 rating-based q, P6 permanent-loss line, P11 credibility-weighted manager adjustment, P12 selection and workout records, P13 Dimson beta vs the index | hy-funds, hy-issuers | open |
| 2026-12-04 | approx | November Nordic anchor spread: ~510 confirms the hy-funds stub; ≥ 540 tests the "wider" watch call (hy-funds 29 Nov). **HY market run applies 2026-11-29.3:** P2 horizon blend for non-energy FTD 2028–29 (reference E / R ~0.254 → ~0.243; companies read it as a reference row only), P7 E&P row reads TTF, P9 cross-asset Bear check; fix the "no HY row reads them" line | hy, hy-funds | open |
| 2026-12-31 | yes | Hofseth first covenant test (hy-funds 29 Nov) | hy-funds, hy-issuers | watch |
| 2027-01-15 | approx | Norse estates (Norse Atlantic Airways AS, 27 Nov; parent Norse Atlantic ASA also bankrupt 30 Nov, Newsweb 687829): trustee's first report or creditors' meeting (date unknown; recovery estimate 10, range 0–25; hy-issuers 28 Nov) | hy-issuers, hy-funds | watch |
| 2027-02-28 | yes | North Investment Group standstill ends (missed 5 Nov coupon, re-default; hy 28 Nov) | hy | watch |
| 2026-12-10 | approx | ERCOT data-center (large-load) audit due: Texas siting policy, AI BBB state-siting signpost (ai 5 Nov) | ai, kospi | open |
| 2027-02-24 | approx | ODL Q4 2026 report and Q4 dividend (date not announced; Q4 2025 was 25 Feb) | odl | open |
| 2026-12-31 | approx | DRAM/NAND monthly contract price print (December) and TrendForce Q1-27 outlook — memory cycle signpost | ai, skh, smsn, kospi | open |
| 2026-12-11 | yes | US FY27 stopgap expires (lame-duck Congress; war funding) | oil, equity, defense, ai | watch |
| 2026-12-16 | yes | Riksbank rate decision and MPR | hy, shb | open |
| 2026-12-17 | yes | Norges Bank rate decision and MPR 4/26: re-test the NIBOR Base (market path +0.17 / +0.33 / +0.71 pp above Base, 4 Nov); new I-44 projection for the equity Base NOK anchor (spot 2.0% stronger than 110.0; switch at 3%) | hy, equity | open |
| 2026-12-31 | yes | Achilles EUR 100m amortisation | hy-issuers, hy | open |
| 2027-01-03 | yes | New US Congress seated (Democratic House and Senate): war funding and war-powers votes, sanctions | oil, equity, defense, ai | open |
| 2027-01-07 | approx | Samsung Q4 preliminary results (early Jan) | smsn, ai, kospi | open |
| 2027-01-11 | approx | Ohio and Georgia governors sworn in (data-center pause pledges; AI BBB state-siting signpost) | ai, kospi | open |
| 2027-01-12 | approx | HX: company certificate on whether the new super senior bond top-up is needed | hy-issuers, hy-funds | open |
| 2027-01-12 | yes | Texas Legislature convenes: data-center siting and grid-cost bills (AI BBB state-siting signpost) | ai, kospi | open |
| 2027-01-14 | yes | TSMC Q4 report | tsm, ai | open |
| 2027-01-19 | yes | Texas governor sworn in (data-center pause pledge; Abbott's own pause on new loads ≥ 75 MW since 3 Aug) | ai, kospi | open |
| 2027-01-28 | approx | SK hynix Q4 report and the rest of the FY2026 return (~KRW 35tn: year-end dividend and Q4 buyback) (late Jan) | skh, ai, kospi | open |
| 2027-01-27 | approx | Microsoft Q2 FY27 report (late Jan; Yahoo estimate): Anthropic IPO mark in other income (~$5.5bn pre-tax at $111.78; in non-GAAP EPS, a one-off); third-party GPU capacity delayed to H2 FY27; operating-lease additions outside capex | msft, ai | open |
| 2027-01-28 | approx | Meta Q4 report and first 2027 capex figure (late Jan; none given on 21 Oct): K1 2027 against 1,120 and the E-rest row | ai | open |
| 2027-01-27 | approx | Samsung Q4 report and board decision on the rest of the 2026 return (KRW 55–75tn) and any 2027+ policy (late Jan; Yahoo estimate 27 Jan) | smsn, ai, kospi | open |
| 2027-01-29 | yes | Scatec Q4 report (first quarter without the Philippine reserve market against the 200–300 guide, any NGCP contract, 2027 guidance, net debt at 31 Dec) (Scatec financial calendar, confirmed 24 Nov) | scatec | open |
| 2027-03-19 | yes | Scatec annual report 2026 (project-level debt and DSCR notes for Mendubim, South Africa and Ukraine; impairment test assumptions) (financial calendar 24 Nov) | scatec | watch |
| 2027-04-30 | yes | Scatec Q1 2027 report (first quarter with a 2027 guide to test; Philippines after the redesign proposal; AGM 21 Apr before it) (financial calendar 24 Nov) | scatec | open |
| 2027-02-02 | approx | Alphabet Q4 report and 2027 capex guide (early Feb) | googl, ai | open |
| 2027-02-04 | approx | Amazon Q4 report and first 2027 capex figure (early Feb) | amzn, ai | open |
| 2027-02-04 | yes | Intrum Q4 report | hy-issuers, hy-funds | open |
| 2027-02-03 | yes | Handelsbanken year-end report 2026 | shb | open |
| 2027-02-04 | yes | DNB Q4 2026 report (DNB financial calendar) | dnb | open |
| 2026-12-18 | yes | DNB 0.75% buyback ends (cap NOK 3,790m incl. the state's share; dnb v1.2) | dnb | watch |
| 2026-12-31 | approx | Finance ministry decision on the IRB risk-weight floors (Finanstilsynet advises keeping 25% / 35%; exact date unknown; dnb v1.2) | dnb | open |
| 2026-12-18 | yes | Storebrand 2026 buyback tranche ends (907m of 1bn done by 27 Nov; stb v2.0) | stb | watch |
| 2026-12-17 | approx | Storebrand tax case: appeal deadline (one month from service of the 17 Nov Oslo District Court judgment; ~NOK 1.6bn tax reversal if final, +0.7 pp sensitivity, not in Base; stb v2.0) | stb | watch |
| 2027-02-10 | yes | Storebrand Q4 report | stb | open |
| 2027-02-11 | yes | Kongsberg Q4 report | kog, defense | open |
| 2027-02-11 | approx | HX February coupon: cash, tap or PIK (decides the HX carry basis in Heimdal) | hy-issuers, hy-funds | open |
| 2027-02-15 | approx | Nordic Trustee annual default report (sets the 2027 allowance for unseen defaults) | hy, hy-funds | open |
| 2027-02-17 | yes | SED Q4 2026 report (company calendar, user 19 Nov) | sed | open |
| 2027-03-31 | yes | SED: Ventura closing long-stop (T-16 Phase 6 end moved to its own row, 31 Jan 2027; sed v3.0) | sed | open |
| 2027-01-31 | yes | SED T-16 Phase 6 firm end (Jan 2027 at $131k, Q3 report); rig to Singapore, idle until Phase 7 (sed v3.0) | sed | open |
| 2026-12-07 | yes | SED Q2 distribution $25m goes ex (NOK 0.32 per share per Yahoo 1 Dec `[E]`; last day with the right 4 Dec, record 8 Dec) (sed v3.0) | sed | watch |
| 2026-12-11 | approx | SED Q2 distribution paid (sed v3.0) | sed | watch |
| 2026-12-31 | yes | SED EDrill-1 firm PTTEP contract ($94k) ends, no follow-on award yet; Base bridges into Feb 2027. An award is Rig BBB checkpoint 17 (sed v3.0) | sed, rig | open |
| 2027-02-28 | yes | SED T-15 firm end (extended from Jan to Feb 2027, Q3 report); a follow-on prints to Rig BBB (sed v3.0) | sed, rig | open |
| 2027-03-15 | approx | SED–Ventura definitive agreement and shareholder meetings (Q1 2027, dates not given): Base is already combined (sed v3.1); update the terms: share adjustments for overruns and delay, closing date, recipient of the deferred H2-26 distribution ($40m, modelled shared; SED holders only +1.5 pp) | sed | open |
| 2026-12-31 | approx | Ventura SSV Catarina: Eni Indonesia tender result (6 months firm + 6 optional from Q1 2027; "clarity before year-end", Ventura Q3). Base: won at ~$235k; Bear: idle ~9 months, then $205k (sed v3.1) | sed, rig | open |
| 2027-01-31 | approx | Ventura DS Carolina (910 days, ~$370k) and SSV Victoria (1,455 days, ~$320k) start their Petrobras contracts ("January 2027"). A start after 1 Mar 2027 cuts Ventura's 605m shares by $145k a day per rig; Brazil start 1 Apr: Base 12.4% (sed v3.1) | sed | open |
| 2027-09-30 | approx | Ventura $250m bridge matures (bullet Sep 2027; refinancing planned after the Petrobras starts; modelled 1 Jul 2027 at 9.0%, $40m a year amortisation) (sed v3.1) | sed | watch |
| 2029-07-14 | approx | Petrobras may end SSV Victoria from day 910 of its 1,455-day contract (exercise: combined Base 4.2%) (sed v3.1) | sed | watch |
| 2027-04-30 | yes | SED annual report 2026 (company calendar, user 19 Nov) | sed | watch |
| 2027-05-27 | yes | SED annual general meeting (company calendar, user 19 Nov) | sed | watch |
| 2027-03-31 | approx | Scatec–EBRD Egypt platform closing (SPA signed 22 Oct 2026; closing date and cash to Scatec not disclosed; date assumed) | scatec | open |
| 2027-04-12 | approx | Philippine reserve-market redesign proposal to the ERC (NGCP, PEMC, IEMOP; due within 6 months of the 12 Oct 2026 suspension) | scatec | open |
| 2027-04-15 | approx | French presidential election (April–May 2027): defence budget path after the LPM | defense | open |
| 2027-06-30 | approx | DOF: Skandi Implementer delivered to its buyer (Q2 2027); proceeds repay debt | dof | open |
| 2027-06-30 | approx | Scatec repays SCATC05 (NOK 1,453m, due Q1 2028) in H1 2027 per the Q3 presentation | scatec, hy-funds | open |
| 2027-06-30 | approx | UK 2027 Spending Review (date not set): funds or not the path to 3% / 3.5% of GDP | defense | open |
| 2027-07-15 | approx | SED T-16 Phase 7 (CPOC, 30 months firm, $90k ex-mobilisation confirmed in Q3) starts (mid-July 2027; sed v3.0) | sed | open |
| 2026-11-18 | yes | Hafnia Q3 deck: product-tanker orderbook by year (Shipping BBB MR2 orderbook-trigger retest). Outcome (deck p.21, Vortexa, read from chart): MR 6.4 / 5.1 / 5.4 / 0.8m dwt 2026–29 (~128 / 102 / 108 / 16 MR2), MR2 2028+ ~124 vs the baseline's ~165 `[A]` (different basis; retest with Frontline's count at the shipping run) | shipping | done |
| 2026-11-27 | approx | Frontline Q3 report (late Nov; date not confirmed): orderbook count by segment, company TCE. **Outcome:** read 19/20 Nov: orderbook VLCC 332, Suezmax 215, Aframax/LR2 216; Suezmax 2028–29 Base cut (shipping 28 Nov) | shipping | done |
| 2026-12-31 | approx | Q4 VLCC contracting count against the 3% orderbook trigger (27 confirmed = 2.9%; 3.4% with Hengli) (shipping 28 Nov) | shipping | watch |
| 2026-12-31 | yes | Brazil 12% crude export levy resolution expires (EU-bound advantage ends; Intermodal) (shipping 28 Nov) | shipping | watch |
| 2027-01-15 | approx | DHT Q4 business update: Q1-27 booked share as a check on VLCC Q1 400 (shipping 28 Nov) | shipping | watch |
| 2027-02-27 | approx | Frontline Q4 release: Suezmax orderbook retest (215) (shipping 28 Nov) | shipping, capt | open |
| 2026-11-18 | yes | Samsung Electronics Investor Forum 2026 (Singapore, Morgan Stanley conference), memory session: 2027 HBM and LTA pricing comments Outcome (weekly 21 Nov): no public readout found; press: 2027 HBM sold out at target prices (consistent with smsn v4); stays a [?] signpost in the smsn document | smsn, ai, kospi | done |
| 2026-12-04 | approx | NVIDIA Q3 FY27 10-Q (not filed by 26 Nov per EDGAR; due ~4 Dec, 40 days after the 25 Oct quarter end): guarantee calls, capacity buy-backs exercised, new guarantees and equity commitments in Q3 (vendor-financing flow and funded-customer credit signposts; cascade inventory); also the impaired private stake ($1.8bn), $74bn uncommenced leases, $9.5bn power and systems support, Caprez (related party), buy-back obligations 36 → 32 (nvda v1.7); also read with it: Commerce added Megaspeed (Singapore Nvidia cloud partner at the centre of the Huang affair) and Alibaba's Apex Enterprise Solutions to the Entity List (Telegraph/FT 24 Nov `[E]`; daily news 24 Nov); and NVIDIA told partners to halt AI server shipments to Malaysia, Singapore, Thailand and Indonesia under the new Commerce rule (FT 26 Nov `[E]`, no company statement; daily news 26 Nov) | ai, nvda, skh, smsn | watch |
| 2026-12-04 | approx | NVIDIA 10-Q run (user, 23 Nov; moved 26 Nov: 10-Q not yet filed): with the 10-Q update, add competition (custom silicon, AMD) to `docs/nvda-analysis.md` as a labelled sensitivity and a watch call in Step 6b, not in Base, from `docs/review-nvda-competition.md`: gross margin −5 / −10 pp from 2028 and share −10 pp (Base 6.6% / 3.6% / 5.1% at $167.01); state the double-count caveat against the customer-funding Base and the exit P/E 15. Also read (daily news 3 Dec): S&P put the AA rating on CreditWatch negative on 25 Nov (governance; resolution within 90 days, likely one notch `[E]`); the $3.1bn Zankore (Indonesia) chip loan with an NVIDIA 100 MW compute backstop stalled in syndication, backstop terms not final (Bloomberg 3 Dec `[E]`: funded-customer credit signpost); Huang's direct holdings 345,748 shares lower on the 2 Dec Form 3 than in September, unexplained (`[F]` filing); DayOne cutting Megaspeed's 18 MW Malaysia lease; Lutnick public Senate hearing 17 Dec. 10-Q not on EDGAR at 08:00 3 Dec; NVDA $151.72 (2 Dec close) vs P_k $156.1, margin −2.9%, marginal | nvda | open |
| 2026-12-17 | yes | Lutnick (Commerce) public testimony, Senate Banking Committee on NVIDIA chip exports (his X post 2 Dec `[E]`; was a closed-door interview) (daily news 3 Dec) | nvda, ai | watch |
| 2027-02-23 | approx | S&P CreditWatch negative on NVIDIA's AA rating resolved (placed 25 Nov; within 90 days; one notch to AA- expected if governance gaps remain `[E]`) (daily news 3 Dec) | nvda | watch |
| 2026-11-27 | yes | SK hynix Q3 dividend goes ex (record 30 Nov) | skh | watch |
| 2026-11-29 | approx | SK hynix: Solidigm re-disclosure on the reported ~KRW 60tn US NAND fab (promised within a month of the 29 Oct 6-K) | skh, ai | watch |
| 2027-02-24 | approx | NVIDIA board committee: conclusion of the foreign-intelligence review of Huang (no date; tied to Q4); also Huang's closed-door House testimony and the Chief Compliance Officer appointment (no dates) | nvda, ai | watch |
| 2026-12-01 | approx | Silicon Data month-end GPU rental indices: B200 against its 2026 high $7.03 (Bear: −20% for three months), H100; price leg of the funded-customer credit signpost and the NVIDIA cascade | ai, nvda | watch |
| 2026-12-07 | approx | DNB AM November factsheet for DNB Teknologi (holdings 30 Nov) | dnbtek | open |
| 2026-12-15 | yes | Anthropic staged lock-up releases begin (days 27 / 48 / 62 / 76: 15 Dec, 5 Jan, 19 Jan, 2 Feb); over-allotment option expires ~18 Dec | anthropic, amzn | watch |
| 2026-12-31 | yes | Anthropic first test of the $5bn liquidity covenant | anthropic | watch |
| 2027-03-15 | approx | Anthropic FY2026 results, first report as a listed company (date not given; likely Feb–Mar); staged lock-up steps tied to it | anthropic, ai, amzn, googl | open |
| 2027-05-17 | yes | Anthropic general lock-up expiry (day 180; or Q1-27 results if earlier); founders may sell 29% | anthropic | watch |
| 2026-11-25 | approx | Anthropic closing 8-K: confirms the $26bn Class N placement (Google and NVIDIA 120.48m each, Microsoft 12.05m) and the 147.0m over-allotment exercise (anthropic v1.1 assumes exercised). **Outcome:** filed 25 Nov: 1,127.0m shares at $83 (1,103.4m primary incl. the 147m option in full) and the $26.0bn Class N placement (ai 28 Nov) | anthropic, amzn, googl, nvda | done |
| 2026-12-14 | approx | Anthropic research quiet period ends (~25 days after first trade, convention): first broker ratings and consensus | anthropic, ai | watch |
| 2027-11-18 | yes | Anthropic one-year lock-up ends for co-founders and holders above 0.5% (or after the Q3-27 results if earlier) | anthropic | watch |
| 2026-12-07 | yes | Alphabet $0.22 dividend goes ex (paid 14 Dec): re-mark point; re-mark earlier if GOOGL closes at or below $269.9 (marginal band, googl v2.2) | googl | watch |
| 2026-12-08 | yes | Microsoft AGM (DEFA14A of 9 Nov; governance only), virtual, 8:30 PT | msft | watch |
| 2026-12-09 | yes | Microsoft at the Barclays Global Technology Conference (Kirk Koenigsbauer, President and COO Microsoft 365; 14:00 PT): M365 Copilot seats and pricing, the T software watch | msft | watch |
| 2026-12-09 | yes | Microsoft at the Wells Fargo TMT Summit (Hayete Gallot, EVP Security; 15:45 PT) | msft | watch |
| 2026-12-15 | approx | Microsoft next quarterly dividend declaration (mid-December) | msft | watch |
| 2027-01-10 | yes | USTR Section 301 port-fee suspension ends (23:59 ET 9 Jan) and China's special-port-fee suspension ends (10 Jan): Shipping BBB Bull signpost "fees return and split the fleet" | shipping | open |
| 2027-02-24 | approx | NVIDIA Q4 FY27 report (date not announced; Q4 guide $130bn ±3%, GM 71–72%) | nvda, ai, skh, smsn, kospi, tsm, dnbtek, global-index | open |
| 2027-06-30 | approx | NVIDIA–Hugging Face closing ($12.93bn, H1 2027; DOJ review) | nvda | watch |
| 2026-11-25 | yes | Hafnia Q3 dividend form: TORM-share special dividend (0.0380 TORM per share, ~$1.28) or, without third-party cooperation by 25 Nov, 90% of Q3 profit in cash; record and payment dates set then (v8 shows the verdict does not depend on the form). Outcome 25 Nov: decision deferred to no later than 9 Dec (jurisdictions, settlement mechanics, US Thanksgiving; Newsweb `[F]`); new row 9 Dec (daily news 27 Nov) | hafnia | done |
| 2027-02-26 | approx | Hafnia Q4 2026 report (date not announced) | hafnia | open |
| 2026-11-23 | approx | DNB Global Indeks A NAV of 20 Nov published (indicative ≈ 812.5 from URTH × USD/NOK): confirms whether the pre-alert at NAV 830 is crossed (E / R trigger 728); global-index v7 21 Nov | global-index | watch |
| 2027-01-31 | approx | Equinor AHTS term award, reversal deadline of the supply AHTS turn call: an award of ≥ 2 vessels by 31 Jan restores NS AHTS Base 2027 £60k (now £52k); none announced by 21 Nov (supply 21 Nov) | supply, dof | open |
| 2027-02-26 | approx | Subsea7 Q4 2026 report (late Feb, date not announced): NS CSV watch-call signpost (book-to-bill < 0.8 again, after 0.5 in Q3, or idle newbuild CSVs → cut); Q3: utilisation 84%, backlog $12.5bn, 2027 ~$8bn guide (supply 21 Nov) | supply | open |
| 2026-11-20 | yes | DOF ownership: A.P. Møller Maritime buys a further 1.2m shares (19 Nov, NOK 129.06) and 0.65m (20 Nov, NOK 123.38); 2.8m over 18–20 Nov (~1.1%, NOK 357m) (insider notices). Signal, not a value input; read in dof 21 Nov | dof | done |
| 2026-11-24 | yes | Borr Prospector 5 total-loss insurance, $200m due for payment (World Oil 19 Nov `[E]`; borr v4 has it to debt): confirm receipt; credit read for the Borr 2032/2034 notes (daily news 23 Nov) | hy-issuers, borr | watch |
| 2026-11-24 | yes | South Korea market support: listed companies' daily buyback limits eased for three months from 24 Nov; stabilisation fund (last used 2008) on standby; KOSPI −5% on 23 Nov to a 10-month low (daily news 23 Nov `[E]`). Outcome: KOSPI +7% on 24 Nov on Huang's return (SK hynix 1,158,000, Samsung 189,400); no surprise against the documents (daily news 24 Nov) | kospi, skh, smsn | done |
| 2026-11-23 | yes | Amazon–Decart acquisition announced 23 Nov (Decart Optimization Stack and team; terms not disclosed, ~$7.5bn per Bloomberg `[E]`; regulatory approval pending): small against Amazon's value; read at amzn's next run (daily news 24 Nov) | amzn | done |
| 2026-12-01 | approx | Huang testifies before the Senate Banking Committee ("next week", Telegraph/Bloomberg 24 Nov `[E]`) and NVIDIA GTC event (LYNX 24 Nov `[E]`); NVIDIA $0.25 dividend ex 2 Dec (Yahoo) (daily news 24 Nov) Outcome: Senate Banking hearing set for 3 Dec (open; new event); dividend ex 2 Dec | nvda, ai | done |
| 2026-12-21 | yes | BIS 16 Nov foundry rule: TSMC and Samsung paused advanced-chip shipments to China-designed customers until licences are granted (FT 19 Nov `[E]`); in-transit shipments under the old terms end 21 Dec. TSMC China ~5% of revenue; read with Nov revenue (~10 Dec) (daily news 23 Nov) | tsm, smsn | watch |
| 2026-12-31 | approx | DOF Skandi Forza delivery to the buyer (Q4 2026; date not given): ~$35m gain in Q4 reported EBITDA, net cash ~$30m; 2-year bareboat charterback to ~Dec 2028 (dof v 25 Nov models it) | dof | watch |
| 2026-12-09 | yes | Hafnia announces the Q3 special-dividend form (TORM-share distribution of 20,356,061 TORM A shares, or the cash policy) and the record date, no later than 9 Dec (Newsweb 25 Nov `[F]`); verdict does not depend on the form (v8) (daily news 27 Nov) | hafnia | watch |
| 2026-11-27 | yes | Shearwater GeoServices Q3 2026 report (financial calendar, Newsweb 27 Nov `[F]`; TotalEnergies 4D Angola award 25 Nov): credit read for the held bond (Stressed, ~86 stale; HH 3.3, HH+ 3.8, SIS 2.24) at hy-issuers' next run (daily news 27 Nov) | hy-issuers | watch |
| 2027-02-26 | yes | Shearwater GeoServices Q4 2026 report (financial calendar, Newsweb 27 Nov `[F]`) | hy-issuers | watch |
| 2026-12-03 | yes | Huang public testimony, Senate Banking Committee (NVIDIA general counsel Teter before the House 2 Dec). Read with it: DOJ subpoenas to NVIDIA as a witness in the chip-smuggling probes (Bloomberg 2 Dec `[E]`); NYT: NVIDIA flagged Megaspeed internally in Jun 2025, then its Malaysian affiliate received > $800m of NVIDIA-based equipment Oct 2025–Feb 2026 `[E]`; Lutnick to testify to Senate Banking within ~2 weeks; House Democrats' investigation from 3 Jan; Tencent may shift up to half of its 2027 NVIDIA spend (≥ CNY 30bn) to Chinese chips (Reuters 2 Dec `[E]`; China data-centre revenue already excluded). Read at the 10-Q run (~4 Dec) (daily news 2 Dec) | nvda, ai | watch |
| 2026-12-09 | yes | FOMC decision: 25 bp hike priced, 50 bp ~12% (CME FedWatch, 2 Dec `[E]`); US 10-year 5.07%, dollar index near a 21-month high (daily news 2 Dec) | equity, ai, hy | watch |
| 2026-12-11 | approx | Anthropic index decisions: Russell 1000 addition after the 11 Dec close and Nasdaq-100 December review (announcement ~11 Dec, effective ~21 Dec) (one source `[E]`; daily news 2 Dec) | anthropic | watch |
| 2026-12-04 | yes | OpenAI ended November at ~$50bn annualised revenue, ~20% below its internal Q4 target (WSJ via Bloomberg 4 Dec `[E]`; slow GPT-6.2 uptake; FT: $20bn round hard to close); global AI sell-off 4 Dec (NVDA −7.8% early, KOSPI −5%, memory, Oracle, CoreWeave down). Lab-revenue and funded-customer signpost: read at the AI BBB run (daily news 4 Dec) | ai, nvda, anthropic, msft | open |
| 2026-12-04 | yes | Huang's public Senate Banking testimony (3 Dec): says NVIDIA chips are being smuggled to China, end-use tracking "nearly impossible"; committee authorised a Lutnick subpoena if he does not appear within two weeks; senators pushed for board subpoenas (not authorised) `[E]`; NVIDIA expanded its export-compliance programme `[F]`. Read in the 10-Q run (daily news 4 Dec) | nvda | open |
| 2026-12-04 | yes | Heimdal November reports (Nordnet forum, Heimdal Sander ~3 Dec `[E]`): HH −0.8%, HH+ −1.8% in November vs DNB Carnegie Nordic HY +0.3%; YTD +3.1 / +6.0%; effective yield 9.21% / 9.90% after fee (coupon used for bonds below 70, Heimdal Martin); Norse the largest negative, Trustly the largest positive; month-end swing pricing pulled returns down (daily news 4 Dec) | hy-funds, hy-issuers | open |
| 2026-12-04 | yes | NVIDIA files NT 10-Q (Form 12b-25, 4 Dec `[F]`): Q3 FY27 10-Q late; reassessing shipments of controlled products in Taiwan and its disclosures after the Congressional hearings; **material weaknesses** in internal control, earlier effectiveness conclusion not to be relied on; says past statements not misstated; probe of ex-sales chief Ajay Puri's relationship with a Super Micro sales lead (CNBC `[E]`); first late filing since 2006; NVDA ~$138.81 (−8%) (weekly run 5 Dec) | nvda, ai | open |
| 2026-12-09 | approx | NVIDIA Q3 FY27 10-Q filing expected "by Wednesday" (NT 10-Q 4 Dec; 12b-25 grace to ~9 Dec): the 10-Q items of the 4 Dec event (guarantees, capacity buy-backs, impaired stake, leases) and the competition sensitivity; a further delay is a new event | nvda, ai | open |
| 2026-12-04 | yes | US November payrolls −6k (consensus ~+85k), unemployment 4.0%, Sep/Oct revised down; FOMC 9 Dec hike still ~95% priced, 2027 hikes cut from three to two (Reuters/Xinhua `[E]`); Nasdaq −2.4%, S&P 500 −1.5% on the AI sell-off (weekly run 5 Dec) | hy, equity, ai | watch |
| 2026-12-11 | yes | Point Properties written procedure: maturity extension to 30 Dec (no payment at the 30 Nov final maturity; event of default notified 3 Dec `[F]`) (hy 5 Dec) | hy | watch |
| 2026-12-15 | approx | Proximar written procedure: all parent debt to equity at NOK 0.15; longstop 20 Dec (first default Sep 2025, moved out of the 2026 log) (hy 5 Dec) | hy | watch |
| 2026-12-16 | yes | Taptravel second written-procedure vote (hy 5 Dec) | hy | watch |
| 2026-12-18 | yes | Ellos bond redeemed at 103.78 if new financing is in place by 10 Dec (hy 5 Dec) | hy-issuers, hy-funds | watch |
| 2026-12-23 | yes | Magnolia Bostad written procedure: maturity Feb 2028 → Feb 2030, covenant step-up removed, SEK 200m equity, 1% fee; held by FF at 0.60% (hy 5 Dec) | hy-issuers, hy-funds | open |
| 2027-01-05 | approx | Heimdal December reports: a second month of Nordic issuance below NOK 10bn fires the Bear issuance signpost (November ~EUR 0.7bn, the first); anchor ≥ 540 bp confirms the "wider" watch call (hy 5 Dec) | hy, hy-funds | open |
| 2026-12-07 | yes | Norse Atlantic ASA delisted from Oslo Børs (last trading day 4 Dec `[F]`); bond workout continues (weekly run 5 Dec) | hy-issuers | watch |

## Change log

Kept in `docs/log/register-log.md` (moved 12 Nov 2026).
