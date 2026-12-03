# Weekly update

The running report of the update chain (`update-chain` skill): the weekly run on Saturdays (Mode E)
and the daily company news search on weekdays (Mode F). Newest entry first. The bookkeeping is in
`docs/update-register.md`; the numbers are in the documents themselves.

## Daily news — Thursday 3 Dec 2026

**Updated:** none (no report). NVIDIA's news goes into its 10-Q run (10-Q due 4 Dec, not on EDGAR at 08:00).
- NVIDIA (nvda): $3.1bn Zankore chip loan with an NVIDIA compute backstop stalls in syndication; S&P CreditWatch negative on the AA rating (since 25 Nov) `[E]`.
- NVIDIA (nvda): Huang's direct holdings 345,748 shares lower on the 2 Dec Form 3, unexplained `[F]`; Lutnick public Senate hearing 17 Dec `[E]`.
- NVIDIA (nvda) $151.72 is now below P_k $156.1: clears at close (+2.9%), price only. TSMC $370.61 back to marginal `[F]`.
**Minor:** Scatec +6.9% (no release found); SK hynix +3.6%, Samsung +2.8%; Alphabet −2.8%; Brent ~$92; Heimdal forum: no new post.
**Register:** NVIDIA 10-Q run brief extended; added Lutnick hearing 17 Dec, S&P CreditWatch resolution ~23 Feb.

## Daily news — Wednesday 2 Dec 2026

