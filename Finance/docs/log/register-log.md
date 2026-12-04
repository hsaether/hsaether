# Update register — change log

Moved out of `docs/update-register.md` on 12 Nov 2026 (lean documents). New entries go at the end.


- **2026-10-24:** register created; first fill from the document headers.
- **2026-10-24 (later):** report dates from the user: CAPT Q3 30 Nov, SED Q3 18 Nov, Storebrand
  Q3 21 Oct (reported; the analysis is from 19 Oct; first entered as 23 Oct, corrected from the
  Storebrand run) and Q4 10 Feb 2027, TSMC Q4 14 Jan 2027,
  Micron Q1 FY27 16 Dec, Rheinmetall Q3 5 Nov.
- **2026-10-24 (update run):** shb (v3, changed), stb (kept unchanged), borr (v3, Bull only),
  hafnia (v7, price and FX re-mark) updated and recorded. Added: Handelsbanken year-end report
  3 Feb 2027, TORM Q3 4 Nov, Borr's input from Equity BBB.
- **2026-10-24 (news run):** rig small update on the Gulf escalation since 22 Oct: kept
  unchanged (no offshore suspension or force majeure found; Gulf-jackup Bear catalyst not
  triggered). Added the Westwood weekly counts of 26 Oct and 2 Nov.
- **2026-10-25:** new document `skh` (`docs/skhynix-analysis.md`, v1) with its inputs (ai, equity,
  hy, nvda, mu). Back-references added: `ai` reads it as a loop company check, and `dnbtek` reads it
  as a company block; both entered at the date they last used the layer path for SK hynix (24 and
  22 Oct), so the next check flags them. Events: SK hynix Q3 now also affects skh; added Samsung Q3
  (29 Oct) and the end of SK hynix's buyback (19 Nov); NVIDIA Q3 and Micron FQ1 also affect skh.
- **2026-10-25 (links check):**
  - Added `mu` ← `skh` as a loop peer check. Micron's peer table uses SK hynix's market
    multiples, and should use the analysis from now on.
  - Added DNB Teknologi's existing company blocks, which were missing from the register:
    - amzn, nvda, tsm, msft and googl (`main`);
    - mu (`loop`, memory evidence).
  - Not linked: global-index and equity (SK hynix is an emerging-market name outside MSCI World),
    and portfolio (no direct holding).
- **2026-10-25:** `plsv` (Paratus) retired on the user's instruction: type static, its five inputs
  removed, the Paratus Q3 event dropped. The file stays as a cited source.
- **2026-10-25:** new document `smsn` (`docs/samsung-analysis.md`, v1) with its inputs (ai, equity,
  hy, nvda, mu, skh). Back-references: `ai` (loop company check, layer method only until 24 Oct),
  `dnbtek` (company blocks for the common and preference shares, layer path only until 22 Oct), and
  `mu` and `skh` (loop peer checks, not yet read), so the next check flags them. Events: Samsung Q3
  (29 Oct) now also affects smsn and includes the Q3 dividend; SK hynix Q3, NVIDIA Q3 and Micron FQ1
  also affect smsn; added Samsung's Q4 report and January board on the rest of the 2026 return
  (~29 Jan 2027, approx).
- **2026-10-25 (register audit):** first lint run (`update_check.py lint`). No structural
  error. Added 12 links the document headers name but the register lacked (dnbtek ← hy, hy-funds,
  global-index, portfolio (loop); equity ← global-index (loop); global-index ← hy-funds; hy ←
  hy-issuers (loop); mu ← hy-funds; msft ← hy; portfolio ← equity, hy, oil). New table "Not
  links" for six references judged not to be inputs. smsn and skh rows checked: correct.
- **2026-10-25 (week-ahead input):** from DNB Carnegie Week Ahead (23 Oct, user input):
  - **new status `watch`**, for data and decisions where a hold is expected;
  - **as `watch`:** FOMC 28 Oct, Norway retail 28 Oct, ECB 29 Oct, US GDP and PCE 29 Oct, Sweden
    GDP indicator 29 Oct, Norway registered unemployment and Norges Bank FX 30 Oct, euro-area and
    France GDP and France CPI 30 Oct;
  - **as `open`:** the UK Budget on 28 Oct (defense).
- **2026-10-26:** new document `kospi` (`docs/kospi-analysis.md`, v1, type fund, iaf-valuation
  2026-10-18.2) with its inputs: smsn and skh (company blocks), ai, equity, hy (`main`), and hy-funds,
  global-index and dnbtek (comparison rows, `main`). Downstream search of `docs/` (Kospi, EWY, FLKR,
  KORX, FLXK, MSCI Korea): only market-mood mentions in ai, msft, smsn and skh; no document reads it.
  Events: kospi added to SK hynix Q3 (28 Oct), Samsung Q3 (29 Oct), NVIDIA Q3, Micron FQ1 and the
  Samsung January board; new `watch` events for the MSCI November review (~12 Nov) and the FTSE and
  KOSPI 200 December reviews (~11 Dec). Lint: no structural error, no hints after naming the
  comparison files in the header.
- **2026-10-26 (later):** `kospi` v1.1, the user's choice to follow one or two candidates: FLXK and
  KORX. The MSCI November review event `dropped` (no candidate tracks MSCI); the FTSE and KOSPI 200
  December event now names FLXK and KORX. No value other documents read moved.
- **2026-10-26 (odl):** new document `odl` (`docs/odl-analysis.md`, v1, type company,
  iaf-valuation 2026-10-18.2, stale after 9 Nov). Inputs: rig (HE semis NCS row), oil (background
  via rig scenarios) and equity (exit cross-check, NOK path), all `main`. Not links: odl ↔ hy (the
  header says HY BBB is not used). Downstream search of `docs/` (Odfjell, ODL, ODRG02): only
  market facts in rig (fixtures, cover) and Odfjell Technology (a different issuer) in hy-funds; no
  document reads the analysis. Events: Odfjell Q3 report (3 Nov) added; odl added to Transocean
  Q3 (2 Nov); new event for the Deepsea Nordkapp 2028 rate (by 31 Dec, approx; odl, rig). Lint:
  no structural error, no hints.
- **2026-10-26 (v1.2):** `kospi` personal tax and account type removed at the user's instruction;
  candidates unchanged (FLXK, KORX). No value other documents read moved.
- **2026-10-26 (v1.3):** `kospi` follows FLXK only (user). The December event now names the FTSE
  review and FLXK only (KOSPI 200 review and KORX removed). No value other documents read moved.
