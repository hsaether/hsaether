# Supply Market BBB — 5 December 2026

**Status: Final** · small update on passed events Sat 5 Dec 2026 (skill `supply-market-bbb` revision **2026-11-18.1**, `iaf-valuation` **2026-11-27.1**; last full run Steps 0–11 on 28 Nov) · **Supply Market BBB kept unchanged**: neither passed event has an outcome (no November *Seabreeze* yet, as Seabrokers issues a combined November–December report ~mid-December; the Petrobras PSV ranking is not public); no value other documents read moved · as of **5 Dec 2026** (information cut-off 5 Dec, 11:00 Europe/Oslo; North Sea spot still on the October *Seabreeze* and Clarksons' November prints) · **stale after 28 Dec 2026**

## Interface (values other documents read)

As of **5 Dec 2026**: every row re-tested on 28 Nov; 5 Dec checked the two passed events (no outcome) and the week's news; no point value moved (NS AHTS spot last set 18 Nov, NS PSV spot and PLSV 12 Nov). Inputs: Oil Market BBB 28 Nov (Brent paths and mid-cycle unchanged), Rig Market BBB 28 Nov (OSV-relevant activity unchanged). Cells Bear / Base / Bull (point values; ranges under "Paths per row"). North Sea in GBP k/day, South America in USD k/day. The stub is identical across scenarios. Weights 25/50/25 are a convention, never a probability. Tags: `[F]` fact · `[E]` external forecast or secondary · `[A]` own assumption · `[?]` unknown.

**Turn calls (28 Nov 2026, checked 5 Dec; Leading view, families L1–L6 scored +1 / 0 / −1 against Base; probabilities are our own estimates, not the 25/50/25 convention)**

| Row | Call vs Base | Prob. | Families | Base moved? | Market-implied | Reversal signpost (date) |
|---|---|---|---|---|---|---|
| NS AHTS — spot | **Down: 2027 £60k → £52k (−13%)**, visible in Q1-27 (set 18 Nov) | 60% | L1 −1 (no Equinor AHTS award 32 days after bids, 5 Dec; no moored-rig move cluster before Q2-27) · L6 −1 (Jun–Sep arrivals still in the pool; AHTS Group: North Sea spot "at seasonal low", its fleet 64% utilised in Oct at $39.4k per contract day) · L5 0 (Solstad Maritime 0% vs OSEBX 0% since 18 Nov; was −1) · L2 +1 (DOF and Equinor term lock-ups) · L4 0 (AHTS Group refinanced, no orders) | **Yes** (18 Nov) | About £52k (Solstad Maritime +5% vs OSEBX +3% since 27 Nov) | December average ≥ £50k (January *Seabreeze*, ~early Feb 2027) or an Equinor AHTS term award of ≥ 2 vessels by 31 Jan 2027 → restore £60k |
| NS large PSV — spot / term | Flat (£18.5k / £19.5k in 2027); 2028 fade kept | 55% | L2 +1 (GEOS Energy Pace UK term; Energy Swan NCS from Jan 2027; GEOS Q3 93.3%, Havila Q3 95.5%) · L6 −1 (Capital Offshore's 9 deliveries in 2027; COSL's 46 PSVs 2028–30, China) · L5 −1 (GEOS P/B 0.67; Havila −24% vs 50-day, P/B 0.74) · L1 0 | No (watch: down for 2028) | Below Base (owners at P/B < 1) | Q2-27 spot avg < £15k → cut; NCS 2027–28 term print < NOK 230k by 31 Mar 2027 → cut term |
| NS CSV (150–250 t) | Flat for the row; high-end (> 250 t) tightening, not a row | 50% | L2 +1 (Seven Viking's Equinor IMR frame extended to end-2028 in direct continuation, 26–27 Nov; Skandi Africa) · L3 0 (Subsea7 Q3 book-to-bill 0.5, 2027 backlog $6.1bn) · L6 −1 (~30 newbuild CSVs 2027–28) · L5 +1 (Subsea7 +14%, DOF +11% vs OSEBX 0% since 18 Nov; prices EPCI backlog, not vessel-only charters) | No (watch) | About Base for the row | Subsea7 Q4 (late Feb 2027, date `[?]`) book-to-bill < 0.8 again, or ≥ 5 newbuild CSVs delivered without work by mid-2027 → cut |
| Brazil PSV | **Basis check first**; down if the row is the charter rate | 55% | L1: PSV 4500 ceiling **TDA $35.45k** (charter) / CDE $43.59k (incl. fuel); PSV 3000 TDA $29.85k; Brazilian-flag vessels only; judged on CDE; ranking not public by 5 Dec. PN 2027–31: 30 new E&P support-vessel charters (types `[?]`) vs 40 in PN 2026–30 | No (watch) | n/a (Tidewater −10% in a month, global drivers) | Bid ranking published: charter bids ≤ $34k → Base 2028–29 to ~$35k; CDE basis confirmed with bids ≥ $40k → raise |
| Brazil PLSV / RSV 2029 (new 28 Nov) | **Up: 2029 $300k → ~$315k** if the rest of the 2028 roll prices at ≥ $310k | 50% | L1 +1 (PN 2027–31: ~7,000 km of rigid and flexible lines and umbilicals vs ~6,000 km, +17%; decommissioning $11bn, 27 platforms) · L2 +1 (Safira 4-year award; Jade bridge expected) · L4 +1 (A.P. Møller bought 4.26m DOF shares 18–25 Nov) · L6 −1 (Safira +1 PLSV from Q4-28; the 2028 round was negotiated down 10–15%) | No (watch: Petrobras price discipline and a cheaper 300 t unit keep it below 60%) | Above Base for DOF's book (NOK 141.2 on 4 Dec vs P_k 127.5) | Petrobras tender for the rest of the 2028 roll: ≥ $310k → raise 2029; ≤ $270k → toward Bear |
| Brazil AHTS / RSV | Flat; contracted | 65% | L2 +1 (DOF's 4-year Petrobras terms from 1Q27) · L1 0 (rig demand floor 20 vs 23 rig-years; exploration +40%; decommissioning +13%) | No | n/a | Petrobras OSV tendering stops after the current round (Q2-27) |

- **What the market prices (L5, 18–27 Nov closes):** DOF +10.7% (dividend-adjusted, NOK 137.8), Subsea7 +14.0% (NOK 344.8), Solstad Maritime 0%, Solstad Offshore ~+1% over the month, Tidewater −10.5% over the month (USD 78.19), OSEBX 0.0% (2,073). The subsea and Brazil names now price above Base; the North Sea PSV names (GEOS, Havila) and the AHTS name (Solstad Maritime) do not. DOF's major holder kept buying (A.P. Møller Maritime 950k / 1.2m / 650k / 637k / 819k shares on 18, 19, 20, 24 and 25 Nov at NOK 123–129, ~NOK 540m). **27 Nov → 4 Dec closes:** DOF NOK 141.2 (+2.5%), Subsea7 376.6 (+9.2%; +24.5% since 18 Nov, cause `[?]`, partly the oil-service rally with Brent +$4 on 1 Dec), Solstad Maritime 28.55 (+4.6%), Havila 0.692 (−1.1%), Tidewater USD 76.77 (−1.8%), OSEBX 2,127 (+2.6%) `[F]`. Subsea7 is the CSV row's L5 reference, not a covered owner, and prices EPCI backlog: the CSV watch call stays at 50%; no call moves.
- **Scorecard (5 Dec):** no call closed (no November *Seabreeze*, no PSV ranking). 18 Nov "Brazil AHTS / RSV / PLSV flat" **hit** (PN 2027–31 raised E&P capex 12%; the reversal, a cut > 10%, did not happen); the other four 18 Nov calls **open**; the PLSV/RSV 2029 watch call opened 28 Nov. Hit rate 1 / 1 closed; no family weight changed.

**Rates, k/day**

| Row Bear / Base / Bull | Currency | Stub Q4-26 | 2027 | 2028 | 2029 | Mid-cycle |
|---|---|---|---|---|---|---|
| NS large PSV — spot | GBP | 16.4 / 16.4 / 16.4 | 11.0 / 18.5 / 21.0 | 10.0 / 16.5 / 23.0 | 10.0 / 16.5 / 22.0 | 11.0 / 14.0 / 17.0 |
| NS large PSV — term | GBP | 18.3 / 18.3 / 18.3 | 16.5 / 19.5 / 21.0 | 15.0 / 19.0 / 22.0 | 14.5 / 19.5 / 23.0 | 14.5 / 17.0 / 19.5 |
| NS AHTS — spot (> 22k bhp) | GBP | 43 / 43 / 43 | 45 / 52 / 120 | 38 / 65 / 110 | 35 / 60 / 100 | 30 / 38 / 50 |
| NS subsea / CSV-IMR (vessel only) | GBP | 55 / 55 / 55 | 45 / 55 / 62 | 40 / 52 / 65 | 38 / 50 / 65 | 38 / 45 / 52 |
| Brazil PSV (PSV 4500 class) | USD | 40 / 40 / 40 | 33 / 38 / 42 | 31 / 38 / 45 | 31 / 40 / 47 | 31 / 36 / 41 |
| Brazil AHTS (15–18k bhp, vessel basis) | USD | 72 / 72 / 72 | 58 / 70 / 78 | 55 / 70 / 82 | 55 / 72 / 85 | 55 / 62 / 70 |
| Brazil RSV (vessel + ROV) | USD | 105 / 105 / 105 | 95 / 105 / 112 | 92 / 107 / 118 | 92 / 110 / 122 | 90 / 100 / 110 |
| Brazil PLSV (550 t, 100% basis) | USD | 300 / 300 / 300 | 275 / 285 / 295 | 270 / 295 / 335 | 265 / 300 / 345 | 215 / 250 / 300 |
| NS medium PSV — spot (secondary, Base) | GBP | 13.0 | 13.0 | 13.0 | 13.0 | 11.0 |
| Guyana/Suriname large PSV (secondary, Base) | USD | 36 | 36 | 37 | 38 | 34 |
| NS AHTS — term; Brazil OSRV (secondary) | — | not set `[?]`: no fixtures with rates | | | | |

**Utilization / cover, % annual average**

| Row Bear / Base / Bull | Series | Stub Q4-26 | 2027 | 2028 | 2029 | Mid-cycle |
|---|---|---|---|---|---|---|
| NS large PSV — spot | Seabrokers spot utilisation | 75 / 75 / 75 | 62 / 75 / 78 | 58 / 74 / 80 | 58 / 74 / 80 | 62 / 70 / 76 |
| NS large PSV — term | Tidewater Europe/Med PSV > 900 active `[E]` | 93 / 93 / 93 | 84 / 88 / 91 | 82 / 89 / 92 | 80 / 89 / 92 | 83 / 87 / 90 |
| NS AHTS — spot | Seabrokers spot utilisation | 48 / 48 / 48 | 52 / 62 / 70 | 50 / 64 / 72 | 50 / 65 / 72 | 52 / 60 / 66 |
| NS subsea / CSV-IMR | Westwood ROVSV `[E]` + owner status `[A]` | 90 / 90 / 90 | 78 / 85 / 90 | 74 / 83 / 90 | 72 / 82 / 89 | 75 / 80 / 85 |
| Brazil PSV | Spinergie S. America `[E]` | 84 / 84 / 84 | 80 / 84 / 87 | 77 / 83 / 89 | 77 / 85 / 90 | 78 / 83 / 87 |
| Brazil AHTS | Spinergie S. America `[E]` | 84 / 84 / 84 | 80 / 84 / 87 | 78 / 84 / 88 | 78 / 85 / 89 | 78 / 83 / 87 |
| Brazil RSV | Named-fleet cover/utilization `[A]` | 92 / 92 / 92 | 88 / 92 / 94 | 85 / 91 / 94 | 83 / 90 / 94 | 85 / 89 / 92 |
| Brazil PLSV | Seagems cover (vessel by vessel) + technical utilization | 95 / 95 / 95 | 92 / 95 / 96 | 86 / 92 / 96 | 84 / 91 / 95 | 82 / 88 / 92 |

**Year 1, anchors, scenarios, signposts and readers**

| Item | Value (re-tested 28 Nov 2026, events checked 5 Dec; set 12 Nov, NS AHTS rows 18 Nov) |
|---|---|
| Conventions | NS spot rows: annual = arithmetic mean of the 12 Seabrokers monthly averages (Seabrokers' own fixture-weighted annual runs ~11% lower; IAF uses this convention). Brazil PLSV: 550 t class, vessel + crew, 100% vessel basis. Low confidence: NS CSV, Brazil AHTS, PLSV Bull 2028–29, secondary rows |
| NS large PSV spot, Year 1 (Q1 / Q2 / Q3 / Q4-27, £k) | Bear 7.3 / 16.1 / 10.3 / 10.3 · Base 12.2 / 27.0 / 17.4 / 17.4 · Bull 13.9 / 30.7 / 19.7 / 19.7; Base utilization 69 / 81 / 75 / 75% |
| NS AHTS spot, Year 1 (£k) | Bear 43.2 / 50.9 / 36.9 / 49.1 · Base 49.9 / 58.8 / 42.6 / 56.7 · Bull 115.2 / 135.6 / 98.4 / 130.8; Base utilization 60 / 66 / 60 / 62% (low confidence) |
| Vessel value convention and life | Value = (rate × utilization × 365 − opex × 365 [− PLSV capex $5.8m/yr]) × PV annuity at 8% over the remaining life. Economic life **25 years for every row**; 27.5–30 years are sensitivities, not Base |
| NS large PSV anchors | Mid-cycle value 11 / 19 / 27 $m (12-yr-old); cash floor £9.2k ($12.2k); newbuild parity £20.2k (convention) / £23–25k (Tidewater); reactivation parity `[?]`; asset-implied £17.7k (Bourbon auctions) and £19.3k (GEOS sales) |
| NS large AHTS anchors | 14 / 37 / 70 $m (15-yr-old); floor £11.4k ($15.0k); newbuild parity £46.5k spot-average equivalent at 62% (at ~$90m, China, now sourced: AHTS Group / Clarksons, 26 Nov `[E]`); reactivation `[?]`; asset-implied ~£32k (alternative mid-cycle) |
| NS CSV anchors | 54 / 81 / 111 $m (12-yr-old; low confidence); floor £13.6k ($18.0k); newbuild parity `[?]`; asset-implied ~£33k (vessel only) |
| Brazil PSV anchors | 31 / 46 / 62 $m (12-yr-old); floor $13.0k; newbuild parity $41.7k Brazil-built, $27.7k foreign-built; implied Petrobras 12-yr newbuild charter $52–60k |
| Brazil PLSV anchors | 212 / 343 / 512 $m (11-yr-old, 14 years left; model only); floor $90k incl. G&A (opex $77k); newbuild parity $205–226k at $346–425m; alternative mid-cycle anchors $300k (today) and $205k (parity / previous cycle) |
| Brazil AHTS / RSV anchors | Not set `[?]` (RSV newbuild ~$120m incl. 2 WROV assumed in the DOF analysis `[A]`) |
| Contract cover 2027 / 28 / 29 | NS PSV term fleet ~71 / 50 / 35%; NS CSV ~70 / 45 / 25%; Brazil PSV/AHTS ~75 / 55 / 35%; Brazil RSV ~85 / 70 / 55% `[A]`; PLSV Seagems 92 / 53 / 17% `[F]` (Jade from Q1-28 and Safira from Q4-28 accepted, subject to signature), DOFCON ~97 / 100 / 92%, fleet (16 named units; 17 with Safira from Q4-28) ~95 / 73 / 44% `[A]`; NS PSV and AHTS spot pools: no cover |
| Bear (25%) | Oil Bear and rig Bear. Arrived AHTS supply stays in the North Sea; ~30 CSV newbuilds deliver 2027–28; Brazilian-built PSVs displace foreign tonnage; Petrobras' front-loaded plan (capex $29.5bn in 2027 → $17.8bn in 2031) is cut on oil Bear, OSV tendering thins (30 new charters vs 40) and rig demand sits at the low end (20 rig-years); rest of the 2028 PLSV roll at ~$270k |
| Base (50%) | NCS term demand absorbs PSVs into 2027; AHTS normalises but stays above 2022–25; Petrobras holds production at 3.1–3.2 mboe/d with E&P capex up 12% (PN 2027–31), OSV tendering restarted and 2028–29 FPSO recovery; the 2028 PLSV round prices at ~$300k |
| Bull (25%) | PN 2027–31's subsea scope (~7,000 km of lines, +17%) and exploration (+40%) pull the rest of the PLSV roll to ≥ $330k and Petrobras OSV tendering beyond the 30 charters; North Sea tonnage pulled to Brazil (via Brazilian-flag owners), Guyana and West Africa; attrition, no orders for the focus regions |
| Recalibration triggers | **Fired and assessed 28 Nov, no move:** Petrobras Strategic Plan published (PN 2027–31, 23 Nov: Base confirmed; Bear signpost not crossed; Bull's OSV target not confirmed); ≥ 3 newbuild orders in a core class (COSL 46 PSVs + 13 AHTS for Chinese waters, 2028–30); PLSV lot 5 awarded (Safira, ~$281k); material major-holder buying in DOF (Step 3a run); input baselines re-dated (oil and rig 28 Nov, no supply-relevant change). Pending: NS AHTS Bear signpost (month 2 = November in the combined Nov–Dec *Seabreeze* ~16 Dec; month 3 = December in the January issue ~early Feb; crossed → full update); NS PSV Q4 test (fires if the Nov–Dec average > £15.25k; complete ~early Feb). Not fired: net spot-pool moves, ownership changes at covered owners (Skandi Forza sale is a sale-and-bareboat-back), strikes or force majeure in the focus regions, share moves ≥ 15% vs OSEBX in a month at covered owners (Subsea7, the CSV L5 reference, +24.5% vs OSEBX +2.6% from 18 Nov to 4 Dec, with row news and the oil-service rally) |
| AHTS path (16 → 18 Nov) | 16 Nov: the pre-set rule (month 2 < £50k) cut Base 2027 75 → 60 on Clarksons prints (~NOK 310k ≈ £24.5k early Nov, then −40% in three weeks; Finansavisen `[E]`, grade C). **18 Nov: the turn call (above) cuts it to £52k** without waiting for the December print. Reversal: a December average ≥ £50k (January *Seabreeze*, ~early Feb) or an Equinor AHTS term award (≥ 2 vessels) by 31 Jan restores £60k; ≥ £75k in November (Nov–Dec issue, ~16 Dec) or December restores £75k |
| Signpost states (5 Dec) | NS AHTS spot: Oct £43.8k at 42% `[F]`; Nov ~£24.5k early, the year's NCS low mid-month, then "rates shot up" in the last week (Clarksons via Finansavisen 30 Nov `[E]`, level `[?]`): month 2 of 3, toward Bear, not yet on the anchor series (Nov–Dec *Seabreeze* ~16 Dec) · NS PSV spot: firm (Q3-26 £19.7k; Oct £19.5k at 82%); GEOS Q3 TCE $21.2k at 93.3% · NCS term PSV ~NOK 262k, no new priced print · PLSV 2028 round closed at Base ($295–309k); lot 5 (Safira, 300 t HLS) ~$281k · Petrobras OSV tenders: Base met; PSV ranking not public by 5 Dec; PSV 3000 bareboat: two bidders (CBO, Internav), values `[?]` · Equinor AHTS term award: none by 5 Dec · **PN 2027–31 (23 Nov): E&P $87bn (+12%, > 70% of capex), Bear signpost (cut > 10%) not crossed; Bull signpost (~200 OSVs) not met: 30 new support-vessel charters vs 40** · rest of the PLSV roll: not tendered |
| Dated events | **~12 Dec** (approx; date `[?]`) look again for the Petrobras PSV 4500 / 3000 ranking (charter bids ≤ $34k → Brazil PSV Base 2028–29 to ~$35k; confirms the row basis); ~15 Dec signatures of the 2028 PLSV contracts; **~16 Dec** (approx; 16 Dec in 2025) combined November–December *Seabreeze* with the November averages (AHTS month 2 on the anchor series; ≥ £75k restores £75k; replaces the November stub estimates); **year-end or early 2027** Seagems' decision to buy Safira; **31 Jan** AHTS reversal deadline (Equinor award); **~early Feb 2027** (approx) January *Seabreeze* with the December average (AHTS turn-call signpost ≥ £50k; < £50k crosses the Bear signpost → full update; completes the PSV Q4 test); **11 Feb 2027** Solstad Offshore Q4 `[E]`; **18 Feb 2027** DOF Q4; **late Feb 2027** Subsea7 Q4 (CSV watch-call signpost; date `[?]`) and Tidewater Q4 |
| Reader hy (Oil Service row, OSV and subsea) | No value moved on 28 Nov or 5 Dec. NS PSV firmer (spot Base 2027 £18.5k; term £19.5k / 19.0k / 19.5k); NS AHTS spot weaker (Base 2027 £52k, a spot-pool row; AHTS term kept); Brazil PLSV re-priced up for four vessels to 2031; PN 2027–31 keeps Petrobras E&P capex rising. Nothing points to higher OSV default risk in Base |
| Reader dof (NS and Brazil rows, anchors, economic life) | No row value moved on 28 Nov or 5 Dec. Company items (backlog, not market rates): the DOFCON 2028 PLSV round at the vessels' own rates ($305k / $295k / $295k at 100%, 4 years from Jan 2028); Skandi Mariner firm to Q3 2028; the 7-year smaller-CSV contract (~$110m); Skandi Constructor to Apr 2028; Skandi Africa re-contracted by TechnipFMC ($100–200m). NS AHTS spot (18 Nov): Base 2027 £52k, stub £43k, Year-1 quarters 49.9 / 58.8 / 42.6 / 56.7 for the open spot-pool days. **New 28 Nov:** Skandi Forza (2008 CSV) sold with a two-year bareboat-back, gain ~$35m, net cash ~$30m (company item); PN 2027–31 subsea scope +17% (supports DOFCON and RSV re-contracting); Safira (Seagems, 300 t HLS) competes with the 300–340 t DOFCON units from Q4-28; A.P. Møller kept buying (L4); DOF's price (NOK 137.8) sits 8% above its P_k (127.5), so the market prices DOF's book above Base |
| Other owners (no analyses) | **Solstad:** NS AHTS spot (Solstad Maritime's Q3 record came from it); Brazil CSV terms $74–85k; Normand Maximus enters Solstad Offshore in Oct 2027 at $125m, firm with Saipem Mar 2027–May 2029: growth capex at a 2022 strike, not the NS CSV row. **Tidewater:** Europe/Med PSV realised $24.9k (Q3) vs NS term Base 2027 £19.5k ($25.9k); Brazil (WSUT) on the Brazil PSV row. **AHTS Group (ex-2020 Bulkers; rename at the 8 Dec SGM):** 15 large AHTS (~15% of the global large fleet) on the NS AHTS and Brazil AHTS rows; monthly figures are a cross-check. **Golden Energy / Eidesvik / Havila:** NS PSV term row; GEOS quarterly TCE as a check; the GEOS sales as value points. **Seagems** (not tracked): its Petrobras prints feed the PLSV row |

## Metadata

- **5 Dec 2026 small update (Sat, unattended; skill 2026-11-18.1, iaf-valuation 2026-11-27.1): Supply Market BBB kept unchanged; read Oil Market BBB 28 Nov and Rig Market BBB 28 Nov (unchanged since the last read, not re-read).** Passed events, both without an outcome:
  - **November *Seabreeze* (due ~4 Dec):** not out. On 5 Dec seabrokers.no still serves the October 2026 issue (PDF created 2 Nov). Seabrokers issues a **combined November–December report** (2025: created 16 Dec 2025, carrying the November averages; the December averages came in the January issue, uploaded Feb 2026) `[F]` (S81). So November is due ~16 Dec and December ~early Feb, not early Jan. Clarksons via Finansavisen (30 Nov, headline and lead only) `[E]`, grade C: North Sea AHTS rates "shot up" in the last week of November after the autumn fall; level `[?]` (S67). One week of tightness does not change the AHTS call.
  - **Petrobras PSV 4500 / 3000 ranking:** not public by 5 Dec (Portuguese and English searches). The round is judged on the effective daily cost (CDE = charter + fuel; PSV 4500 ceiling $43.59k, charter cap $35.45k; S70). The PSV 3000 bareboat round (bids 25 Nov) drew CBO and Internav, values `[?]` (S79). Basis evidence for checkpoint 2: the Apr-25 18-PSV round was expected to total "more than $800 million" over 4 years (~$30k a vessel-day across PSV 3000/4500; S14). The CDE ceiling went from $40.67k to $43.59k (+7%), whereas a charter cap of $35.45k would be −13%. So the Apr-25 reference was most likely CDE, and the row ($38k) probably sits on an effective-cost basis `[A]`. It is held until the ranking shows charter bids (watch call, 55%).
  - **Also read:** Newsweb sweep 28 Nov–5 Dec (EIOF 30 Nov: Seven Viking option declared, as logged; Odfjell 30 Nov: Equinor added a well for Deepsea Atlantic, a rig input; no Equinor AHTS award; no DOF, Solstad or AHTS Group contract release) (S78); L5 closes to 4 Dec. Brent ~$92 on 4 Dec and Transocean's closing of Valaris (1 Dec) have no supply effect: FIDs and tenders run on the long end, and the Valaris deal is rig ownership only.
- **28 Nov 2026 weekly run (Sat, unattended; skill 2026-11-18.1): Supply Market BBB kept unchanged.** Every step was run; no value other documents read moved. What was tested:
  - **Petrobras PN 2027–31** (approved 23 Nov; Agência Petrobras release, S73) `[F]`: capex $122bn (+12% vs $109bn), E&P $83bn implementation + ~$3bn evaluation ("more than 70%" of capex; ~+12% vs ~$78bn in PN 2026–30 per Ventura `[E]`; one press summary gives +26% on another base); implementation split 60% pre-salt, 23% post-salt, 12% exploration. Exploration ~$10bn with ~50 wells; nine new production systems 2027–31 (eight contracted, one in contracting; names and years only in the release's charts, not read `[?]`), ~50 complementary projects ($14bn, ~100 complementary wells), decommissioning ~$11bn; production 3.1 mboe/d in 2027, 3.2 from 2028. RTC $24bn (refining 1,813 → 2,173 kb/d by 2031; Boaventura and RNEST Train 2 in 2029). **30 new E&P support-vessel charters** vs 40 in PN 2026–30 (types not stated `[?]`). Paratus Q3 (S74): the plan carries ~7,000 km of rigid and flexible lines and umbilicals (installation and recovery) vs ~6,000 km before. Analysts read it as "more investment, same production"; 27 platforms leave service by 2031 (Ativa via Folhapress `[E]`, S75).
  - **Verdict on the E&P vs refining split:** E&P rises in dollars and keeps its share; refining grows beside it, not at its expense. The Bear signpost (E&P capex cut > 10%) is not crossed; the Bull signpost (~200 OSVs, newbuild tenders) is not met (30 charters, down from 40). For OSV days: subsea scope +17% and decommissioning support PLSV, RSV and AHTS work; exploration +40% supports drilling-support PSV days; the rig floor is lower (20–28 rig-years vs 23–28, rig baseline). **Base confirmed; no row moves.** The new PLSV/RSV 2029 watch call (Interface) carries the upside.
  - **Brazil PLSV:** Seagems' lot 5 is **Safira**, a third-party 300 t HLS vessel under construction, 4 years from Q4 2028, ~$410m (≈ $281k/day, B) `[F]`; Seagems decides on buying it by year-end or early 2027. It adds one PLSV to Brazil from Q4-28 (supply and demand together, below the 550 t row class). Jade is expected to be bridged from Jul 2027 to its Q1-28 contract `[E, company]`, as the Base 95% assumes. Seagems Q3 technical utilisation 98.6%, realised ~$289k per operating day at 100% (B).
  - **North Sea:** no November *Seabreeze* (timing: see 5 Dec). AHTS Group (ex-2020 Bulkers, 26 Nov, S76): North Sea spot "at seasonal low"; its large-AHTS fleet earned $39.4k per contract day at 64% in October ($44.7k at 75% in September), global fleet `[F]`; management "vessels in short supply and rising day rates" `[E]`. GEOS Q3: TCE $21.2k at 93.3% (≈ £16.0k at the 12 Nov FX), new UK term for Energy Pace. Havila Q3 utilisation 95.5%. Equinor's Seven Viking IMR frame extended to end-2028 (Subsea7, Eidesvik). No Equinor AHTS term award (Newsweb sweep 18–28 Nov).
  - **Supply:** COSL (CNOOC) ordered **59 OSVs for $1.64bn** (46 LNG PSVs, 13 high-horsepower AHTS; Fujian yards; deliveries 2028–30; Chinese coastal waters) `[F]` (S77): a formal trigger (≥ 3 orders in a core class), outside the focus regions; it adds to the 2028–29 Bear supply risk, no row moves. DOF sold Skandi Forza (2008 CSV) with a two-year bareboat-back: ownership only.
  - **Operational line:** Equinor's Bacalhau FPSO (Brazil) shut 5–8 weeks after a dropped object on 18 Nov; Visund shut ~2 months after a 4 Nov fire; Johan Castberg offloading limited. Production effects, not OSV demand. Vår Energi buys ConocoPhillips Norway (Ekofisk; completion ~end-Q1 2027): ownership of an NCS operator only.
- **Analysis date:** Sat 5 Dec 2026, Europe/Oslo (small update; last full run 28 Nov). **Status: Final.** Caveats (open checkpoints):
  - November North Sea spot rests on Clarksons prints via Finansavisen `[E]`, not the anchor series; the combined Nov–Dec *Seabreeze* (~16 Dec) confirms;
  - the Petrobras PSV bid ranking (opened 17 Nov) was not public by 5 Dec, and the Brazil PSV row's basis (charter TDA vs CDE incl. fuel) is unconfirmed (the evidence leans to CDE);
  - the Equinor AHTS term award is not announced (none by 5 Dec);
  - contract cover outside Seagems, DOFCON and DOF's AHTS table is `[A]`.
- **Skill revisions:** this run `supply-market-bbb` **2026-11-18.1** and `iaf-valuation` **2026-11-27.1** (pending-deal rule; no effect on this baseline).
- **Why this run:** update check of 5 Dec, two passed events: the November *Seabreeze* (4 Dec) and the Petrobras PSV 4500 / 3000 ranking (1 Dec). The last full run (28 Nov) was the weekly market-baseline run after Petrobras PN 2027–31; Step 3a was run then for every core row, and L5 was refreshed on 5 Dec.
- **Previous baseline:** 28 Nov 2026 (7 days). **Window:** stub Q4-26 + 2027–2029; no roll (that is in January).
- **Stale after 28 Dec 2026** (30 days from the last full re-test on 28 Nov, kept because this run checked events only; the same date as the oil and rig baselines). Planned checks that can force a small update earlier: the Petrobras PSV 4500 / 3000 ranking (look again ~12 Dec); the combined Nov–Dec *Seabreeze* (~16 Dec: AHTS month 2 on the anchor series, the Q4 stubs); the Equinor AHTS term award; the January *Seabreeze* (~early Feb: December average, AHTS month 3, Bear signpost, PSV Q4 test); a tender for the rest of the 2028 PLSV roll.
- **Inputs (read only; no own oil or rig view):**
  - **Oil Market BBB, 28 Nov 2026** (Final, pre-OPEC+, stale after 28 Dec): Brent Bear / Base / Bull 2027 65 / 80 / 118; 2028 60 / 73 / 102; 2029 60 / 72 / 90; mid-cycle 60 / 70 / 82; long end Dec-27 77.02, Dec-28 72.08, Dec-29 70.20, Dec-30 68.83. Its readers row for supply, "Unchanged", is agreed: FIDs and tenders run on the long end and mid-cycle, at Petrobras' planning range and far above offshore breakevens. OPEC+ (29 Nov) kept its targets and the oil baseline has not changed since 28 Nov (checked 5 Dec), so there is nothing new to read.
  - **Rig Market BBB, 28 Nov 2026** (Final, full update, stale after 28 Dec; changed yes, affects none): Base rates, mid-cycles and values kept; drillship Base MCU 2027 91 → 93% (no OSV effect). Rig activity for OSV demand: NCS net HE semis 2027 vs 2026 +1 (Hercules out Q1-27; Endurance Q2, Barents Jun in); Deepsea Atlantic ~60 days of Equinor UK P&A from Oct 2027 (UK +, NCS −, net zero for the pool); UK Beacon Pacific from Q3-27; Brazil 47 operating / 35 drilling (1 Nov), Ventura's DS Carolina and SSV Victoria restart for Petrobras in Jan 2027 after yard stays (~+1 PSV-year each `[A]`, below the minimum); Petrobras rig demand 20–28 rig-years over five years (was 23–28); DS-18 leaves Suriname after May 2027. All below the minimum change.
- **Series per row.** The PLSV utilisation series is Seagems' vessel-by-vessel cover, the only public vessel-level PLSV series (checkpoint 3).

| Row | Rate series | Utilization / cover series |
|---|---|---|
| NS large PSV — spot | Seabrokers *Seabreeze* monthly average, "PSVs > 900 m²", GBP/day | Seabrokers North Sea spot average utilisation, large PSV |
| NS large PSV — term | Leading-edge NCS/UK term fixtures, GBP/day (NOK/USD converted at fixture-date FX); cross-check: Golden Energy (GEOS) fleet dayrate | Tidewater Europe/Med PSV > 900 m² active utilisation (proxy `[E]`) |
| NS AHTS — spot | Seabrokers monthly average, "AHTS > 22,000 bhp", GBP/day | Seabrokers spot utilisation, large AHTS |
| NS subsea / CSV-IMR | Vessel-only term/seasonal charters, GBP/day | Westwood global ROVSV utilisation (proxy `[E]`) + owner fleet status |
| Brazil PSV | Petrobras PSV 4500-class tender/award leading edge, USD/day | Spinergie South America PSV/AHTS utilisation (proxy `[E]`) |
| Brazil AHTS | Petrobras 15–18k bhp AHTS, vessel basis, USD/day | As Brazil PSV |
| Brazil RSV | Petrobras RSV, vessel + 2 WROV package, USD/day | Named-fleet cover `[A]` |
| Brazil PLSV | Petrobras PLSV, 550 t class, vessel + crew (services stated), USD/day at 100% vessel basis | Seagems vessel-by-vessel cover + technical utilisation |

- **Annual spot convention:** the annual value is the **arithmetic mean of the 12 Seabrokers monthly averages**. Seabrokers' own annual figure is fixture-weighted and runs ~11% lower; IAF must use the convention stated here.
- **FX** (AllRatesToday, **12 Nov 2026 07:48 UTC**): **GBP/USD 1.32675 · GBP/NOK 12.6808 · GBP/BRL 7.41381** (USD/BRL 5.588; USD/NOK 9.558).
  - The weaker BRL lowers the USD cost of Brazilian crew; rows are quoted in USD, so no rate moves.
  - No row is re-converted. Figures converted earlier keep their stated FX (17 Oct GBP/USD 1.33265; 10 Oct 1.3235; fixture dates as logged).
  - **16 Nov conversions:** Norges Bank daily rate **GBP/NOK 12.6491 (13 Nov 2026**, the latest published at the cut-off; 12 Nov 12.6359), source S68. NOK 310,000 ≈ **£24.5k**; £50k ≈ NOK 632k; £75k ≈ NOK 949k.
- **Oldest load-bearing inputs:** *Seabreeze* October 2026 (observed Oct, published early Nov; a monthly series, so the "> 1 week" staleness flag applies until the combined Nov–Dec issue, ~16 Dec); the Fearnleys CSV orderbook (Dec 2025, stale); the Westwood global fleet count (Q4-25).
- **Not read `[?]`:** the North Sea spot month for November from any broker (Seabrokers' combined Nov–Dec issue is due ~16 Dec; Hagland's spotlist is dynamic; no Westshore, Fearnley or Hagland November 2026 item found on 5 Dec; SSY private); the Finansavisen article bodies (paywalled), so the "year's lowest" fixture and the late-November rebound are `[?]` in level and vessel; PN 2027–31's FPSO list, Brent assumption and the types of the 30 support-vessel charters (charts in the release, not extractable as text); the Petrobras PSV ranking; the Tidewater call transcript; Solstad Maritime's Q3 segment utilisation. Owner releases came from the Newsweb backend called directly (no Edge connection used).
- **Tags:** `[F]` fact · `[E]` external forecast or secondary · `[A]` own assumption · `[?]` unknown. Fixture grades: A stated rate · B value ÷ days · C secondary · D unknown.

## Conclusion

**Supply Market BBB kept unchanged on 28 Nov and 5 Dec** (5 Dec: neither the November *Seabreeze* nor the Petrobras PSV ranking is out). Petrobras PN 2027–31 (23 Nov), the decisive Brazil signpost, confirms Base: E&P capex rises ~12% and keeps > 70% of the plan, refining grows beside it, and the subsea scope grows ~17% (~7,000 km of lines). It neither crosses the Bear signpost (E&P cut > 10%) nor meets the Bull's (~200 OSVs): new support-vessel charters fall from 40 to 30. The PLSV lot-5 award (Safira, ~$281k), COSL's 59-OSV order for Chinese waters and the week's North Sea items are each below the minimum change. **Current values were set on 18 Nov (NS AHTS spot Base 2027 £60k → £52k on the turn call) and 12 Nov (NS large PSV spot, Brazil PLSV).**

**What the leading indicators say (Step 3a, 28 Nov):** the market now splits. Subsea and Brazil names price above Base (DOF +11% and Subsea7 +14% against a flat OSEBX since 18 Nov; A.P. Møller's continued DOF buying), consistent with the new PLSV/RSV 2029 watch call (50%, below the 60% rule). North Sea PSV and AHTS names do not (GEOS and Havila below book, Solstad Maritime flat). The North Sea AHTS call (down, 60%) holds on two families (L1, L6).

**Why the current values stand (set 18 and 12 Nov; re-tested 28 Nov):**

1. **NS AHTS spot, Base 2027 £52k** (turn call, 60%; 16 Nov rule had set £60k):
   - Evidence to 16 Nov: *Seabreeze* October £43.8k at 42% `[F]`; Clarksons via Finansavisen `[E]`, grade C: ~NOK 310k ≈ £24.5k early November, then −40% in three weeks to the year's lowest NCS rate. Basis caveat: Clarksons is Norwegian sector in NOK, *Seabreeze* North Sea-wide (2026 sector spread ~30%).
   - Leads (18 Nov), three families down, one up: **L1** no moored-semi move cluster before Q2-27 (Hercules tow-out Q1, Endurance Q2; rig input 12 Nov) and the Equinor AHTS term award still not out 15 days after bids; **L6** the Jun–Sep arrivals are still in the pool (October net −2); **L5** Solstad Maritime, the most spot-AHTS-exposed listed owner, trades 5% below its 50-day average at a forward EPS 14% below 2026. **L2 (+)** term lock-ups (DOF, Equinor) remain the offset.
   - Size: the old Q1-27 point (£57.6k) needed a rebound from ~£25k to above October's level in mid-winter; nothing in the leads supports that. **£52k** (−13%) puts Q1-27 at £49.9k, Q2 £58.8k, still above the 2022–25 annual means (£36–50k) and above newbuild parity (£46.5k spot-average equivalent): "normalises but stays above 2022–25" holds.
   - Not moved: utilisation 2027 62% (no November utilisation print; 3 pp minimum); 2028 £65k and 2029 £60k (the leads concern the 2027 pool; 2028 rests on a full year of three semi arrivals); mid-cycle; Bear £45k; Bull. Stub kept at £43k: December at the new winter level (£53.3k) gives £40.5k (−6%, below the minimum).
2. **NS large PSV spot, Base 2027 £18.5k at 75%** (+12% on the annual average: above the 10% minimum change, below the 15% quarter trigger). Several independent points agree:
   - *Seabreeze* Jul–Oct: £15.3k / 21.4k / 22.3k / 19.5k at 62–82% utilisation `[F]`. The de-seasonalised H2-26 run-rate is ~£18–21k `[A]` (Jul–Oct ~£20.9k; May–Oct ~£17.8k on the 2023–25 factors), against a 2026 full-year mean of ~£17k.
   - Tidewater Europe/Med PSV > 900 m² (42 vessels, mostly North Sea): $24.9k at 92.6% in Q3, up from $23.8k at 88.5% in Q2 `[F]`. Tidewater's worldwide leading-edge term rate is $27.4k, +12.5% q/q `[F]`.
   - Term absorption takes PSVs out of the 2027 spot pool: Ross Offshore/Harbour's three PSVs from Jan 2027, seven Equinor extensions, and the NEO NEXT+ and EnQuest UK terms.
   - Rig input: NW Europe moored semis are up ~1 rig-year in 2027 vs 2026 (Endurance, Barents and Beacon Pacific in; Hercules out).
   - 2028–29 stay at £16.5k. The evidence concerns 2027. The fade comes from supply (Capital Offshore's 9 PSV deliveries in 2027, migration) and rig MCU easing (NCS HE 93% by 2029). Nothing moves 2028–29 by 10%.
3. **Brazil PLSV, recalibrated on the 2028 tender round** (trigger: a large Petrobras tender awarded). Base 2028 295 and 2029 300 are confirmed by the round. Bear 2028 270 and 2029 265 (utilisation 86 and 84%); Bull mid-cycle 300; stub 300 (six-month leading edge, mechanical).

**Kept after testing (re-tested 28 Nov):**
- **NS AHTS term lock-ups** take tonnage out of the spot pool and are kept as support for 2028: DOF reports "very strong" AHTS contract coverage for 2027–28, two term awards from Q1-27 and Skandi Mariner extended to Q3 2028; the rig input has three moored semi arrivals and one departure in NW Europe in 2027.
- **NS PSV term, £19.5k:** no priced term print since 17 Oct. Benchmarks at the row: Tidewater's realised Europe/Med rate ≈ £18.8k (Q3); the GEOS PSV sales capitalise ~£19.3k per paid day; GEOS' Q3 fleet TCE $21.2k ≈ £16.0k at 93.3% (older contracts, small fleet).
- **Also kept:** the NS CSV, Brazil PSV (ranking not public), Brazil AHTS, Brazil RSV and secondary rows; every mid-cycle value; economic life (25 years), the AHTS seasonal factors and the 25/50/25 convention weights.

**PLSV read (the 2028 round, now with lot 5):**
- **Lots 1–4** (Fearnley Securities via Infront TDN, 9 Nov, `[E]`; corroborated by DOF's Q3 report and Paratus' Q3, which confirm Petrobras' final results of 9 Nov): 4 years from Jan 2028, negotiated down 10–15% from the first bids; signatures remain. **Jade $309k** (550 t, the direct comparable, +4.7% vs Base 2028 295, below the 5% minimum); **Buzios $305k** (650 t); **Recife, Olinda $295k** (300–340 t). Median $300k (n = 4). The BRL share of the rates is `[?]`.
- **Lot 5, Safira** (Seagems, awarded 17 Nov `[F]`): a 300 t horizontal-lay vessel under construction, 4 years from Q4 2028, ~$410m ≈ **$281k/day** (B, scope as the round). It is below the row class, adds one PLSV to Brazil from Q4-28 and is priced inside the band.
- **Verdict:** the round confirms Base (2028 295, 2029 300), sets the Bear floor and today's level (~$300k, Bull mid-cycle and stub). PN 2027–31's subsea scope (+17%) supports the rest of the 2028 roll (five Seagems vessels Apr–Sep 2028; Subsea7's 2025 contracts), which Petrobras has not tendered: that is the PLSV/RSV 2029 watch call.

**Base in two sentences:**
- **North Sea:** large PSV spot ~£18.5k in 2027, fading to £16.5k as supply responds, and term ~£19–19.5k on NCS well and P&A work. Large AHTS falls from 2026 (~£96k) to £52k in 2027 as the arrived supply stays in the spot pool through the winter (October £43.8k, November ~£25k), then £65k / £60k in 2028–29 as rig moves and term lock-ups absorb it.
- **South America:** Brazil PSV/AHTS hold a 2027 plateau with Petrobras tendering restarted (PSV bids 17 Nov) and E&P capex up 12% in PN 2027–31, then recover in 2028–29 with FPSO start-ups. RSV (~$105k) and PLSV (~$285–300k) are long-contract markets; PLSV's 2028 re-pricing is done at ~$300k for four of the ~12 rolling vessels (Safira, ~$281k, is new to the fleet).

**Row ranking (strongest → weakest):**
1. **Brazil PLSV / RSV:** the 2028 round at $281–309k for 4 years; subsea scope +17% in PN 2027–31; one 300 t newbuild (Safira) from Q4-28, no 550 t newbuilds.
2. **NS PSV term and spot:** tight H2-26 and term absorption into 2027.
3. **NS AHTS:** scarce high-end tonnage (no orders for the focus regions), but October and November show the arrived supply.
4. **Brazil PSV/AHTS:** plateau and local newbuilds; tenders restarted; 30 new charters in PN 2027–31 (was 40).
5. **NS CSV:** ~30 speculative newbuild CSVs (150–250 t AHC crane, global, mostly China) deliver H2-26 to 2028, with a record year in 2027 (Fearnley Offshore Supply).

**Main catalysts:**
- **Bear:** oil Bear (an Iran–USA deal plus an OPEC+ market-share fight; not closer, per the oil baseline of 28 Nov), with the arrived AHTS supply staying in the North Sea, CSV newbuild deliveries, global PSV deliveries in 2028–30 (Capital Offshore, Union Vega, COSL's 46 PSVs), and a front-loaded Petrobras plan cut on oil Bear with thinner OSV tendering.
- **Bull:** PN 2027–31's subsea and exploration growth turns into OSV tenders beyond the 30 charters and a rest-of-roll PLSV price ≥ $330k. North Sea tonnage is pulled to Brazil (the PSV 4500/3000 tenders admit vessels up to 20 years old but only under the Brazilian flag), Guyana and West Africa. The fleet attrits and nothing is ordered for the focus regions.

## Year 1 by quarter — North Sea spot (GBP k/day; utilization %)

| Row | Scenario | Q1-27 | Q2-27 | Q3-27 | Q4-27 | Year avg | Seasonal factors (years used) |
|---|---|---|---|---|---|---|---|
| NS large PSV — rate | Bear | 7.3 | 16.1 | 10.3 | 10.3 | 11.0 | 0.66 / 1.46 / 0.94 / 0.94 (2023–2025) |
| NS large PSV — rate | **Base** | 12.2 | 27.0 | 17.4 | 17.4 | 18.5 | same |
| NS large PSV — rate | Bull | 13.9 | 30.7 | 19.7 | 19.7 | 21.0 | same |
| NS large PSV — utilization | Base | 69 | 81 | 75 | 75 | 75 | `[A]`, from the 2026 monthly pattern |
| NS AHTS — rate | Bear | 43.2 | 50.9 | 36.9 | 49.1 | 45.0 | 0.96 / 1.13 / 0.82 / 1.09 (2023–2025) |
| NS AHTS — rate | **Base** | 49.9 | 58.8 | 42.6 | 56.7 | 52.0 | same |
| NS AHTS — rate | Bull | 115.2 | 135.6 | 98.4 | 130.8 | 120.0 | same |
| NS AHTS — utilization | Base | 60 | 66 | 60 | 62 | 62 | `[A]` |

- **Factors:** the quarterly mean of the Seabrokers monthly averages ÷ the annual mean, averaged over 2023–2025.
- **PSV seasonality** is strong and stable: Q2 peaked in all three years. In 2026 the shape was flatter (Q2/annual ~1.28, H2 firmer). If 2026's shape repeats, Base Q2-27 is ~£24k and H2 is higher, with the same annual mean.
- **AHTS seasonality** is weak and noisy, so the AHTS quarters carry low confidence.

## Asset values and anchors

| Row | Newbuild $m, lead time | Secondhand $m (age, date) | Reactivation $m, lead time | Value mid-cycle Bear / Base / Bull $m | Cash floor k/d | Reactivation parity k/d | Newbuild parity k/d |
|---|---|---|---|---|---|---|---|
| NS large PSV | 40–41 (China, SEACOR/Capital orders) `[F/E]`; ~2–3 yrs | 19.0–23.6 (Bourbon Calm/Clear/Front 2012, Rainbow 2014; 2026 auctions) `[F]`; GEOS Energy Partner 27.25 and Energy Passion 28.0 (large PSVs, Passion a PX121; build years `[?]`, ~2013–14 `[A]`), MPSV Energy Empress 30.0; gross prices, closed Dec-25 to Mar-26 `[F]` | `[?]` (laid-up fleet "scrapped in place" `[E]`) | 11 / 19 / 27 (12-yr-old) | £9.2 ($12.2) `[A]` | `[?]` | £20.2 convention `[A]`; £23–25 (Tidewater "low 30s" $) `[E]` |
| NS large AHTS | `[?]` (no > 300 t BP orders; ~90 assumed `[A]`) | 27.1 avg (15 large AHTS to 2020 Bulkers, $406m, Sep-26) `[F]`. Medium-large (200 t BP / 16k bhp, < 22k bhp class): Skandi Atlantic ~23 (Jan-26), Skandi Emerald 23 (2011, Jun-26), Skandi Peregrino 21.6 (2010, 16,315 bhp, 2 Oct 26) `[F]` | `[?]` | 14 / 37 / 70 (15-yr-old) | £11.4 ($15.0) `[A]` | `[?]` | £46.5 spot-avg equivalent at 62% util `[A]` |
| NS CSV (vessel only) | `[?]` (DOF SALT 310 pair, price not disclosed); CSOV €65m `[F]` (wind) | 46.5–60.4 (Bourbon Evolution 805/806/808, 2014, 150 t crane, Aug–Sep 26) `[F]`. High-end, outside the row: Normand Maximus (900 t / 550 t VLS) $125m intra-group strike for Oct-27, fixed Oct-22 `[F]`, not a market price; Skandi Implementer (400 t, 2018) sold, price `[?]` | — | 54 / 81 / 111 (12-yr-old; low confidence) | £13.6 ($18.0) `[A]` | — | `[?]` |
| Brazil PSV (Brazilian flag) | 85–90 (Brazil/US-built 5,500 dwt) `[E]`; 4–5 yrs `[E]` | 34.6 avg EV (Tidewater–WSUT, 22 PSVs incl. backlog, Feb-26) `[F]` | — | 31 / 46 / 62 (12-yr-old) | $13.0 `[A]` (Tidewater Americas opex $12.0 `[F]`); lower in USD with the weaker BRL (5.59) | — | $41.7 Brazil-built `[A]`; $27.7 foreign-built `[A]`; implied Petrobras 12-yr newbuild charter $52–60 `[B]` |
| Brazil PLSV (550 t, 100%) | 267 (Seabras/IHC, 2012) and ~317 (Subsea7, 2012) `[E]`; today ~346–425 `[A]` (cost inflation); ~3 yrs | none found `[?]`; Seagems book PP&E $187m a vessel `[F]` | — | 212 / 343 / 512 (11-yr-old, 14 yrs left) `[A]`, model only | $90 incl. G&A; opex $77 (Seagems Q2-26, 100%) `[B]`; BRL-linked crew cost lower in USD | — | $205–226 at $346–425m `[A]` |
| Brazil RSV | `[?]` (DOF 4 at Navship; DOF analysis assumes ~$120m incl. 2 WROV `[A]`) | `[?]` | — | `[?]` | `[?]` | — | `[?]` |
| Fleet cross-check | — | DOF broker average **$4,081m for 57 owned vessels** (30 Jun 2026, as printed in the Q3 report; $4,085m in the Q2 material; ≈ $71.6m a vessel, mixed CSV/AHTS/PLSV at 50%) `[F]` | — | — | — | — | — |

**Method `[A]`** (conventions from the skill):
- **Value** = (rate × utilization × 365 − opex × 365 [− capex for PLSV, $5.8m/yr]) × PV annuity at 8% over the remaining life. A 25-year life gives 12 years left at age 13 (PSV, CSV), 10 years for the AHTS and 14 years for an 11-year-old PLSV.
  - PLSV Bull: 300 × 92% × 365 = $100.7m − $32.9m opex − $5.8m capex = $62.1m × 8.244 = **$512m**.
- **Newbuild parity** = opex + 25-year annuity at 8% on the price, at 85% utilization (AHTS: per spot-paid day at 62%; PLSV: 95% and incl. $5.8m capex).
- **Opex:** PSV $12.2k/day (Tidewater Europe/Med vessel opex $10.8k in Q3 `[F]` ($56.2m ÷ 5,220 available days) + drydock ~$1.5k `[A]`); AHTS $15k and CSV $18k `[A]`; Brazil PSV $13k `[A]`; PLSV $90k incl. G&A `[B]`.
- **Asset-implied rates:**
  - A 2013 PSV at $21m (Bourbon auctions) capitalises **~£17.7k** per paid day.
  - The GEOS PSVs at $27.25–28m (avg $27.6m, ~13 years left) capitalise **~£19.3k** per paid day at 85% ($25.6k). That equals the NS term Base (£19.5k): buyers priced today's term level, not mid-cycle.
  - The 2020 Bulkers average ($27.1m) capitalises **~£32k** spot-average-equivalent for large AHTS, the alternative mid-cycle anchor. The three DDW sales (200 t class, 15–16 years, $21.6–23m) were **flat through 2026** while spot set records: buyers do not price 2026 as permanent.
  - A Bourbon 2014 CSV at $55m capitalises **~£33k**, vessel only.
- **PLSV:** values above the 2012 newbuild price reflect today's tight market at an 8% discount rate. No PLSV transaction exists to test them, so they are model-only and sensitive to life and rate.

**Economic life per row** `[A]` (8% annuity method):

| Row | Life (years) | Evidence | Test against transactions | Alternative / what would move it |
|---|---|---|---|---|
| NS large PSV | **25** | MSI: vessels older than 15 years struggle for work in Northern Europe and migrate to the Middle East/Asia `[E]` (S38). Operator caps: ADNOC 20, ONGC 21, Aramco 23 `[E]`; Petronas 20 (since 2022). Petrobras' PSV 4500/3000 tenders cap age at 20 years `[F]`. The second life abroad is inside the 25 years | A 2013 PSV at $21m capitalises ~£17.7k over 12 years left, about the term mid-cycle (£17k × 87%), so 25 years is consistent. The GEOS sales ($27–28m) sit above the mid-cycle model value ($19m), but they capitalise today's term level (~£19.3k), not a longer life | None; shorter for UK spot-only tonnage |
| NS AHTS (large) | **25** | As PSV. Scrap value is negligible (MSI: ~$0.5m per OSV), so exit is by uncompetitiveness, not scrapping | DDW 200 t units (15–16 yrs, $21.6–23m) already imply ~£31k at 25 years, against a £38k mid-cycle. **At 30 years the same prices imply ~£28k** `[A]`. Buyers do not pay for a longer life | None |
| NS CSV (150–250 t) | **25** | No age cap found. High-end CSVs get mid-life upgrades | Bourbon Evolution 805/806/808 (2014, 150 t) at $46.5–60.4m vs a model value of ~$85m at 25 years (13 left, mid-cycle £45k × 80%) and ~$101m at 30 years `[A]`. The market is below even the 25-year value | 30 years only with transactions at or above the 25-year model value |
| Brazil PSV / AHTS | **25** | Petrobras prefers newbuilds for fleet renewal; the new PSV tenders cap age at 20 years `[F]` | Tidewater–WSUT ($34.6m average EV per PSV incl. backlog) cannot isolate life | None |
| Brazil RSV | **25** | No evidence either way | No transaction | `[?]` |
| Brazil PLSV | **25** | Seagems' Extended Dry-Docking (EDD) programme is approved up to 20 years of age for its five 550 t Panama-flagged PLSVs (S60): one fewer SPS docking in each vessel's life. It lowers docking capex and supports working to the end of 25 years, not a longer life | Model value at 25 years is already ~30% above the 2012 newbuild price; 30 years would add ~$60m a vessel | 30 years only if a class extension beyond 25 years is approved **and** Petrobras accepts the vessels on post-2032 contracts |

- **Reading for IAF:** 25 years is not a conservative convention for this market. Where transactions exist (PSV, AHTS, CSV), buyers pay at or below the 25-year model value at mid-cycle rates; the GEOS PSV sales are the exception, and they price today's term rate. A 30-year life would push model values further above what the market pays, unless mid-cycle rates were cut at the same time. DOF's 27.5–30-year cases therefore stay sensitivities, not Base. No open route to a longer life is left: the Seagems EDD approval lowers docking capex, not life.

## Scenario definitions

| Scenario | Weight (convention) | Oil BBB scenario | Rig BBB scenario | Catalyst(s) | Mechanism | Earliest | Signposts |
|---|---|---|---|---|---|---|---|
| **Bear** | 25% | Bear (Brent 65 / 60 / 60; mid-cycle 60) | Bear (FID deferrals; NCS HE MCU 92 / 88 / 83%; drillships 380 / 375 / 360) | **Demand:** oil Bear cuts UK drilling and late-window FIDs. Petrobras trims its front-loaded plan (capex $29.5bn in 2027 → $17.8bn in 2031; analysts call it more oil-price-dependent `[E]`), rig demand sits at the low end (20 rig-years), OSV tendering thins after the current PSV round (30 new charters, not more), and the rest of the 2028 PLSV roll re-prices ~10% below the round (Safira at ~$281k is a cheaper alternative). **Supply:** the AHTS tonnage that arrived in Jun–Sep 2026 stays in the North Sea; 12 Brazilian-built PSVs (local-content priority) displace foreign vessels back to the North Sea; ~30 CSV newbuilds deliver in 2027–28; global PSV deliveries 2028–30 (COSL 46, Capital Offshore, Union Vega) | NS PSV spot back to the 2024–25 band (£10–11k); AHTS ~£35–45k (October 2026 is the template); CSV rates fall toward asset-implied levels; Brazil PSV/AHTS slip 10–20% on re-tenders; the rest of the PLSV roll at ~$270k | Q1 2027 (AHTS: under way) | Large AHTS monthly avg < £50k for 3 months (Oct = month 1; Nov = month 2 on Clarksons `[E]`) · NS large PSV spot < £12k in Q2/Q3 · ≥ 3 large PSVs return from Brazil in a quarter · a Petrobras capex cut > 10% at a plan revision (PN 2027–31: not crossed, E&P +12%) · no Petrobras OSV tender beyond the PSV round by Q2-27 · NCS HE rig MCU < 92% · rest of the PLSV roll < $270k |
| **Base** | 50% | Base (80 / 73 / 72; mid-cycle 70) | Base (NCS HE 97 / 96 / 93%; Brazil flat at 35 drilling; drillships 420 / 455 / 470 at 93 / 95 / 94%) | NCS well campaigns, Equinor/Aker BP/Vår term demand and Harbour's Norge campaign absorb PSVs into 2027; the UK is spot-heavy with rising P&A and its first multi-year terms. AHTS supply has answered the 2026 scarcity: rates normalise but stay above 2022–25. Petrobras has restarted OSV tendering (PSV 4500/3000, bids 17 Nov); PN 2027–31 holds production at 3.1–3.2 mboe/d with nine new systems, E&P capex +12% and subsea scope +17%: a 2027 plateau and 2028–29 FPSO recovery. The 2028 PLSV round prices at ~$300k | PSV spot ~£18.5k in 2027, then £16.5k; term ~£19–19.5k; AHTS £60k / £65k / £60k; Brazil PSV ~$38–40k; RSV/PLSV contracted | Ongoing | Q2-27 PSV spot avg £20–28k · H1-27 large AHTS avg £50–75k · NCS term PSV NOK 230–265k for 2027 starts · Petrobras PSV bids (17 Nov) at $36–42k · PN 2027–31 E&P capex within ±10% (**+12%**, just above the band; Petrobras attributes part of it to inflation and FX, production is flat and the OSV target fell 40 → 30: read as Base) |
| **Bull** | 25% | Base or Bull (2027 80–118) | Bull (drillships 450 in 2027, MCU 97% by 2028; FIDs) | **Demand:** PN 2027–31's subsea scope (~7,000 km, +17%), exploration (+40%, ~50 wells incl. 15 on the Equatorial Margin) and decommissioning (27 platforms) turn into OSV tenders beyond the 30 charters; Guyana/Suriname and West Africa grow; NCS well campaigns, rig moves and floating-wind mooring. **Supply:** no orders for the focus regions; attrition (fleet > 20 yrs from 25% to 31% of tonnage `[E]`); net departures from the North Sea, as the PSV 4500/3000 4-year terms pull PSVs to Brazil via Brazilian-flag owners; no 550 t PLSV newbuilds | NS PSV spot toward newbuild parity (£21–23k); term £21–23k; AHTS stays > £100k; Brazil PSV $42–47k; the rest of the PLSV roll at ≥ $330k (the level of the 2028 round's first published bids) | Q1 2027 | Petrobras OSV tenders beyond the 30 charters (PN 2027–31: target 30, not met) · net departures ≥ 3 large PSVs per quarter · large AHTS > £100k through H1-27 · NCS term PSV > NOK 275k · rest of the PLSV roll > $320k · Petrobras PSV bids > $42k · first large AHTS or PSV order at > $45m by a North Sea owner |

## Paths per row — utilization % / rate k/day, point (range)

| Scenario | Row | 2027 | 2028 | 2029 | 3-yr avg | Mid-cycle |
|---|---|---|---|---|---|---|
| Bear | NS large PSV — spot (£) | 62 (58–66) / 11.0 (9.0–13.0) | 58 (54–62) / 10.0 (8.0–12.0) | 58 (54–62) / 10.0 (8.0–12.0) | 59 / 10.3 | 62 / 11.0 |
| **Base** | **NS large PSV — spot (£)** | **75 (71–79) / 18.5 (15.5–21.5)** | **74 (70–78) / 16.5 (13.0–20.0)** | **74 (70–78) / 16.5 (13.0–20.0)** | **74 / 17.2** | **70 / 14.0** |
| Bull | NS large PSV — spot (£) | 78 (75–82) / 21.0 (18.0–24.0) | 80 (77–84) / 23.0 (19.5–26.0) | 80 (77–84) / 22.0 (19.0–25.0) | 79 / 22.0 | 76 / 17.0 |
| Bear | NS large PSV — term (£) | 84 (82–86) / 16.5 (15.5–17.5) | 82 (79–85) / 15.0 (14.0–16.5) | 80 (77–83) / 14.5 (13.0–16.0) | 82 / 15.3 | 83 / 14.5 |
| **Base** | **NS large PSV — term (£)** | **88 (86–90) / 19.5 (18.0–21.0)** | **89 (86–91) / 19.0 (17.5–20.5)** | **89 (86–92) / 19.5 (17.5–21.5)** | **89 / 19.3** | **87 / 17.0** |
| Bull | NS large PSV — term (£) | 91 (89–93) / 21.0 (20.0–22.0) | 92 (90–94) / 22.0 (20.5–23.5) | 92 (90–94) / 23.0 (21.0–25.0) | 92 / 22.0 | 90 / 19.5 |
| Bear | NS AHTS — spot (£) | 52 (47–57) / 45 (35–55) | 50 (45–55) / 38 (30–46) | 50 (45–55) / 35 (28–42) | 51 / 39 | 52 / 30 |
| **Base** | **NS AHTS — spot (£)** | **62 (57–67) / 52 (40–65)** | **64 (59–69) / 65 (48–82)** | **65 (60–70) / 60 (45–75)** | **64 / 59** | **60 / 38** |
| Bull | NS AHTS — spot (£) | 70 (65–75) / 120 (100–145) | 72 (67–77) / 110 (90–135) | 72 (67–77) / 100 (80–125) | 71 / 110 | 66 / 50 |
| Bear | NS CSV — vessel only (£) | 78 (74–82) / 45 (40–50) | 74 (70–78) / 40 (35–45) | 72 (68–76) / 38 (33–43) | 75 / 41 | 75 / 38 |
| **Base** | **NS CSV — vessel only (£)** | **85 (82–88) / 55 (48–62)** | **83 (80–86) / 52 (45–59)** | **82 (78–86) / 50 (43–57)** | **83 / 52** | **80 / 45** |
| Bull | NS CSV — vessel only (£) | 90 (88–92) / 62 (57–67) | 90 (87–93) / 65 (59–71) | 89 (86–92) / 65 (59–71) | 90 / 64 | 85 / 52 |
| Bear | Brazil PSV ($) | 80 (78–82) / 33 (31–35) | 77 (74–80) / 31 (28–34) | 77 (74–80) / 31 (28–34) | 78 / 31.7 | 78 / 31 |
| **Base** | **Brazil PSV ($)** | **84 (82–86) / 38 (35–41)** | **83 (80–86) / 38 (35–42)** | **85 (82–88) / 40 (36–44)** | **84 / 38.7** | **83 / 36** |
| Bull | Brazil PSV ($) | 87 (85–89) / 42 (40–44) | 89 (87–91) / 45 (42–48) | 90 (88–92) / 47 (43–51) | 89 / 44.7 | 87 / 41 |
| Bear | Brazil AHTS ($) | 80 (78–82) / 58 (52–64) | 78 (75–81) / 55 (48–62) | 78 (75–81) / 55 (48–62) | 79 / 56 | 78 / 55 |
| **Base** | **Brazil AHTS ($)** | **84 (82–86) / 70 (62–78)** | **84 (81–87) / 70 (62–80)** | **85 (82–88) / 72 (63–82)** | **84 / 71** | **83 / 62** |
| Bull | Brazil AHTS ($) | 87 (85–89) / 78 (72–84) | 88 (86–90) / 82 (75–90) | 89 (87–91) / 85 (77–93) | 88 / 82 | 87 / 70 |
| Bear | Brazil RSV ($) | 88 (86–90) / 95 (90–100) | 85 (82–88) / 92 (85–98) | 83 (80–86) / 92 (85–98) | 85 / 93 | 85 / 90 |
| **Base** | **Brazil RSV ($)** | **92 (90–94) / 105 (100–110)** | **91 (89–93) / 107 (100–115)** | **90 (87–93) / 110 (102–118)** | **91 / 107** | **89 / 100** |
| Bull | Brazil RSV ($) | 94 (92–96) / 112 (107–117) | 94 (92–96) / 118 (110–125) | 94 (92–96) / 122 (113–130) | 94 / 117 | 92 / 110 |
| Bear | Brazil PLSV ($, 100%) | 92 (90–94) / 275 (265–285) | 86 (82–90) / 270 (255–285) | 84 (80–88) / 265 (245–285) | 87 / 270 | 82 / 215 |
| **Base** | **Brazil PLSV ($, 100%)** | **95 (93–97) / 285 (275–295)** | **92 (88–95) / 295 (280–325)** | **91 (87–95) / 300 (280–335)** | **93 / 293** | **88 / 250** |
| Bull | Brazil PLSV ($, 100%) | 96 (94–98) / 295 (285–305) | 96 (93–98) / 335 (305–365) | 95 (92–97) / 345 (305–385) | 96 / 325 | 92 / 300 |

**Stubs (Q4-26, identical across scenarios):**
- **NS spot rows:** October actual (*Seabreeze*) plus the rest of the quarter at the Base winter level `[A]` (the mean of Base Q4-27 and Q1-27); for AHTS, November is taken from the Clarksons print.
  - PSV rate (19.52 + 2 × 14.8) / 3 = **16.4**; utilisation (82 + 2 × 72) / 3 = **75**.
  - AHTS rate (43.79 + 24.5 + 61.5) / 3 = **43** (November NOK 310k ≈ £24.5k `[E]`, held for the month as rates kept falling; December at the 16 Nov Base winter level, (65.4 + 57.6) / 2; at the 18 Nov level, (56.7 + 49.9) / 2 = 53.3, the stub is 40.5, −6%, below the minimum, so 43 is kept); utilisation (42 + 42 + 61) / 3 = **48** (November at the October level `[A]`; no print).
  - Cross-checks: October × the 2025 Nov/Oct and Dec/Oct ratios (n = 1) give PSV 16.4. AHTS with December at the 2025 Dec/Nov ratio (1.22) on November gives 33. Stub ranges: PSV 15.3–16.4; AHTS 33–47. The November *Seabreeze* replaces the November estimates.
- **NS PSV term:** rate **18.3** (no priced term print since 17 Oct; the six-month median is £18.4k). Utilisation **93** = the latest observed quarter, Tidewater Q3 92.6% `[F]`; Q3 is the seasonal high, Q4-25 was 87.7%.
- **PLSV: 300** = the six-month Petrobras leading edge: the 2028 round's median, n = 4 ($295–309k; start Jan 2028, inside the ~18-month window). Mechanical; no Q4-26 PLSV day is open. The stub sits above Base 2027 (285) because 2027 has no new-start contracts: open 2027 PLSV days are bridges, such as Jade's gap from Jul 2027 to its new contract in Jan 2028, and Petrobras has priced such bridges as extensions at in-force levels (Buzios, Recife and Olinda were extended to Jan 2028; rates undisclosed).
- **PLSV utilisation:** 2027 Seagems firm cover is ~92%, because Jade's contract ends in Jul 2027; Base 95% assumes Jade is bridged at least half the gap, as Petrobras did for DOFCON, and Seagems now expects it to be employed in the gap (Q3 report, 27 Nov `[E]`); Bear has Jade idle. 2028–29: Jade is booked from Jan 2028 for 4 years (subject to signature), so Bear carries signature and mobilisation risk and the five Seagems re-contracts (Apr–Sep 2028) with gaps.

**Secondary rows (Base, point (range), low confidence):**
- **NS medium PSV spot:** £13.0k (10–16) each year. 2026 Jan–Oct monthly mean ~£15k; October £17.4k at 78% `[F]`.
- **Guyana/Suriname large PSV:** $36k (32–40) / $37k / $38k.
  - Tidewater Americas PSV > 900 m² realised $34.2k at 81.1% active utilisation in Q3 `[F]`. From Q3 that region includes WSUT (Brazil), so it is more Brazil-weighted.
  - Demand is still adding up (the fifth Stabroek FPSO, Errea Wittu, first oil guided Q4-26). DS-18 leaves Suriname after May 2027 (rig baseline), a small offset in H2-27.
  - DOF has two AHTS on Caribbean project work, 150 days combined, $15–25m (≈ $50–83k per vessel-day, project scope) `[F]`. This is context for a Guyana/Suriname AHTS row, which is not set.

**Contract cover per row and year `[A]` unless stated** (this is why the spreads differ):
- **NS PSV spot pool:** no cover. The spread is wide from 2027.
- **NS PSV term fleet:** ~71 / 50 / 35%.
  - Five-year Equinor terms: North Barents, Sygna Tide, Polaryssel.
  - 2027 one-well terms: Energy Swan, Viking Queen and Aurora Galaxy (Ross Offshore for Harbour's Norge campaign, ~265–290 days from Jan 2027).
  - Equinor extensions into 2027–28: Viking Avant, Havila Charisma, Havila Foresight, Skandi Flora, Skandi Mongstad, Island Crusader, Kongsborg, Edda Fram.
  - UK: Falcon Tide and Forth Tide (EnQuest) to Sep/Oct 2027; the medium PSVs Havila Fanø and Herøy (NEO NEXT+) to Sep 2029, outside the large-PSV fleet.
- **NS AHTS:** mostly spot.
  - DOF's AHTS fleet has "very strong" cover for 2027–28: 11 AHTS on contracts beyond mid-2029 (Brazil and international); Skandi Vega (Equinor) to Q3 2029; Skandi Mariner to Q3 2028; two AHTS on > 1-year terms from Q1-27 `[F]` (S59, S60).
  - The Equinor AHTS term tender (1/3/5 years) is not yet awarded.
- **NS CSV:** ~70 / 45 / 25%.
  - Firm work: Normand Sentinel to end-2027; Navigator 450 days from Q2-26; DOF's I-class LOI for H1-28 (award due mid-Nov); DOF's Q1-27 decommissioning campaign; Skandi Nomad to Nov 2027.
  - Skandi Constructor firm to Apr 2028 (region `[?]`) and a 7-year contract for one smaller DOF CSV (below the row class) are both below the 2 pp minimum.
- **Brazil PSV/AHTS:** ~75 / 55 / 35%. DOF starts 5 AHTS on new 4-year Petrobras contracts in 1Q27 "at better terms" `[F]`.
- **Brazil RSV:** ~85 / 70 / 55% (DOF: 3 more RSVs on 4-year contracts from 1Q27 `[F]`).
- **Brazil PLSV, vessel by vessel:**
  - **Seagems `[F]`:** contract ends Jade Jul-27 (new 4-year contract from Jan 2028 at $309k, subject to signature); Diamante and Topazio Apr-28; Esmeralda and Rubi May-28; Onix Sep-28. Cover **~92% in 2027, ~53% in 2028, ~17% in 2029**.
  - **DOFCON `[F]`:** Buzios, Recife and Olinda are extended to Jan 2028, then on new 4-year contracts (subject to signature); Açu is on its 2024 contract to mid-2029; Vitória and Niterói are on 3-year contracts from 1Q27. Cover ~97 / 100 / 92%.
  - **Subsea7 (4) `[A]`:** three 3-year and one 4-year contract from 2025, so ~100 / 60 / 15%.
  - **Fleet level (16 named high-spec PLSVs) `[A]`:** **~95 / 73 / 44%**. Lot 5 is Safira, a 300 t HLS newbuild, contracted 4 years from Q4 2028 (+1 unit, ~0.2 vessel-years in 2028, 1 in 2029; contracted, so it does not lower fleet cover).
  - **The rest of the 2028 roll is the PLSV swing point:** five Seagems vessels (Apr–Sep 2028) and Subsea7's three 3-year contracts. Petrobras has not yet tendered them.

**Anchor-to-estimate rate bridges (Base 2027):**
- **NS PSV spot, £18.5k:**
  - Anchor: *Seabreeze* Jul–Oct mean £19.6k at 76% `[F]`; de-seasonalised ~£20.9k (Q3/Q4 factor 0.94), or ~£17.8k on May–Oct (the Q2 factor 1.46 pulls May–Jun down) `[A]`.
  - 2026 full year ~£16.8–17.1k, with Nov–Dec at £13.2–15.0k: the weak Q1-26 (£10.5k) holds it down.
  - Supply: Capital Offshore's 9 PSV deliveries in 2027 (global, not assigned to the North Sea); Aurora Galaxy arrives on term (supply and demand together). Demand: NW Europe moored semis +~1 rig-year; term absorption takes ≥ 3 PSVs out of the spot pool.
  - Partial persistence of the H2-26 tightness gives **£18.5k** (range 15.5–21.5), against 2026's ~£17k.
- **NS PSV term, £19.5k:**
  - 2027-start leading edge: Energy Swan ~£20.6k ($27.2k, NOK 262k; $8.7m firm over ~320 days incl. a one-month October charter, B). If the October month earned ~$35k, the 290-day NCS leg is ~£20.0k.
  - The five-year Equinor terms, at NOK 230–240k (£18.0–18.8k), carry a duration discount.
  - Cross-checks: Tidewater Europe/Med PSV > 900 realised $24.9k ≈ £18.8k in Q3 (fleet average incl. older contracts); GEOS PSV sales capitalise ~£19.3k.
  - Weighting 2027 starts over five-year terms gives **£19.5k**.
- **NS AHTS spot, £52k** (turn call 18 Nov; was £60k under the 16 Nov rule):
  - 2026 Jan–Oct mean £106.6k, inflated by the Rosebank hook-up and the Q1 rig-move cluster. October £43.8k at 42% `[F]`; November ~£24.5k and falling (Clarksons `[E]`).
  - 2027 demand: three moored-semi arrivals (Endurance Q2, Barents Jun, Beacon Pacific Q3, ~3 AHTS × 3–5 days each), the Hercules tow-out (Q1) and well-to-well moves.
  - Supply: the 9 Jun–Sep arrivals are still in the pool (October net −2, one AHTS); term lock-ups (DOF; Equinor tender pending) are the offset.
  - Result: **£52k** on the 18 Nov turn call (Interface): Q1-27 at £49.9k no longer assumes a winter rebound above October's level; the December *Seabreeze* and the Equinor award are the reversal tests.
- **NS CSV:** **£55k ($73k)**, low confidence.
- **Brazil PSV, $38k:** Petrobras reference $40.7k (Apr-25); Tidewater "> $42k" medium `[E]`. The 17 Nov bid opening is the first print (ranking not public by 28 Nov; ceilings TDA $35.45k / CDE $43.59k).
- **Brazil AHTS, $70k:** DOF $82.2k blended incl. ROV; the Petrobras AHTS newbuild tender was cancelled 19 Jun 2026 `[F]`, so there is no new Brazilian-built AHTS supply.
- **Brazil RSV:** **$105k**.
- **Brazil PLSV:** Base 2027 **$285k** = in-force contracts.
  - Seagems contractual $269–289k (avg ~$285k, n = 6); realised $278–281k (Q4-25 to Q2-26) and ~$289k per operating day in Q3-26 `[F/B]`.
  - The 2024 tender gave ~$274k (six 3-year contracts, ~$1.8bn) `[B]`. Subsea7's 2025-start awards (~$263k incl. services) are comparable. DOFCON earns ~$180–245k at 100% until Jan 2028 (smaller/older lay systems `[B]`).
  - 2028 round: Jade $309k (550 t), Buzios $305k (650 t), Recife and Olinda $295k (300–340 t); median $300k, n = 4 (C, corroborated by DOF, B). Base 2028 $295k and 2029 $300k stand (+1.7% / 0% vs the median; Jade +4.7%).

**PLSV mid-cycle:**
- Anchors: the previous contract round averaged $200.8k (Q2-24). Convention newbuild parity at today's cost is $205–226k. The 2024 round was ~$274k. **Today's level is ~$300k (2028 round).**
- No 550 t PLSV newbuild is on order (Safira is a cheaper 300 t horizontal-lay unit). Four-year Petrobras terms do not finance a $350–425m vessel with a ~3-year lead time, so supply cannot respond inside the window.
- **Base $250k** sits between parity and today (the 2028 round moves that midpoint by ~3%, below the 5% minimum).
- **Bear $215k** ≈ parity and the previous round + inflation.
- **Bull $300k** = today's level holds.
- **Alternative anchors for IAF:** $300k (today) and $205k (parity / previous cycle).

**Base vs owner guidance:**
- **Tidewater:** guides 2027 revenue $1.70–1.75bn (2026: $1.43–1.44bn, incl. WSUT for a full year) and 51–53% gross margin. Its worldwide leading-edge term rate is $27.4k (+12.5% q/q), and its earlier guided path was +$3–4k/day a year in 2027–28 `[E]`. Base sits below that globally; the NS PSV rows are close to it.
- **DOF:** "the market environment remains supportive". Its firm 2027 backlog equals 72% of the mid-point of its 2026 revenue guidance `[E]`.
- **Solstad Maritime:** "well positioned for 2027" `[E]`.
- **AHTS Group (26 Nov):** "vessels in short supply and rising day rates" `[E]`, about global term rates for large AHTS; the NS AHTS spot row is a winter-pool call (its own October figures: 64% at $39.4k per contract day).
- Base is set from cover, tenders and fixtures, not from guidance.

**Forecast vs actual (2026, partly observed):** large PSV Jan–Oct mean £17.5k; with Nov–Dec at the Base winter level (14.8) the year is ~£17.1k (17 Oct estimate ~£16.6k). Large AHTS Jan–Oct mean £106.6k; **~£96.0k** for the year with November at £24.5k `[E]` and December at £61.5k (~£93.4k with December at £29.9k).

## Market check

| Row | Utilization latest (month, series) | Leading-edge median / range / n (6 mo) | Trend 6–12 mo | Cover 2027 / 28 / 29 | Base 2027 vs leading-edge |
|---|---|---|---|---|---|
| NS large PSV — spot | **82% (Oct)**; Sep 80, Aug 79, Jul 62, Jun 65, May 68 (Seabrokers) | Monthly avgs May–Oct: median £20.0k; Oct £19.5k (fixtures £11.9–41.3k); Sep £22.3k | 2026 Jan–Oct mean £17.5k, +56% vs 2025 same months; H2 firmer than Q2 | spot pool — | 18.5 vs Jan–Oct mean 17.5 (+6%); vs Jul–Oct 19.6 (−6%) |
| NS large PSV — term | Tidewater Eur/Med PSV > 900: **92.6% (Q3)**, 88.5% (Q2); GEOS fleet 93.3% (Q3; TCE $21.2k); Havila 95.5% (Q3) | 2027 starts: £20.6k (n = 1, B); all terms: median £18.4k / £18.0–20.6k / n = 3. No priced print since 17 Oct (extensions all D). Tidewater Eur/Med realised $24.9k ≈ £18.8k (Q3) | Firming; one-well 2027 terms on the NCS; first multi-year UK terms | 71 / 50 / 35 `[A]` | 19.5 vs 20.6 (−5%) |
| NS AHTS — spot | **42% (Oct)**; Sep 61, Aug 73, Jul 55, Jun 80, May 53; Nov `[?]`; AHTS Group global fleet 64% (Oct), 75% (Sep) | Monthly avgs May–Oct: median £106.4k; Oct £43.8k (fixtures £21.9–71.6k), lowest since Sep 2025. Nov: ~NOK 310k ≈ £24.5k (Clarksons, early Nov, C), then the year's lowest NCS rate (16 Nov, level `[?]`). Term context (D/B): DOF AHTS > 1-year terms from Q1-27 at ~$41–68k; Skandi Mariner ~$33–55k (Q2-27 to Q3-28) | Record H1; break in Oct as arrivals landed; −40% in three weeks to mid-Nov | ~0 (DOF's AHTS mostly termed out) | 52 vs Jan–Oct 106.6 (−51%); vs Oct 43.8 (+19%); vs Nov ~24.5 (+112%) |
| NS CSV | Sea1 subsea 100% (Q2); Westwood ROVSV 75% (2025); DOF fleet 86% (Q3, all segments) | No 2026 NS vessel-only fixture with a disclosed rate (n = 0). H1-25 class levels (Fearnley Offshore Supply) `[E]`: 150 t AHC often > $60k (≈ £45k), 250 t AHC often > $80k (≈ £60k) | Softening into the newbuild wave; high-end employed (Normand Maximus with Saipem from Mar 2027) | 70 / 45 / 25 `[A]` | 55 vs ~45–60 (grade C): inside the band |
| Brazil PSV | Low-to-mid 80s `[E]` | Ref. $40.7k (Apr-25, basis `[?]`); Tidewater > $42k (medium) `[E]`; n < 3. **Ceilings for the 17 Nov round: PSV 4500 TDA $35.45k / CDE $43.59k; PSV 3000 TDA $29.85k / CDE $37.99k** `[E]`; ranking not public | Plateau; tenders restarted (PSV 4500 × 5 lots, PSV 3000 × 2) | 75 / 55 / 35 `[A]` | 38 vs ~40 (−5%) |
| Brazil AHTS | Low-to-mid 80s `[E]` | $82.2k blended incl. WROV (May-25 `[B]`); Westhon $49.5k / $65.1k (`[C]`, undated) | Firm; DOF's 5 new 4-year contracts from 1Q27 "at better terms" | 75 / 55 / 35 `[A]` | 70 vs ~75 vessel-equivalent |
| Brazil RSV | `[A]` ~92% | ~$108k / $102–127k / 4 | Firm; 12-year newbuild terms | 85 / 70 / 55 `[A]` | 105 vs 108 (−3%) |
| Brazil PLSV (100%) | Seagems 98.6% (Q3), 93.7% (Q2) technical | **2028 round: $300k / $295–309k / 4** (Jade 550 t $309k; C, corroborated by DOF, B); lot 5 Safira (300 t HLS) ~$281k (B). In force: Seagems contractual avg ~$285k / $269–289k / 6 | +42% from $201k (Q2-24) in the 2024 round; a further +5% in the 2028 round | Seagems **92 / 53 / 17** `[F]`; fleet ~95 / 73 / 44 `[A]` | 285 vs 300 (−5%; 2027 has no new starts); Base 2028 295 vs 300 (−1.7%) |

**Anchors:**
- **NS PSV:** floor £9.2k; newbuild parity £20.2k (convention) / £23–25k (Tidewater); asset-implied £17.7k (Bourbon auctions) and **£19.3k (GEOS sales)**. The Base term (£19.5k) and the Base 2027 spot (£18.5k) sit just below convention parity, so there is no newbuild trigger yet.
- **NS AHTS:** floor £11.4k; newbuild parity ~£46.5k (at ~$90m, China `[E]`); asset-implied ~£32k (the alternative mid-cycle). 2026 values were flat at $21.6–23m for 200 t-class units.
- **Brazil PSV:** foreign-built parity $27.7k < Base $38k < Brazil-built parity $41.7k < implied Petrobras newbuild charter $52–60k.
- **Brazil PLSV:** floor $90k < newbuild parity $205–226k (today's cost `[A]`) < Base mid-cycle $250k < today's $300k. Today is above parity, but only Safira (300 t, Q4-28, contracted) responds inside the window.

## Drivers

### Oil and rig input and translation

| Input (Oil BBB 28 Nov; Rig BBB 28 Nov) | Supply effect |
|---|---|
| Brent Base 80 / 73 / 72; mid-cycle 70; long end Dec-28 72.08, Dec-29 70.20, Dec-30 68.83 (within $0.7 of 10 Nov) | FIDs and tenders run on the long end and mid-cycle, which sit at Petrobras' planning range (PN 2026–30 used $70 for 2027–30 `[E]`; the PN 2027–31 assumption is in a chart, not read `[?]`) and far above offshore breakevens ($30–40 `[E]`, rig baseline; Petrobras' own CTPP $31/boe). NCS sanctioned projects and Petrobras capex are protected. Only spot-exposed UK activity is marginally weaker. **Not material: agrees with the oil baseline's "Unchanged"** |
| Brent Bear 65 / 60 / 60; Bull 118 / 102 / 90 | Bear: UK drilling and exploration fall with a 6–18 month lag; Petrobras' front-loaded capex (2027 $29.5bn → 2031 $17.8bn) is the first to be trimmed; hits 2028–29. Bull: cash flow lifts tenders with a lag. The Bear catalyst (a deal) is not closer per the oil baseline of 28 Nov |
| Diesel crack 58 / 41 / 33; TTF gas path added (oil 28 Nov) | Fuel is paid by charterers on North Sea time charters and supplied by Petrobras in Brazil. No rate effect; TTF has no OSV read (NCS gas drilling is booked) |
| **NCS HE semis: net +1 in 2027 vs 2026.** In: Transocean Endurance (Equinor, Q2-27), Transocean Barents (Vår, Jun 2027–Jun 2030). Out: **Hercules to Canada in Q1-27**. Deepsea Atlantic (with ~60 days of Equinor UK P&A from Oct 2027) and Spitsbergen to Dec 2027; Nordkapp to end-2028; Norge (Harbour) to Oct 2028, options to Mar 2029, then Shell Mar–Jul 2029. NCS HE MCU 97 / 96 / 93% | **PSV:** 2–3 PSVs per semi campaign (DNO/Yantai 3; Ross/Harbour for Norge 3) `[F]`; NCS PSVs are often shared, so 2–3 `[A]`. Net 2027 vs 2026: Endurance ~0.75 + Barents ~0.6 − Hercules ~0.85 ≈ +0.5 rig-years, i.e. ~+1–1.5 PSV-years. **AHTS:** two arrival hook-ups plus one tow-out in 2027 (~3 AHTS × 3–5 days each) and ~3–5 moored well-to-well moves a year per semi `[A]` |
| **UK: Beacon Pacific** (stranded CIMC 6G HE semi, likely moored `[A]`), six firm wells for Serica from Q3 2027, options incl. P&A; VALARIS Norway (Ithaca, Q2-27, ~200 days); VALARIS 122 (INEOS, DK from Feb 2027, UK from Jul 2027); Valaris 248 P&A (41 wells from Apr-27) and the SNS P&A award; Intrepid moves UK → NO in Q3-27 | **PSV:** +~1–1.5 PSV-years in H2-27 (Beacon Pacific); jackup campaigns ~1 PSV each. Together with the NCS line, NW Europe moored semis are +~1 rig-year in 2027 vs 2026 (≈ +2–3 PSV-years; ~2 pp of a 100+ vessel large-PSV fleet `[A]`). **AHTS:** one more arrival positioning (Q3-27) and rig moves. Supportive; below the 2 pp / 5% minimums on its own |
| NCS jackup P&A from Q3-27 (Noble Interceptor, Ekofisk, 670 days; a DNO well first) | P&A supply and standby PSV demand; shifts some UK work toward the NCS in H2-27 |
| Brazil: 47 operating / 35 drilling (1 Nov), flat; outstanding Petrobras rig-days 2027 210, 2028 1,185, 2029 780; Ventura's DS Carolina and SSV Victoria restart Jan 2027 after yard stays; PN 2027–31 rig demand 20–28 rig-years over five years (was 23–28) `[E]`, ~50 exploration wells (+25%); DS-8 to Shell Brazil (Mar 2027); DS-17 Equinor to Jan 2028 | Flat drilling-support PSV demand (the two Ventura restarts add ~2 PSV-years in 2027 `[A]`, below the minimum; the lower floor is a 2029–31 Bear risk); AHTS demand stays FPSO/mooring-driven. Drillship rates do not change OSV demand |
| Guyana/Suriname: DS-18 (Petronas) to May 2027, then to the US Gulf | −1 drillship in Suriname from mid-2027: a small PSV demand offset (~1–2 PSVs `[A]`) for the secondary row; not material |

**Political line (Brazil):** Lula was re-elected on 25 Oct (51.79%) `[F]`, so management and policy continue: CEO Chambriard stays and local content is kept. PN 2027–31 (23 Nov) answered the open question: E&P keeps > 70% of capex and rises ~12%; refining (RTC $24bn) grows beside it. Petrobras also approved extraordinary shareholder pay of R$15.6bn (23 Nov) `[F]`. BRL is weaker (USD/BRL 5.59 on 12 Nov), which lowers the USD cost of Brazilian crew. There is no rate effect.

**Operational line:** no war or force-majeure impact in the focus regions. Equinor's Bacalhau FPSO (Brazil) is shut 5–8 weeks after a dropped object (18 Nov) and Visund ~2 months after a fire (4 Nov) `[F]`: production effects, no OSV demand change. Tidewater books Middle East conflict costs (~$19.8m in 2026) outside the focus regions.

### Demand in vessel-days

- **North Sea — NCS:**
  - Secured: Equinor/Aker BP/Vår term demand (5-year PSV terms; Aker BP's 4-year PSV frame).
  - **Harbour's Transocean Norge campaign** takes three PSVs via Ross Offshore (Energy Swan, Viking Queen, Aurora Galaxy; ~265–290 days from early Jan 2027) `[F]`. That is ~800–870 PSV-days of well support, and the second 3-PSVs-per-semi calibration point after DNO/Yantai.
  - Equinor keeps extending incumbents (Viking Avant, Havila Charisma, Havila Foresight, Skandi Flora, Skandi Mongstad, Island Crusader, Kongsborg, Edda Fram) into 2027–28: term demand rolled, not added.
  - Rig changes: Endurance and Barents in, Hercules out (see the table): net +~0.5 rig-years in 2027 and +~1 in 2028.
  - Norway spot runs above the UK (Feb NOK 168k ≈ £13.2k vs UK ~£10.8k, SSY `[F]`).
- **North Sea — UK:** declining exploration drilling, rising P&A, and term appetite.
  - P&A: Valaris 248 from Apr-27; NEO NEXT+ riserless P&A (Hornbeck) from Q2-27. Beacon Pacific (Serica) from Q3-27.
  - Terms: NEO NEXT+ moved Havila Fanø and Herøy to 3-year terms to Sep 2029 (~730 PSV-days a year secured); EnQuest extended Falcon Tide and Forth Tide to Sep/Oct 2027; Peterson extended Havila Borg (SNS) to Sep 2027 `[F]`.
  - Jackdaw has production approval; the Rosebank decision is expected by end-2026 `[E]`.
- **AHTS (North Sea):** lumpy (rig moves, hook-ups).
  - 2027 rig moves: Hercules tow-out (Q1), Endurance (Q2), Barents (Jun) and Beacon Pacific (Q3), plus moored well-to-well moves.
  - Equinor's AHTS term tender (1/3/5 years, start Jan-27 or Q3/Q4-27) had bids due 3 Nov; nothing was awarded by 28 Nov. An award of several vessels would take high-end units out of the spot pool and is the main near-term support for the spot row.
  - DOF has locked AHTS into term: Skandi Mariner to Q3 2028; two AHTS > 1 year from Q1-27; Skandi Vega to Q3 2029 `[F]`. Solstad Maritime's Q3 record came from its NS AHTS spot/project fleet `[F]`, i.e. from the strong Jul–Sep spot months.
- **Subsea/CSV:**
  - DOF: LOI for an I-class vessel in H1-28 ($50–100m incl. project services; full award due mid-Nov, not seen by 28 Nov); North Sea decommissioning campaign in Q1-27 on one CSV ($15–25m integrated); Skandi Nomad to Nov 2027; Skandi Constructor to Apr 2028 ($25–50m; region `[?]`); a 7-year contract for one smaller CSV incl. ROV (~$110m ≈ $43k/day over 7 years, below the row class) `[F]`.
  - Normand Maximus is firm with Saipem from Mar 2027 to May 2029 (+11 months option), after a Jan–Feb 2027 class docking `[F]`.
  - 2028 subsea demand is being booked; integrated project values are not vessel rates.
- **Offshore wind:** competes for CSVs and W2W capacity; the European CSOV market is near full employment at €50–75k for premium units (Sea1, Q2) `[E]`.
- **Brazil:**
  - 346 OSVs operating (Mar-26 `[E]`); PSV demand ~132 vessel-years `[E]`.
  - **PN 2027–31 (23 Nov) `[F]`:** nine new production systems 2027–31 (eight contracted), ~50 complementary projects with ~100 wells, ~50 exploration wells (15 Equatorial Margin, 16 South/Southeast, 19 other), decommissioning ~$11bn (27 platforms leave service by 2031 `[E]`), ~7,000 km of lines and umbilicals to install or recover (was ~6,000), 30 new E&P support-vessel charters (was 40). In vessel-days: PLSV/RSV and AHTS project days rise (subsea scope, decommissioning); drilling-support PSV days hold (more exploration wells, lower rig floor); new-charter demand is 30 vessels over five years, types `[?]`.
  - FPSO start-ups in 2027 (P-82, P-83, Albacora) and 2028 (Barracuda/Caratinga, SEAP I/II) `[F]`. At 7–8 vessels per FPSO for 12–15 months `[E]`, that is ~25 vessel-years of hook-up demand in 2027–28 `[A]`.
  - **PSV tenders** `[F]` (S53, S54): PSV 4500 (notice 7004675762, lots A–E) and PSV 3000 (notice 7004654576, lots A–B), at least one vessel per lot, so ≥ 7 vessels. Four-year firm terms, start Jun–Oct 2027, 20-year age limit, Petrobras-prequalified **Brazilian-flag vessels only** (S70); proposals open 17 Nov 2026. That is ≥ 28 PSV-years from H2-27. Whether it is replacement of expiring contracts or added demand is `[?]`.
  - **PLSV 2028 round:** four vessels at $295–309k for 4 years from Jan 2028, plus lot 5, Safira (newbuild 300 t HLS, 4 years from Q4 2028, ~$281k). Mostly replacement demand (three DOFCON vessels and Jade re-contract); Safira is net +1 vessel of demand and supply.
  - OSRV renewal continues (Oceanity's FOSRV Purity, 4 years, 30 Oct; no rate).
  - Exploration: Morpho (Equatorial Margin) and BP's Tupinambá find. These are long-dated, Bull-side signals for PN 2027–31, with no window demand.
  - A Brasil Energia headline (up to 20 PSVs, 12 OSRVs and 1 AHTS) **cannot be dated** and is not used (checkpoint 8).
- **Guyana/Suriname:** Errea Wittu (fifth Stabroek FPSO, 250 kb/d) arrived 21 Aug; first oil guided Q4-26 `[F]`. ExxonMobil vessel RFIs. DS-18 leaves Suriname after May 2027. DOF has two AHTS on a 150-day Caribbean project. Steady growth.

### Supply

- **North Sea PSV:**
  - Capital Offshore's 12 China newbuilds (2 more in 2026, 9 in 2027; global) `[F]`; Union Vega's 2 firm + 4 option PSVs from 2028 (West Africa/South America) `[F]`.
  - DOF's four older PSVs (Skandi Mongstad, Flora, Feistein, Kvitsøy) were delivered to their buyer in Q3 and stay on their contracts (DOF keeps management and a minority stake) `[F]`: ownership only.
  - GEOS sold Energy Partner, Energy Passion and Energy Empress (Dec-25 to Mar-26) `[F]`. The buyers and the vessels' regions after the sales are `[?]`.
  - October spot moves: Sar Brage in; Island Challenger, Skandi Caledonia and Sea Evertsen (AHTS) out; net −2. Aurora Galaxy (from Egypt) joins on term in Jan 2027: supply and demand together.
  - MH Monsoon to Guyana (Nov-26). Migration pull: the Petrobras PSV 4500/3000 tenders (4-year terms from mid-2027, vessels up to 20 years old) can draw North Sea PSVs to Brazil, but only under the Brazilian flag (via Brazilian owners such as DOF's and Solstad's Brazilian companies), which narrows the pull.
- **North Sea AHTS:**
  - Arrivals Jun–Sep: 9 vessels (Aurora Challenger, Bear, Boka Fulmar, Boulder, Fram Prince, Olympic Zeus, Sea Banckert, Sea Evertsen, Skandi Laser); departures 3 in Sep and 1 in Oct (Sea Evertsen) `[F]`.
  - October spot utilisation fell to 42% at £43.8k; Seabrokers cites "a long list" of arrivals after project charters elsewhere ended. Rates fell a further ~40% in the three weeks to mid-November (Clarksons `[E]`); no departure that would answer it is reported.
  - Ownership consolidation only, no new capacity: 2020 Bulkers / AHTS Group (15 large AHTS, refinanced Nov 2026); DDW Offshore's exit.
  - No AHTS newbuild for the North Sea; nobody builds > 300 t BP units ("prohibitive newbuilding costs", DOF).
- **CSV:**
  - **Fearnley Offshore Supply (30 Dec 2025) `[E]`:** ~30 firm newbuilds with 150 t and 250 t AHC cranes, > 20% of the active fleet, mostly China and almost all speculative; deliveries H2-26 to 2028, with 2027 a likely record (Fearnleys, Oct 2025). The figure is broker-sourced but **9–12 months old (stale)** and global. It includes DOF's two SALT 310s (Q4-27/Q1-28).
  - What it means: ~30 vessels against an active fleet of ~150 in this class. They arrive in 2027–28, which supports the Base fade (55 → 52 → 50) and the Bear. Where they work is open: Brazil, West Africa and wind compete with the North Sea.
  - Committed tonnage, capacity and demand together: REM Ocean (250 t, 2027, 8-year DeepOcean/Equinor IMR) and its sister REM Pioneer (2026); a Solstad Offshore newbuild CSV for H1-2029 on a long-term contract (Q2 report) `[F]`.
  - High-end, ownership only: Normand Maximus moves from Solstad Maritime to Solstad Offshore in Oct 2027; Skandi Implementer (400 t) is sold for delivery in Q2-27.
- **Brazil:**
  - 12 Brazilian-built hybrid PSVs (Starnav 6, first delivered Sep-26; Bram 6) have priority; DOF has 4 RSV newbuilds from 2030.
  - The Petrobras AHTS newbuild tender was cancelled (19 Jun 2026) `[F]`, so Brazil AHTS supply grows only by migration. Skandi Amazonas was lost (CTL, May-26).
  - PLSV: no 550 t newbuild; **Safira** (300 t HLS, under construction, third-party owner; Seagems holds an MOU with a purchase option, decision by year-end or early 2027) is +1 from Q4 2028 on its 4-year Petrobras contract `[F]`.
- **Global context:** operational fleet 3,209 and laid-up 377 (Q4-25); orderbook 216 (~4% of fleet) before **COSL's 59 OSVs** (46 LNG PSVs, 13 high-horsepower AHTS; Fujian yards; $1.64bn incl. tax, ~$28m a vessel; deliveries 2028–30; Chinese coastal waters `[F]`, signed 14 Nov): ~+1.8 pp of fleet, mostly for China, so no direct addition to the focus regions; it adds to the 2028–29 Bear supply risk if COSL's older tonnage is released abroad `[A]`. Large AHTS (Clarksons via AHTS Group, 26 Nov `[E]`): one delivery since 2018, none on order outside China, 79 active units > 20,000 bhp and 178 at 16–20k bhp. Share of tonnage > 20 years rising from 25% to 31%; marketed utilization 76% → 77% → > 79% `[E]`.

### Capital cycle (secondhand → newbuild parity → capital → orders)

- **Large PSV:** China newbuild $40–41m at £20–25k parity (COSL's mixed order averages ~$28m a vessel incl. tax, smaller LNG PSVs and AHTS for Chinese waters: not a North Sea price point).
  - The NCS 2027-start term (~£20.6k) and the GEOS sale prices (asset-implied ~£19.3k) sit at convention parity.
  - **Watch for orders.** A second 2027–28 term at ≥ £21k on multi-year tenor, or a PSV order by a North Sea owner, would mark the turn; delivery would be 2029+. The orders so far are by non-North Sea owners (Capital Offshore, Union Vega).
- **Large AHTS:** values flat at $21.6–23m (200 t class, 15–16 yrs) and $27.1m average (2020 Bulkers), against record 2026 spot. Capital goes into consolidation and term lock-ups, not newbuilds.
- **Brazil:** capital enters via Petrobras-backed 12-year newbuild charters (implied $52–60k/day) and M&A (Tidewater–WSUT; OceanPact–CBO). Local content is kept.
- **CSV:** the speculative orders have already happened, and 2027–28 deliveries are the Bear catalyst. Owners keep high-end CSVs in-house: Solstad Offshore buys Normand Maximus at a 2022 strike, and DOF sells Implementer.
- **PLSV:** today's rate (~$300k, 2028 round) is above parity at today's cost ($205–226k `[A]`), yet no 550 t unit is ordered; the only addition is Safira, a cheaper 300 t horizontal-lay newbuild (cost "materially lower" than a 550 t replacement, Paratus `[E]`) placed against a 4-year contract. Four-year terms, a ~3-year lead time and ~20 high-spec units held by three players `[F, company]` mean supply cannot respond inside the window.

### Region × segment matrix (material cells)

| Region × type | Utilization / status | Rate level / recent fixtures | Trend | Oil sensitivity | Confidence |
|---|---|---|---|---|---|
| NCS PSV | Term-heavy; one-well 2027 terms (Harbour/Norge ×3); GEOS fleet 93.3% (Q3) | 2027 starts ~£20.6k (Energy Swan); 5-yr Equinor NOK 230–240k; well option ~£25k (100 days) | Firming; the net semi count is +1 in 2027 (Hercules out) | Low (sanctioned) | Medium |
| UK PSV | Spot-heavy but with term appetite (NEO NEXT+ 3 yrs; EnQuest 1 yr) | Rates `[?]` (all D) | Up in 2026; P&A growth; Beacon Pacific from Q3-27 | Medium–high | Medium |
| North Sea PSV (pool) | Spot 82% (Oct); Tidewater Eur/Med PSV > 900 92.6% (Q3) | £19.5k (Oct); Tidewater realised $24.9k (Q3) | Tight H2-26 | Low–medium | Medium–high (data) |
| North Sea AHTS | 42% spot (Oct) | £43.8k (Oct), after £110.7k (Sep); Nov ~£24.5k (Clarksons, C); term ~$41–68k (DOF, B/D) | Broke in Oct as arrivals landed; year's lowest NCS rate in mid-Nov; Equinor term tender pending | Low (rig/FPSO-driven) | High (data), low (direction) |
| North Sea CSV | High (Sea1 100%, Q2) | Solstad 3 CSVs ~$143k incl. services (Dec-25/Jan-26) | Softening; high-end employed | Medium | Low |
| Brazil PSV | Low-to-mid 80s `[E]` | Ref. $40.7k; > $42k medium (Tidewater); bids opened 17 Nov, ranking `[?]` (Brazilian flag only) | Plateau; tenders restarted; PN 2027–31: 30 new charters | Low (policy) | Medium–low |
| Brazil AHTS | Low-to-mid 80s `[E]` | DOF $82k blended; 5 DOF AHTS start 1Q27 "at better terms" | Firm; no Brazilian-built additions | Low | Low |
| Brazil RSV | High | $102–127k | Firm | Low | Medium |
| Brazil PLSV | 98.6% (Seagems Q3, technical) | 2028 round $295–309k (n = 4), Safira (300 t) ~$281k; in force $269–289k (Seagems), ~$263k (Subsea7), ~$180–245k (DOFCON to Jan 2028) | Re-pricing up at the 2028 roll; subsea scope +17% in PN 2027–31 | Low | Medium |
| Brazil CSV (not a row) | — | Solstad $74–85k (2026 starts) | Firm | Low | Medium |
| Guyana/Suriname PSV | Tidewater Americas PSV > 900 active 81.1% (Q3; incl. WSUT Brazil from Q3) | $34.2k realised (Americas, Q3) | Growing (fifth FPSO); DS-18 leaves mid-2027 | Low | Low |

Not assessed: other North Sea (DK/NL), Argentina, Trinidad, Colombia, Falklands.

### Global context

- **Tidewater Q3-26 `[F]`** (8-K, 9 Nov; vessel revenue ÷ days worked):

| Region / class | Day rate Q3-26 | Q2-26 | Active utilisation Q3-26 | Q2-26 |
|---|---|---|---|---|
| Europe/Med PSV > 900 m² (42 vessels) | $24,905 | $23,760 | 92.6% | 88.5% |
| Europe/Med AHTS > 16k bhp (3) | $55,455 | $44,502 | 75.1% | 80.5% |
| Americas PSV > 900 m² (12) | $34,153 | $35,554 | 81.1% | 71.4% |
| Worldwide fleet (212) | $23,775 | $22,938 | 79.2% | 81.4% |

- Worldwide weighted leading-edge term rate **$27,373** (+$3,033, +12.5% q/q). Europe/Med vessel opex ~$10.8k per available day.
- Guidance: 2027 revenue $1.70–1.75bn (2026: $1.43–1.44bn); management cites "a tight offshore vessel supply backdrop" `[E]`.
- WSUT (22 PSVs, Brazil) closed in Q3, so the Americas average now blends in Brazil.
- **Golden Energy** (North Sea cross-check; S78): Q3 average TCE $21.2k at 93.3% (Jul 91.3, Aug 93.7, Sep 94.3%) `[F]`; Energy Pace on a new UK term, Energy Swan on the NCS from Jan 2027; the company now reports quarterly updates, not monthly figures.
- **AHTS Group (ex-2020 Bulkers; S76):** 14 large AHTS operating, the 15th (GH Challenger) in December (~15% of the global large fleet); October $39.4k per contract day at 64% (September $44.7k at 75%), global, incl. mobilisation; refinanced to ~$2.7m net debt a vessel `[F]`.
- **DOF Q3 `[F]`:** fleet utilisation 86% (Q3-25: 87%). Shipowning EBITDA was up 26% y/y "primarily driven by new contracts at better terms and good spot market earnings". Backlog is $7.0bn incl. post-quarter additions.

### Balance check

- **NS large PSV:**
  - Base spot 2027 £18.5k at 75% with term at £19.5k. **Consistent:** term absorption (three Norge PSVs, Equinor extensions, UK terms) shrinks the spot pool in 2027. Demand rises a little (NW Europe moored semis +~1 rig-year), and supply adds mainly global newbuilds not assigned to the North Sea.
  - Spot fades to £16.5k at 74% in 2028–29 while term holds at £19.0–19.5k. **Explained:** the spot average includes the winter trough (Q1 factor 0.66), and newbuild deliveries and possible returns from Brazil loosen the spot pool first. A term premium over the annual spot mean is normal.
- **NS AHTS:**
  - Base holds utilisation ~62–65% with the rate at £60–65k in 2027–29, ~40% below 2026. The rate is set by peak-day scarcity; more vessels remove the extreme days.
  - October (42%, £43.8k) is the first month where supply clearly exceeded spot demand: the Base mechanism, but faster and deeper.
  - November (~£24.5k `[E]`) repeats it: the arrived tonnage has not left. Base 2027 (62%, £52k) still needs the winter rig moves, the 2027 semi arrivals and departures, and term lock-ups (DOF; the Equinor tender) to absorb part of it; Bear (£45k) is the case where none of that happens.
  - 2028 (£65k) above 2027 (£52k) is +25%: a full year of the three 2027 semi arrivals and more term lock-ups support it, and the 2027 cut is a winter-pool call, not a cycle call. A 2028 turn call needs its own leads (rig moves booked for 2028, Equinor's term award).
- **Brazil PSV:** flat demand + 12 newbuilds − foreign departures ≈ flat utilisation in 2027–28. The PSV tenders (≥ 7 vessels from mid-2027) are mostly renewal `[?]`.
- **PLSV:**
  - 2027 is ~92–95% covered (Jade's bridge is the gap).
  - 2028: four of the ~9 roll vessels are re-priced at $295–309k for 4 years; Seagems' five (Apr–Sep 2028) and Subsea7's three still roll. Safira adds one contracted unit from Q4-28, so fleet cover is unchanged.
  - Base 2028 (295) needs Petrobras to keep ~20 high-spec PLSVs employed at about today's level, and the round just did that for four.
  - Bear (270) carries only the rest of the roll at ~10% below the round, plus signature risk.
- **Fleet reconciliation:** no regional census is available (`[?]`). No vessel is counted twice. 2020 Bulkers (AHTS Group), DDW, WSUT, OceanPact–CBO, Normand Maximus, the DOF PSV and Skandi Forza sales and the GEOS sales are ownership changes only. COSL's 59 OSVs (2028–30) and Safira (Q4-28) are firm future deliveries, counted once. North Sea arrivals and departures are listed by name.

## Signposts and monitoring

| Signpost | Threshold (Bear / Bull) | Now (5 Dec) | Direction |
|---|---|---|---|
| NS large PSV spot, quarterly avg | Q2/Q3 < £12k / > £22k | Q3-26 £19.7k; Oct £19.5k at 82%; Tidewater Eur/Med PSV > 900 92.6% (Q3) | Firm; Base 2027 £18.5k |
| NS PSV Q4-26 spot test | Q4 > 15% from the 17 Oct Base quarter (£14.5k) | Fires if the Nov–Dec average > £15.25k; no November data | Pending (November in the Nov–Dec *Seabreeze* ~16 Dec; December in the January issue ~early Feb) |
| NS large AHTS spot, monthly avg | < £50k for 3 months / > £100k through H1-27 | **Oct £43.8k at 42% (month 1); Nov ~£24.5k early, the year's low mid-month, a rebound in the last week, Clarksons `[E]` (month 2; Nov–Dec *Seabreeze* ~16 Dec confirms)** | **Toward Bear**; the AHTS rule fired (Base 2027 £60k); December (January issue, ~early Feb) is month 3 |
| NCS term PSV rate (2027 starts) | < NOK 215k / > NOK 275k | ~NOK 262k (Energy Swan, n = 1); no priced print since; GEOS sales capitalise ~£19.3k | Up; no new print |
| UK PSV term appetite | UK operators back to spot only / multi-year UK terms spread to large PSVs | NEO NEXT+ 3-year terms (Havila Fanø, Herøy; medium); EnQuest 1-year (Falcon Tide, Forth Tide; large); Serica's Beacon Pacific campaign from Q3-27 | Towards Bull; not crossed |
| Equinor AHTS term tender | No award / 5-year award above Base 2027 spot | Bids were due 3 Nov; **no award announced by 5 Dec** (Newsweb sweeps 18 Nov–5 Dec; web search) | Pending; an award of ≥ 2 vessels by 31 Jan reverses the AHTS turn call |
| Net large PSV/AHTS moves into the NS spot pool | ≥ +3 per quarter / ≤ −3 per quarter | AHTS ~+6 net (Jun–Sep); Oct net −2 (classes partly `[?]`); Aurora Galaxy (PSV) arrives Jan 2027 on term | AHTS supply arrived; Q4 so far −2 |
| Petrobras Strategic Plan 2027–31 | E&P capex cut > 10% or OSV target cut / ~200 OSVs and newbuild tenders confirmed | **Published 23 Nov:** E&P $87bn (+12%, > 70% of capex); new E&P support-vessel charters **40 → 30** (whether the 16 already signed under Mar Aberto are excluded is `[?]`; types `[?]`); subsea scope ~7,000 km (+17%); exploration +40% | **Closed: Base.** Capex side toward Bull, OSV-count side toward Bear; neither threshold met in substance (the charter count is fleet renewal, not vessel-day demand) |
| Petrobras OSV tenders | None beyond the PSV round by Q2-27 / ≥ 2 large tenders by Q1-27 | PSV 4500 (5 lots) and PSV 3000 (2 lots) opened **17 Nov** (Brazilian flag only; judged on CDE; ranking not public by 5 Dec); PSV 3000 bareboat (bids 25 Nov: CBO and Internav, values `[?]`); SDSV (bids 4 Dec, result `[?]`); UMS (signature Mar 2027, start Jan 2028); PLSV 2028 round concluded incl. lot 5 (Safira) | Base met; Bull nearly met (four tenders open by Q4-26) |
| PLSV 2028 round (5 lots, 4 yrs) | < $255k / > $310k (100% basis) | **Concluded at $281–309k** (Jade $309k; Buzios $305k; Recife, Olinda $295k; Safira ~$281k, 300 t); signatures remain | **Base (closed).** Replaced by the next row |
| Rest of the 2028 PLSV roll (Seagems ×5 Apr–Sep 2028; Subsea7 ×3) | < $270k / > $320k | Not tendered `[?]` | Pending |
| CSV newbuild deliveries | ≥ 10 delivered by end-2027 without contracts / slip | ~30 on order `[E]` (stale count); REM Ocean (committed) in outfitting; Solstad newbuild CSV H1-2029 (committed) | Building |
| First large PSV/AHTS order by a North Sea owner | — / order at ≥ $45m (PSV) | None by a North Sea owner (Union Vega 2 + 4 options, Capital Offshore 12; COSL 46 PSVs + 13 AHTS for Chinese waters, 14 Nov: non-NS owners) | Global PSV supply growing from 2027–30 |

**Open checkpoints and data gaps** (numbers kept stable; closed items removed):
- **1. Seabrokers pre-2020 annual series** (2012–2019) for the mid-cycle.
- **2. Petrobras PSV award rates and the row basis:** the 17 Nov PSV 4500/3000 ranking (bid rates by lot, bidders' flags, replacement vs added demand) and the Apr-25 18-PSV awards; the ABEAM fleet by flag. **Basis:** the round's ceilings split charter (TDA $35.45k) from effective cost incl. fuel (CDE $43.59k), and the round is judged on CDE. Confirm which one the Apr-25 $40.7k reference and the row are on; the evidence leans to CDE (5 Dec: Metadata). For owner valuation the row should be the charter rate (TDA). Ranking not public by 5 Dec; look again ~12 Dec.
- **3. PLSV:** signatures of the 2028 round (~15 Dec); Seagems' Safira purchase decision (year-end or early 2027) and Safira's rate split (value ÷ days only); the BRL share of the rates; the timing of the tender for the rest of the 2028 roll. Method: a fleet-level PLSV cover series in place of Seagems' vessel table, now that Paratus is not tracked (skill question).
- **4. North Sea spot-pool size and laid-up counts** (the availability chart is not extractable).
- **5. AHTS/CSV opex.** Large AHTS newbuild price now sourced (~$90m China, AHTS Group/Clarksons `[E]`); a North Sea-spec (> 300 t BP) price is still `[?]`.
- **6. NS CSV vessel-only fixtures with rates** (Normand Maximus/Saipem: no rate; Skandi Constructor: value range only, region `[?]`).
- **7. Vessel-per-rig and vessel-per-FPSO ratios;** two NCS points of 3 PSVs per semi campaign (DNO/Yantai; Ross/Harbour for Norge).
- **8. Westhon AHTS result date; Brazil OSRV rates; date of the Brasil Energia "33 vessels" round.**
- **9. Second broker series** (Hagland, Fearnley, Westshore); no public North Sea weekly series since SSY went private.
- **10. Vessel-by-vessel cover.** Seagems and DOFCON done; DOF's AHTS table (S59) is a Gantt chart: only the 11 end dates beyond mid-2029 are readable as text, and the 2027–28 bars are not. NS term fleet, Brazil PSV/RSV and CSV still `[A]`.
- **11. Energy Swan spec and leg split; the Viking Queen, Aurora Galaxy and Viking Avant rates.**
- **12. PN 2027–31 detail:** the FPSO list and start years, the Brent assumption (charts in the release) and the types of the 30 new support-vessel charters; whether the 30 exclude the 16 Mar Aberto vessels already signed.
- **13. Equinor AHTS term tender** (award, vessels, tenor, rate); nothing announced by 5 Dec. Watch DOF, Solstad, Siem, Island, Aurora and AHTS Group releases and the Nov–Dec *Seabreeze*.
- **14. Havila Fanø/Herøy spec and term rate.**
- **16. Newsweb:** the backend (api3.oslo.oslobors.no newsreader list/message/attachment) answers direct calls without the Edge connection (28 Nov). Method note for the skill's Quirks.
- **17. Post-election Petrobras measures:** none beyond PN 2027–31 and an extraordinary shareholder payment (R$15.6bn, 23 Nov) to 28 Nov; CEO and local content kept.
- **18. Skandi Implementer buyer and price** (a 400 t CSV value point, above the row class; the DOF Q3 report gives no price); the Union Vega PSV price and option declarations. Skandi Nomad's crane class and region `[?]`.
- **19. Q4 NS spot test:** the combined November–December *Seabreeze* (~16 Dec, approx) carries the November averages: it replaces the November estimates in the stubs and confirms AHTS month 2 on the anchor series (≥ £75k restores £75k). The December average comes in the January issue (~early Feb, approx), which is month 3: ≥ £50k restores £60k under the turn call; < £50k crosses the Bear signpost and triggers a full update that tests AHTS 2028–29 and Bear. Also wanted: the Finansavisen 16 and 30 Nov bodies (the "year's lowest" fixture and the late-November rebound: vessel, rate, date) and Clarksons' class definition.
- **20. Classes of the October spot movers** (Sar Brage, Island Challenger, Skandi Caledonia).
- **22. Skandi Mariner's region and spec** (OE Digital tags "Europe"; a 2017 Salt 200 design is reported but unverified). It decides whether the ~$44k/day option is a North Sea AHTS term print.
- **23. The GEOS PSV sales** (Energy Partner, Energy Passion): build years and buyers' regions, to place them as North Sea value points.
- **24. The Tidewater call (10 Nov)** for North Sea and Brazil commentary; transcript not found.
- **25. Seabrokers access (method note for the skill's Quirks):** `www.seabrokers.no` returns Cloudflare 403 and WebFetch times out, but `seabrokers.no` (no www) serves the latest-issue redirect and the PDFs to curl (5 Dec; ~80 s for a 9 MB PDF). November has no stand-alone issue: Seabrokers publishes a combined November–December report in mid-December.

## Change log

- **5 Dec 2026 — small update on passed events (skill 2026-11-18.1; iaf-valuation 2026-11-27.1), kept unchanged:** no November *Seabreeze* yet (combined Nov–Dec issue ~16 Dec; December averages ~early Feb, so the AHTS signpost dates move) and no Petrobras PSV ranking (look again ~12 Dec; basis evidence leans to CDE). Clarksons: late-November AHTS rebound, level `[?]`. Inputs oil and rig 28 Nov, not re-read. Readers: none.
- **28 Nov 2026 — weekly update (skill 2026-11-18.1; iaf-valuation 2026-11-27.1), kept unchanged:** PN 2027–31 (E&P +12%, subsea scope +17%, support-vessel charters 40 → 30) confirms Base; PLSV lot 5 (Safira ~$281k, +1 vessel from Q4-28), COSL's 59 OSVs (China, 2028–30), GEOS/Havila/AHTS Group Q3–Oct figures, Seven Viking extension: all below the minimum change. Scorecard: Brazil AHTS/RSV/PLSV "flat" hit; new PLSV/RSV 2029 watch call (up, 50%). Inputs oil and rig 28 Nov. Readers: none (no value moved).
- **21 Nov 2026 — small update on news (skill 2026-11-18.1), kept unchanged:** Equinor AHTS tender (no award; AHTS turn call holds), Subsea7 Q3 (utilisation 84%, book-to-bill 0.5; NS CSV watch call kept), Oil BBB 18 Nov and rig notes 18–19 Nov. Readers: none.

## Appendix

### Fixture and award log (entries behind current rates, cover and anchors)

| Vessel | Class | Region | Charterer | Start | Firm term | Rate | Scope | Grade | Source |
|---|---|---|---|---|---|---|---|---|---|
| **Skandi Buzios** (2017, 650 t lay system, sister of Açu) | PLSV | Brazil | Petrobras | 1 Jan 2028 (or 360 days after signing) | 4 yrs | **$305k** (100%) | Charter + services (vessel + crew) | C (corroborated by DOF, B) | S58, S59 |
| **Skandi Recife / Skandi Olinda** (340 t system / 300 t contracted) | PLSV | Brazil | Petrobras | 1 Jan 2028 | 4 yrs | **$295k** each (100%) | As above | C (corroborated by DOF, B) | S58, S59 |
| **Sapura Jade** (Seagems, 550 t) | PLSV (row class) | Brazil | Petrobras | Jan 2028 | 4 yrs | **$309k** (100%) | As above | C | S58 |
| **Safira** (lot 5; third-party newbuild, 300 t HLS) | PLSV (below the row class) | Brazil | Petrobras | Q4 2028 | 4 yrs | ~$410m ≈ **$281k** (100%) | As the round | B (value ÷ 1,460 days) | S74 |
| Skandi Olinda extension (announced 5 Nov) | PLSV | Brazil | Petrobras | Apr 2027 → Jan 2028 | +304 days | `[?]` | — | D | S59 |
| Skandi Mariner (option declared 9 Nov) | AHTS (spec `[?]`; reported 2017, Salt 200, unverified) | `[?]` ("Europe" tag) | `[?]` | Q2 2027 → Q3 2028 | ~15 months (~455 days `[A]`) | $15–25m ("Significant") ≈ $33–55k/day (mid ~$44k) | TC | D (range) | S60 |
| Two DOF AHTS (announced 30 Jul) | AHTS (`[?]`) | `[?]` | `[?]` | Q1 2027 | > 1 year each | $15–25m each ≈ $41–68k/day at 365 days | TC | D (range) | S60 |
| Two DOF AHTS, Caribbean | AHTS | Caribbean | `[?]` | 2026–27 `[?]` | 150 days combined | $15–25m ≈ $50–83k per vessel-day | Project | D (project value) | S59 |
| Skandi Constructor extension (11 Nov) | CSV (`[?]` class) | `[?]` | `[?]` | to Apr 2028 | extension | $25–50m ("Substantial") | `[?]` | D | S60 |
| DOF smaller CSV, 7-year contract (11 Nov) | Small CSV (below the row class) | `[?]` | `[?]` | `[?]` | 7 yrs | ~$110m ≈ $43k/day over 7 years | Vessel + ROV | B (value ÷ days, full-year hire assumed) | S60 |
| Normand Maximus | High-end CSV (900 t / 550 t VLS) | Worldwide | Saipem | Mar 2027 (after a Jan–Feb 2027 class docking) | to May 2029 (26 months) + 11 months option | `[?]` | Vessel (+ services per LOI) | D | S62 |
| Aurora Galaxy / Energy Swan / Viking Queen | PSV (Aurora Galaxy class `[?]`; Energy Swan large) | NCS | Ross Offshore for Harbour Energy (Transocean Norge campaign) | early Jan 2027 | ~265–290 days | `[?]` (Energy Swan ~£20.6k, B, from the 2 Oct release) | TC | D (Swan B) | S53 |
| Havila Charisma / Havila Foresight | PSV (Havyard 833L / MT 6010 MkII) | NCS | Equinor | direct continuation | 1-year options to Dec 2027 / Jan 2028 | `[?]` | TC | D | S53 |
| Skandi Flora, Skandi Mongstad, Island Crusader, Kongsborg | PSV | NCS | Equinor | direct continuation | 1-year extensions | `[?]` | TC | D | S53 |
| Edda Fram | PSV | NCS | Equinor | direct continuation | 6 months to Apr 2027 | `[?]` | TC | D | S53 |
| Havila Borg (2009, Havyard 832) | PSV (medium `[?]`) | SNS (NL) | Peterson Den Helder | direct continuation | option to Sep 2027 (+15 months options) | `[?]` | TC | D | S53 |
| Falcon Tide / Forth Tide (2013, Ulstein PX105) | Large PSV | UK | EnQuest | direct continuation | 1 year to Sep / Oct 2027 (+12 months options) | `[?]` | TC | D | S53 |
| Siem Opal | AHTS on supply duties | NCS | Equinor | Oct 2026 | spot | `[?]` | Supply duties (PSV shortage) | D | S53 |
| Large PSV spot (Oct avg) | > 900 m² | North Sea | various | Oct 2026 | spot | **£19,519 (11,926–41,337)** | TC | A (broker avg) | S53 |
| Large AHTS spot (Oct avg) | > 22k bhp | North Sea | various | Oct 2026 | spot | **£43,794 (21,864–71,555)** | TC | A (broker avg) | S53 |
| Large AHTS spot (Clarksons, week to ~1 Nov) | AHTS (Clarksons class `[?]`) | North Sea (Norwegian NOK quote) | various | late Oct / early Nov 2026 | spot | **~NOK 310,000 ≈ £24.5k** (13 Nov FX 12.6491); "rates continue to fall" despite a small rise in fixtures | TC | C | S67 |
| Large AHTS spot (Clarksons, to mid-Nov) | "store ankerhåndteringsskip" | NCS | `[?]` | mid-Nov 2026 | spot | −40% in three weeks; **the year's lowest NCS rate** (level and vessel `[?]`) | TC | C (claim; no number) | S67 |
| Large AHTS spot (Sep avg) | > 22k bhp | North Sea | various | Sep 2026 | spot | £110.7k (70–145k) | TC | A (broker avg) | S1 |
| FOSRV Purity | OSRV (fast) | Brazil | Petrobras | `[?]` | 4 yrs firm | `[?]` | TC | D | S56 |
| Petrobras PSV 4500 (lots A–E) / PSV 3000 (lots A–B) tenders | PSV 4500 / PSV 3000 | Brazil | Petrobras | Jun–Oct 2027 | 4 yrs | `[?]` (proposals opened 17 Nov 2026; ranking not public by 28 Nov); 20-year age limit; Brazilian flag only | TC | — (tender, no award) | S53, S54, S70 |
| Seven Viking (Eidesvik/Subsea7 JV) | IMR vessel | NCS | Subsea7 for Equinor (IMR frame) | Jan 2028, direct continuation | extension to end-2028 | `[?]` (Subsea7's frame extension "sizeable", $50–150m, incl. services) | Vessel + IMR services | D | S78 |
| Energy Pace (GEOS) | Large PSV | UK | `[?]` | 2026–27 `[?]` | term | `[?]` | TC | D | S78 |
| Viking Avant (2004, LNG) | PSV (large `[?]`, spec not re-verified) | NCS | Equinor | direct continuation | to end-2027 (+ option) | "current market terms" `[?]` | TC | D | S40 |
| Havila Fanø / Havila Herøy | Medium PSV `[?]` (spec to confirm) | UK | NEO NEXT+ Energy E&P UK | direct continuation of spot work (Oct 2026) | 3 yrs to Sep 2029 (+ 3 × 1 yr) | "market terms" `[?]` | TC | D | S40 |
| Skandi Nomad | CSV (crane class `[?]`) | `[?]` | `[?]` | Nov 2026 | 12-month option declared; firm to Nov 2027 | < $15m ("Limited") → < ~$41k/day at full-year hire | `[?]` | D (upper bound) | S40 |
| DOF CSV, North Sea decommissioning | CSV | North Sea | North Sea operator (unnamed) | Q1 2027 | one campaign | $15–25m ("Significant") | Integrated: PM, engineering, ROV, survey, removal, disposal | D (project value, not a vessel rate) | S40, S41 |
| **Energy Swan** | Large PSV | NCS (+1 month undisclosed region) | two international charterers | Oct 2026 / Jan 2027 | ~1 month + ~290 days (+ ~500 days options) | $8.7m firm ≈ $27.2k ≈ **£20.6k / NOK 262k** (2 Oct FX) | TC | B | S28 |
| Energy Paradise | PSV | North Sea (Peterson) | Peterson | mid-Oct 2026 | well option ~100 days | $3.4m ≈ $34.0k ≈ £25.1k (10 Sep FX) | TC | B | S28 |
| DOF I-class vessel | Subsea/CSV | `[?]` | undisclosed | H1 2028 | LOI, "Large" ($50–100m) | `[?]` | incl. project management, engineering, logistics | D | S28 |
| Sygna Tide (2014, VARD 1 07) | Large PSV | NCS | Equinor | ~late Oct 2026 | 5 yrs + 5×1 | `[?]` | TC | D | S1 |
| North Barents (2017, ST-216) | Large PSV | NCS | Equinor | 2026 | 5 yrs | `[?]` | TC | D | S1 |
| Polaryssel | Large PSV | NCS | Equinor | 1 Jan 2026 | 5-yr extension | NOK 233k (£18.3k) | TC | C | S20 |
| Kongsborg | Large PSV | NCS | Equinor | 2026 | term | NOK 230–240k | TC | C | S20 |
| Viking Prince | PSV | NCS | Aker BP | 2026 | 3 yrs (4-yr frame) | `[?]` | TC | D | S21 |
| MH Monsoon | PSV | Guyana | Saipem | ~Nov 2026 | 250 days + 100 | `[?]` | TC | D | S1 |
| Skandi Iguaçu, Angra, Paraty, Urca | Large AHTS (260–350 t BP) | Brazil | Petrobras | Jan/Feb 2026 | 4 yrs | $82.2k blended (3 with WROV) | TC + ROV | B | S10 |
| DOF 5 AHTS + 3 RSV (new 4-yr contracts) | AHTS / RSV | Brazil | Petrobras | 1Q 2027 | 4 yrs | > $950m per fleet incl. extensions; per-vessel `[?]` | — | D | S35 |
| Skandi Commander | RSV | Brazil | Petrobras | Jan 2027 | 4 yrs | $102.7k | Vessel + ROV | B | S9 |
| 4 × DOF RSV newbuilds | RSV | Brazil | Petrobras | 2030 | 12 yrs | ~$114k | Vessel + 2 WROV | B | S9 |
| OceanPact RSVs (A3 / A4) | RSV | Brazil | Petrobras | 2025 | `[?]` | bids $127k / $102k | Vessel + ROV | A (bids) | S11 |
| Normand Commander / Flower / Valiant | CSV | Brazil | Petrobras | Q1-26 / Jan-26 / Q4-26 | 4 / 4 / 2 yrs | $74.0k / $78.8k / $84.9k | excl. ROV (Commander) | B | S12 |
| Normand Navigator / Cutter / Jarstein | CSV | Brazil / NCS | subsea contractor | Dec-25/Jan-26 | 175 days total | $142.9k | incl. ROV/survey | B | S12 |
| Seagems: Diamante / Topazio / Esmeralda / Onix / Jade / Rubi | PLSV 550 t | Brazil | Petrobras | 2024–25 | to Apr-28 / Apr-28 / May-28 / Sep-28 / Jul-27 / May-28 | $289k / $289k / $269k / $289k / $287k / $287k (100%) | Vessel + crew; BRL component | A (company) | S35 |
| Seagems fleet realised | PLSV | Brazil | Petrobras | — | — | $278k (Q4-25), $281k (Q1-26), ~$280k per working day (Q2-26, 100%) | contract revenue | A/B | S8, S35 |
| 2024 Petrobras PLSV round (Seagems) | PLSV | Brazil | Petrobras | 2025 | 6 × 3 yrs | ~$1.8bn ≈ $274k | — | B | S35 |
| Seven Rio / Cruzeiro / Sun / Waves | PLSV | Brazil | Petrobras | 2025 | 3/3/3/4 yrs | ~$263k (comparable) | incl. services | B | S13 |
| DOFCON (Açu, Niterói, Vitória; Buzios, Recife) | PLSV | Brazil | Petrobras | 1Q27 / to Jan-28 | 3 yrs / extensions | ~$180–245k (100%) | — | B | S35 |
| Petrobras PSV 4500 (tender, Apr-25) | PSV | Brazil | Petrobras | 2026 | 4 yrs | reference $40,670.51 | TC | A (reference) | S14 |
| 12 × hybrid newbuild PSVs (Bram 6, Starnav 6) | PSV 5,500 dwt | Brazil | Petrobras | 2026–28 | 12 yrs | R$16.5bn total ≈ $52–60k/day | incl. newbuild capital | B | S15 |
| Petrobras PSV 3000 bareboat | PSV | Brazil | Petrobras | `[?]` | bareboat + technical management | `[?]` (bids closed 28 Aug 2026) | BBC | D | S32 |
| Theseus Z / Apollo Z | AHTS / AHTS-R | Brazil | Petrobras | `[?]` | `[?]` | $49.5k / $65.1k | TC | C (undated) | S16 |
| Normand Vibran / Trym | PSV | Brazil | Petrobras | 2024–25 `[?]` | 4 yrs 4 mo | ~$27.6k (NOK 500m total) | TC | B | S17 |

### Fleet register, newbuilds and reactivations (material items)

| Vessel / group | Class | Owner | Status / date | Effect | Source |
|---|---|---|---|---|---|
| Energy Partner / Energy Passion / Energy Empress | PSV / PSV (PX121) / MPSV | GEOS → undisclosed buyers | Sold at $27.25m / $28.0m / $30.0m gross; closed Dec-25 to Mar-26 | Ownership only; PSV value points (asset-implied ~£19.3k) | S60 |
| Four DOF PSVs (Skandi Mongstad, Flora, Feistein, Kvitsøy) | PSV (2008–12) | DOF → buyer with DOF minority stake | Delivered in Q3-26; stay on current contracts; DOF manages | Ownership only | S18, S59 |
| Skandi Connector | Cable layer | DOF → buyer `[?]` | Delivered Q3-26 | Outside the rows | S59 |
| Normand Tonjer | `[?]` | Solstad Offshore (56%) → buyer `[?]` | Sold in Q3-26 ($24m accounting gain) | Ownership only | S62 |
| Solstad Offshore newbuild CSV | CSV (spec `[?]`) | Solstad Offshore | Contracted Q2-26 for delivery H1-2029, backed by a long-term contract | Committed CSV supply and demand together, after the window | S62 |
| Hercules (rig) | HE semi (SFL, Odfjell-managed) | — | Leaves Norway for Canada (≥ 400 days from Q1 2027) | NCS PSV/AHTS demand −1 semi from Q1-27 | S65 |
| Beacon Pacific (rig) | Stranded 6G HE semi (CIMC) | — | Six firm wells for Serica, UK, from Q3 2027 | UK PSV/AHTS demand +1 semi from Q3-27 | S65 |
| NS spot movers, Oct 2026 | Arrival Sar Brage; departures Island Challenger, Skandi Caledonia, Sea Evertsen (AHTS) | various | Oct 2026 (Seabreeze; excludes term/layup moves) | Net −2 for the spot pool; classes `[?]` except Sea Evertsen | S53 |
| Aurora Galaxy | PSV | Aurora Offshore | From Egypt to the NCS, on hire early Jan 2027 (Harbour/Norge) | NS PSV +1 on term: supply and demand added together | S53 |
| Skandi Implementer | High-end CSV (2018, 137.6 m, 400 t crane rated to 3,000 m, 129 berths) | DOF → undisclosed buyer | Sale agreed 23 Oct 2026; delivery Q2 2027; price not disclosed | Ownership only. Gulf of Mexico, outside the NS CSV row class (150–250 t) and the focus regions | S51 |
| Union Vega Offshore PSVs | PSV, 84 m, 900 m² deck, battery-hybrid (Breeze design) | Union Vega Offshore (UK-based JV formed Apr 2026) | Ordered at Fujian Mawei: 2 firm + 4 options; first delivery 2028; price not disclosed (Baird, 19 Oct 2026) | Global PSV +2 firm from 2028, aimed at West Africa/South America. Below the ≥ 3-order trigger | S51 |
| REM Ocean | CSV/ESCV, 250 t crane, methanol-ready | Rem Offshore | Hull delivered by Song Cam (Vietnam) 15 Jun 2026; outfitting at Myklebust (Norway); delivery 2027 | NS CSV +1 in 2027, committed (8-yr DeepOcean/Equinor IMR to 2035): capacity and demand added together. Sister REM Pioneer due 2026 | S41 |
| Normand Maximus | High-end CSV (900 t, 550 t VLS, 178 m) | Solstad Maritime → Solstad Offshore | Option declared 6 Oct 2026; delivery Oct 2027; $125m, debt-financed | Ownership only | S28, S33 |
| Skandi Atlantic / Emerald / Peregrino | AHTS (200 t BP / 16,315 bhp) | DDW Offshore (Akastor) → unnamed buyers | Sold Jan / Jun / Oct 2026 at ~$23m / $23m / $21.6m | Ownership only; DDW has no vessels left | S28, S34 |
| Petrobras AHTS newbuild tender | AHTS | — | Cancelled 19 Jun 2026 | No Brazilian-built AHTS additions | S35 |
| Safira | PLSV, 300 t HLS (newbuild under construction, yard `[?]`) | Third-party owner; Seagems MOU with purchase option (decision by year-end or early 2027) | Petrobras 4-year contract awarded 17 Nov 2026, from Q4 2028 | Brazil PLSV +1 from Q4-28 (contracted: supply and demand together) | S74 |
| Skandi Forza | CSV (2008) | DOF → buyer with a DOF minority stake | Sale agreed 24 Nov; delivery Q4 2026; two-year bareboat-back to DOF; gain ~$35m, net cash ~$30m | Ownership only | S78 |
| COSL newbuild programme | 46 LNG PSVs + 13 high-horsepower AHTS | COSL (CNOOC) | Signed 14 Nov 2026; Fujian yards; deliveries 2028–30; $1.64bn incl. tax | Global supply +59 for Chinese waters; not assigned to the focus regions | S77 |
| ACE Aristotelis + 11 sisters | PSV (8) / MPSV (4) | Capital Offshore (UOS Capital) | 1 delivered Sep-26; 2 more 2026; 9 in 2027 | Global supply +12 (not assigned to the NS) | S1 |
| Starnav Elektra + 5; Bram 6 | PSV (Brazil-built) | Starnav / Bram | First delivered Sep-26; rest 2026–28 | Brazil +12 Brazilian-flag, priority | S1, S15, S42 |
| 15 large AHTS | AHTS | AHTS AS → 2020 Bulkers (to be renamed AHTS Group at the 8 Dec SGM) | SPA Sep-26; 14 operating, GH Challenger joins Dec 2026; refinancing 25–30 Nov | Ownership only | S1, S25, S76 |
| 2 × SALT 310 CSVs | CSV 250 t | DOF (from Geveran affiliate) | Q4-27 / Q1-28 | NS/global CSV +2 | S18 |
| Sea1 Peridot / Diamond + 2 | CSV | Sea1 Offshore | 2027–28 | CSV +4 | S22 |
| Skandi Amazonas | AHTS | DOF | CTL May-26 | Brazil AHTS −1 | S18 |
| WSUT (22 PSVs) | PSV | Wilson Sons → Tidewater | Closed ~Sep-26 | Ownership only | S1, S6 |
| CBO | PSV/OSV | → OceanPact (70 vessels) | Closed (CADE) | Ownership only | S1 |
| 9 AHTS arrivals / 3 departures | AHTS | various | Jun–Sep 2026 | NS AHTS supply up (net ~ +6) | S1 |
| Global orderbook | 216 OSVs | — | Q4-25 | ~4% of fleet | S5 |

### Vessel-by-vessel availability and cover

- **Built:** Seagems PLSVs (92 / 53 / 17% for 2027 / 28 / 29; Jade booked from Jan 2028) and DOFCON PLSVs (~97 / 100 / 92%). Fleet level, 16 named units: ~95 / 73 / 44% `[A]` (Paths section).
- **Not yet built:** NS term fleet, Brazil PSV/AHTS/RSV, CSV (checkpoint 10). DOF's AHTS table (Q3 report) gives end dates for 11 AHTS beyond mid-2029 (Hera Q4-30; Vega Q3-29; Mover Q3-30; Iguaçu, Angra, Urca, Paraty, Fluminense Q4-30; Botafogo Q2-29; Lifter, Logger Q1-30) and "very strong" 2027–28 cover; the 2027–28 bars are not readable as text.

### North Sea spot history (Seabrokers, GBP/day; annual = mean of monthly averages)

| Year | Large PSV (> 900 m²) | Large AHTS (> 22k bhp) | Seabrokers own annual (PSV / AHTS) |
|---|---|---|---|
| 2020 | 5,838 | 16,687 | — |
| 2021 | 9,413 | 20,379 | — |
| 2022 | 13,227 | 38,170 | — |
| 2023 | 15,947 | 35,612 | 13,696 / 36,320 |
| 2024 | 12,346 | 39,691 | 11,570 / 39,956 |
| 2025 | 10,691 | 49,820 | 9,567 / 44,526 |
| 2026 Jan–Oct | 17,546 | 106,632 | 15,954 / 106,574 (YTD) |
| Nov 2026 (not Seabrokers) | `[?]` | ~24,500 `[E]` (Clarksons NOK 310k, early Nov; S67) | — |

- Monthly 2026, large PSV: 5,691 · 12,221 · 13,625 · 25,392 · 20,040 · 19,970 · 15,278 · 21,445 · 22,275 · **19,519 (Oct)**.
- Monthly 2026, large AHTS: 90,283 · 127,966 · 91,116 · 117,150 · 131,234 · 155,875 · 102,188 · 96,015 · 110,702 · **43,794 (Oct)**.
- Spot utilisation 2026 (Jan–Oct), large PSV: 61 · 76 · 67 · 89 · 68 · 65 · 62 · 79 · 80 · **82%**; large AHTS: 57 · 69 · 37 · 63 · 53 · 80 · 55 · 73 · 61 · **42%**.
- October, other classes: medium PSV £17,355 at 78%; medium AHTS £41,455 at 34%. Monthly 2025 Nov–Dec (for the stub cross-check): large PSV 7,964 · 7,775; large AHTS 80,726 · 98,383.

### Sources

| ID | Source | Content | Definition / universe | Observed / published |
|---|---|---|---|---|
| S1 | Seabrokers *Seabreeze* Monthly Market Report, September 2026 (PDF via seabrokers.no/chartering/seabreeze) | NS average spot rates, utilisation, arrivals/departures, fixtures, S&P, newbuilds | North Sea spot market; Seabrokers classes; arrivals/departures exclude term/layup | Sep 2026 / early Oct 2026 |
| S2 | Seabrokers *Seabreeze* March 2026, Dec 2025, Dec 2024, Nov–Dec 2023, Dec 2021 (PDFs) | Monthly spot averages 2020–2025, utilisation, own annual averages | Same | 2021–2026 |
| S3 | SSY Offshore Spot Market Update, 22 Feb 2026 (PDF) | Norway (NOK) vs UK (GBP) PSV spot | Broker fixture lists (samples) | 22 Feb 2026 |
| S4 | Tidewater Q2 2026 results release (PDF) and earnings call | Day rates, utilization, opex by region and class; guidance | Company fleet, blended regions | Q2-26 / 3–4 Aug 2026 |
| S5 | Westwood Insight (10 Mar 2026; 21 May 2026) | Global OSV fleet, laid-up, orderbook, utilization; ROVSV/pipelay utilization | Westwood MarineLogix | Q4-25 / Mar–May 2026 |
| S6 | Tidewater 8-K exhibit (SEC), 22 Feb 2026 | WSUT acquisition | Company | Feb 2026 |
| S7 | Riviera (OSJ, Arctic Offshore, 25 Mar 2026); Rystad; Spinergie | Brazil OSV count, FPSO vessel needs, PSV demand, utilization | Broker/analyst `[E]` | 2025–2026 |
| S8 | Paratus Energy Services: Q2 2026 results (11 Sep 2026); tender update (18 Sep 2026) | Seagems (Paratus reports a **50% share**; restated to 100%), PLSV 2028 tender | Company | Sep 2026 |
| S9 | World Oil (11 May 2026); Baird/Nasdaq (Skandi Commander) | DOF RSV newbuilds and Skandi Commander | Company announcements | 2025–2026 |
| S10 | World Oil / DOF (21 May 2025) | 4 large AHTS, 4 yrs, ~$480m | Company | May 2025 |
| S11 | InfoMoney (23 Jan 2025) | Petrobras RSV tender bids | Tender result (bids) | Jan 2025 |
| S12 | Shipping Telegraph / OE Digital / Riviera (Solstad CSV awards) | Petrobras CSV contracts; 3-CSV package | Company | Dec 2025–2026 |
| S13 | GlobeNewswire (Subsea7, 1 Jun 2024) | 4 PLSV contracts > $1.25bn | Company | Jun 2024 |
| S14 | Offshore Magazine (3 May 2025; re-read 5 Dec 2026); SINAVAL | Petrobras 18-PSV tender (4-year terms, Brazilian flag preferred, lowest price first), contracts "totaling more than $800 million combined"; PSV 4500 reference rate (basis not stated) | Tender documents via press | Apr–May 2025 |
| S15 | Agência Petrobras / InfoMoney / Eixos (12 Dec 2024) / Seabreeze | 12 hybrid newbuild PSVs, R$16.5bn, 12-yr contracts | Petrobras | Dec 2024–2026 |
| S16 | Westhon news page | Petrobras AHTS tender results | Undated `[?]` | `[?]` |
| S17 | Seatrade/energy-pedia (snippets) | Solstad Normand Vibran/Trym | Company | 2024–25 `[?]` |
| S18 | DOF Group releases (30 Jul 2026) and Q2 2026 summaries | PSV sales, SALT 310 CSVs, Skandi Amazonas CTL | Company | Jul–Aug 2026 |
| S19 | Riviera (31 Mar 2026; Jun–Jul 2026 rate articles incl. Hagland Norway averages) | NS AHTS NOK rates, peaks, Rosebank hook-up | Broker-based press `[E]` | Mar–Aug 2026 |
| S20 | Search snippets (Bower/Remøy news, broker commentary) | Polaryssel NOK 233k; Kongsborg NOK 230–240k | Secondary, grade C | 2025–2026 |
| S21 | Baird Maritime (Eidesvik Q2 2026) | Aker BP 4-yr frame; Viking Prince 3 yrs | Company | Aug 2026 |
| S22 | Baird Maritime (Sea1 Offshore Q2 2026) | Segment utilization, newbuild CSVs | Company | Aug 2026 |
| S23 | OE Digital (subsea vessel outlook 2026) | CSV rates, ~30 newbuild CSVs | Analyst `[E]` | 30 Dec 2025 (see S36) |
| S24 | AllRatesToday `get_rates_authenticated` | GBP/USD, GBP/NOK, GBP/BRL at 10 Oct 11:40 UTC, 2 Oct 05:59 UTC, 10 Sep 10:59 UTC, 5 Oct 05:37 UTC; USD/BRL 20 Dec 2024 | Mid-market | 5–10 Oct 2026 |
| S25 | Pulse2 / 2020 Bulkers LOI | 15 large AHTS, $406m; "~40% discount to newbuild parity" | Company `[E]` for the parity claim | Sep 2026 |
| S26 | Oilnow.gy / OGJ / Guyana DPI | Errea Wittu arrival 21 Aug, first oil Q4 guided; ExxonMobil vessel RFIs | Press / government | 2026 |
| S28 | **Newsweb backend via the Edge connection** (api3.oslo.oslobors.no newsreader): SOFF/SOMA 6 Oct (683645/6); GEOS 2 Oct (683466) and 10 Sep (681967); EIOF 7 Oct (683713); DOFG 2 Oct (683479); AKAST 2 Oct (683483); SOMA 30 Sep (683290); SOFF 7 May (Normand Maximus LOI) | Primary owner releases | Exchange releases `[F]` | 7 May – 7 Oct 2026 |
| S32 | Lefosse newsletters (24 Aug, 14 Sep 2026) | Petrobras opportunities: PSV 3000 bareboat; P-91 FPSO deadline | Law-firm digest of Petrobras notices | Aug–Sep 2026 |
| S33 | OE Digital (6 Oct 2026), Offshore Source (7 Oct 2026) | Normand Maximus specs and option | Press | Oct 2026 |
| S34 | Placera (Akastor, 4 Jun 2026); Riviera (28 Apr 2026); TradeWinds snippet | DDW sales of Skandi Atlantic, Emerald, Peregrino; Peregrino 2010, 16,315 bhp | Company / press | 2026 |
| S35 | `docs/PLSV-analysis.md` (Paratus Q2-26 deck at 100%, vessel table, 2024 tender) and `docs/DOF-analysis.md` (DOF CMD 15 Sep 2026: Brazil contracts, DOFCON, broker values, Petrobras AHTS tender cancellation) | Company figures compiled by the IAF analyses | Company `[F]`/`[B]` as tagged there | 5 Oct 2026 |
| S36 | [OE Digital — "Subsea Vessel Market Outlook 'Robust' for 2026" (J. Skjong, Fearnley Offshore Supply)](https://www.oedigital.com/news/533915-subsea-vessel-market-outlook-robust-for-2026) | ~30 firm 150/250 t AHC CSV newbuilds, > 20% of the active fleet, mostly China, almost all speculative; H1-25 rates 150 t > $60k, 250 t > $80k; fixtures ~4× spread | Broker `[E]` | 30 Dec 2025 |
| S37 | [Riviera — "Speculative ordering behind record CSV deliveries" (Fearnleys)](https://www.rivieramm.com/news-content-hub/news-content-hub/speculative-ordering-behind-record-csv-deliveries-86209) | > 25 CSVs (150–250 t), deliveries H2-26 to 2028, 2027 a likely record; Salt 150 t series, DEME OCV 2028, Purus Salt 311 × 2; softening demand | Broker `[E]` | 2 Oct 2025 |
| S38 | [Offshore Engineer — "Why don't OSVs get scrapped?" (MSI)](https://www.oedigital.com/news/485621-market-why-don-t-osvs-get-scrapped) | Northern Europe vessels > 15 years struggle for work; scrap value ~$0.5m per OSV; operator age caps ADNOC 20, ONGC 21, Aramco 23 | Analyst `[E]` | 1 Mar 2021 (old; structural) |
| S39 | Search summaries: Solstad (Normand Navigator LOI, Feb 2026; Normand Maximus LOI, May 2026), Subsea7 (Normand Subsea; Seven Viking), Petronas age cap 20 years (Edge Malaysia, Dec 2022), Paratus extended dry-docking (briefglance, 2026) | Fixture search (no rates disclosed); age caps; PLSV docking | Company / press `[E]`, grade C | 2022–2026 |
| S40 | **Newsweb backend via the Edge connection**, sweep 9–17 Oct 2026: HAVI 16 Oct (684238), EIOF 16 Oct (684224), DOFG 14 Oct (684066) and 12 Oct (683962) | Primary owner releases | Exchange releases `[F]` | 12–16 Oct 2026 |
| S41 | [Offshore Energy — REM Ocean arrives in Norway (16 Oct 2026)](https://www.offshore-energy.biz/2026/10/16/methanol-ready-energy-subsea-construction-vessel-arrives-in-norway-for-completion); [Offshore Energy — DOF decommissioning (13 Oct 2026)](https://www.offshore-energy.biz/2026/10/13/north-sea-operator-appoints-dof-for-subsea-decommissioning) | CSV newbuild status; DOF award (copy of S40) | Press | 13–16 Oct 2026 |
| S42 | [Transporte Moderno (22 Sep 2026)](https://transportemoderno.com.br/2026/09/22/navio-hibrido-abre-renovacao-da-frota-offshore-da-petrobras/) | Starnav Elektra (first PSV of the 12); Starnav BNDES financing (4 PSV + 4 OSRV, 5,500 dwt); Petrobras plan for 40 new support vessels by 2030 (12 PSV, 10 OSRV, 16 RSV, 2 AHTS; US$2bn); "48 contracted by end-2026, 96 in 2027 incl. barges and tugs" (CEO via BNDES) | Press `[E]`; the counts do not reconcile (40 vs 48), so the figures are context only | 22 Sep 2026 |
| S43 | Search summaries: Petrobras director R. Baruzzi at ROG.e 2026 on PN 2027–31; PN 2026–30 approved 27 Nov 2025 | Petrobras plan timing | Press `[E]`, grade C | Sep 2026 |
| S44 | AllRatesToday `get_rates_authenticated` | GBP/USD 1.33265, GBP/NOK 12.5557, GBP/BRL 6.74794 | Mid-market | 17 Oct 2026 14:03 UTC |
| S46 | [TSE — Presidente do TSE anuncia reeleição de Lula (Oct 2026)](https://www.tse.jus.br/comunicacao/noticias/2026/Outubro/presidente-do-tse-anuncia-reeleicao-de-lula-e-faz-balanco-do-2o-turno-das-eleicoes-2026); [CNBC — Lula wins historic fourth term (26 Oct)](https://www.cnbc.com/2026/10/26/brazil-lula-win-presidential-election-runoff-vote.html) | Runoff result: Lula 64,256,232 votes (51.79%), F. Bolsonaro 59,826,041 (48.21%); turnout 128.2m of 158m | Electoral court `[F]`; press `[E]` | 25–26 Oct 2026 |
| S47 | [InfoMoney/Reuters — CEO da Petrobras vê queda das ações após vitória de Lula como especulativa (26 Oct)](https://www.infomoney.com.br/mercados/ceo-da-petrobras-petr4-ve-queda-das-acoes-apos-vitoria-de-lula-como-especulativa/) | Chambriard statement | Press (Reuters) `[E]`; statement, not a measure | 26 Oct 2026 |
| S48 | Forbes Brasil "O que Lula quer manter e mudar na economia em um novo mandato" (Oct 2026; search summary only); Eixos / Chambriard on the next plan (diesel self-sufficiency, Sep 2026) | Programme keeps local content in Petrobras contracting; 44 of 48 ships contracted at Brazilian yards (Chambriard) | Press `[E]`, grade C (summary only) | Sep–Oct 2026 |
| S49 | [BM&C News — Petrobras prepara Plano de Negócios 2027-2031 (23 Oct)](https://bmcnews.com.br/empresas-e-negocios/petrobras-prepara-plano-de-negocios-2027-2031-para-novo-ciclo-quinquenal/) | Board round 23 Oct, "não representa a aprovação definitiva"; no date, no figures; PN 2026–30 stays the reference | Press `[E]` | 23 Oct 2026 |
| S51 | [Baird Maritime — DOF sells Skandi Implementer](https://www.bairdmaritime.com/offshore/exploration-development/offshore-construction/dof-sells-skandi-implementer-vessel) and OE Digital (23 Oct); [Baird Maritime — Union Vega orders hybrid PSVs (19 Oct)](https://www.bairdmaritime.com/offshore/vessels-rigs/psvs/union-vega-orders-hybrid-vessels) | DOF vessel sale; PSV newbuild order | Press copies of company releases `[F]` | 19–23 Oct 2026 |
| S53 | Seabrokers *Seabreeze* Monthly Market Report, **October 2026** (PDF via seabrokers.no/chartering/seabreeze; `pdftotext -raw/-table`) | NS average spot rates and utilisation (Oct), arrivals/departures, term fixtures (Ross/Harbour, Equinor, EnQuest, Peterson, NEO NEXT+), Siem Opal, Petrobras PSV 4500/3000 tenders, Morpho, S&P (Bourbon auctions), newbuilds, rigs (Beacon Pacific/Serica) | North Sea spot market; Seabrokers classes; arrivals/departures exclude term/layup | Oct 2026 / early Nov 2026 |
| S54 | alertalicitacao.com.br copies of DOU notices **7004675762** (PSV 4500, lots A–E) and **7004654576** (PSV 3000, lots A–B), Petronect | "At least one vessel" per lot; republished after a change to the edital; proposals open 17 Nov 2026 12:00. Term and start from S53 | Third-party copy of the official notice `[F]`; vessel count per lot `[?]` | Undated republication / read 4 Nov 2026 |
| S56 | Nordic Financial `search_filings` (source newsweb, 2026): CMMB/Oceanity 30 Oct (FOSRV Purity, 4-year Petrobras); DOFG, GEOS, EQNR releases to 4 Nov (no Equinor AHTS award) | Owner releases | Exchange releases `[F]` | to 4 Nov 2026 |
| S58 | Fearnley Securities note via Infront TDN (user input, 9–10 Nov 2026); Petrobras' own publication not seen | PLSV 2028 round final results: Skandi Buzios $305k, Skandi Recife and Olinda $295k, Sapura Jade $309k; 4 years from 1 Jan 2028; negotiated down 10–15% from first published levels; signatures remain | Broker note `[E]`, grade C; partly corroborated by S59 | 9 Nov 2026 |
| S59 | [DOF Group ASA, Q3 2026 Financial Report (PDF)](https://cdn.prod.website-files.com/629f1b36bee3b058907852a0/6af558ea5b8d71d3def35728_DOF%20Group%20ASA%20Financial%20Report%20Q3%202026.pdf) and the dof.com release | Utilisation 86% (87%); backlog $7.0bn incl. additions; PLSV qualification (> $500m backlog addition, subject to award); AHTS capacity table; contract list since Q3; Shipowning EBITDA +26% on better terms and spot; outlook "supportive"; broker FMV $4,081m (57 vessels, 30 Jun) | Company `[F]` (management reporting, DOFCON at 50%) | Q3-26 / dated 11 Nov, published 12 Nov 2026 |
| S60 | Nordic Financial `search_filings` (source newsweb): DOFG 9 Nov (Skandi Mariner), 11 Nov (7-year small CSV; Skandi Constructor), 30 Jul (two AHTS > 1 year from Q1-27), 3 Jul (Skandi Vega to Q3 2029); Paratus Q2-26 report (28 Aug: EDD up to 20 years for five 550 t Panama-flagged PLSVs); GEOS Q4-25 report (26 Mar 2026: Energy Partner $27.25m, Energy Passion $28m, Energy Empress $30m) and H1-26 report | Owner releases and reports | Exchange releases `[F]` | Jul–Nov 2026 |
| S61 | Tidewater 8-K, Exhibit 99.1 (9 Nov 2026), via FinancialFilings (filing 76076473) | Q3-26 day rates, utilisation, available days and vessel opex by region and class; leading-edge $27,373; 2026 and 2027 guidance; WSUT closed | Company `[F]`; regional averages blend classes and contract types | Q3-26 / 9 Nov 2026 |
| S62 | [Inderes copy of Solstad Maritime Q3 2026 release](https://www.inderes.fi/releases/solstad-maritime-asa-presentation-of-third-quarter-2026-results) (4 Nov); [Baird Maritime on Solstad Offshore Q3 2026](https://www.bairdmaritime.com/offshore/offshore-support-maintenance/solstad-offshore-earnings-saipem-contract) (4 Nov); Nordic Financial: SOFF Q2-26 release (15 Jul; newbuild CSV H1-2029) | SOMA record adjusted EBITDA $117m driven by the NS AHTS spot/project fleet; SOFF utilisation 92%, Normand Tonjer sold, Normand Maximus firm with Saipem Mar 2027–May 2029 | Company `[F]` via copies; segment utilisation not read `[?]` | 15 Jul – 4 Nov 2026 |
| S63 | Vessel specs: OilfieldTechnology (20 Apr 2017: Skandi Búzios delivered, sister of Skandi Açu, 650 t), Vard references and OilfieldTechnology (19 Feb 2019) for Skandi Recife (340 t Huisman system) and Skandi Olinda (300 t contracted) | PLSV lay-system classes for the comparability test | Press/yard `[E]`; contracted vs design capacity may differ | 2017–2019 |
| S64 | AllRatesToday `get_rates_authenticated` | GBP/USD 1.32675, GBP/NOK 12.6808, GBP/BRL 7.41381 | Mid-market | 12 Nov 2026 07:48 UTC |
| S65 | `docs/oil-market-bbb.md` (28 Nov 2026) and `docs/rig-market-bbb.md` (28 Nov 2026): Interface sections and latest change-log entries | Oil and rig inputs (Brent paths, long end; rig activity for OSV demand: Hercules, Beacon Pacific, Deepsea Atlantic UK P&A, Ventura restarts, DS-18, Brazil counts, Petrobras rig demand 20–28) | Workspace baselines | 27–28 Nov 2026 |
| S66 | Search summaries (Safras; Nord Investimentos) on PN 2026–30 | Petrobras plans with Brent $70 for 2027–30; capex $109bn | Press `[E]`, grade C | Nov 2025 (PN 2026–30) |
| S67 | Finansavisen (F. H. Njøsen): [“Fra millionrater til 310.000 kroner dagen”](https://www.finansavisen.no/energi/2026/11/02/8392408/fra-millionrater-til-310.000-kroner-dagen) (2 Nov; headline, lead and caption read: Clarksons, "a small rise in AHTS fixture activity in the North Sea last week, but rates still fell"); "Ratene i Nordsjøen på bunnivåer: Har falt 40 prosent på tre uker" (16 Nov; lead pasted by the user and seen in search); "Offshoremarkedet i Nordsjøen: Ratene skyter opp" (30 Nov; headline and lead in search only: AHTS "fikk et løft" last week after the autumn fall) | NS AHTS spot level (NOK) and direction; the year's lowest NCS rate; the late-November rebound (level `[?]`) | Press citing Clarksons `[E]`, grade C; NOK quote (Norwegian sector), Clarksons class `[?]`; not the anchor series | late Oct – late Nov 2026 / 2, 16 and 30 Nov 2026 |
| S68 | [Norges Bank exchange rates API](https://data.norges-bank.no/api/data/EXR/B.GBP+USD.NOK.SP?lastNObservations=3&format=csv&locale=en) | GBP/NOK 12.6491 (13 Nov), 12.6359 (12 Nov); USD/NOK 9.5634 (13 Nov) | Official daily rate | 11–13 Nov 2026 |
| S69 | Yahoo Finance charts and quotes (DOFG, SOFF, SOMA, TDW, SUBC, FTI, GEOS, HAVI, EIOF, OSEBX) | Weekly closes 14 Aug–18 Nov; 50/200-day averages, P/B, forward EPS | Exchange prices `[F]`; consensus fields `[E]` | 18 Nov 2026 close |
| S70 | [Clickpetróleo, 17 Nov 2026](https://clickpetroleoegas.com.br/petrobras-cinco-licitacoes-embarcacoes-apoio-psv-ums-sdsv-ctl01/) (citing BNamericas 13 Nov) | Petrobras ceilings: PSV 4500 TDA $35,454.20 / CDE $43,593.58; PSV 3000 TDA $29,853.52 / CDE $37,992.90; 4-yr terms; PSV 3000 bareboat, UMS, SDSV dates | Press copy of tender documents `[E]` | 13–17 Nov 2026 |
| S71 | TechnipFMC Q3 2026 release (29 Oct, via search summaries); DOF release 17 Nov (Skandi Africa); insider notice 18 Nov (A.P. Møller Maritime, via Finansavisen, user input) | Subsea inbound $2.05bn (book-to-bill 0.8), ≥ $14.5bn Q4-26–Q4-27; Skandi Africa "Very Large" ($100–200m); 950,000 DOF shares at NOK 128.01 | Company releases `[F]`; press `[E]` | 29 Oct – 18 Nov 2026 |
| S72 | [Subsea7 Q3 2026 release](https://menafn.com/1111987414/Subsea-7-SA-Announces-Third-Quarter-2026-Results) (19 Nov, copy); [Q2 2026 release](https://www.inderes.dk/en/releases/subsea-7-sa-announces-second-quarter-and-half-year-2026-results) (Q2 utilisation 85%, book-to-bill 1.1); Yahoo SUBC.OL, DOFG.OL daily closes 10–20 Nov | Q3 utilisation S&C 84% / Renewables 92%; intake ~$0.9bn, book-to-bill 0.5; backlog $12,544m ($6.1bn for 2027); 2026 revenue ~$8bn, 2027 ~$8bn at ~25% margin; SUBC NOK 302.4 (18 Nov) → 316.0 (19 Nov) → 319.4 (20 Nov); DOF ex-div NOK 3.90 on 20 Nov | Company `[F]` (guidance `[E]`); exchange prices `[F]` | 19–20 Nov 2026 |
| S73 | [Agência Petrobras — Petrobras aprova Plano de Negócios 2027-2031](https://agencia.petrobras.com.br/w/negocio/petrobras-aprova-plano-de-neg%C3%B3cios-2027-2031) (release text; charts not extractable) | Capex $122bn ($113bn + $9bn); E&P $83bn + ~$3bn, > 70%; split 60/23/12/5; nine new systems 2027–31; ~100 complementary wells; exploration $10bn, ~50 wells; decommissioning ~$11bn; RTC $24bn; 30 new E&P support-vessel charters; production 3.1 / 3.2 mboe/d | Company `[F]` | 23 Nov 2026 |
| S74 | Paratus Energy Q3 2026 report (Newsweb 687610, attachment) and release of 18 Nov (strategic review of the Seagems stake) | Seagems technical utilisation 98.6%, contract revenue $78.6m (50%); Safira (300 t HLS) 4-year contract from Q4 2028, ~$410m; Jade final result 9 Nov, bridge expected; PN 2027–31 ~7,000 km of lines vs ~6,000 | Company `[F]` (outlook `[E]`); management reporting at 50% | Q3-26 / 27 Nov 2026 |
| S75 | [Tribuna Online / Folhapress — Plano de negócios da Petrobras prevê 21 navios](https://tribunaonline.com.br/economia/plano-de-negocios-petrobras-navios/); [Terra](https://www.terra.com.br/economia/petrobras-eleva-em-12-plano-de-investimentos-entre-2027-e-2031-para-us-122-bilhoes,aa1f53c6cbad4d2061d0f0af20392c595s8pf515.html); Clickpetróleo (24 Nov) | Support-vessel charters 40 → 30; capex by year 29.5 / 28.3 / 23.8 / 22.3 / 17.8; analyst reads (Ativa, Citi, BTG); 27 platforms out by 2031 | Press `[E]`, figures from the plan | 23–25 Nov 2026 |
| S76 | 2020 Bulkers (AHTS Group) company update and presentation (Newsweb 687452, 26 Nov) | 15 large AHTS (~15% of the global large fleet); Oct $39.4k per contract day at 64%, Sep $44.7k at 75%; North Sea spot "at seasonal low"; no vessels on order, one delivery since 2018; newbuild ~$90m China (Clarksons) | Company `[F]`; market charts Clarksons `[E]` | 26 Nov 2026 |
| S77 | [gCaptain — China Oilfield Services orders 59 offshore vessels](https://gcaptain.com/china-oilfield-services-orders-59-offshore-vessels-in-1-6-billion-shipbuilding-deal/) (18 Nov; HKEX filing 16 Nov) | 46 LNG PSVs + 13 high-hp AHTS, three Fujian yards, deliveries 2028–30, RMB 10.928bn incl. tax, Chinese coastal waters | Press copy of an exchange filing `[F]` | 14–18 Nov 2026 |
| S78 | Newsweb backend (direct calls), sweeps 18–28 Nov and 28 Nov–5 Dec 2026 (second sweep: EIOF 30 Nov (687777, Seven Viking option), ODRG 30 Nov (687751, Deepsea Atlantic well), SOFF/SOMA 30 Nov buy-backs; no OSV contract release); Yahoo closes 4 Dec (DOFG, SOMA, SUBC, HAVI, TDW, OSEBX). First sweep: GEOS 24 Nov (687259, Q3 update), DOFG 24 Nov (687265, Skandi Forza), DOFG trade notices 18–25 Nov (686868, 687022, 687106, 687321, 687433), SUBC 26 Nov (687578) and EIOF 27 Nov (687624, Seven Viking), HAVI 18 Nov (686858, Q3), EQNR 25 Nov (687435, shut-ins), VAR 23 Nov (687128); Yahoo quotes and charts (DOFG, SOFF, SOMA, SUBC, TDW, GEOS, HAVI, EIOF, FTI, OSEBX), closes to 27 Nov | Owner and operator releases; L5 prices | Exchange releases `[F]`; prices `[F]` | 18–27 Nov 2026 |
| S79 | [Clickpetróleo, 1 Dec 2026](https://clickpetroleoegas.com.br/cbo-e-internav-disputam-licitacao-da-petrobras-para-afretamento-e-gerenciamento-de-embarcacao-de-apoio-offshore-do-tipo-psv-3000-fpsv) (citing Brasil Energia 30 Nov) | PSV 3000 bareboat + technical management (Petronect 7004598410, bids 25 Nov): CBO and Internav bid; values, term and winner not stated | Press `[E]` | 25 Nov – 1 Dec 2026 |
| S81 | Seabrokers site check (seabrokers.no, no www, 5 Dec 2026): the latest-issue link serves *Seabreeze* October 2026 (PDF created 2 Nov 2026); *Seabreeze* November–December 2025 (PDF created 16 Dec 2025; November 2025 averages); *Seabreeze* January 2026 in the 2026/02 upload folder | Publication calendar of the anchor series | Publisher `[F]` | 5 Dec 2026 |

Sources no longer cited by a current value (earlier oil/rig inputs, election-period price and poll data, superseded FX) are in git history.

**Assessed and rejected / limited (standing):**
- **PLSV round (user input):** used as `[E]`, grade C. DOF's Q3 report corroborates the three DOFCON qualifications, the Jan 2028 start and a backlog addition consistent with the rates, but not the rates themselves. The lot-5 rate is not in the input.
- **Tidewater Q3:** an aggregator page (Panabee) gave the same headline figures with internal inconsistencies (13% vs 12.5%; a 226-vessel fleet). Rejected in favour of the 8-K tables. Q3-2025 Tidewater items surface in Q3-2026 searches and are rejected as the wrong year.
- **November North Sea spot (16 Nov; re-checked 5 Dec):** Seabrokers still shows October; no Westshore, Fearnley, Hagland or Riviera item dated November 2026 was found (Riviera's "anchor-handling market cools down" is 7 Aug 2026; e24 "Millionrater tilbake" is 2023). Clarksons via Finansavisen (S67) is used as `[E]`, grade C, for the AHTS rule: one source family (three prints to 30 Nov), consistent in direction with the October *Seabreeze* until the late-November rebound. A Baird Maritime column with "NOK 2 million rates in October" and "< 50% utilisation" is dated **10 Nov 2025** (wrong year) and rejected; Riviera/TradeWinds AHTS items in the searches are 2023–2025.
- **Skandi Mariner spec** (2017, Salt 200, 95 m, from an OE Digital page tagged "Europe"): unverified, and the region is not stated. The value is used as a D-grade range only.
- **Equinor AHTS tender:** web results were 2018–2024 Equinor AHTS awards and 2019–2022 Solstad/Equinor items; nothing from Nov 2026 was found.
- **Solstad Q3 segment utilisation:** a Quartr summary gave Q2 AHTS utilisation (63% → 88%) but no Q3 figure. Not used.
- **Brasil Energia** "Petrobras deve contratar sete novos PSVs 4500" (403, undated) and "afretar até 33 embarcações" (20 PSV, 12 OSRV, 1 AHTS; paywalled, undated): not used (checkpoint 8).
- **Normand Maximus $125m:** an intra-group option at a 2022 strike; an ownership change and asset reference, not a market valuation.
- **offshoreindustry.co.uk:** rejected (no traceable source; its rate ranges contradict the broker series). **SSY weekly** after Feb 2026: not available. **Hagland spot list:** not read (dynamic). **Brasil Energia, Seatrade, Marinelog, BNamericas, Splash247:** 403; search snippets only (grade C).