**Updated:** none (no report). NVIDIA news goes into its 10-Q run (~4 Dec); hy-funds runs with the November fund reports (~4 Dec).
- NVIDIA (nvda): 12-hour House interview; DOJ subpoenas NVIDIA as a witness; NYT: Megaspeed flagged in 2025, yet > $800m shipped via Malaysia; Senate hearing 3 Dec `[E]`. Marginal at $156.67.
- Memory (ai, skh, smsn): November DRAM contract +1.8%, NAND −8% (first fall in 23 months); in line with the AI BBB turn call `[F]`.
- Micron (mu) $731.58, +22% since 27 Nov (Korea's record chip exports, conference comments): fails at close, −13% `[E]`. TSMC $378 now fails narrowly (price only).
- Transocean closed Valaris on 1 Dec: 68 rigs (rig) `[F]`.
- Heimdal forum (hy-funds): Jøtul turned round, Foxway the largest 2026 contributor; CCC forced selling hit the market `[E]`.
**Minor:** Brent ~$95 (Hormuz attacks); Fed hike priced for 9 Dec; SED ex 7 Dec NOK 0.32; Amazon Ergo model; DOF NOK 143.
**Register:** done: memory print, Transocean–Valaris, Booster 1 Dec, Huang House; added: Huang Senate 3 Dec, FOMC 9 Dec, Anthropic index ~11 Dec.

## Daily news — Monday 30 Nov 2026 (run from the chat session; the scheduled run started late in parallel)

**Updated:** `hy-issuers` (018bdc3): Norse recovery 10 → 22 (pledged account, spares); HX SSSN Stressed → Vote/standstill (creditor talks = default, standstill to 15 Feb; PD 33 → 53%) · `stb` v2.0: 5.3 → 3.5%, fails · `dnb` v1.2: 7.0 → 6.3%, fails.
- Norse Atlantic ASA (parent) also bankrupt 30 Nov; Heimdal marks the bond ~30 (HH −0.13, HH+ −0.40 pp) [F/E].
- OPEC+ (29 Nov): targets kept, 2027 baselines deferred to 6 Jun; Brent ~88; no oil note [E].
- CAPT Q3 (on hold): all 13 newbuild options exercised, fleet 33 → 47; dividend NOK 3.50 [F].
- Shearwater Q3: backlog $755m, cash $79m, covenant headroom ~$45m; Stressed kept [F].
**Minor:** ODL Atlantic option exercised; KOSPI +6% (support fund); TrendForce sees DRAM gains fading 2027.
**Needs you:** HX's creditor deal (Q1 2027) can hit the SSSN Heimdal holds; the HX-at-YTM case (Unattractive) is now ~even. hy-funds re-runs with the November reports (~4 Dec).
**Register:** OPEC+ done; HX standstill 15 Feb, Potential Transaction Q1, Spitsbergen 15 Jun; Shearwater covenant 31 Dec; CAPT ex 9 Dec; OKEA EGM 21 Dec; OPEC+ 6 Jun.

## Weekly run — Saturday 28 Nov 2026 (market baselines only; run from the chat session)

**Scope (user, 27 Nov):** the seven market baselines in order — oil (with the TTF gas path), shipping, rig, supply, hy, equity, ai — and no company or fund analyses. The scheduled task did not start at 09:05; the user asked for the run in the chat session (~11:30). update-chain 2026-11-21.2.

**Check (28 Nov):** list 1 had supply (Petrobras 2027–31 plan passed), hy (SSB Q3 national accounts), dnb and stb (stale; not run, company). Oil (stale after 30 Nov; gas path event 29 Nov), shipping, rig, equity and ai are run on the user's request. Deferred: hy-funds, kospi (own updates 30 Nov). On hold: defense, borr, capt, kog, rhm, shb.

**Progress:**
- `oil` changed (d95751e): Brent Base 80 / 73 / 72, mid-cycle 70 kept; diesel crack 2027–28 64 / 48 → 58 / 41 (Russian runs halved; crack trigger fired); **TTF gas path added** (Base €64 / 37 / 28, mid-cycle 26). Affects shipping, var. Pre-OPEC+ (29 Nov): oil note Mon 30 Nov if 2027 supply moves > 0.5 mb/d or Brent front ≤ 77.2 / ≥ 104.5.
- `shipping` changed (e5a48da): Suezmax Base 2028–29 44 / 30 → 39 / 27 ($k; orderbook 215, trigger fired), Bull cut; products, VLCC and Aframax paths kept; stubs Aframax 210 → 245, LR2 170 → 190. Affects capt (on hold); Hafnia not material.
- `rig` changed, affects none (f66864d): every Base rate, mid-cycle and value kept; UDW drillship Base MCU 2027 91 → 93% (Westwood Oct 95%, backlog 159.3), Bull 2027 475 → 450; jackup "lower" call cut to 30%. Transocean–Valaris votes passed, closing ~1 Dec.
- `supply` kept unchanged (8937598): Petrobras PN 2027–31 (23 Nov; E&P ~$86bn, +12%; subsea lines +17%) confirms Base; COSL's 59 OSV orders (China), PLSV lot 5 (Safira ~$281k) and APMM's DOF buying assessed, no path moved. (Stopped once by the usage limit and resumed.)
- `hy` changed (9b8793d): NIBOR Base 2028–29 4.78 / 4.58 → 4.49 / 4.31 (NOK swaps −11 to −26 bp; trigger), 2027 4.79 kept; GDP kept (SSB Q3 mainland +0.1% q/q; watch call 2027 lower, 45%); spreads 490 bp, defaults 3.0 / 3.5 / 3.5% kept; HY window return 7.5 → 7.3%; E / R 0.254 kept. Affects equity, ai, hy-funds, dnb, stb. **Norse Atlantic Airways AS bankrupt; event of default on the parent's USD 30m convertible (27 Nov)** → hy-issuers / hy-funds event, not run today.
- `equity` changed (76bd45f): World Base 8.2 → 6.3% (rally; URTH 197.66, pre-alert no longer crossed; E / R 0.065); Oslo 4.0 → 2.1% — **oil/gas energy split adopted** (gas 28.5% of the energy block; −1.8 pp), skill bumped to 2026-11-28.1; Oslo exit P/B 1.78 → 1.71; NOK path kept. Affects ai, dnb, stb. (Stalled once and stopped once by the usage limit; resumed.)
- `ai` changed (d6a448b): H1 compute 2027 up applied (EPS .92 → .97, revenue $730bn → 770bn; three families); K1 capex, H2 memory, H3 foundry and the rest kept; layer baskets at the 27 Nov close: all six 12.7 → 10.4%. Affects nvda (10-Q ~4 Dec).
- **Added on the user's request:** fund-implied spread check (Nordnet 1-month NAV returns): FFK ~+17 bp, Sissener ~+14, FF HY ~+21 → Nordic market ~+15–20 bp in November (~505–510 bp); Heimdal N ~+90 bp, Pluss ~+80 bp → Heimdal's own names. Rule added to hy-market-bbb 2026-11-28.1 (331e9c2). Next: hy-issuers (Norse at Heimdal's 50, EHAB, Booster, Heimdal's other names), then hy-funds.
- `hy-issuers` changed (bd2e700): Norse In restructuring (Heimdal mark 50; our recovery 10, range 0–25); Heimdal's November gap ~1.0 pp explained (Intrum, HX, market, Norse), −0.92 (HH) / −0.73 (HH+) pp a book-wide fall on 16–20 Nov with global CCC; EHAB off the held list; compacted 709 → 541.
- `hy-funds` changed (29 Nov): stub spread 510 bp (fund-implied market +20 bp); Heimdal spread beta 1.2 (range 1.1–1.5); all five Attractive. **HH N on the line:** E / R 0.270 (106% of 0.254; 0.304 at beta 1); Marginal at beta ≥ ~1.3 or with the November own-book widening not earned back. HH+ 0.284, SIS 0.354, FF HY 0.493, FFK 0.536.

**Summary:** Brent kept; diesel cracks and Suezmax cut; TTF gas path added; NIBOR 2028–29 −0.3 pp; World 6.3% and Oslo 2.1% (oil/gas split); AI compute 2027 up. Heimdal Høyrente (held) Attractive on the line after Norse and a book-wide November widening.

**Needs you:** Heimdal Høyrente's verdict hinges on its spread beta (1.2 used; Marginal at ≥ 1.3) — the November reports (~4 Dec) decide it. Oil note Mon 30 Nov if OPEC+ moves 2027 supply > 0.5 mb/d. Nothing pushed.

**Left for next run:** dnb and stb (stale; flagged by hy and equity), nvda (10-Q ~4 Dec, ai flag), var (gas path), capt (held).

**Events in the next 14 days:** OPEC+ 29 Nov · Samsung DRAM contract print, Norse Q3 (may not appear), IQQK/kospi own update 30 Nov · Transocean–Valaris closing ~1 Dec · Heimdal Norse re-mark ~2 Dec · Heimdal/Fondsfinans November reports, anchor spread, NVIDIA 10-Q, FactSet ~4 Dec · EHAB vote 7 Dec · SED Q2 ex 7 Dec / paid 11 Dec · TSMC November revenue ~10 Dec · OPEC/IEA reports ~11 Dec · Micron FQ1 16 Dec · Riksbank 16 Dec · Norges Bank MPR 17 Dec.

## Daily news — Friday 27 Nov 2026

- **Updated:** `sed` 6.7% → 8.4%, **fails** at NOK 6.60 (Q3: net debt $12m above model, H2 distributions deferred until after Ventura) `[F]`.
- **Updated:** `dof` 12.6% → 9.9%, **fails (flipped from marginal)** at NOK 133.90: price only; APMM ~26.7%, 16.3m shares below the 1/3 offer line `[F]`.
- Norse Atlantic (hy-issuers): flights suspended 26 Nov; takeover-with-financing talks, else bankruptcy `[F]`. Already in the 26 Nov Deep-distress mark.
- Micron (mu) −4.5% after TrendForce cut 2027 memory revenue (Chinese SSD order cuts) `[E]`; still clears at $601.25.
- AI financing (ai): Citi and JPMorgan reportedly selling AI-loan books; Alphabet CDS at a record `[E]`.
- Minor: NVIDIA $149.30 clears at close (price only); Hafnia dividend form by 9 Dec; Borr director buys 1m shares; Shearwater Angola award, Q3 today; no fund-house forum posts.

**Needs you:** DOF (held) flipped to fails (marginal at NOK 130.1 or less); SED (held) fails, reversing the 21 Nov memo's "clears".

**Left for next run:** `dnb`, `stb` (stale date only; Saturday). On hold (user): `defense`, `kog`, `rhm`, no news.

**Register:** SED distribution ex 7 Dec, EDrill-1 roll-off, T-15/T-16 ends, Ventura agreement; Hafnia form 9 Dec; Shearwater Q3/Q4.

## Daily news — Wednesday 25 Nov 2026

- **Updated:** `dof` 13.1% → 12.6%, **marginal (flipped from clears)** at NOK 126.00: mostly the price (+1.6%); the Skandi Forza sale and charterback is about NAV-neutral (−0.09 pp) `[F]`.
- SK hynix (skh) −10.8% to KRW 1,030,000 and Samsung (smsn) −9.9% to 170,700 in Seoul after the US chip sell-off; price only, both still clear by wide margins `[F]`.
- Minor: Hafnia dividend form, Trustly Q3 and Norse Q3 not out by 08:00; NVIDIA 10-Q not filed yet; Borr insurance receipt unconfirmed; Scatec flagging notice; no fund-house forum posts.

**Needs you:** DOF (held) flipped clears → marginal; it clears again at NOK 125.3 or less and fails above NOK 130.4.

**Left for next run:** `dnb`, `stb` (stale date only, no news; Saturday). On hold (user): `defense`, `kog`, `rhm`, no news.

**Register:** Forza sale event done; Forza delivery (Q4, watch) added.

## Daily news — Tuesday 24 Nov 2026

- **Updated:** none (no report in the window; no item moves a value the documents read).
- Price only, verdict bands at the 24 Nov close vs each P_k: NVIDIA (nvda) $155.38, fails → marginal (+0.5%); Micron (mu) $629.79, clears → marginal (+0.8%); Microsoft (msft) $496.13, clears → marginal (+0.2%); Alphabet (googl) $279.05, marginal → fails (−5.5%) `[F]`.
- DOF (dof, held) NOK 126.00: clears → marginal (+1.1%), price only `[F]`.
- NVIDIA (nvda): Commerce put Megaspeed and Alibaba's Apex on the Entity List; Huang testifies to Senate Banking next week `[E]`. Goes into the 10-Q run.
- Anthropic (anthropic) $81.91, below its $83 IPO price; still fails `[F]`.
- Minor: BNP cuts Micron to Neutral `[E]`; Kuo says Google TPU-8i 2027 orders −20% `[E]`; KOSPI +7%; Borr insurance not yet confirmed; no fund-house forum posts.

**Left for next run:** `dnb`, `stb` (stale date only, no news; Saturday). On hold (user): `defense`, `kog`, `rhm`, no news.

**Register:** Korea support and Amazon–Decart closed; Huang testimony/GTC (~1 Dec) added; Entity List note added to the NVIDIA 10-Q event.

## Daily news — Monday 23 Nov 2026

- **Updated:** none (no report in the window; no item moves a value the documents read).
- NVIDIA (nvda): Bessent says the administration "needs answers" on China chip sales and compliance; Trump urges the board to rehire Huang; board has ruled it out `[E]`. Already in v2.0's probe and leadership lines.
- Market (equity, ai): worst week since 2020 (S&P −8.6%, SOX −17%); KOSPI −5% today; Korea eases buyback limits from 24 Nov `[F]`.
- Trump threatens a "tremendous tax" on US firms building data centres abroad (msft, googl, amzn; AI BBB owns it) `[E]`.
- TSMC and Samsung (tsm, smsn) paused advanced-chip shipments to China-designed customers under the 16 Nov BIS rule (FT `[E]`); TSMC China ~5% of revenue.
- Minor: Heimdal forum yields HH N 10.33%, HH+ 10.91% `[E]`; Amazon–Decart ~$7.5bn; YouTube ~$3bn settlement; Borr insurance due 24 Nov.

**Left for next run:** `dnb` (stale since 21 Nov, no news; Saturday). SK hynix and Samsung re-mark: in progress elsewhere (10:00 task). On hold (user): `defense`, `kog`, `rhm`, no news.

**Register:** added Borr insurance (24 Nov), Korea support (24 Nov), Amazon–Decart (~27 Nov), BIS foundry pause (21 Dec); Heimdal 4 Dec event extended.

## Week 47 — Saturday 21 Nov 2026 (scheduled run)

Skill revisions: `update-chain` 2026-11-12.2; `supply-market-bbb` 2026-11-18.1; `iaf-valuation` 2026-11-18.1.
*Run complete. After the three runs the check shows list 1 empty; there were no loop checks.*

### Check (21 Nov)

- List 1 (3 items, in order): `supply` (Subsea7 Q3 19 Nov; Equinor AHTS tender checkpoint 20 Nov), `dof` (same two events; DOF ex-dividend 20 Nov), `global-index` (stale since 17 Nov; equity, ai, nvda, hy changed).
- Deferred: `kospi` (own update 30 Nov). On hold (user): `defense`, `borr`, `capt`, `kog`, `rhm`, `shb`. `portfolio`: never run unattended.
- Run list: `supply` and `global-index` in parallel (no link between them), then `dof` on the new supply baseline.
- Housekeeping: entries before 7 Nov moved to `docs/log/weekly-update-2026-11.md` and `docs/log/weekly-update-2026-10.md`.

### News sweep (14–21 Nov; company news from the daily entries of 17, 18 and 20 Nov and this week's runs)

- **Oil (oil):** IEA OMR 13 Nov: 2027 demand growth +2.0 mb/d, unchanged; 2026 −2.7 mb/d; larger 2027 surplus `[F]`. Below the 0.5 mb/d trigger: read at the oil run before OPEC+ (29 Nov).
- **US–China (nvda, ai, shipping):** Trump–Xi at APEC Shenzhen 18–19 Nov: no chip or port-fee agreement found; US says it does not negotiate export controls `[E]`.
- **Ukraine (defense, on hold):** Abu Dhabi talks 10–11 Nov: a prisoner-swap deal, no ceasefire, no date for the next round `[F]`.
- **NVIDIA (nvda):** Huang agreed to testify behind closed doors, no date set (Moolenaar via BGov `[E]`). The SEC-probe report is already in v2.0.
- **Tankers (shipping):** VLCC rates fell more than 60% from their record by 13 Nov; FFAs point to a peak `[F]`. Already in the 13 and 18 Nov shipping runs.
- **Norges Bank (hy):** 4.5% held on 4 Nov; next decision 17 Dec. No Nordic HY default or bondholder notice found for held issuers beyond `hy-issuers` of 19 Nov.
- **Register:** eight passed `watch` events closed with outcomes; none surprised (commit a5c425d).

### Progress

- **`supply`, done, kept** (recorded, stale after 12 Dec; commit a14127f). Equinor AHTS term tender: no award by 21 Nov, so the AHTS turn call (Base 2027 £52k) holds; reversal deadline 31 Jan. Subsea7 Q3: utilisation 84% (Q2 85%), book-to-bill 0.5, backlog $12.5bn, 2027 guide ~$8bn; NS CSV watch call kept flat. Events added: AHTS reversal deadline (31 Jan), Subsea7 Q4 (~26 Feb).
- **`dof`, done, changed yes, flipped marginal → clears** (recorded, stale after 18 Dec; commit abc1edd). Ex-dividend re-mark at NOK 124.00 (20 Nov) / USD/NOK 9.750: Base 12.8% → 13.1%, P_k NOK 127.4, margin +1.8% → +2.7% (bottom of the clears band; fails above NOK 130.0). No sector row moved; the krone +0.20 pp, the close below the dividend-adjusted price +0.15 pp. A.P. Møller Maritime bought 1.85m more shares 19–20 Nov (2.8m over 18–20 Nov, ~1.1%).
- **`global-index`, done, changed yes, still fails** (recorded, stale after 6 Dec; commit 68489c1). v7, DNB Global Indeks A only (Nordnet Global Indeks dropped, user 1 Nov), NAV 835.76 (19 Nov): Base after cost 4.58% → 6.66%, P_k NAV 703 → 723, margin −19.0% → −13.5%, E / R 0.008 → 0.081. Compacted 808 → 405 lines. Register: inputs amzn and mu added.

### Summary

- **`dof` flipped to clears:** Base 13.1%, margin +2.7%. The cause is the ex-dividend price and the krone; no sector row moved.
- **`global-index` still fails** but is nearer: 6.66%, −13.5%. On the indicative 20 Nov NAV of ≈ 812.5 the margin is −10.6% and the pre-alert at NAV 830 is crossed.
- **Supply BBB kept unchanged:** no Equinor AHTS award, and Subsea7's Q3 is steady. No Base path moved.

### Updated

| Document | Changed or kept | What moved | Stale after |
|---|---|---|---|
| `supply` | kept | Nothing; turn-call families and signposts re-read (Equinor tender, Subsea7 Q3) | 12 Dec |
| `dof` | changed | Base 12.8% → 13.1%; P_k NOK 130.6 → 127.4 at NOK 124.00; margin +1.8% → +2.7%; **marginal → clears** | 18 Dec |
| `global-index` | changed | Base 4.58% → 6.66%; P_k 703 → 723; margin −19.0% → −13.5%; fails; E / R 0.008 → 0.081 | 6 Dec |

### Needs you

- `dof` (a holding) **flipped from marginal to clears**, at the bottom of the band. It fails again above NOK 130.0.
- `global-index`: the pre-alert (NAV 830) is likely crossed on the 20 Nov NAV, which is due about 23 Nov (watch event added).
- A register row from another session, "User request (21 Nov): re-mark SK hynix and Samsung at the 23 Nov Seoul close", was in the working copy. It was committed with the supply record (a14127f); Monday's daily run picks it up.
- Not obtained: the Petrobras PSV 4500 / 3000 bid ranking (not public), the November North Sea spot print, and Nordnet's "Total pris" for the fund cost (0.25% carried).
- Flags only, no action asked: the Equity BBB `world3.py` lacks the GOOGL v2.3 and NVIDIA v2.0 interim values (Base −0.03 pp). The AI BBB E-rest row's Bear exit P/E of 17 sits above where Meta and Oracle trade.

### Left for next run

- `kospi`: deferred to its own update on 30 Nov (smsn, skh and ai changes waiting).
- `oil`: stale after 30 Nov; OPEC+ on 29 Nov with 2027 quotas, then its downstream as the change gate flags.
- `sed`: Q3 on 27 Nov, in the daily run.
- On hold (user): `defense` (5 causes waiting), `rhm` (3), `borr` (1), `capt`, `kog`, `shb`.

### Events in the next 14 days

- 23 Nov: DNB Global Indeks A NAV of 20 Nov (pre-alert test); skh and smsn re-mark at the Seoul close (user request).
- 25 Nov: Trustly Q3; Norse Atlantic Q3 (approx.); NVIDIA 10-Q; Anthropic closing 8-K; Hafnia dividend form; Petrobras PSV 3000 bareboat bids.
- 26 Nov: SSB Q3 national accounts. 27 Nov: SED Q3; German 2027 budget (on hold); Petrobras plan 2027–31 (approx.); Westwood rig dashboard; Frontline Q3.
- 29 Nov: OPEC+ (2027 quotas). 30 Nov: CAPT Q3 (on hold); MSCI review effective; SK hynix dividend record; DRAM/NAND contract prints; Dooba and Point deadlines; DOF dividend paid.
- 1 Dec: Transocean–Valaris closing; Booster standstill ends; GPU rental indices. ~4 Dec: November *Seabreeze* (AHTS and PSV Q4 test); Heimdal November reports; Polish budget vote.

## Daily news — Friday 20 Nov 2026

- **Updated:** `anthropic` Base 3.8% → −4.6%, fails (re-mark at the $97.17 first close; P_k $58.9).
- **Updated:** `amzn` Base 5.2% → 7.7%, fails (Anthropic stake at market, $338.6bn).
- **Updated:** `googl` Base 9.1% → 10.9%, fails narrowly (margin −3.0%).
- **Updated:** `msft` Base 9.6% → 11.9%, **marginal (flipped)**, from the price alone.
- Anthropic (anthropic, amzn, googl, msft): IPO priced at $83, above the $70–78 range; upsized to 980m shares (~$81bn); first close $97.17 (+17%) `[F]`.
- Minor: no new fund-house forum posts; DOF $0.40 goes ex today; Alphabet C$ notes; Microsoft Ignite (products only).

**Needs you:** `msft` flipped to marginal. Subsea7's Q3 (19 Nov) is not read yet. Left for Saturday's weekly run: `supply`, `dof`, `tsm`, `global-index`.

**Register:** added Anthropic closing 8-K (~25 Nov), quiet-period end (~14 Dec) and one-year lock-up (18 Nov 2027); Alphabet ex-dividend (7 Dec); Microsoft AGM (8 Dec) and dividend declaration (~15 Dec).

## Daily news — Wednesday 18 Nov 2026

- **Updated:** `nvda` Base 17.7% → 20.7%, clears (Q3 $115.8bn, Q4 guide $130bn; cascade −15.2%).
- **Updated:** `hafnia` Base −0.5% → 7.4%, fails (Q3; P_k NOK 81.6 vs 90.00).
- Hafnia (hafnia): TORM stake to be paid out as special dividend (~$1.28/share), else 90% cash; form set 25 Nov `[F]`.
- NVIDIA (nvda, ai): GM guide 71–72%, supply commitments $390bn, $1.8bn stake impaired; BIS remote-access rule issued 16 Nov `[F]`.
- DOF (dof, supply): Skandi Africa re-contracted by TechnipFMC, "Very Large" ($100–200m), in direct continuation; term not given (17 Nov, added from user input) `[F]`.
- DOF (dof): A.P. Møller Maritime buys 950k shares at NOK 128.01 (NOK 121.6m) after Fredriksen's ~NOK 900m (Finansavisen, user input) `[E]`.
- Minor: Hofseth corrected Q3; Anthropic prices tonight; Trump–Xi in Shenzhen; fund-house forum posts unchanged.

**Needs you:** `ai` is due its rebuild: NVIDIA's guide sits at its Bull row. SED Q3 not out yet; Petrobras PSV ranking not public. `supply`, `mu`, `tsm`, `global-index` left.

**Register:** added NVIDIA Q4 (~24 Feb), Hugging Face closing, Hafnia dividend form (25 Nov), Hafnia Q4 (~26 Feb).

## Daily news — Tuesday 17 Nov 2026

- **Updated:** none. No tracked company reported or had material news since the 16 Nov runs.
- NVIDIA (nvda): Q3 FY27 out tonight ~22:20 CET, call 23:00; consensus revenue ~$108.8bn against the $108bn guide; runs tomorrow `[F]`.
- Anthropic (anthropic, amzn, googl): book ~6× covered, bankers weigh pricing above $70–78; pricing 18 Nov, so a re-mark is likely `[E]`.
- Borr (borr, on hold; hy-issuers): Q3 confirmed for 18 Nov after the NYSE close, call 19 Nov `[F]`.
- Minor: fund-house forum posts unchanged since 10 Nov; Hafnia and SED report tomorrow morning.

**Needs you:** `hafnia` is in list 1 only for TORM's ex-dividend; left for tomorrow's Q3 run. Petrobras PSV tender opens today (`supply`, weekly run).

**Register:** Borr Q3 date set firm (18 Nov). No events added.

## Daily news — Thursday 12 Nov 2026

- **Updated:** `nvda` Base 20.9% → 19.8%, clears (re-mark at $173.73; Base kept, no board decision yet).
- NVIDIA (nvda): board met on Huang after a second affair report; search firm hired, interim CEO weighed; −8.6% after hours `[E]`.
- NVIDIA (nvda, ai): BIS rule on Chinese remote chip access via Malaysia, Singapore, Thailand reportedly near `[E]`.
- DOF (dof, on hold): Q3 EBITDA ex gains $219m (+13%), backlog $7.0bn, dividend $0.40 ex 20 Nov `[F]`.
- Minor: TSMC ADR +5% on 11 Nov; MSFT −2.3%; Alphabet HKD/SGD bonds; Amazon Italy VAT probe; Micron $1bn into Anthropic; Anthropic book oversubscribed.

**Needs you:** DOF's Q3 is out; its hold waits for the Supply check. `rig`, `shipping`, `supply` and `shb` (Riksbank) are left for the weekly run.

**Register:** nvda recorded. Added: NVIDIA board decision (12 Nov), BIS rule (~30 Nov), DOF ex-dividend (20 Nov).

## Daily news — Wednesday 11 Nov 2026

- **Updated:** `tsm` Base 13.7% → 9.5%, **fails (flipped)**: price +12.6% to $396.48; October revenue +59.7% y/y, above the +45% signpost; stub kept.
- **Updated:** `amzn` Base 6.6% → 5.2%, fails (price re-mark at $270.87).
- **Updated:** `googl` kept, Base 9.1%, fails.
- Anthropic (googl, amzn, ai): S-1/A of 10 Nov, range $70–78, Q3 revenue $17.0bn; both stakes sit near carrying value; pricing ~18 Nov `[F]`/`[E]`.
- NVIDIA (nvda): CEO probe goes on, board hired Wachtell; read at the 17 Nov Q3 run `[E]`.
- CoreWeave (ai): Q3 revenue $3.66bn, FY26 guide raised to $13.0–13.3bn, backlog $132.5bn `[F]`.
- Minor: HH+ yield 10.65% NOK (Heimdal Erik `[E]`); Claude for Word vs MSFT; Taptravel outcome not out.

**Needs you:** `tsm` flipped to fails. The 11 Nov holds (rig, shipping, supply, Oslo names, shb) end today, and DOF reports tomorrow. `oil`, `hy` and `ai` are left in list 1.

**Register:** googl, amzn, tsm recorded. Anthropic pricing moved to 18 Nov. Added: TSMC board (done), November revenue ~10 Dec, dividends ex 10 Dec and 11 Mar.

## Daily news — Tuesday 10 Nov 2026

- **Updated:** none. No tracked company reported or had material news since 9 Nov.
- Taptravel (hy-issuers): written-procedure vote closed 9 Nov; no outcome notice found yet `[F]`.
- Anthropic (googl, amzn, ai): still no price range or share count in the S-1/A of 2 Nov; roadshow timing is press-reported only `[E]`.
- Minor: Sissener October report (+0.2%, yield 7.7%) already in hy-funds; Heimdal and Fondsfinans forum posts unchanged since 5 Nov; TSMC October revenue not yet out.

**Needs you:** `oil` (stale since 7 Nov) and `hy`/`hy-issuers` (Taptravel event) are in list 1; they are market baselines, left for the weekly run or you.

**Register:** no events added; Taptravel vote event stays open until the outcome is out.

## Daily news — Monday 9 Nov 2026

- **Updated:** none. No tracked company reported or had material news over the weekend.
- Taptravel (hy-issuers): bondholder written-procedure vote closes today 15:00 CET (new SEK 50m share issue, senior bonds 8% PIK, overdue interest paid in cash after); outcome not yet out `[F]`.
- Anthropic (googl, amzn, ai): S-1/A of 2 Nov still has no price range or share count; roadshow expected from ~10 Nov `[E]`.
- Minor: fund-house forum posts (Heimdal, Sissener, Fondsfinans) are unchanged since 4 Nov; Fondsfinans Oct reports already read.

**Register:** no events added; Taptravel vote and Anthropic roadshow events stay open. `oil` and `hy-issuers`/`hy-funds` remain in list 1 (stale and Hofseth covenant event); left for the weekly run or the user.

## Week 45 — Saturday 7 Nov 2026 (scheduled run)

Skill revisions: `update-chain` 2026-11-05.2; `ai-market-bbb` 2026-11-06.1; `iaf-valuation` 2026-11-01.1.
*In progress — this entry is written as the run goes.*

### Check (7 Nov)

- List 1 has 28 items. `hy`'s anchor-spread event (6 Nov) was already used in the 5 Nov update: marked done, no re-run.
- `defense` and `rhm` stay on hold (user, per the daily entries 4-6 Nov): not run.
- `portfolio`: never run unattended.
- Run list (max 6): `ai` (equity changed 6 Nov) first, then `googl`, `borr`, `amzn`, `msft`, `hy-issuers` as capacity allows.

### Progress

- **`ai`, done, changed yes (prices only)** (recorded, stale after 17 Nov). Update 7: no path moved. Equity 6 Nov and HY reference 0.254 read; all six baskets return 10.0% Base NOK at the 6 Nov close; memory basket 21.6%, margin +28.1%. TSMC ADS is 1.7% above its hurdle price (marginal band). Event added: CoreWeave Q3 (10 Nov).
- **`googl`, `borr`: running** (two in parallel). Then `amzn`, `msft`, `hy-issuers` if capacity allows.