- **2026-10-27 (scatec):** new document `scatec` (`docs/scatec-analysis.md`, v1, type company,
  iaf-valuation 2026-10-18.2, stale after 26 Nov). Inputs: equity (exit cross-check, NOK path) and
  hy (Bear refinancing spread), both `main`; no sector BBB covers renewables, so the asset marks
  and the Philippine reserve-market view are own assumptions. Downstream search of `docs/`
  (Scatec, SCATC): hy-funds holds Scatec bonds (Sissener, Fondsfinans HY), linked `hy-funds ←
  scatec` as `loop` (issuer credit check, not yet read); no other document uses the company.
  Events: Scatec Q3 report (30 Oct) and the Philippine reserve-market redesign proposal (~12 Apr
  2027, approx), both open. Lint: no structural error, no hints.
- **2026-10-27 (sed):** `sed` news update for the T-16 CPOC award (iaf-valuation 2026-10-18.2):
  Base IRR 8.3% → 6.7%, P_k NOK 6.02 → 6.03, price 6.55 → 6.80; verdict still fails; recorded
  `--changed no` (leaf), stale after 17 Nov. The 27 Oct award event now names `rig` only (a
  tender-assist print, ~$95k effective, for the next Rig BBB run). Events added: T-16 Phase 6
  end (~31 Mar 2027) and Phase 7 start (~1 Jul 2027), both approx.
- **2026-10-28 (run):** rig and supply small updates, both kept unchanged (`--changed no`);
  events closed: Westwood 26 Oct (count not public), T-16 award, Brazil runoff. `dof` news update
  for the Skandi Implementer sale, `--changed yes` (Base 11.3% → 9.0%, now fails); sale event done,
  delivery event added (~30 Jun 2027). Missing links added: `portfolio` ← capt, dof, hafnia, sed
  (`main`; the overview quotes each holding's IRR and verdict), entered at its 11 Oct base.
- **2026-10-28 (skh):** `skh` version 2 after the Q3 report, `--changed yes` (Seoul Base 27.7% →
  21.1%, still clears; nearly all from the price, +16%). The 28 Oct event now names ai, smsn and kospi
  only; the 19 Nov buyback event done (finished 21 Oct). Events added: Q3 business report (~16 Nov),
  Q3 dividend record date (30 Nov), Q4 report and the rest of the FY2026 return (~28 Jan 2027).
- **2026-10-28 (kospi):** `kospi` v1.4, FLXK only at the user's instruction (the six other ETFs and
  the KOSPI 200 comparison removed); SK hynix v2 inputs and 28 Oct prices. `--changed no` (no reader).
- **2026-10-28 (googl):** `googl` v2 after the Q3 report (iaf-valuation 2026-10-18.2), `--changed yes`
  (Base 3.8% → 4.6%, fails). The Alphabet Q3 event stays open for `ai` only. Events added: call
  transcript re-check (29 Oct), 10-Q (~5 Nov), Q4 report (~2 Feb 2027).
- **2026-10-29 (msft):** `msft` v3 after the Q1 FY27 report and call (iaf-valuation 2026-10-18.2),
  `--changed yes` (Base 8.8% → 9.5%, fails; company-block moves small). The Microsoft Q3 event stays
  open for `ai` only. Event added: Q2 FY27 report (~28 Jan 2027). update-chain 2026-10-29.1: Mode F
  now updates reporting companies at once.
- **2026-10-29:** `kospi` v1.5: FLXK cannot be bought on Nordnet (user's order rejected; no KID in
  Nordnet's instrument data). The followed fund is now IQQK (KID present). MSCI November review
  event back to `watch` (re-caps IQQK); FTSE December review `dropped`. No value other documents
  read moved.
- **2026-10-29 (smsn):** `smsn` v2 after the Q3 report, `--changed yes` (common Base 26.9% → 23.3%,
  preference 29.5% → 25.6%, both clear; new: chip bonus pool 12% of DS profit). The Samsung Q3 event
  stays open for ai and kospi. Event added: Q4 preliminary (~7 Jan 2027).
- **2026-10-29 (ai):** `ai` Update 5 (ai-market-bbb 2026-10-29.1, references refreshed), `--changed yes`:
  E-layer Base 2027 .97 → .92; all else kept; Bear signpost crossed (platform equity funding). Events
  done: Microsoft, Alphabet and SK hynix Q3 (all readers done); Samsung Q3 stays open for kospi.
  Events added: Samsung DART Q3 report (~14 Nov), Oracle Q2 FY27 (~10 Dec).
- **2026-10-29 (change gate):** msft, googl, mu, skh and smsn read AI BBB Update 5; the rows they read
  are unchanged (per its for-downstream table), so each got a kept-unchanged note and `--changed no`.
- **2026-10-29 (global-index):** re-mark, `--changed yes` (small: Base −0.08 pp, verdicts unchanged).
- **2026-10-29 (kospi):** v1.6 with Samsung v2 and 29 Oct prices, `--changed no`; Samsung Q3 event done
  (all readers done); kospi added to the Samsung DART event (~14 Nov). The dnbtek input is left unread
  (its 30 Oct run follows Amazon's report).
- **2026-10-29 (kog):** `kog` v2 after the Q3 report, `--changed yes` (Base −19.9% → −16.2%, fails; price
  +13% on the day). Links added: kog ← equity (exit references, new in v2) and portfolio ← kog (the overview
  quotes its margin of safety). The Kongsberg Q3 event stays open for defense; Q4 (11 Feb 2027) added.
  New event: Heimdal Høyrente NAV −1.4% in a week (open, hy-funds and hy-issuers).
- **2026-10-30 (scatec):** `scatec` v2 after the Q3 report (iaf-valuation 2026-10-29.1), `--changed yes`
  (Base 14.5% → 16.4%, P_k NOK 86.5 → 95.5 vs 84.65, +13%, clears; Bear −17.9%; the Bear corporate NIBD
  that hy-funds reads moved 6.0 → 8.5bn by 2029). Q4 Philippine EBITDA guided 200–300 (impact −80m);
  corporate NIBD 5.7bn at 30 Sep. Scatec Q3 event done. Events added: Scatec Q4 report (29 Jan 2027),
  EBRD Egypt platform closing (~31 Mar 2027, date assumed), SCATC05 repayment (H1 2027). The ERC
  redesign event (~12 Apr 2027) stays open.
- **2026-10-30 (amzn):** `amzn` v2 after the Q3 report (iaf-valuation 2026-10-29.1), `--changed yes` (Base
  6.8% → 9.2%, fails). The Amazon Q3 event stays open for `ai`. Event added: Amazon Q4 (~4 Feb 2027).
- **2026-10-31 (hy-issuers):** update on Heimdal's marks (user paste of the managers' forum posts), `--changed
  yes`: Intrum and Trustly Distressed, HX split, new Fund read-out section. Intrum Q3 and the Heimdal NAV events
  stay open for hy-funds. Events added: Trustly Q3 (25 Nov), HX top-up certificate (~12 Jan 2027); the Heimdal
  October report event (~6 Nov) now also names hy-funds.
- **2026-10-31 (dnbtek):** re-run on Amazon v2, MSFT v3, GOOGL v2, SK hynix v2, Samsung v2, AI Update 5 and
  the index funds; `--changed yes` (Base 7.2% → 8.6%, fails; P_k NAV 6,715 vs 7,375). Memory now via company
  blocks; after-tax rows removed (no-tax rule).
- **2026-10-31 (hy-funds):** re-run, `--changed yes` (HH N 0.219 → 0.239, Attractive; HH+ 0.355; SIS 0.347;
  FF HY 0.395; FFK 0.424; HY reference unchanged at 0.196). Events done: Intrum Q3, Heimdal NAV week. Events
  added: FF and Sissener October reports (~10 Nov), Intrum Q4 (4 Feb), HX February coupon (~11 Feb), Nordic
  Trustee default report (~15 Feb); hy-funds added to the HX certificate event.
- **2026-11-01 (hy-funds):** checkpoint 1 closed on the user's word: Heimdal's report yields are in NOK.
  No carry correction; the NOK-basis case (0.29–0.34) dropped. `--changed no`.
- **2026-11-01 (global-index):** scope note: Nordnet Global Indeks dropped from the next run (user); no value
  changed now. `--changed no`.
- **2026-11-01 (googl):** price re-mark (30 Oct close $279.84, −13.9%), `--changed no` (EPS, D_t, V_T
  unchanged; only interim V_t glide moved; readers unaffected).
- **2026-11-01 (review-kospi):** new static document `docs/review-kospi-analysis.md` (review of kospi v1.6
  for an IQQK position; no inputs tracked, read by no document, no events). `kospi` rev used corrected
  2026-10-29.1 → 2026-10-18.2 to match its header (the header wins); no value changed.
- **2026-11-01 (review-kospi):** section 5 added on the user's follow-up: E / R against HY is not the gate
  for IQQK; the analysis should lead with the memory cycle (to be written in the AI BBB H2 layer). Static,
  no value other documents read.
- **2026-11-01 (ai):** Update 6 (ai-market-bbb 2026-11-01.1: new Step 2b memory cycle), `--changed yes`
  (no path moved; the kospi memory basket row moved on prices and skh, smsn, kospi lead with the new
  section). Amazon Q3 event done. Events added: contract price prints (~30 Nov, ~31 Dec); ai and kospi
  added to the SK hynix business-report event. iaf-valuation 2026-11-01.1: cyclical positions lead
  with the cycle.
- **2026-11-02 (nvda):** v1.1 light update, `--changed yes` (Base 13.0% → 13.3%, P_k $220.1 → $211.7; Bear
  −4.0% → −11.4% from AI Update 2's Bear path, read late). Not-links row nvda–global-index removed (v1.1
  takes World from Equity BBB only).
- **2026-11-04 (oil):** recorded the 31 Oct weekly-run oil update the run left unrecorded: kept unchanged,
  stale after 7 Nov (planned follow-up).
- **2026-11-04 (change gate):** amzn, googl, msft, mu, skh and smsn read AI BBB Update 6 (rows unchanged);
  skh and smsn also NVIDIA v1.1 (supply commitments unchanged), mu also hy-funds 31 Oct (reference
  unchanged). Each got a kept-unchanged note and `--changed no`.
- **2026-11-04 (kospi):** v1.7 per the user's review (cycle-first, withholding in Base, korea.py stub fix,
  E / R gate dropped), 4 Nov Seoul close, `--changed no`.
- **2026-11-04 (change gate, rig):** borr, odl, sed and hy read the 4 Nov rig update (their rows unchanged);
  kept-unchanged notes, `--changed no`.
- **2026-11-04 (oil):** update for OPEC+ (held) and the US midterms (Democratic House and Senate), `--changed
  no` (paths, mid-cycle and weights kept; stub and Year-1 quarters mechanical; catalyst timing text). OPEC+ event
  done; the midterm event now names defense and equity. Events added: OPEC+ 29 Nov, Brent trigger watch (30 Nov),
  FY27 stopgap 11 Dec (watch), new Congress 3 Jan 2027.
- **2026-11-04 (supply):** small update, `--changed no` (paths kept; Q4-26 spot stubs re-marked; DOF takes the
  AHTS stub at its Q3 run on 12 Nov). Two recalibration triggers fired: full update due after the full rig
  update. Seabreeze October done; Equinor AHTS award moved to ~20 Nov (bids were due 3 Nov); Tidewater fixed to
  9 Nov; added Petrobras PSV proposals 17 Nov and Seabreeze November (~4 Dec).
- **2026-11-04 (hy-issuers):** Heimdal October reports read, `--changed yes` (Borr to Watch; HX SSSN to
  Stressed; HH net 2027 Base vs paths −0.15 → −0.50). Heimdal October event done. Flags: HY BBB stale trigger
  (October Nordic spread 490 bp, +60 bp); the October report shows the box yield (HH 8.78%) separately from the
  NOK yield (9.60%), which reopens the funds' yield-basis question. Events: Heimdal November reports (~4 Dec);
  hy-issuers added to the FF/Sissener October reports event.
- **2026-11-04 (rig, entered 5 Nov):** small update on Q3 fleet status (Transocean, Valaris, Noble, Seadrill) and
  Westwood September, `--changed yes`: recalibration trigger on UDW drillships; drillship Base 2027 400 → 420,
  Bull 430 → 450; other rows kept. Westwood Sep and 2 Nov events done (Transocean already done by the daily run);
  the early-Nov Q3 event stays open for borr; added Westwood October dashboard (~27 Nov). (These lines were missed
  on 4 Nov because a failed event-done stopped the script.)
- **2026-11-05 (review-ai-debt, ai):** new static document `docs/review-ai-debt-and-market-power.md` (evaluation of
  debt-funded AI expansion, data-centre multiples and market power; Mode D: Documents row only, no inputs, read by no
  document). Event added for ai: Meta Q4 report and first 2027 capex figure (~28 Jan 2027). `ai` recorded as of
  2026-11-05, `--changed no`: no path, scenario or verdict other documents read moved; the AI baseline got a second
  5 Nov note, a credit-by-tier signpost row and re-read signposts (neocloud funding and capex ÷ OCF with debt share
  crossed; Oracle credit row extended). The `record` command also moved the ai Inputs dates for mu, amzn, nvda, msft,
  googl, skh and smsn to their latest; they were restored by hand to the dates actually read (1 Nov and earlier),
  because the review did not re-read those analyses' 2–4 Nov changes. Lint: structure none, B none; C hints are the
  three older portfolio rows (dof, kog, hafnia), unrelated to this change, left.
- **2026-11-05 (ai, method change):** on the user's go-ahead the four method additions from `docs/review-ai-debt-and-market-power.md`
  were applied to `ai-market-bbb` (revision 2026-11-01.1 → **2026-11-05.1**): tiers for the E layer, credit by tier in
  K3, an independent per-company K1 build and payback coverage in Step 3; new `references/credit_tests.py` and
  `payback.py`. The baseline got the standing outputs (K1 company build, K3 credit row, payback coverage, tier tables);
  no value moved. `ai` recorded with `--rev 2026-11-05.1 --changed no --skip-inputs mu,amzn,nvda,tsm,msft,googl,skh,smsn`
  so the company-analysis input dates stay at what was read. No other skill or CLAUDE.md line changed.
- **2026-11-06 (ai, revert):** on the user's instruction ("not the qualification grade to be expected") the
  2026-11-05.1 method additions are reverted: `ai-market-bbb` → **2026-11-06.1** (text again 2026-11-01.1's;
  `references/credit_tests.py` and `payback.py` removed). `docs/ai-market-bbb.md`: second 5 Nov note, K1 company
  build, K3 credit-by-tier row, payback coverage, tier tables and the credit-by-tier signpost row removed; signposts
  back to the first 5 Nov reading (neocloud funding and capex ÷ OCF: first leg only). `ai` rev column set to
  2026-11-06.1; no value moved, so no record and no cascade. The review document stays as a static record, marked
  not adopted; the Meta Q4 event kept (a genuine K1 read-out), its review reference dropped.
- **2026-11-06 (mu, tsm, nvda, entered 6 Nov):** re-marks on the 5 Nov sell-off close (SOX −10 to −12% on fears that
  the Democratic sweep slows the data-centre build; AI BBB 5 Nov: a price event). mu v3 fails → clears (18.3%,
  +14.5%); tsm v1.1 light update fails → clears narrowly (13.7%, +4.8%; also read ai Updates 2–6, nvda, equity);
  nvda v1.2 clears by more (17.9%, +16.7%). All `--changed yes` (Base IRR and verdicts that dnbtek, global-index and
  the AI company check read moved), stale after 17 Nov (NVIDIA Q3). Event added: TSMC October revenue (~10 Nov).
- **2026-11-06 (equity):** Update 2, full update on the 5 Nov closes, `--changed yes`, stale 6 Dec. World Base
  5.2% → 6.6%, Oslo 2.5% → 2.6%; triggers moved with the HY reference (0.254); none crossed, World 1.6% above its
  pre-alert. New loop inputs amzn and mu (company blocks). Midterm event: equity read, defense left. Events: equity
  added to Norges Bank MPR 4/26 (17 Dec); MSCI November month-end (30 Nov) added.
- **2026-11-06 (dnbtek):** re-run on the 4 Nov NAV (5 Nov not yet published; 5 Nov estimate shown beside it),
  `--changed yes` (E / R, trigger NAV, Bear 2027 and the Sissener row moved), stale 17 Nov, skip global-index and
  portfolio. Base 8.6%, margin −8.9%, fails; E / R trigger now 6,399, below P_k 6,721. Edge texts: dnbtek→hy now
  supplies the HY reference, dnbtek→hy-funds only Sissener R. Events added: 5 Nov NAV (~7 Nov), October report (~15 Nov).
- **2026-11-06 (kospi):** version 1.8, price re-mark on the 6 Nov Seoul close, `--changed yes`, stale 17 Nov, skip
  hy-funds (on hold). Paths and blocks unchanged; margin +11% → +25%. Edge texts: the HY reference moves from
  kospi→hy-funds to kospi→hy. kospi added to the state-siting signpost events (ERCOT 10 Dec, governors, Texas Legislature).
- **2026-11-06 (dof):** news note on the Skandi Olinda extension (user link), `--changed no`, stale-after kept at
  11 Nov (Q3 12 Nov), inputs skipped (not re-read). Already inside every scenario; the rate is undisclosed. Supply BBB
  takes it as company backlog in its next update; no row moves.
- **2026-11-06 (hy-funds):** short update for Sissener on its October report (user), `--changed yes`, stale 10 Nov.
  The other four funds are not rerun; their 31 Oct E / R is restated against the new reference 0.254, and Heimdal
  Høyrente N falls to 94% (Marginal band). hy-issuers needs the Hofseth re-mark (~72) and an Intrum 2028 row
  (Sissener holds ~2%). October-reports event narrowed to Fondsfinans; Sissener November report (~8 Dec) added.
- **2026-11-06 (hy-funds, correction):** the user supplied Sissener's Norwegian NOK-R October report (F32): October
  +0.19% (derived ~+0.1%) and Intrum 2028 at 1.7% (~2%). Sissener E / R 0.333 → 0.343 (135% of 0.254); still
  Attractive. No date or link change.
- **2026-11-07 (holds, user):** HOLD prefixes in the notes: rig, shipping, supply and the Oslo companies (dof, sed,
  odl, scatec, capt, hafnia, dnb, stb) and shb until Wed 11 Nov; defense, rhm and kog until lifted; borr only on
  request (its value is the credit read in hy-issuers).
- **2026-11-07 (trigger rule, update-chain 2026-11-07.1):** new Documents column `affects` (after `last change`).
  Set by hand for the unread changes: hy → hy-issuers, global-index, portfolio (spread path and the HY reference;
  NIBOR path unchanged, so not the companies); equity → global-index, portfolio (World return; Oslo exit references
  and the NOK relative path barely moved); ai (7 Nov prices only), mu, nvda, tsm (price re-marks) → none; hy-funds,
  dnbtek → portfolio; all others `all`. Backup of the register before the change in the session scratchpad.
- **2026-11-08 (capt):** news note on the Amor 15-month TC (user paste), `--changed no`, inputs skipped (on hold to
  11 Nov; not re-read). ~+$14m in Base, verdict unchanged. Events: the TC (done) and a shipping period-market
  data point (watch).
- **2026-11-09 (dof):** news note on the Skandi Mariner option (user paste), `--changed no`, inputs skipped (on hold to
  11 Nov; not re-read), stale-after kept at 11 Nov. Event added (done).
- **2026-11-09 (portfolio retired):** the user deleted `docs/portfolio-overview.md` and does not keep a portfolio
  document. Its Documents, Inputs and Not links rows are removed, and `portfolio` is taken out of the `affects` lists.
- **2026-11-09 (capt):** on hold, only on request (user; position sold). No full update is planned at Q3 (30 Nov).
- **2026-11-09 (hy-issuers, hy-funds):** Fondsfinans' October report (user link). hy-issuers short update (`--affects hy-funds`,
  stale 18 Nov), then the full hy-funds re-run (`--affects none`: kospi, global-index and mu read only the market reference, now
  from hy; dnbtek reads Sissener, unmoved; stale 5 Dec). Events: Fondsfinans October reports and the Hofseth covenant step done
  (first test 31 Dec); Fondsfinans November holdings and the Cegal repayment added (watch).
- **2026-11-09 (hy-funds, Arctic):** Arctic Return L rerun on its October report and the 5 Nov HY BBB (user), `--affects none`.
  E / R 0.119 → 0.109; step-ups shift slightly, no graded fund or verdict moves.
- **2026-11-10 (dof, dnb):** news notes (user), both `--changed no`, inputs skipped (on hold to 11 Nov). Events: PLSV results (done),
  DNB Capital Markets Day (done), a supply PLSV data point (watch), and two NVIDIA watch items (probe; export controls).
- **2026-11-10 (iaf-valuation 2026-11-10.1):** output layout rules (user, after the NVIDIA report structure review). Every
  iaf document now shows the newer revision in list 6; that triggers no run. The NVIDIA Q3 event names the restructure.
- **2026-11-11 (nvda):** v1.3 short update (user, before 16:00), `--changed no`, stale 17 Nov. Base kept; China and customer
  financing answered in the Summary. Events: House briefing and Trump–Xi (18 Nov, watch), Senate Banking (Jan), Supermicro trial (Mar).
  tsm note corrected to v1.2 (the daily run recorded the dates but kept the v1.1 text).
- **2026-11-11 (oil):** full update (user ran the due list), `--changed yes --affects none` (Base Brent 2027 −4.5%, below the
  15% recalibration trigger; every reader checked, none near 1 pp or a verdict flip), stale 30 Nov. F27 trigger event done (fired
  4 Nov); IEA OMR, re-armed front trigger, Russian jet ban end and STEO added (watch).
- **2026-11-11 (hy, hy-issuers):** hy kept unchanged (`--changed no`; Taptravel, CPI, Riksbank minutes, oil 84 checked). hy-issuers:
  the Taptravel outcome added by hand (not held; `--changed no`). Events: Taptravel and CPI done; the Riksbank minutes stay open
  for shb only; November CPI (watch) and the Taptravel longstop added.
- **2026-11-11 (ai):** kept unchanged (`--changed no`), stale 17 Nov. CoreWeave event done; CoreWeave Q4 (~25 Feb) added.
  Open checkpoint 10 in the AI BBB: H1 assumes the neoclouds and labs NVIDIA helps fund stay funded (a method question for the user).
- **2026-11-11 (review-ai-h1):** new static review of AI BBB checkpoint 10 (user asked for a proper evaluation); no inputs,
  no readers. Nothing applied to the AI BBB or its skill until the user decides.
- **2026-11-11 (ai, Option A+):** applied on the user's go-ahead ("I trust the evaluation"): skill 2026-11-11.1, H1 note,
  widened signpost, checkpoint 10 closed. `--changed no`. A separate evaluation of K1 sustainability is running (user).
- **2026-11-11 (review-ai-k1):** new static review of K1 sustainability (user); no inputs, no readers. Nothing applied.
- **2026-11-11 (dof hold):** the user wants Supply BBB considered after DOF's Q3 (12 Nov) and before the DOF update, so dof is held
  until that check (the daily run would otherwise update dof first). Odfjell link of 11 Nov is an old release (Dec 2023 / Jan
  2024; Nordkapp to end-2026), superseded by the Jul 2026 extension to end-2028 already in odl: no change.
- **2026-11-11 (holds ended):** the 7 Nov holds to Wed 11 Nov are removed (10 rows: rig, shipping, supply and the Oslo names,
  shb). Still held: defense, rhm, kog (until lifted), borr and capt (on request), dof (supply check first).
- **2026-11-11 (ai, Option D):** re-run under skill 2026-11-11.2 (user: "Yes, apply D"), `--changed yes --affects nvda, msft,
  googl, amzn, dnbtek, global-index, equity`. The agent marked msft and googl urgent on a ±5% band; the iaf bands are ±2%, and
  both stay below −2% on the upper bound (−4.4% / −4.7%), so no verdict can flip and neither is marked urgent. tsm and the memory
  readers are not affected (H3, H2 kept). review-ai-k1 marked adopted. Events: GPU rental indices (watch), January roll-forward.
- **2026-11-12 (supply skill 2026-11-12.1):** Paratus not tracked (user: overhead, narrow segment); its company note in the
  skill is replaced by a market-data-only line. If a second covered owner is needed, Solstad Offshore (SOFF) is preferred, then
  Subsea 7 (SUBC). No register row changes (plsv already static since 25 Oct).
- **2026-11-12 (rig):** full update (user), `--changed yes --affects none` (only Bull 2027, the stub and secondary ranges moved;
  every reader checked), stale 12 Dec. SED Q3 event now also names rig; Westwood dashboard and the Hakuryu-5 FID added (watch).
  Noted for hy: its Oil Service text still quotes the drillship Bear as 400 (380 since 10 Oct); text only.
- **2026-11-12 (supply):** full update on rig 12 Nov (user), `--changed yes --affects none` (NS PSV spot Base 2027 +12%, PLSV Bear
  and Bull mid-cycle only; DOF's Base rows unchanged), stale 12 Dec. Tidewater Q3 and the PLSV data point done; DOF Q3 event now
  dof only; PLSV signatures (watch) and Tidewater Q4 added. The agent ran one read-only git command at its start (it failed, nothing
  changed); reported to the user.
- **2026-11-12 (dof):** hold lifted after the supply check; full update after Q3 in the new iaf layout, `--changed yes --affects none`
  (no readers), stale 12 Dec. Verdict fails → marginal. The 10 Nov "possible ~$60m upside" note is refuted: the round's rates are
  Petrobras totals, DOF's own backlog figures give a flat basis. DOF Q3 event done; dividend ex 20 Nov (watch), Q4 18 Feb and
  annual report 7 Apr 2027 added.
- **2026-11-12 (shb hold):** user: wait with Handelsbanken to its quarter report. HOLD until 3 Feb 2027 (year-end report); the
  Riksbank decision and minutes events are marked done here and are read at that run.
- **2026-11-12 (iaf-valuation 2026-11-12.1):** three rules from the DOF run (user): awarded-not-signed contracts at the awarded
  rate in every scenario; a rate-basis check for JV and charter-plus-services rates; model scripts kept in
  references/models/<id>/ (DOF and NVIDIA v1.3 copied; DOF reproduces 11.8% / P_k 127.9). Method only; list 6 shows it.
- **2026-11-12 (lean documents):** the user adopted lean documents. CLAUDE.md rule; update-chain 2026-11-12.1; lint part D (size
  budget); this change log moved here from the register (register 738 → 437 lines). Documents are compacted at their own next run;
  the AI BBB is compacted now (agent).
- **2026-11-12 (nvda):** v1.5 news update after Huang's resignation (user), `--changed yes --affects ai, equity, global-index, dnbtek`
  (no verdict flips), stale 17 Nov. Board-decision event done; 13F, Anthropic pricing, NDAA and permanent-CEO events added. The
  agent ran one read-only `git config` by mistake (no change); a v1.4 re-mark of 08:22 came from the daily run.
- **2026-11-12 (log folder):** docs/archive/ is git-ignored (**/Archive/ in the root .gitignore), so the register log moved to
  docs/log/register-log.md to stay versioned; references updated (CLAUDE.md, update-chain, memory).
- **2026-11-12 (ai, compaction):** AI BBB compacted to the lean rules (3,228 → 763 lines, Interface section first), `--changed no`.
  2,458 interface numbers checked (38 removed, all superseded); every script reproduces the figures. Old version in git.
- **2026-11-13 (events, duplicates):** two duplicate events set to `dropped`: the DOF $0.40 ex-dividend `watch` row (the
  `open` row stays) and the Westwood October dashboard `open` row (the `watch` row with the MCU/backlog re-run test stays).
  The two Anthropic IPO rows are not duplicates (different documents and status) and stay.
- **2026-11-13 (odl):** v2.1 ex-dividend re-mark, compacted 721 → 450 lines; Base IRR 8.1% → 9.0%, hurdle NOK 95.5 vs NOK 102.80, fails. `--changed yes --affects none`; event "ODL Q3 dividend ... goes ex" done.
- **2026-11-13 (shipping):** update run; stub and "now" asset values re-marked, paths unchanged. `--changed yes --affects none`. Events: port-fee deadline and Amor watch done; Trump–Xi gets shipping; added Hafnia Q3 deck (watch), Frontline Q3 (watch), port-fee suspensions end 10 Jan 2027 (open). capt Inputs row: Suezmax added (header uses VLCC / Suezmax / Aframax-LR2).
- **2026-11-13 (oil, compaction):** Oil BBB compacted to the lean rules (703 → 392 lines, Interface section first), `--changed no` (as of kept at 11 Nov). 1,815 numbers checked against the pre-compaction copy, none new; tables compared row by row. One wording fix in the original (2029 HO open interest: F29 81 lots as well as Z29).
- **2026-11-13 (anthropic, new document, Mode D):** Documents row (company, stale after 19 Nov for the final price). Inputs: ai, equity, hy (main). Readers: amzn, googl, msft, nvda (main: stake / placement / Azure commitment, not yet read), ai (loop: company check). Not links: anthropic → amzn, googl, nvda, msft (cross-checks only); tsm, mu (placement stakes immaterial). Events: anthropic added to the 18 Nov IPO pricing row; new rows for the lock-up releases (15 Dec), liquidity covenant (31 Dec), FY26 results (~Mar 2027, open), day-180 lock-up (17 May 2027).
- **2026-11-13 (rig, compaction):** Rig BBB compacted to the lean rules (1,143 → 634 lines, Interface section first), `--changed no` (as of kept at 12 Nov). 178 Interface numbers and 164 rate/MCU cells checked against the pre-compaction copy, 0 errors. Fixed in the original: GreatWhite fixture ~430 → ~432 (as used in the body), Norge current contract per the 2 Nov fleet status ( / ), Seadrill backlog ,813m (10-Q). Open for the next run: NCS HE leading-edge sample says n = 8 but names 7 (Endurance 402 escalated vs 399 as signed).
- **2026-11-13 (news, nvda):** WSJ story (Finansavisen / BusinessToday 13 Nov): Huang's August meeting, Kress cut the OpenAI backstop by half, guarantee framework, deals paused, Caprez-led credit support. Mode C verdict: already in nvda v1.5 (inventory, Base excludes cross-funding, sensitivity (a), Bear) and the AI BBB signposts; no update now. Check items added to the 17 Nov NVIDIA Q3 event.
- **2026-11-13 (supply, compaction):** Supply BBB compacted to the lean rules (985 → 715 lines, Interface section first), `--changed no` (as of kept at 12 Nov). 493 Interface number tokens and 10 tables (85 rows) checked against the pre-compaction copy, 0 value differences. Fixed in the original: large-PSV spot utilisation Sep 2026 = 80% (restated 4 Nov) in the appendix list as well.
- **2026-11-13 (nvda, ai, user):** vendor-financing cascade (user's argument: funding cannot stop without breaking customers, so it compounds). NVIDIA Q3 event (17 Nov) now asks for a cascade stress test next to Base and Bear; new open AI BBB event (17 Nov) to add the signpost "Funded-customer credit stress".
- **2026-11-13 (hy, compaction):** HY BBB compacted to the lean rules (1,345 → 767 lines, Interface section first), `--changed no` (as of kept at 11 Nov; inputs not marked read). 2,938 numbers checked against the pre-compaction copy; one derived value added to the Interface: Base NIBOR window 4.38% (= (0.24 × 4.80 + 4.79 + 4.39 + 3.86) / 3.24, the value readers already used). Contradictions resolved to the latest current value: market-path check (10 Nov), 2027 Brent strip 81.2, DNB Carnegie Oct spread (+50 bp), sector risk premia (table values).
- **2026-11-13 (equity, compaction):** Equity BBB compacted to the lean rules (1,069 → 775 lines, Interface section first), `--changed no` (as of kept at 6 Nov; inputs not marked read). 482 Interface numbers and 43 row groups checked against the pre-compaction copy, 0 mismatches. Open for the next run: World Bull exit multiple 18.5 (exit reference) vs 18.6 (2029 value multiple) in the same run; World top-10 weight 26.6% (MSCI 30 Oct) vs 26.77% (URTH 4 Nov).
- **2026-11-13 (equity ← global-index removed):** the loop row covered only the AI-split flags of the 17 Oct World rebuild; the compacted equity document no longer names global-index (lint C), so the row is removed (header wins).
- **2026-11-13 (nvda, ai, user):** price leg added to the cascade test (funded marginal buyers set the clearing price; stop → surplus → lower price on all sales, used-GPU overhang, excess-purchase charges; gross margin tested below the Bear's 68–72%). AI signpost event: read with the GPU rental indices (stale since 1 Sep) and add used-GPU resale prices.
- **2026-11-13 (nvda):** v1.6 (user): cascade stress test beside Base and Bear (−20.8% at exit 13, P_k $61.7; price and margin the worst step) and re-mark at $166.19 (Base 17.8% → 17.7%, clears); compacted 655 → 440. `--changed yes --affects none` (earlier names kept by the script). 17 Nov Q3 event now asks to refresh the cascade.
- **2026-11-16 (ai):** news note, `--changed no`: Samsung and SK hynix Q3 business reports (both filed 16 Nov) read against the memory rows (no floor level; H2 Base kept); new signpost "Funded-customer credit stress" (touched: CoreWeave ~15%, CDS > 1,000 bp; no event); GPU rental/resale Bull-side (B200 $6.87). Events added: NVIDIA 10-Q (~25 Nov, watch), Silicon Data month-end (~1 Dec, watch). Samsung event stays open until smsn and kospi have run.
- **2026-11-16 (supply):** small update on sector news (user): AHTS rule applied early, NS AHTS spot Base 2027 £75k → £60k, stub 66 → 43. `--changed yes --affects dof` (dof not urgent: AHTS spot pool 1.5 vessel-years in 2027, ~$7m EBITDA). Above the recalibration trigger: dof held for the user's go-ahead (stop-and-ask rule). Events: 4 Dec Seabreeze row updated; December Seabreeze (~6 Jan) added.
- **2026-11-16 (smsn):** v3 after the Q3 quarterly report (DART, filed 16 Nov; no LTA prices or floors): common KRW 196,800 Base 23.3% → 34.2% (P_k 327,423, clears), preference 36.6%; mostly price (−15% since 29 Oct) and the consensus refresh; compacted 1,006 → 447. `--changed yes --affects none` (kospi ~+0.9 pp from the consensus refresh, under the 1 pp test). Events: Investor Forum 18 Nov (watch) added; Q4 report row corrected to ~27 Jan, return KRW 55–75tn.
- **2026-11-16 (dof):** upstream update (Supply BBB AHTS rule) and re-mark at NOK 127.10 (13 Nov close): Base 11.8% → 12.3%, P_k NOK 127.8, margin +0.6%, marginal (AHTS effect −$6.8m 2027 EBITDA, −0.07 pp); compacted 824 → 449. `--changed yes --affects none`. dof added to the 4 Dec Seabreeze event.
- **2026-11-16 (dnbtek):** v8 on the October factsheet (30 Oct holdings) and the changed ai, amzn, nvda, smsn: NAV 7,603.41 (12 Nov), Base 8.6% → 9.1%, P_k 7,029, margin −7.6%, fails; E / R 0.126; compacted 794 → 445. `--changed yes --affects kospi` (comparison row; no flip). October report event done; November factsheet (~7 Dec) added.
- **2026-11-16 (skh):** v3 after the Q3 business report (6-K, 16 Nov): Seoul KRW 1,120,000 Base 21.1% → 44.0% (P_k 2,145,028, clears); ADR marginal → clears (28.8%); mostly price (−25%) and consensus (+15%); report items +1.5% (44.4tn long-term debt investments counted as cash; tax owed 27.6tn); compacted 921 → 448. `--changed yes --affects kospi,ai` (dnbtek trimmed: ~+0.4 pp, no flip). Events: Q3 ex-dividend 27 Nov and Solidigm ~29 Nov (watch); business-report event done.
- **2026-11-16 (kospi):** v1.9 on Samsung v3, SK hynix v3 and DNB Teknologi v8: IQQK EUR 91.6 Base 20.8% → 23.3%, margin +31.9%, clears; capped Bear −6.8%; compacted 836 → 380. `--changed yes --affects none` (no readers). Samsung Q3 report event done (filed 16 Nov; no LTA prices or floors). MSCI review row corrected to 30 Nov (effective).
- **2026-11-18 (nvda):** v1.7 after Q3 FY27 (17 Nov; revenue $115.8bn, Q4 guide $130bn, GM guide 71–72%, commitments $390bn): at $155.46 (17 Nov close, pre-report) Base 17.7% → 20.7%, P_k $193.0, margin +24.2%, clears; cascade −20.8% → −15.2%; 440 lines. `--changed yes --affects ai` (EPS path unchanged; skh/smsn/tsm read the commitments as a signpost via the AI rebuild). Q3 and BIS-rule (issued 16 Nov) events done; Q4 report (~24 Feb) and Hugging Face closing added; 10-Q watch widened. Petrobras PSV and SED Q3 rows annotated (not out by 08:00).
- **2026-11-18 (hafnia):** v8 after Q3 (18 Nov): at NOK 90.00 / USD/NOK 9.624 (17 Nov close) Base −0.5% → 7.4%, P_k NOK 81.6, margin −9.4%, fails; Bear −11.0%, Bull 31.0%; TORM stake distributed as special dividend (cash fallback gives P_k 81.7); compacted 609 → 448. `--changed yes --affects none`. Q3 report, TORM ex-dividend and deck events done (MR2 orderbook outcome noted for shipping); dividend-form decision (25 Nov, watch) and Q4 report (~26 Feb) added.
- **2026-11-18 (ai event):** the 17 Nov event "add a signpost Funded-customer credit stress" set done: the signpost was added in the 16 Nov ai note (ee7cc8f).
- **2026-11-20 (anthropic):** v1.1 re-mark on the 424B4 ($83, above the $70–78 range; 956.35m new + 23.65m secondary, option 147.0m) and the $97.17 first close: Base 3.8% → −4.6%, P_k $58.9, margin −39.4%, fails (at $83: 0.3%, −29.0%). `--changed yes --affects amzn` (stake $338.6bn at market vs $238.7bn carried, ~+0.9 pp); googl, msft kept from the earlier change; nvda, ai not material. NVIDIA-stake pricing watch event done; added closing 8-K (~25 Nov), quiet-period end (~14 Dec), one-year lock-up (18 Nov 2027).
- **2026-11-20 (amzn):** v2.1 re-mark at $257.37 (19 Nov) with the Anthropic stake at market ($338.6bn pre-tax, Anthropic v1.1): Base 5.2% → 7.7%, P_k $227.8, margin −11.5%, fails; compacted 898 → 414. `--changed yes --affects none` (dnbtek ~+0.04 pp, equity and ai rows unmoved); equity not re-read. amzn added to the Anthropic closing 8-K and lock-up events.
- **2026-11-20 (googl):** v2.2 re-mark at $272.66 (19 Nov) with the Anthropic stake at market (1,775.0m shares, $172.5bn pre-tax; $10bn placement out of cash) and HY BBB 18 Nov: Base 9.1% → 10.9%, P_k $264.5, margin −3.0%, fails (marginal band from $269.9); compacted 1,101 → 423. `--changed yes --affects none` (block V_T and EPS within the minimum change; the move is mostly price). Added the 7 Dec ex-dividend.
- **2026-11-20 (msft):** v3.2 re-mark at $498.30 (19 Nov close, ex-dividend day), Anthropic v1.1 (12.05m placement shares) and HY BBB 18 Nov: Base 9.6% → 11.9%, P_k $496.9, margin −0.3%, **fails → marginal (flipped, price only)**; compacted 831 → 430. `--changed yes --affects none` (block V_T and EPS within the minimum change). Ex-dividend and Anthropic IPO pricing events done (all four company runs dealt with the pricing; ai keeps its other causes). Added AGM 8 Dec and dividend declaration ~15 Dec.
- **2026-11-21 (weekly run, events):** eight passed `watch` events closed `done` with outcomes in the row (IEA OMR 13 Nov: 2027 demand +2.0 mb/d unchanged, below the 0.5 mb/d trigger; NVIDIA probe, export rule, 13F, House briefing; Trump–Xi; DNB Teknologi 5 Nov NAV; Samsung Investor Forum, no readout). None surprised, so none set to `open`. Lint A: none.
- **2026-11-21 (supply):** small update on news (Equinor AHTS tender: no award; Subsea7 Q3 read): kept unchanged. `--changed no`, stale after 12 Dec. Events: Equinor tender checkpoint and Subsea7 Q3 done; added the 31 Jan 2027 AHTS reversal deadline and Subsea7 Q4 (~26 Feb 2027). A user-request row (skh, smsn re-mark at the 23 Nov Seoul close) was already in the working copy from another session and is committed with this change.
- **2026-11-21 (dof):** ex-dividend re-mark at NOK 124.00 (20 Nov) / USD/NOK 9.750 on the unchanged Supply BBB rows: Base 12.8% → 13.1%, P_k NOK 127.4, margin +2.7%, **marginal → clears (flipped)**. `--changed yes --affects none` (no document reads dof). Events: DOF ex-dividend done; A.P. Møller Maritime buying 19–20 Nov added (done, signal).
- **2026-11-21 (global-index):** v7 at NAV 835.76 (19 Nov), DNB Global Indeks A only: Base 4.58% → 6.66%, P_k 723, margin −13.5%, fails (not flipped); E / R 0.081; compacted 808 → 405. `--changed yes --affects none` (kospi and dnbtek use it as a comparison row; ranking unchanged). Inputs added: global-index ← amzn, mu (main, company blocks CA, CU). Event added: 20 Nov NAV (~23 Nov, watch). Documents notes of supply, dof and global-index rewritten to the current state.
- **2026-11-23 (daily news, events):** no document updated (no report in the 20–23 Nov window; weekend news moves no value read). Events added: Borr Prospector 5 insurance due 24 Nov (hy-issuers, borr; watch); Korea market support from 24 Nov (kospi, skh, smsn; watch); Amazon–Decart (~27 Nov; amzn; watch); BIS foundry-rule pause with the 21 Dec in-transit end (tsm, smsn; watch). Heimdal 4 Dec event line extended with the ~21 Nov forum yields (HH N 10.33%, HH+ 10.91%). Lint part A: none.
- **2026-11-23 (nvda):** v2.1 on the news (Huang reinstated by the board 22–23 Nov, 8-K): re-mark at $167.01 (23 Nov 10:17 ET, +33%): Base 20.7% → 9.4%, P_k $156.1 unchanged, margin −6.6%, **clears → fails (price only)**; Huang-regime funding case ($100bn a year: 7.7%); cascade −19.1%. `--changed no --affects none`. Events: permanent-CEO event done; 10-Q carries the Huang-regime test; foreign-intelligence conclusion (~24 Feb, watch) added. Overview row updated.
- **2026-11-23 (review-nvda-comp):** new static review `docs/review-nvda-competition.md` (user question: NVIDIA against custom silicon and AMD for LLMs). No inputs, no readers; no events. Nothing applied: a competition sensitivity in nvda was declined for now (user).
- **2026-11-24 (daily news, events):** no document updated (no report in the 23–24 Nov window; news is price-driven or already in the documents). Events: Korea market support (24 Nov) done with outcome (KOSPI +7%); Amazon–Decart done (announced 23 Nov, terms not disclosed); new watch ~1 Dec: Huang's Senate Banking testimony, NVIDIA GTC, NVDA ex-dividend 2 Dec (nvda, ai); the NVIDIA 10-Q watch row now also carries the Megaspeed and Alibaba Apex Entity List additions. Lint A none.
- **2026-11-25 (dof):** news update and re-mark on the Skandi Forza sale (24 Nov) at NOK 126.00 / USD/NOK 9.792: Base 13.1% → 12.6%, P_k NOK 127.8, margin +1.4%, **clears → marginal** (price −0.69 pp, krone +0.19 pp, Forza −0.09 pp). `--changed yes --affects none` (no downstream reads the verdict; supply reads DOF as a check, no CSV value point since the price was not disclosed). Forza event done; event added: Forza delivery (Q4, ~31 Dec, watch).
- **2026-12-02 (daily news, events):** no document updated (no company report in the 30 Nov–2 Dec window; news is price-driven, a sector signpost in line with the baselines, or read at runs already due: nvda 10-Q ~4 Dec, hy-funds with the November reports ~4 Dec). Events done with outcomes: November DRAM/NAND print (DRAM +1.8%, NAND −8%; in line with the AI BBB turn call), Transocean–Valaris closed 1 Dec (68 units), Booster 1 Dec standstill (superseded by 28 Dec), Huang House interview 1 Dec, Senate hearing "next week" row. Added: Huang Senate Banking 3 Dec with the DOJ-subpoena and Megaspeed items (nvda, ai; watch), FOMC 9 Dec (equity, ai, hy; watch), Anthropic index decisions ~11 Dec (anthropic; watch); SED ex-date row carries NOK 0.32. Overview closes refreshed to 1–2 Dec. Lint A: none; C hint hy ← equity is the 29 Nov loop link (hy names it at its next run).
- **2026-12-03 (daily news, events):** no document updated (no company report in the 2–3 Dec window; NVIDIA's news is read at its 10-Q run due 4 Dec, 10-Q not on EDGAR at 08:00; no new fund-house forum post). The NVIDIA 10-Q run event now also names the S&P CreditWatch (25 Nov), the stalled $3.1bn Zankore loan with an NVIDIA backstop, Huang's unexplained share-count drop and DayOne–Megaspeed. Added: Lutnick public Senate hearing 17 Dec (watch; nvda, ai), S&P CreditWatch resolution ~23 Feb 2027 (watch; nvda).
- **3 Dec 2026 — new document `solstad`** (Mode D): Documents row; Inputs supply, equity, hy (main); Not links oil and rig (through Supply), supply ← solstad (named only, data via "For other modules"); search of docs/ found Solstad only in supply and the register; events: Q4 11 Feb 2027 (made firm, solstad added), buyback and Maximus class renewal Jan 2027, Normand Superior off contract Feb 2027, Maximus delivery and financing Oct 2027, SOMA debt maturity 16 Jan 2029. Lint run.
- **2026-12-03 (msft):** v3.4 on the user's files (Microsoft FY26 Q4 and FY27 Q1 call transcripts, Q2 outlook slides, 10-Q) and the 2 Dec close $476.54: Base 12.9% → 13.8%, P_k $499.9, +4.9%, clears; pre-IPO Anthropic holding ~97m shares `[A]` added; finance-lease basis resolved. `--changed yes --affects none`. Events: Barclays and Wells Fargo conferences (9 Dec, watch) added, AGM time; Q2 FY27 report row carries the Anthropic one-off. Overview row updated.
- **2026-12-03 (var, wording):** user question on the COP deal and dividend capacity: the deal's cost restated in hurdle terms (NOK 1.7 a share, 3.9% of the price; the 6.7 pp IRR is inflated by the negative IRR). Sustaining margin \.4/boe cross-checked against Q3-26 actuals (\.4/boe at \.7 realised, −22% of each \$ of price). No value changed; `--changed no`.
- **2026-12-04 (proposal-method-change, new static document, Mode D):** proposal on how the method is changed (user request); static row added; no inputs, no readers, no events. Nothing in it is applied.
