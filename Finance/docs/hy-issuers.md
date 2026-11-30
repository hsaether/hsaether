# Nordic HY — master watchlist and company bond assessment — 30 November 2026

**Status (30 Nov 2026; news update for three names on the 28 Nov distress screen; skill
`hy-market-bbb` revision 2026-11-29.3, rules P8, P10 and P12 applied to these names):** Final. Inputs:
HY Market BBB 28 Nov (NIBOR Base 4.79 / 4.49 / 4.31; spreads Base 490 bp; FTD 3.0 / 3.5 / 3.5%; E / R
reference 0.254), Newsweb 27–30 Nov, Heimdal's Norse post of ~30 Nov. All other names and prices as on
28 Nov (not rerun). **Stale after 5 Dec 2026** (Heimdal and Fondsfinans November reports and holdings).
Book target 800 lines.

- **Changed this run:**
  - **Norse Atlantic: recovery 10 → 25 nominal (range 10–40; PV 22 at 15% over ~1 year, P10).** The
    parent Norse Atlantic ASA also filed for bankruptcy on 30 Nov. Heimdal re-marked the bond 50 →
    **~30** (HH 0.35 → 0.22%, HH+ 1.0 → 0.6% of NAV `[E]`) and named the collateral: a blocked account
    pledged to the lenders and tools and spare parts. Further NAV mark from ~30: **HH −0.06, HH+
    −0.16 pp** (was −0.28 / −0.80 from 50). First workout-record entries (P12).
  - **HX SSSN: Stressed → Vote or standstill.** The Q3 report (30 Nov) shows that the creditor talks
    on a "Potential Transaction" trigger an event of default under the SSSN terms. Holders of more than
    50% of the SSSNs signed a **standstill to 15 Feb 2027**. Going-concern material uncertainty;
    funding needed in H1 2027. Base PD 33.1 → **53.1%**; Bear PD 73.0% kept.
  - **Shearwater: Q3 read; Stressed kept** on the stale ~86. Undated quotes of 92.8–94 `[E]` point
    to Watch but are not applied.
  - **Named 2027 Base:** HH 2.14 → **2.20**, HH+ 2.14 → **2.19** (HX SSSN). Bear: HH **5.30**, HH+
    **5.31** (kept). SIS 1.11 / 2.85, FF 0.34 / 0.90 and FFK 0.09 / 0.30 are kept.

## Metadata

- **Question:** for each company that matters in the analysed funds, what return can its bonds be
  expected to give, and what is the risk? This table **is** the funds' credit loss: the at-risk bonds
  below, with these prices, PDs and recoveries, are what `docs/hy-funds-analysis.md` charges. Bonds that
  are not on the watchlist carry no loss in Base.
- **Price inputs** (each price states its basis):
  - FX-adjusted market value ÷ nominal from fund holdings, which includes accrued interest:
    Fondsfinans 31 Oct; Sissener's annual report 31 Dec 2025 and later reports.
  - Manager marks (Heimdal's Nordnet forum posts `[E]`; clean `[A]`), checked against trades and
    quotes where found.
  - Prices derived from Heimdal's monthly contributions: the price move ≈ contribution ÷ the
    start-of-month weight, less one month's carry `[A]`.
  - Oldest input: end-2025 (Viaplay and W&T, both stale).
- **Heimdal daily NAV** (since the 28 Nov run): heimdalfondene.no chart data (`admin-ajax` `get_chart_data`;
  class A NO0010782519, N NO0012948878, Pluss B NO0013580654), daily to 26 Nov `[F]`. They match
  Nordnet's 1-week, 1-month and 3-month returns to 0.01 pp.
- **Scan coverage:** as stated in `docs/hy-market-bbb.md` (Metadata). The Stamdata feed was read to
  27 Nov (S42: 30 Oct–27 Nov) in the 28 Nov market run. Held companies were read issuer by issuer on
  28 Nov from these sources:
  - Heimdal's Nordnet forum (HH and HH+ pages, posts 8 Oct–27 Nov);
  - Heimdal's holdings pages (30 Oct) and Nordnet's fund underlyings (ISINs);
  - E24, and the issuers' share prices (Yahoo);
  - FRED HY OAS, and TradingView (Intrum notes).
- **Method `[A]`** (skill F9; status scale in the skill's Definitions):
  - **Yield** = approximate YTM, or yield to an assumed call at 102 within 1.5 years when the clean
    price (≈ dirty − 0.25 × coupon) is above 102, plus the NOK hedge pickup (USD +0.9, EUR +2.6,
    SEK +2.8 pp).
  - **Status value (1-year Base PD):** Performing 0 · Watch 5% · Stressed 10% (80 to below 90) ·
    Distressed 20% (60 to below 80) · Deep distress 50% (< 60) · Vote or standstill 50% ·
    Maturity flag 30% · In restructuring (in default; valued on its own). A price older than one
    month is **stale**.
  - **PD rule:**
    - Performing bonds: 0 in Base; the Bear 2027 sector rate in Bear.
    - At-risk bonds: implied PD = (yield − NIBOR − 3 pp) ÷ (1 − Base recovery); **Base PD =
      (status value + implied) ÷ 2; Bear PD = 1.3 × the higher of the two**, unless an override is
      shown.
  - **Recovery (% of par):** secured 55 / 40, senior unsecured 35 / 25, hybrid 25 / 10 (Base / Bear),
    adjusted for known asset cover (Hofseth 60 / 45; Intrum 45 / 30; HX SSSN 70 / 50).
  - **Loss if default** = (price − recovery) ÷ price + half a year's yield. **EL** = PD × loss if
    default.
  - **1-year return:** Base = yield − EL. Bear = yield − Bear EL − credit duration × Bear spread
    shock (energy +5.5 pp, others +4.2 pp; at-risk names +4.0–5.0 pp).
  - **Restructurings in progress:** the loss is in the price. Return on today's value is Base 0,
    Bull +25%, and Bear −25% (secured on modern saleable assets, terms priced) or −40% (otherwise).
    Once the outcome is known (29.3, P10), Base = the ultimate recovery discounted at ~15% over the
    resolution time; Bear and Bull keep the flat rule. Norse is valued this way.
  - **Equity-drop rule (29.3, P8):** none of Norse, HX or Shearwater has listed shares now (Norse
    ASA bankrupt; HX and Shearwater privately owned), so the rule does not apply to them.
- **Tags:** `[F]` fact · `[E]` external or secondary · `[A]` own assumption · `[?]` unknown.
- **Funds:** FF = Fondsfinans High Yield B · FFK = Fondsfinans Kreditt B · SIS = Sissener Corporate
  Bond NOK-R · HH = Heimdal Høyrente N · HH+ = Heimdal Høyrente Pluss B.

## Conclusion

- **Performing bonds earn their yield in Base:**
  - Floatel 9.6% (Bear −1.3%) · Archer 8.6% (−2.3%) · McDermott 10.9% (−5.5%);
  - Nynas 10.8% (+0.4%) · European Energy hybrid 13.5% (−2.8%).
  - Their Bear loss comes from the Bear catalysts (an oil Bear for drillers and E&P).
- **At-risk bonds pay more than their expected loss, but carry the Bear risk:**

| Bond | Status | Yield | PD (Base) | Loss if default | Base 1-year return | Bear 1-year return |
|---|---|---|---|---|---|---|
| Borr 2032/2034 (~93, derived 30 Oct) | Watch | 12.1% | 7.3% | 47% | 8.7% | −13.8% |
| Intrum 8.5% 2030 (68.0, tender 10 Nov) | Distressed | 25.1% | 25.8% | 46% | 13.1% | −14.7% |
| Trustly FRN 2030 (79, ~30 Oct mark) | Distressed (at the 80 edge) | 20.7% | 24.3% | 41% | 10.7% | −13.2% |
| HX super senior 2028 (~84, derived 30 Oct) | Vote or standstill | 24.6% | 53.1% | 29% | 9.2% | −19.7% |
| Hofseth (~72 dirty, 31 Oct) | Distressed | 21.3% | 26.9% | 27% | 14.0% | −16.2% |
| Intrum 7.75% 2028 (~84.3, tender proxy 10 Nov) | Stressed | 20.2% | 16.3% | 57% | 11.0% | −8.9% |
| Sigma Holdco (Flora) (79.2, 31 Oct) | Distressed | 18.2% | 18.0% | 65% | 6.5% | −18.3% |
| Magnolia Bostad (88.0, 31 Oct) | Stressed | 25.7% | 24.9% | 50% | 13.2% | −15.4% |
| Heimstaden AB 6.75% hybrid (84.7, 31 Oct) | Stressed | ~14% `[A]` | 9.1% | 78% | 6.9% | −11% |
| Shearwater (price stale) | Stressed | 18.4% | 16.8% | 45% | 10.8% | −10.8% |
| Tullow (price stale) | Stressed | 19.4% | 17.9% | 47% | 11.0% | −10.5% |
| W&T Offshore (price stale) | Watch | 14.6% | 10.0% | 48% | 9.8% | −7.8% |

  The market prices them for a 10–42% default chance a year (implied PD; the HX SSSNs show 56%,
  inflated by their assumed recovery of 70). If they do not default they return 12–27%; if they
  do, they lose 27–65% of today's value.
- **Expensive or long performing bonds give little in Base for their Bear risk:** BlueNord (111.5,
  ~3.6% to an assumed call; Bear −11%), NEO NEXT+ (7.5% / −12.6%, unsecured E&P), Ocean Yield (7.0% /
  −6.6%), Kistefos (8.4% / −6.9%).
- **Restructurings in progress:** **Norse** (see below), HX's old 2030 loan (12.5), Booster
  (missed interest since 28 May; standstill to 28 Dec) and Jøtul (recapitalised). Booster's and
  Jøtul's prices are not public.
- **Norse Atlantic: In restructuring, recovery 25 nominal (10–40), PV 22.**
  - **Events** `[F]`:
    - 25 Nov: the company called its situation "critical", the shares fell 77% and Heimdal sold all
      its shares (E24).
    - 26 Nov: Heimdal marked the bond 100 → 50 on broker indications `[E]`.
    - 27 Nov: the bond's issuer, Norse Atlantic Airways AS, filed for bankruptcy. Nordic Trustee
      notified an event of default on the parent's USD 30m convertible. The lessors served
      termination notices on all 12 aircraft (Newsweb 687622); the company contested them.
    - 30 Nov: no Q3 report (687716). **The parent, Norse Atlantic ASA, filed for bankruptcy**
      (687829); the other subsidiaries assess their own position.
    - ~30 Nov: Heimdal wrote the bond down to ~30, "close to what we will likely recover" `[E]`.
  - **Valuation:** see the section below. Base −27% of the ~30 mark, Bear −40%, Bull +25%.
- **Heimdal's November gap** (section below): of HH's −1.31% over the month, −0.92 pp is not
  explained by carry, rates, the Nordic market or a named mark; for HH+ it is −0.73 pp.
  - It is a book-wide re-pricing, timed with the global CCC sell-off of 16–20 Nov. HH's NOK yield
    rose 9.75% (3 Nov) → 10.33% (20 Nov), and HH+'s to 10.91% `[E]`.
  - The NAV has already paid for it. Unless a name defaults, it comes back as carry and pull-to-par.
  - The named loss changes by < 0.05 pp if the re-pricing sits in the at-risk names `[A]`.
- **HX (Q3 report and November update, 30 Nov; Newsweb 687825 `[F]`):**
  - **Debt:** super senior class = the EUR 50m cash management facility (PIK, EURIBOR + 6.5% from
    19 Aug, matures **30 Jun 2027**), a guarantee tranche, and the **7% SSSNs, EUR ~78m** (EUR 21m new
    money plus EUR 57m from the 1-for-3 roll-up; due 30 Jun 2028 at 104). Behind them: the 7% Senior
    notes 2030 (listed) and the 12.5% Junior notes 2030. The Spitsbergen financing matures 15 Jun
    2027. Debt due within a year: EUR 69.2m (nominal).
  - **Q3:** revenue EUR 75.5m (+27%); EBITDA −5.7m (normalised −2.0m, +3.6m on a year ago). Operating
    cash flow −12.2m. Cash EUR 28.0m at 30 Sep, plus 34.0m restricted, 16.0m ATOL escrow and 14.0m held
    by card acquirers. Equity −EUR 149m. 2026 normalised EBITDA guided at **−20 to −27m**; breakeven
    targeted in 2027.
  - **Demand is improving:** Q3 booking intake +46%; 2027 departures EUR 221.9m on the books (+7%),
    2028 EUR 57.7m (+108%).
  - **Funding need in H1 2027:** operating losses, the Fram docking (Q2) and the Spitsbergen lease
    repayment (June). The directors report a **material uncertainty on going concern until the
    "Potential Transaction" with creditors closes** (target Q1 2027). The CEO is stepping down (9 Nov).
    The 24.9% ETICA stake is being sold, subject to conditions.
  - **SSSN event of default:** the creditor talks trigger an event of default under the SSSN terms.
    Holders of more than 50% agreed a **standstill to 15 Feb 2027** (extendable). Status → **Vote or
    standstill**.
  - **Will the Potential Transaction hit the SSSNs?** `[A]`
    - The SSSN holders are inside the standstill, so the SSSNs are in the talks. The funding gap sits
      ahead of the SSSN maturity: the facility and Spitsbergen ~EUR 66m due in June 2027, plus H1
      losses.
    - Likely shape: new money and a facility extension. The 2030 layers are equitised or written
      down. The SSSNs get a PIK, an extension, or new money ahead of them.
    - About **50% that the SSSNs are amended** in a way that counts as a default under the NT
      definition (the status value). Most of that loss is small (time and PIK).
    - About **15% for a principal haircut**: the super senior class (~EUR 150m) sits on ship book
      values of EUR 316m.
  - **The old 2030 loan (12.5, Heimdal)** stays In restructuring. Q3 note 12 puts the listed Senior
    notes at a fair value of 80% of carrying (EUR 160m against 200m, 30 Sep `[F]`). At that level, the
    Junior 12.5% notes are the likelier match for Heimdal's 12.5 mark than the Senior stub; open
    `[?]`.
  - **The next tests:**
    - Heimdal's November report (contributions; whether HX was re-marked after the 23 Nov notice).
    - The Feb 2027 coupons, which fall inside the standstill.
    - The terms of the Potential Transaction.
- **Shearwater (Q3, 27 Nov; Newsweb 687621 `[F]`): Stressed kept.**
  - **Q3:** revenue $107.0m (146.5m a year ago); EBITDA $14.7m; net loss $34.1m. Utilisation 59% on
    7.3 active vessels. Multi-client revenue $36m.
  - **Backlog $755m** (3.5× Q2; more than half multi-year). Three vessels are fully committed for 2027
    and H1 coverage is high. No reactivations are planned.
  - **Liquidity and leverage:** cash $79.1m (131.6m at 30 Jun). NIBD $517m, 4.4× LTM EBITDA. The
    RCF ($50m) is fully drawn. Bonds $300m 9.5% due Apr 2029, pari passu with the bank loan ($213m).
  - **Covenants:** free liquidity ≥ $30m; **equity ratio ≥ 30% against 33% now**. That leaves room
    for roughly $45m of further losses `[A]`; the Q3 loss was $34m. The leverage covenant has been
    suspended since Q2.
  - **June 2026 amendment** (written resolution `[F]`): $40m equity from Rasmussengruppen; bank
    instalments deferred from Jan 2027; redemption price raised to 102; consent fee 0.25%. It was
    compensated, so it is a routine amendment, not an FTD.
  - **Reading:** liquidity is weaker now, but the 2027 visibility is much better and the owner
    supports the company. The equity-ratio covenant at the Q4 and Q1 tests is the risk.
  - **Price:** no dated quote. Undated aggregator prices are 92.8 and 94.0 `[E]` (one shows YTD
    +0.47%, which does not fit the 83.0 at end-2025 `[?]`). Heimdal's contributions point to ~88–93
    `[A]`.
  - Stressed stays on the stale ~86 until a dated price exists. At Watch (~93), the named loss would
    fall by HH −0.09, HH+ −0.10 and SIS −0.06 pp. Not listed, so the equity-drop rule does not
    apply.
- **Trustly (Q3 read 26 Nov):**
  - Q3 adjusted EBITDA was SEK 86.9m (42.3m in Q2) and cash SEK 103.5m at 30 Sep. The equity raise
    closed at ~USD 60m `[F]`.
  - Gross leverage is still ~12× annualised Q3 EBITDA, and interest (~SEK 420m a year) exceeds
    EBITDA. The raise buys about two years of cash burn `[A]`.
  - It stays Distressed at the 80 edge (note 6).

## Heimdal's November gap (fund-implied check, skill Leading view)

**Fund-implied spread check, returns to 26 Nov** (Nordnet; Heimdal from its daily NAV `[F]`; the
three agreeing funds from the 28 Nov market run):

| Fund | 1 week / 1 month / 3 months | Implied spread move, 1 month | Reading |
|---|---|---|---|
| FF Kreditt B | +0.01 / +0.44 / +0.96 | ~+17 bp | Market |
| Sissener R | +0.24 / +0.56 / +0.91 | ~+14 bp | Market |
| FF High Yield B | +0.16 / +0.47 / +0.93 | ~+21 bp | Market |
| Heimdal Høyrente N | −0.22 / −1.31 / −2.32 | ~+61 bp after the named marks below (+17 market, ~+44 own) | Own book |
| Heimdal Høyrente Pluss B | −0.96 / −1.65 / −2.09 | ~+52 bp after the named marks (+17 market, ~+35 own) | Own book |

**Decomposition of the one-month return** (26 Oct–26 Nov; pp of NAV; class N and B):

| Item | HH N | HH+ B | Source |
|---|---|---|---|
| Return | **−1.31** | **−1.65** | Heimdal daily NAV `[F]` |
| Carry (NOK yield after fee × 31/365: 9.75% and 10.43%) | +0.83 | +0.89 | HH: Heimdal 3 Nov post `[E]` (class N ~+0.01 more); HH+ B = A 10.28% + 0.15 `[A]` |
| Rate effect (rate duration ~1.1 × fall in the 2-year swap) | +0.17 | +0.17 | 28 Nov market run |
| Nordic market spread (+17 bp × credit duration ~2.1) | −0.36 | −0.35 | Check above |
| Late-October marks on 27 Oct: Intrum 80 → 73.75, HX old loan 25 → 12.5 | −0.62 | −0.47 | Heimdal 28 Oct post `[E]`; October reports `[F]`; HH+ Intrum ~−0.20 `[A]` |
| Swing pricing and other moves, 26–30 Oct | +0.13 | −0.10 | Residual of those days; HH+ swing on 30 Oct `[F]` |
| Norse shares, sold 25 Nov | ~−0.15 | ~0 | Sale: E24 25 Nov `[F]`; value NOK ~13m → ~1.8m, forum `[E]` |
| Norse bond 100 → 50 (26 Nov NAV) | −0.35 | −1.00 | Heimdal Erik 27 Nov `[E]` |
| Other, 26 Nov | −0.05 | −0.06 | Residual |
| **Unexplained, 30 Oct–25 Nov** | **−0.92** | **−0.73** | Residual |

- **Against the first estimate** (28 Nov market run: 1.5–1.9 pp unexplained after carry, rates and
  the Norse bond): the late-October marks (−0.62 / −0.47) are already in this document. They fall
  inside Nordnet's one-month window but are October events. With the Nordic market and Norse's shares,
  ~1.0 pp of the 1.9 / 1.7 pp is explained. The open part is the −0.92 / −0.73 pp in November.
- **If the HH+ swing pricing of 30 Oct (−0.25) was reversed in November**, the HH+ residual is ~−1.0.
  No reversal step is visible: 2 Nov was only +0.07 `[?]`.
- **When it happened** (HH N daily NAV `[F]`):
  - 30 Oct–11 Nov: +0.16%.
  - 11–16 Nov: −0.28%.
  - **16–20 Nov: −0.84%** (HH+ −0.74%), against **FF HY B −0.15%** over the same days.
  - 23–24 Nov: +0.42% (HH+ +0.41%).
- **What moved on those days** `[F]` (FRED):
  - US CCC OAS: 13.10% on 16 Nov → **14.02%** on 20 Nov → 14.17% on 25 Nov.
  - US HY OAS: 3.34 → 3.76%. Euro HY: 3.26 → 3.54%.
  - Borr's insurance ($200m) was received on 24 Nov, the day of HH's +0.28% `[F]` (`docs/borr-analysis.md`).
- **The yield confirms it:**
  - HH's NOK yield rose 9.75% (3 Nov) → 10.33% (20 Nov), while NOK swaps fell. The book's spread
    widened ~60–65 bp, against ~17 bp for the Nordic market.
  - The excess, ~45 bp × credit duration 2.1, is ≈ −0.95 pp: the size of the residual.
  - HH+'s yield is 10.91% (20 Nov), up from 10.43% (B, 30 Oct).
- **Names behind it** (no bond prices; ranges `[A]`):

| Name (HH / HH+ weight, 30 Oct) | Signal in November | Possible contribution, HH / HH+ (pp) |
|---|---|---|
| Intrum 8.5% 2030 (3.0 / 3.1) | Shares −21% from 30 Oct to 19 Nov (−10.6% on 19 Nov on ~100m shares) `[F]`; S&P (6 Nov) and Moody's (16 Nov) outlooks to negative `[E]`; tender 68.0 (10 Nov); TradingView quote 73.90 (undated) `[E]`; no NAV step on 9–10 Nov | 0 to −0.24 (re-mark 73.75 → 68) |
| Borr 2032/2034 (5.6 / 4.4) | Shares $4.02 (30 Oct) → $3.18 (17 Nov) → $4.08 (25 Nov) `[F]`; Q3 18 Nov; insurance received 24 Nov | ~0 to −0.1 net (dip and recovery) |
| Archer shares (part of 6.0 / 6.7; Heimdal raised its Archer equity in October `[E]`) | Shares NOK 18.24 → 17.10 (−6%) `[F]` | ~−0.06 if ~1% of NAV is shares |
| Lower-rated USD/EUR fixed-rate sleeve (Borr, Shearwater, DGOC, Neo Next, Flora, Sigma, European Energy hybrid, Performance Shipping; ~40% of NAV `[A]`) | Global CCC +90 bp; no Nordic price | the rest, ~−0.5 to −0.6 `[?]` |

- **Reading:**
  - No named default other than Norse is visible. Agilyx (HH+ 6.1%) reported positive Q3 EBITDA on
    10 Nov `[E]`, and HH+ rose that day.
  - In November, Heimdal's book behaved like global single-B and CCC credit, not like the Nordic
    market. One month is weak evidence. For the funds file, it is a test of the spread beta (β = 1)
    used for HH and HH+ in R. A β of ~1.4 for HH (~1.8 for HH+) would put the verdict at the line
    `[A]`.
  - The name-level split comes with Heimdal's November reports (~4 Dec): contributions and the top-10
    weights.

## Norse Atlantic — restructuring valuation (30 Nov)

| Item | Value |
|---|---|
| Bond | Norse Atlantic Airways AS 15% senior secured, USD 52m, NO0013759332 (issued Aug 2026 at 95, redeemed at 103 in May 2027; 3% fee on a sale) `[F]`. HH+ holds this ISIN (Nordnet underlyings `[F]`); HH's "loan" is assumed to be the same bond `[A]` |
| Issuer and parent | Issuer bankrupt 27 Nov; **parent Norse Atlantic ASA bankrupt 30 Nov** (Newsweb 687829 `[F]`), so no parent support is left |
| Fund mark | **~30** (Heimdal Erik, Nordnet forum ~30 Nov: "close to what we will likely recover" `[E]`). The weights imply it: HH 0.22 ÷ 0.35 × 50 = 31; HH+ 0.6 ÷ 1.0 × 50 = 30 |
| NAV effect of 50 → ~30 | **HH −0.13, HH+ −0.40 pp**, probably in the 30 Nov NAV `[?]` |
| Collateral (Heimdal) | A **blocked account pledged to the lenders**, plus **tools and spare parts "of significant value"** `[E]`. Sizes not stated `[?]` |
| Our recovery (P10, ultimate) | **25 nominal, range 10–40** `[A]`; resolution ~1 year; **PV at 15% ≈ 22** |
| Return on the ~30 mark | **Base −27%** (to 22) · Bear −40% · Bull +25% (flat rule: security of unclear value) |
| Further NAV mark from ~30 | **HH −0.06 (Bear −0.09, Bull +0.06) · HH+ −0.16 (−0.24, +0.15)**; timing: stub or Q1 2027, as the estate realises |
| Carry to remove | 15% × weight at the mark: HH 0.03, HH+ 0.09 pp |
| Total cost from par | Bond, at our PV: HH 0.70 × 0.78 = −0.55, HH+ 2.0 × 0.78 = −1.56 pp. Plus HH's shares, ~−0.15 |

**Why 25 nominal (was 10 on 28 Nov)** `[A]`:

- **The 28 Nov estimate was too low.** It assumed near-zero cash and few owned parts. Heimdal holds
  the bond and knows the security package, and it names a pledged blocked account and owned tools
  and spare parts.
- **The blocked account reaches the bond first.** A bank account pledged to the bondholders sits
  outside the free estate. Only the estate's realisation costs come before the bond.
- **The parts are worth less than book:**
  - 787 rotables and tooling sell slowly and at a discount in a liquidation;
  - the lessors may claim parts installed on, or pooled for, their aircraft;
  - estate costs come first.
- **Point:** 25, below Heimdal's ~30 for those claims and the sale discount. Discounted at 15% over
  ~1 year, that gives 22.
- **Range:** 10 if only the blocked account pays and the parts are contested; 40 with a large blocked
  balance and a good parts sale. Slots and the UK business are upside only.
- **What would change it:** the trustee's first report (assets, the blocked balance), the security
  package in the bond terms, the parts sale, and Heimdal's next mark.

## Master watchlist — open entries

Held names only; names that are not held are in `docs/hy-market-bbb.md` (Appendix, Watchlist).
Weights: Heimdal 30 Oct holdings pages `[F]` · Fondsfinans 31 Oct holdings `[F]` · Sissener 30 Sep
top 10 or earlier.

| Issuer | Row | Status now | On list since (date: price, status) | Price now (date; basis) | Next decisive event | Held by (% of NAV) | Outstanding NOKm |
|---|---|---|---|---|---|---|---|
| **Norse Atlantic Airways AS 15% secured 2027** | Other (airline) | **In restructuring** (issuer bankrupt 27 Nov; parent 30 Nov) | 6 Oct: ~95 assumed, Watch | **~30** (Heimdal, ~30 Nov `[E]`); our recovery 25 nominal, PV 22 (10–40) `[A]` | Trustee's first report (blocked account, parts); Heimdal's next mark | **HH 0.22, HH+ 0.6 (at ~30)** | ~510 (USD 52m) |
| Borr Drilling: 8.75% 2032 and 9.00% 2034 senior secured | Oil Service | Watch | 4 Nov: ~93 derived, Watch | ~93 (30 Oct; derived, range 91–96) `[A]`; shares $4.08 (25 Nov) | $200m insurance received 24 Nov and applied to debt `[F]`; coupon ~$110m 15 Jan 2027; Heimdal November report | HH 5.6, HH+ 4.4 | ~18,800 |
| HX: old 2030 loan (Senior stub or Junior notes `[?]`) | Consumer (cruise) | In restructuring | 6 Oct: ~45 assumed, In restructuring | 12.5 (Heimdal mark ~27 Oct `[F]`) | Potential Transaction terms (target Q1 2027); Feb 2027 coupon | HH 0.35, HH+ 0.27 | ~2,070 |
| HX: 7% super senior bonds 2028 (SSSN) | Consumer (cruise) | **Vote or standstill** (event of default; standstill to 15 Feb 2027) | 30 Oct: ~96 assumed, Watch | ~84 (30 Oct; derived, range 79–88) `[A]`; becomes stale on 1 Dec | Heimdal November report; **standstill expiry 15 Feb 2027**; Potential Transaction terms | HH ~1.05, HH+ ~0.83 (HX total 1.40 / 1.10 less the old loan) | ~900 (EUR ~78m) |
| Booster Precision | Industry (auto) | In restructuring (first default 28 May) | 5 Oct: `[?]`, Vote or standstill | `[?]` | **Standstill and technical maturity 28 Dec**; restructuring concept agreed in principle (NT 25 Nov) | HH 0.30, HH+ 0.20 | ~650 |
| Jøtul | Consumer | In restructuring | 6 Oct: `[?]`, In restructuring | `[?]` | Terms of the new bonds | HH 0.30, HH+ 0.10 | `[?]` |
| Hofseth | Consumer (seafood) | Distressed | 6 Oct: 77.0, Distressed | ~72 dirty ≈ 70 clean (31 Oct, FF) | Covenant test 31 Dec (equity ratio 27.5%); NOK 600m raise still open | FF 0.91, FFK 0.75, SIS 2.6 | `[?]` |
| Sigma Holdco (Flora, KKR) | Consumer | Distressed | 6 Oct: 81.6, Stressed | 79.2 (31 Oct, FF) | Within a point of the 80 edge (Stressed at 80: Base PD ~13) | FF 0.83, HH 3.7, HH+ 3.0 | `[?]` |
| Flora Food (opco, secured) | Consumer | Watch | 6 Oct: ~95 assumed, Watch | ~95 assumed | Same group as Sigma | HH 4.1, HH+ 3.8 | `[?]` |
| Magnolia Bostad | Real Estate | Stressed | 6 Oct: 86.4, Stressed | 88.0 (31 Oct, FF) | Swedish residential sales | FF 0.60 | `[?]` |
| Heimstaden AB 6.75% hybrid | Real Estate | Stressed | 9 Nov: 84.7, Stressed | 84.7 dirty (31 Oct, FF) | Call or extension (first call not read `[?]`) | FF 0.40 | `[?]` |
| Shearwater | Oil Service | Stressed | 6 Oct: ~86, Watch | ~86 (Feb 2026, **stale**); undated 92.8–94 `[E]` | A dated price; equity-ratio covenant at Q4 (≥ 30%, 33% now) | HH 3.3, HH+ 3.8, SIS 2.24 | ~3,000 (USD 300m) |
| Tullow | E&P | Stressed | 6 Oct: ~88, Watch | ~88 (Feb 2026, **stale**) | A current price | SIS 1.80 | `[?]` |
| Viaplay | Other (media) | Stressed | 6 Oct: 89.6, Watch | 89.6 (end-2025, **stale**) | A current price | HH 1.3, HH+ 1.6, SIS ~1.6 `[A]` | `[?]` |
| W&T Offshore | E&P | Watch | 11 Oct: ~92, Watch | ~92 (end-2025, **stale**) | A current price | SIS 2.8 | `[?]` |
| Foxway (Ytinrete BidCo) | Other | Watch | 6 Oct: 96.3, Watch | 93.7 (31 Oct, FF) | — | FF 1.05, FFK 0.58, HH 2.5, HH+ 2.9 | `[?]` |
| Trustly | Finance | Distressed (at the 80 edge) | 6 Oct: ~95 assumed, Watch | 79 (~30 Oct, Heimdal mark; bid 76/77, offer 80.375) `[E]` | Q4 report; Heimdal November contribution | HH 3.8, HH+ 3.7, SIS 1.84 | ~3,870 |
| Intrum 7.75% 2028 exchange notes (XS3099990296) | Finance | Stressed | 7 Nov: ~85 assumed, Stressed | ~84.3 (10 Nov; SEK 2028 tender price, proxy) `[E]`; TradingView 84.39 (undated) | Q4 report 4 Feb 2027 | SIS 1.7 | `[?]` |
| Intrum 8.5% 2030 exchange notes (XS3099996814) | Finance | Distressed | 6 Oct: ~90 assumed, Watch | 68.0 (tender, 10 Nov `[F]`); Heimdal 73.75 (27 Oct); TradingView 73.90 (undated `[E]`) | S&P and Moody's outlooks negative (6 and 16 Nov); Q4 report 4 Feb 2027 | HH 3.0, HH+ 3.1 | ~7,600 |
| Convene (new VRN 2029, NO0013770479) | Other | Watch (recapitalised Sep; FTD `[?]`) | 6 Oct: ~90 assumed, Watch | ~90 assumed | Whether the recapitalisation is an FTD | HH 1.2, HH+ 3.0 | `[?]` |

## Outcome record

| Issuer | From (date: price, status) | To (date: status or outcome) | Outcome | Note |
|---|---|---|---|---|
| Kistos | 6 Oct: ~100, Watch | 11 Oct: Performing | Cured | Oman approval; summons was a routine escrow waiver (adopted 20 Oct, 0.10% fee) |
| Eldorado Drilling | 6 Oct: ~100, Watch | 11 Oct: Performing | Cured `[A]` | First contract; amendment purpose not read |
| Intrum (Sissener's bond) | 6 Oct: ~90, Watch | 11 Oct: repaid (**wrong**; corrected 7 Nov) | Back on the list 7 Nov as Stressed | Only the 7.75% 2027s were tendered at 102; the 2028s stayed |
| Shearwater, Tullow, Viaplay | 6 Oct: Watch | 18 Oct: Stressed | Reclassified | Rule applied to stale 80–90 prices |
| Intrum 8.5% 2030 | 6 Oct: ~90, Watch | 27 Oct: 73.75, Distressed; 10 Nov: 68.0 (tender) | Price fall; no default | Q3 goodwill impairment; servicing income falling |
| Trustly | 6 Oct: ~95 assumed, Watch | 30 Oct: 79, Distressed | Assumption corrected | Sissener bought at 75.50 in June; ~70 at 30 Sep, rose in October |
| HX Hold Co | 6 Oct: ~45, In restructuring | 30 Oct: split into the old loan (12.5) and the SSSNs | Terms read | The August deal primed the Senior SSNs that did not roll up (FTD) |
| HX SSSN 2028 | 30 Oct: ~96, Watch | 4 Nov: ~84 derived, Stressed | Price fall; no default | October contribution less the old-loan mark |
| Borr 2032/2034 | 25 Oct: par, Performing | 4 Nov: ~93 derived, Watch | Price fall; no default | Prospector 5 lost 24 Oct; insurance $200m received 24 Nov |
| Sigma Holdco | 6 Oct: 81.6, Stressed | 9 Nov: 79.2, Distressed | Price fall; no default | — |
| Varel Oil & Gas | 6 Oct: 89.9, Stressed | 9 Nov: not in FF's or FFK's lists | Sold `[A]`; no default | Exit not confirmed by the manager |
| Heimstaden AB hybrid | not held | 9 Nov: 84.7, Stressed | New purchase | FF bought at low prices in late October |
| **Norse Atlantic** | 6 Oct: ~95 assumed, Watch | 26 Nov: Deep distress (~40 assumed); 27 Nov: In restructuring (bankruptcy; mark 50); 30 Nov: parent bankrupt, mark ~30 | **Defaulted (FTD)** | Recovery 25 nominal, PV 22 (10–40) `[A]`. Visible at 1 Jan: `[?]` (on the list from 6 Oct at an assumed ~95) |
| **HX SSSN 2028** | 4 Nov: ~84 derived, Stressed | 30 Nov: Vote or standstill | Event of default on the creditor talks; standstill to 15 Feb 2027 | Not an FTD yet; one if the Potential Transaction amends the SSSNs without compensation |
| **EHAB (Esmaeilzadeh Holding)** | 5 Oct: `[?]`, Watch | 28 Nov: leaves the held list (Vote or standstill in the market file) | Sold (FF exited by Aug; not in FF's or FFK's lists `[F]`) | Written procedure 18 Nov: all SEK 1,649m into 90% of a new MidCo; vote 7 Dec |
| **Booster** | 5 Oct: Vote or standstill | 28 Nov: first default re-dated to **28 May** (missed interest; was 3 Sep) | In restructuring | Interest and principal due 28 Nov postponed; standstill and technical maturity to 28 Dec (NT 25 Nov) |

**Year-end 2025 → latest price** (FF and Sissener annual reports; the first transition data):

| Bond | 31 Dec 2025 (price: status) | Latest (date: price, status) | Outcome so far |
|---|---|---|---|
| Foxway | 74.65: Distressed | 31 Oct: 93.7, Watch | Recovered; no default |
| Tullow | 73.5: Distressed | Feb 2026: ~88, Stressed | Extended to 2028 with a consent fee (not an FTD) |
| Esmaeilzadeh (EHAB) | 76.25: Distressed | FF exited by Aug; debt-to-equity vote 7 Dec | FTD pending (vote) |
| Sunborn | 71.0: Distressed | FF exited by Aug | `[?]` |
| Sigma Holdco | 87.0: Stressed | 31 Oct: 79.2, Distressed | No default; weaker |
| Varel Oil & Gas | 87.25: Stressed | 30 Sep: 89.5; sold | No default |
| Caybon | 85.5: Stressed | Interest deferral (Sep); swap into Caybon LP adopted 17 Nov; FF exited | FTD `[A]` |
| Shearwater | 83.0: Stressed | Feb 2026: ~86, Stressed | No default |
| Viaplay | 89.6: Stressed | No newer price | `[?]` |
| Hofseth | 97.9: Performing | 31 Oct: ~72, Distressed | Fell into distress inside the year |
| Magnolia Bostad | 95.0: Performing | 31 Oct: 88.0, Stressed | No default yet |

- **Reading:** of nine bonds below 90 at year-end, Caybon defaulted, EHAB is voting on a
  debt-to-equity swap, and none of the rest is a confirmed default 11 months later. Two performing
  bonds fell into stress, and Norse, a Watch name at an assumed price, defaulted. That is too few
  cases to recalibrate the 5 / 10 / 20% status values. The next data point is the 2026 annual reports.

**Workout record per manager** (29.3, P12; entry mark → exit or recovery; the funds file reads it
for the Base recovery on that manager's named bonds):

| Manager · name | Path of the mark | Handling | Closed? |
|---|---|---|---|
| Heimdal · Norse 15% 2027 | Issued at 95 (Aug 2026); 100 in the NAV until 25 Nov → 50 (26 Nov) → ~30 (~30 Nov) → our recovery 25 nominal, PV 22 | **Held to the loss** (bond not sold; shares sold on 25 Nov after −77%). Loss from par: HH −0.55, HH+ −1.56 pp | Open (estate) |
| Heimdal · HX old 2030 loan | 25 (30 Sep, Heimdal) → 12.5 (27 Oct); our assumed ~45 of 6 Oct was too high | Held; workout in the Potential Transaction | Open |
| Heimdal · HX SSSN | ~96 (new money Aug 2026) → ~84 (30 Oct, derived) | Held; bought new money into the August restructuring | Open |
| Heimdal · Booster, Jøtul | No public marks | Held through default or recapitalisation | Open |
| Fondsfinans · Foxway | 74.65 (31 Dec 2025) → 93.7 (31 Oct) | Held; recovered without default | Open, positive |
| Sissener · Trustly | Bought at 75.50 (June) → ~70 (30 Sep) → 79 (Heimdal mark, Oct) | Bought into stress | Open |

- **Closed cases: 0.** No adjustment to any manager's Base recovery is founded yet. Norse is the
  first Heimdal case that will close, at about a 78% loss from par.

## Company bond table

| Company | Row | Bond | Price (date) | Yield, NOK-hedged | Status | PD 1y Base / Bear (market-implied) | Recovery Base / Bear | Loss if default Base / Bear | EL Base / Bear | Exp. 1y return Base / Bear | Held by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Floatel | Oil Service | 9.75% 2029 USD, secured | 104.9 (31 Aug) | 9.6 | Performing | 0 / 4.0 (3.9) | 55 / 40 | — / 67 | 0 / 2.7 | **9.6 / −1.3** | FF, HH, HH+, FFK |
| Archer | Oil Service | 9.5% 2030 USD, secured | 106.7 (31 Aug); 104.5 (Heimdal, 22 Oct `[E]`) | 8.6 | Performing | 0 / 4.0 (1.8) | 55 / 40 | — / 67 | 0 / 2.7 | **8.6 / −2.3** | FF, HH, HH+, FFK |
| McDermott | Oil Service | 10.5% 2031 USD, secured | 104.5 (31 Aug) | 10.9 | Performing (restructured twice before) | 0 / 4.0 (6.9) | 55 / 40 | — / 67 | 0 / 2.7 | **10.9 / −5.5** | FF, SIS, FFK |
| Nynas | Industry | 11.75% 2028 USD, secured | 105.8 (end-2025) | 10.8 | Performing | 0 / 6.0 (6.7) | 55 / 40 | — / 68 | 0 / 4.1 | **10.8 / +0.4** | SIS |
| European Energy | Other | 10.5% hybrid 2036 EUR | 100.2 (31 Aug) | 13.5 | Performing; subordinated | 0 / 6.0 (7.6) | 25 / 10 | — / 97 | 0 / 5.8 | **13.5 / −2.8** | FF, HH, HH+, FFK |
| DGOC | E&P | 9.75% 2029 USD, secured | 106.4 (31 Aug) | 8.9 | Performing | 0 / 8.0 (2.5) | 55 / 40 | — / 67 | 0 / 5.3 | **8.9 / −4.7** | FF, HH, HH+, SIS, FFK |
| Kistefos | Finance | NOK FRNs 2027–30, unsecured | ~104 (31 Aug) | 8.4 | Performing | 0 / 6.0 (0.9) | 35 / 25 | — / 80 | 0 / 4.8 | **8.4 / −6.9** | FF, HH, HH+, SIS, FFK |
| Ocean Yield | Shipping | 7.39% FRN 2031 NOK, unsecured | 103.5 (31 Aug) | 7.0 | Performing | 0 / 3.0 (0.0) | 35 / 25 | — / 79 | 0 / 2.4 | **7.0 / −6.6** | FF, SIS, FFK |
| NEO NEXT+ Energy | E&P | 6.625% 2031 USD, unsecured | 101.6 (31 Aug) | 7.5 | Performing | 0 / 8.0 (0.0) | 35 / 25 | — / 79 | 0 / 6.3 | **7.5 / −12.6** | FF, HH, HH+, FFK |
| BlueNord | E&P | 7.875% 2031 USD, unsecured | 111.5 (31 Aug) | ~3.6 to call `[A]` | Performing; expensive | 0 / 8.0 | 35 / 25 | — / 79 | 0 / 6.4 | **3.6 / −11.0** | FF, HH, FFK |
| Kistos | E&P | NOK/USD bonds | ~100 `[?]` | ~10 `[A]` | Performing | 0 / 8.0 | 55 / 40 | — / 65 | 0 / 5.2 | **~10 / ~−9** | FF, FFK |
| Eldorado Drilling | Oil Service | USD bonds | ~100 `[?]` | ~10 `[A]` | Performing | 0 / 4.0 | 55 / 40 | — / 65 | 0 / 2.6 | **~10 / ~−6** | FF, FFK |
| Borr Drilling | Oil Service | 8.75% 2032 ($1,100m) + 9.00% 2034 ($935m) USD, senior secured; 5% a year amortised at 102.5 from Jul 2027 `[F]` | ~93 (30 Oct; derived, range 91–96) `[A]` | 12.1 (YTM ~11.2 + 0.9) | Watch (note 5) | 7.3 / 12.5 (9.6) | 55 / 40 | 47 / 63 | 3.4 / 7.9 | **8.7 / −13.8** | HH, HH+ |
| Foxway | Other | 9.642% FRN 2028 EUR, secured | 93.7 (31 Oct, FF) | 17.9 | Watch, recovered | 13.7 / 29.2 (22.4) | 55 / 40 | 50 / 66 | 6.9 / 19.3 | **11.0 / −8.6** | FF, FFK, HH, HH+ |
| W&T Offshore | E&P | 10.75% 2029 USD, senior secured | ~92 (end-2025, **stale** `[E]`) | 14.6 | Watch | 10.0 / 19.5 (15.1) | 55 / 40 | 48 / 64 | 4.8 / 12.4 | **9.8 / −7.8** | SIS |
| Viaplay | Other | FRN 2028 SEK, post-restructuring | 89.6 (end-2025, **stale**) | 16.0 | Stressed | 11.3 / 19.5 ¹ (12.6) | 35 / 25 | 69 / 80 | 7.8 / 15.6 | **8.2 / −8.4** | HH, HH+, SIS |
| Tullow | E&P | 10.25% 2028 USD (extended) | ~88 (Feb 2026, **stale** `[E]`) | 19.4 | Stressed; amended (consent fee) | 17.9 / 33.5 (25.8) | 55 / 40 | 47 / 64 | 8.4 / 21.5 | **11.0 / −10.5** | SIS |
| Shearwater | Oil Service | 9.5% senior secured 2029 USD (NO0013182766), redeemed at 102 since June; pari passu with the bank loan, behind a $50m super senior RCF | ~86 (Feb 2026, **stale** `[E]`); undated 92.8–94 `[E]` | 18.4 | Stressed (Q3 read 27 Nov) | 16.8 / 30.6 (23.6) | 55 / 40 | 45 / 63 | 7.6 / 19.2 | **10.8 / −10.8** | HH, HH+, SIS |
| Magnolia Bostad | Real Estate | 10.816% FRN 2028 SEK | 88.0 (31 Oct, FF) | 25.7 | Stressed | 24.9 / 51.7 (39.8) | 55 / 40 | 50 / 67 | 12.5 / 34.9 | **13.2 / −15.4** | FF |
| Heimstaden AB | Real Estate | 6.75% hybrid, perpetual, EUR; first call `[?]` | 84.7 (31 Oct, FF, dirty) | ~14 `[A]` | Stressed | 9.1 / 13.0 (8.3) | 25 / 10 | 78 / 95 | 7.1 / 12.4 | **6.9 / −11** | FF |
| Sigma Holdco (Flora, KKR) | Consumer | 8.625% 2031 EUR, thin unsecured holdco layer | 79.2 (31 Oct, FF) | 18.2 | Distressed | 18.0 / 32.5 ² (16.0) | 35 / 25 | 65 / 78 | 11.7 / 25.2 | **6.5 / −18.3** | FF, HH, HH+ |
| Flora Food (opco) | Consumer | 6.875% EUR, senior secured (XS2848926239) | ~95 (**assumed**) | ~11 `[A]` | Watch | 6.1 / 15 ³ (7.1) | 55 / 40 | 48 / 63 | 2.9 / 9.5 | **8.1 / −4.5** | HH, HH+ |
| Hofseth | Consumer | 8.244% FRN 2030 EUR, secured | ~72 dirty ≈ 70 clean (31 Oct, FF) | 21.3 | Distressed; needs new equity | 26.9 / 52.0 ⁴ (33.8) | 60 / 45 | 27 / 48 | 7.3 / 25.0 | **14.0 / −16.2** | FF, SIS, FFK |
| Trustly | Finance | EUR 375m senior secured FRN 2030, EURIBOR + 6.75% (NO0013646943); super senior RCF ahead | 79 (~30 Oct, Heimdal mark) | 20.7 | Distressed (at the 80 edge) | 24.3 / 37.3 (28.7); 19.3 at Stressed ⁶ | 55 / 40 | 41 / 60 | 10.0 / 22.4 | **10.7 / −13.2** | HH, HH+, SIS |
| Intrum (Sissener) | Finance | 7.75% senior secured exchange notes 2028, EUR (XS3099990296) | ~84.3 (10 Nov; SEK 2028 tender price, proxy `[E]`) | 20.2 | Stressed | 16.3 / 29.4 (22.6) | 45 / 30 ⁷ | 57 / 75 | 9.2 / 21.9 | **11.0 / −8.9** | SIS |
| Intrum (Heimdal) | Finance | 8.5% senior secured exchange notes 2030, EUR (XS3099996814 `[F]`, Nordnet underlyings) | 68.0 (10 Nov, Intrum's tender `[F]`); 73.75 Heimdal 27 Oct | 25.1 | Distressed; outlooks negative (S&P, Moody's) | 25.8 / 41.0 (31.5) | 45 / 30 ⁷ | 46 / 69 | 12.0 / 28.1 | **13.1 / −14.7** | HH, HH+ |
| Convene | Other | VRN 2029 NOK (NO0013770479), after the recapitalisation | ~90 (**assumed**) | ~12 `[A]` | Watch | 7.2 / 15 ³ (9.3) | 55 / 40 | 45 / 62 | 3.2 / 9.2 | **8.8 / −3.2** | HH, HH+ |
| HX: 7% super senior (SSSN) | Consumer | 7% super senior secured EUR ~78m, 30 Jun 2028 at 104 | ~84 (30 Oct; derived, range 79–88) `[A]` | 24.6 | **Vote or standstill** (event of default; standstill to 15 Feb 2027); going-concern doubt | **53.1** / 73.0 (56.2) | 70 / 50 ⁸ | 29 / 53 | **15.4** / 38.5 | **9.2 / −19.7** | HH, HH+ |
| HX: old 2030 loan | Consumer | 7% Senior or 12.5% Junior notes 2030 `[?]`, behind ~EUR 150m of super senior debt | 12.5 (~27 Oct, Heimdal mark) | coupon basis 7%; removed from carry | In restructuring; Potential Transaction terms `[?]` | in default | behind the super senior debt | priced in | — | **0 / −40%** (Bull +25%) | HH, HH+ |
| **Norse Atlantic Airways** | Other (airline) | 15% senior secured USD 52m 2027 (NO0013759332) | **~30 (~30 Nov, Heimdal mark `[E]`)** | — (no coupon; 15% removed from carry) | **In restructuring** (issuer bankrupt 27 Nov; parent 30 Nov) | in default | **25 nominal, PV 22 (10–40)** `[A]` | — | — | **−27% / −40%** (Bull +25%) | HH, HH+ |
| Booster Precision | Industry | EUR 60m FRN, secured | `[?]` | — | In restructuring (missed interest since 28 May; standstill to 28 Dec) | in default | — | priced in | — | **0 / −40%** | HH, HH+ |
| Jøtul | Consumer | NOK | `[?]` | — | In restructuring (recapitalised) | — | — | — | — | **0 / −40%** | HH, HH+ |

**Bear PDs set above the rule** (rule = 1.3 × the higher of the status value and the implied PD):

1. **Viaplay** 19.5 (rule 16.4): post-restructuring credit; kept because it is harsher.
2. **Sigma** 32.5 (rule 26.0): a thin unsecured holdco layer under weak group leverage and interest cover.
3. **Assumed-price names** (Flora opco, Convene 15; rule 8.4–12.1): no published price.
4. **Hofseth** 52.0 (rule 37.4): the NOK 600m equity raise is assumed to fail in Bear.

**Notes (not Bear overrides):**

5. **Borr signposts:**
   - Stressed if a quote or the next contribution puts the notes below 90;
   - Performing again if they recover to ~par;
   - Vote or standstill on any bondholder notice.
   - Q3 (18 Nov): EBITDA ~$79m, leverage ~7.4× annualised; the $200m hull cover was received on
     24 Nov and applied to debt `[F]`. No maturity before 2028 (convertible).
   - In November the shares fell 21% to 17 Nov and recovered by 25 Nov.
   - At Stressed (89): named loss HH +0.10, HH+ +0.08 pp.
6. **Trustly sits one point below the 80 edge.** At Stressed, the Base PD is 19.3 instead of 24.3 and
   the EL 7.9 instead of 10.0. The mark lies inside the bid/offer.
7. **Intrum recovery 45 / 30** `[A]`:
   - the notes are senior secured exchange notes, behind the RCF (SEK 5.2bn drawn at 30 Sep) and the
     7% 2031 notes;
   - at the old 35 / 25: Base PD 20.9, EL 13.3% (HH +0.06, HH+ +0.06 pp).
   - **Price:** the 10 Nov tender bought the 2030s at 68.0 (only €7.3m accepted). TradingView shows
     73.90 for them and 78.50 / 84.39 for the 2029s / 2028s (undated, read 28 Nov `[E]`), close to
     Heimdal's 73.75. 68.0 is kept as the working price until a fund mark or dated quote replaces it.
     At 73.9 the named loss is only ~0.01 pp lower: the PD falls, but the loss if default rises
     `[A]`. The price matters for the NAV mark (73.75 → 68 is −0.23 / −0.24 pp), not for the loss.
8. **HX SSSN recovery 70 / 50** `[A]`:
   - first rank, with the facility, on two modern hybrid ships; ship book EUR 316m (30 Sep);
   - the PD now uses the Vote-or-standstill value of 50% (Base PD = (50 + 56.2) ÷ 2);
   - at 55 / 40: implied PD 37.3, Base PD 43.7, loss if default 47%, EL 20.4% (HH +0.05, HH+ +0.04
     pp);
   - at an assumed 75 (a re-mark after the event of default): yield ~33%, Base PD 67.5, loss if
     default 23%, EL 15.8% (HH +0.00, HH+ +0.00 pp). The NAV mark would be HH −0.11, HH+ −0.09 pp
     `[A]`; not applied.
   - An amendment by the Potential Transaction would move the SSSNs to restructurings in progress.
     Their yield would then leave carry (HH 0.26, HH+ 0.20 pp) instead of the named loss (0.16 /
     0.13).

## Fund read-out (30 Nov; the values `docs/hy-funds-analysis.md` reads)

**Named loss, 2027** (at-risk bonds; pp of NAV = weight × PD × loss if default). Weights: Fondsfinans
31 Oct; Heimdal 30 Oct holdings pages; Sissener as in the funds file.

| Fund | At-risk bonds (% of NAV) | **Named 2027 Base** | **Named 2027 Bear** | Largest contributions (Base) | Change since 28 Nov |
|---|---|---|---|---|---|
| FF HY B | 3.8 | **0.34** | **0.90** | Sigma 0.10, Magnolia 0.07, Foxway 0.07, Hofseth 0.07, Heimstaden 0.03 | none |
| FFK B | 1.3 | **0.09** | **0.30** | Hofseth 0.05, Foxway 0.04 | none |
| SIS NOK-R | 14.6 | **1.11** | **2.85** | Hofseth 0.19, Trustly 0.18, Shearwater 0.17, Intrum 2028 0.16, Tullow 0.15, W&T 0.13, Viaplay 0.12 | none (Shearwater kept) |
| HH+ B | 30.1 | **2.19** | **5.31** | Trustly 0.37, Intrum 0.37, Sigma 0.35, Shearwater 0.29, Foxway 0.20, Borr 0.15, HX SSSN 0.13, Viaplay 0.12, Flora 0.11, Convene 0.10 | 2.14 → 2.19 (HX SSSN to Vote or standstill) |
| HH N | 29.6 | **2.20** | **5.30** | Sigma 0.43, Trustly 0.38, Intrum 0.36, Shearwater 0.25, Borr 0.19, Foxway 0.17, HX SSSN 0.16, Flora 0.12, Viaplay 0.10, Convene 0.04 | 2.14 → 2.20 (the same) |

- Bear catalyst line (performing book), unchanged from 19 Nov: HH 0.84, HH+ 1.18; FFK 0.62.

**Restructurings in progress (HH and HH+ only; pp of NAV)**

| Fund | Weights (HX old loan, Booster, Jøtul, Norse at ~30) | Yield removed from carry | 2027 on restructurings: Base / Bear / Bull |
|---|---|---|---|
| HH N | 0.35 + 0.30 + 0.30 + **0.22** = **1.17** | HX 0.02 (coupon basis; 0.47 at YTM) + Norse 0.03 = **0.05** | **−0.06 / −0.47 / +0.30** (Norse −0.06 / −0.09 / +0.06; others 0 / −0.38 / +0.24) |
| HH+ B | 0.27 + 0.20 + 0.10 + **0.60** = **1.17** | HX 0.02 (0.36 at YTM) + Norse 0.09 = **0.11** | **−0.16 / −0.47 / +0.29** (Norse −0.16 / −0.24 / +0.15; others 0 / −0.23 / +0.14) |

- The Norse amounts are the further mark from Heimdal's ~30 to our PV of 22. The funds file places
  them in the stub or in 2027, by when Heimdal re-marks. They are not added to the named loss.
- **Norse from 50 (the 28 Nov basis):**
  - **HH:** −0.13 realised (~30 Nov NAV) and −0.06 further, so −0.19 in total. The 28 Nov
    estimate was −0.28, so this is 0.09 better.
  - **HH+:** −0.40 realised and −0.16 further, so −0.56 in total, against −0.80 (0.24 better).
- **HX and the funds' "HX at YTM" sensitivity** (it puts HH N at 0.185 and HH+ at 0.180, below the
  Unattractive line of 0.191):
  - The new HX view does not move the Base inputs beyond the SSSN named loss (+0.06 / +0.05).
  - **It makes the YTM case more likely** `[A]`. The Feb 2027 coupons on the 2030 layers fall inside
    the standstill, and the Potential Transaction will probably equitise or write them down. A
    coupon that is not paid takes the old loan off Heimdal's coupon basis (0.47 / 0.36 pp off carry
    instead of 0.02). That is about an even chance, against "low" before.
  - **A second path:** if the transaction amends the SSSNs, their yield leaves carry (0.26 / 0.20)
    in place of the named loss (0.16 / 0.13). That is a net 2027 cost of −0.10 / −0.07.
  - **The decision** comes from Heimdal's November report (~4 Dec: yield basis, HX contribution) and
    the Feb 2027 coupons.
- **November marks already in the NAV** (realised; not 2027 loss; see the gap section):
  - HH: Norse bond −0.35 (26 Nov) and ~−0.13 (~30 Nov `[E]`), Norse shares ~−0.15, unexplained −0.92.
  - HH+: Norse bond −1.00 and ~−0.40, unexplained −0.73.
  - November to 26 Nov: HH N −0.93%, HH+ B −1.20%. FF HY B was +0.26% to 26 Nov.
- **Heimdal yields** (NOK, after fee) `[E]`: HH 9.77% (28 Oct), 9.75% (3 Nov), **10.33% (20 Nov)**;
  HH+ **10.91% (20 Nov)**. Durations on 20 Nov: HH rate 1.08 / credit 2.1; HH+ 1.12 / 2.08.
  - The 20 Nov yields still carry Norse at par with a 15% coupon: ~0.1 pp (HH) and ~0.3 pp (HH+) of
    them is gone.
  - Heimdal Martin (22 Nov): the yield assumes unchanged rates and no lasting losses; DNB Carnegie
    puts the Nordic market's historical loss at 1.5% a year `[E]`.

**Sensitivities on the 2027 named Base loss (pp)**

| Sensitivity | SIS | HH+ | HH |
|---|---|---|---|
| Trustly in the Stressed band (80 or more) | −0.04 | −0.08 | −0.08 |
| Intrum 2030 at 73.9 (TradingView) instead of 68.0 | — | −0.01 | −0.01 |
| Intrum at the old recovery 35 / 25 | — | +0.06 | +0.06 |
| Borr Stressed (89) instead of Watch (~93) | — | +0.08 | +0.10 |
| HX SSSN at an assumed 75 instead of ~84 (NAV mark −0.09 / −0.11 aside) | — | +0.00 | +0.00 |
| HX SSSN recovery 55 / 40 instead of 70 / 50 | — | +0.04 | +0.05 |
| Shearwater at Watch (~93, undated quote) instead of Stressed (~86) | −0.06 | −0.10 | −0.09 |
| November re-pricing spread over the at-risk names (~−3 points each) | — | < +0.05 | < +0.05 |
| HX carry on the YTM basis (carry, not named loss; more likely after 30 Nov) | — | +0.34 | +0.45 |
| HX SSSN amended (yield off carry instead of the named loss; carry) | — | +0.07 | +0.10 |
| Norse recovery 10 / 40 nominal instead of 25 (restructuring line, not named loss) | — | +0.26 / −0.26 | +0.09 / −0.10 |

## Price history (FX-adjusted; Fondsfinans and Sissener data)

| Company | 31 Dec 2025 | 31 Aug 2026 | 30 Sep 2026 | 31 Oct 2026 | Change since year-end |
|---|---|---|---|---|---|
| Hofseth | 97.9 | 77.0 | 76.2 | 72.8 | −25.1 |
| Magnolia Bostad | 95.0 | 86.4 | 87.3 | 88.0 | −7.0 |
| Flora / Sigma | 87.0 | 81.6 | 80.0 | 79.2 | −7.8 |
| Varel Oil & Gas | 87.25 | 89.9 | 89.5 | — (sold) | +2.3 (Sep) |
| Foxway | 74.65 | 96.3 | 96.0 | 93.7 | +19.0 |
| Floatel | 93.5 | 104.9 | — | — | +11.4 (Aug) |
| Norske Skog | 92.5 | 103.2 | — | — | +10.7 (Aug) |
| Tullow | 73.5 | ~88 (Feb) | — | — | ~+15 (Feb) |
| Shearwater | 83.0 | ~86 (Feb) | — | — | ~+3 (Feb) |

**Heimdal-only names: marks and derived prices** (manager marks `[E]`; derived `[A]`):

| Bond | 30 Sep | Latest (date; basis) | Cross-check |
|---|---|---|---|
| Intrum 8.5% 2030 | ~93 (derived) | 68.0 (10 Nov; tender); 73.75 (27 Oct; Heimdal) | Trades 75–77 on 26 Oct `[E]`; TradingView 73.90 (undated) |
| Trustly FRN 2030 | ~70 (derived) | 79 (~30 Oct; Heimdal) | Bid 76/77, offer 80.375; no trade |
| HX old 2030 loan | 25 (stated) | 12.5 (~27 Oct; Heimdal) | Single source |
| HX SSSN 2028 | ~96 (issue) | ~84 (30 Oct; derived, 79–88) | No trade or quote |
| Borr 2032/2034 | ~96–98 (derived) | ~93 (30 Oct; derived, 91–96) | Archer −3% in the same month |
| Norse 15% 2027 | ~95 (assumed) | ~30 (~30 Nov; Heimdal, "close to recovery"); 50 on 26 Nov | Held at 100 in the NAV until 25 Nov |
| Shearwater 2029 | ~86 (Feb, stale) | October ~flat (contributions) | Contributions point to ~88–93 `[A]`; undated aggregator 92.8 / 94.0 `[E]`; not applied |

## Stamdata and news screen, held companies

Scan coverage: Stamdata to 27 Nov (S42, 28 Nov market run; held-company window 4 Aug–27 Nov),
plus company reports, 6-Ks, Heimdal's forum posts and the press for the watchlist names. Newsweb read
on 30 Nov for Norse, HX and Shearwater (messages 687621, 687622, 687716, 687825, 687829).

| Company | Notice or news | Date | Reading |
|---|---|---|---|
| Norse Atlantic | "Financial situation is critical" (25 Nov); shares −77%, Heimdal sold its shares (E24); bond 100 → 50 (26 Nov NAV); **issuer bankrupt 27 Nov**; NT event of default on the parent's convertible; lessors' termination notices on all 12 aircraft (27 Nov); no Q3 report; **parent Norse Atlantic ASA bankrupt (30 Nov)**; Heimdal mark ~30 (~30 Nov `[E]`) | 25–30 Nov | In restructuring (FTD); recovery 25 nominal, PV 22 (10–40) |
| HX | **Q3 and November update (30 Nov):** going-concern material uncertainty; H1 2027 funding need; creditor talks on a Potential Transaction (target Q1 2027); **SSSN event of default with a standstill to 15 Feb 2027 (> 50% of holders)**; cash EUR 28.0m; Q3 EBITDA −5.7m (normalised −2.0m); bookings +46% (Q3), 2028 departures +108% | 23–30 Nov | SSSN Stressed → Vote or standstill; old loan In restructuring |
| Shearwater | **Q3 (27 Nov):** revenue $107.0m, EBITDA $14.7m, utilisation 59%, backlog $755m (3.5× Q2), three vessels fully committed for 2027, no reactivations; cash $79m; equity ratio 33% (covenant 30%) | 27 Nov | Stressed kept (stale price) |
| Other held names (one line) | Jøtul Q3: revenue −13% (In restructuring, no price) · NEO NEXT+ Q3 strong (Performing) · McDermott Q3 delayed to ≤ 7 Dec (Performing; watch the release) · OKEA: chair change, EGM 21 Dec (no status effect) · Booster unchanged (standstill and technical maturity 28 Dec) | 18–30 Nov | No status changes |
| Booster Precision | Missed interest 28 May and 28 Aug; standstill since 4 Jun; **25 Nov: interest and principal due 28 Nov postponed; standstill and technical maturity to 28 Dec**; restructuring concept agreed in principle | 28 May–25 Nov | In restructuring; first default re-dated to 28 May |
| Intrum | Tender settled 10 Nov (2028 SEK 84.26, 2029 79.43, 2030 68.00); **S&P outlook to negative (6 Nov), Moody's (16 Nov)** `[E]`; shares −21% 30 Oct–19 Nov | 6–19 Nov | Distressed kept; a re-mark toward 68 may be inside Heimdal's November fall |
| Borr Drilling | Q3 18 Nov; $200m insurance received 24 Nov and applied to debt `[F]` | 18–24 Nov | Watch kept |
| Trustly | Q3 25 Nov; equity raise closed ~USD 60m | 25 Nov | Distressed kept (79) |
| Hofseth | Q3 16 Nov: revenue −46%, processing contracts lost (Salmon Business `[E]`); NOK 600m raise open; covenant step from 7 Nov | 16 Nov | Distressed; Bear override kept |
| Agilyx (HH+ 6.1%, performing) | Q3 update: GreenDot on track for EUR 19m EBITDA in 2026; group EBITDA positive year to date `[E]` | 10 Nov | Performing; not a November loss source |
| Archer (performing) | Q3 trading update: EBITDA $44.2m, exit from new wind EPC `[E]`; bond 105.5 → 104.5 (Heimdal, 22 Oct `[E]`); shares −6% in November | 21 Oct–25 Nov | Performing |
| HX (earlier) | Written resolutions adopted 13 and 17 Aug; H1: going-concern doubt; old loan 25 → 12.5 (27 Oct) | Aug–Oct | Old loan In restructuring |
| Jøtul | Recapitalisation completed; Q3 investor call 18 Nov | Sep–Nov | In restructuring; no price |
| Convene | Written resolutions with new money (Sep); new VRN 2029 bond in HH+ | Sep | Recapitalisation; FTD `[?]` |
| EHAB | Written procedure 18 Nov: all SEK 1,649m bonds into 90% of a new MidCo; vote 7 Dec | 18 Nov | Not held; market file |

**Market-wide hits that are not held** (28 Nov market run; all in the default log of
`docs/hy-market-bbb.md`): North Investment Group re-default (5 Nov coupon unpaid, standstill to
28 Feb 2027), Caybon swap into Caybon LP (adopted 17 Nov), Geoquip Marine (Watch; meeting 2 Dec),
Oceanity (covenant breaches restated 13 Nov), Point Properties (third extension; vote 11 Dec),
Taptravel (subsidiary bankrupt; vote 16 Dec), Magle Chemoswed PIK, Engebø bridge, Achilles events of
default, Dooba and EHAB. None is a known holding of a tracked fund.

## Data gaps

1. **Stale and assumed prices:** the share of each fund's 2027 named loss that rests on them `[A]`.

| Fund | Named loss 2027 | On a current price (31 Oct holdings, a mark or a tender) | Derived from Heimdal contributions | Stale or assumed | Share stale or assumed |
|---|---|---|---|---|---|
| FF HY | 0.34 | 0.34 | 0 | 0 | 0% |
| FF Kreditt | 0.09 | 0.09 | 0 | 0 | 0% |
| Sissener | 1.11 | 0.53 (Hofseth, Trustly, Intrum 2028 proxy) | 0 | 0.58 (Shearwater, Tullow, W&T, Viaplay) | 52% |
| Høyrente N | 2.20 | 1.34 (Sigma, Trustly, Intrum, Foxway) | 0.35 (Borr, HX SSSN; the SSSN price is stale from 1 Dec) | 0.51 (Shearwater, Flora, Viaplay, Convene) | 23% (30% from 1 Dec) |
| Høyrente Pluss | 2.19 | 1.29 (the same) | 0.28 (Borr, HX SSSN) | 0.62 (the same four) | 28% (34% from 1 Dec) |

   - **All Heimdal prices predate the November re-pricing** (−0.92 / −0.73 pp in the NAV, not
     allocated to names). The November reports (~4 Dec) give contributions per name.
   - Next data steps: FF's November holdings (early Dec); Sissener's semi-annual report at 30 Jun 2026;
     a quote for the Borr notes and the HX SSSNs; a public price page for the W&T and Tullow ISINs.
2. **Heimdal's November gap:** the name-level split of −0.92 (HH) and −0.73 (HH+) pp `[?]`, and
   whether the 30 Oct swing pricing in HH+ was reversed.
3. **Norse:** the size of the pledged blocked account and of the owned parts; the security package in
   the bond terms; the trustees' first reports (issuer and parent); whether Heimdal's ~30 is in the
   30 Nov NAV; HH's exact ISIN `[?]`.
4. **HX:**
   - which bond is "the old 2030 loan" (the Senior notes at 80% fair value on 30 Sep make the Junior
     notes the likelier match `[?]`);
   - an observed SSSN price, and Heimdal's mark after the 23 Nov notice;
   - whether the 2030 layers' coupons are paid in cash (it decides the carry basis);
   - the terms of the Potential Transaction.
4b. **Shearwater:** a dated bond price (the aggregator quotes are undated); the Q4 equity ratio.
5. **Intrum:** a dated quote for the 2030s (68.0 tender vs 73.9 TradingView), which note HH+ holds,
   and the intercreditor ranking behind the 45 / 30 recovery.
6. **Trustly:** the size of the super senior RCF and Sissener's current mark.
7. **Borr:** an observed note price, and the event-of-loss clause in the indenture (the insurance went
   to debt on 24 Nov).
8. Bond terms (coupon, maturity, call) for the `[?]` names, especially BlueNord's call schedule.
9. Eldorado's amendment purpose; Convene's FTD status; Sissener positions beyond the top 10.
10. Havila Shipping: whether FF's end-2025 stub is a bond, and whether any Havila bond is held. The
    banks won on appeal (19 Oct); the Supreme Court deadline was 19 Nov.

## Change log

- **30 Nov 2026 — news update, three names** (skill 2026-11-29.3; P8, P10, P12):
  - **Norse:** parent bankrupt; mark ~30 (Heimdal). Recovery 10 → 25 nominal (PV 22; 10–40). Further
    mark HH −0.06, HH+ −0.16 pp. Workout record started.
  - **HX SSSN Stressed → Vote or standstill** (event of default, standstill to 15 Feb 2027); Base PD
    33.1 → 53.1%. Shearwater Q3 read, Stressed kept. Named 2027 Base HH 2.14 → 2.20, HH+ 2.14 → 2.19.
- **28 Nov 2026 — distress screen and Heimdal gap** (skill 2026-11-28.1):
  - **Norse Deep distress → In restructuring** (issuer bankrupt 27 Nov). Mark 50 (Heimdal); our
    recovery 10 (0–25); further mark HH −0.28, HH+ −0.80 pp.
  - Heimdal's November gap decomposed from daily NAVs: unexplained −0.92 / −0.73 pp, timed with the
    global CCC sell-off of 16–20 Nov.
  - EHAB out (not held); Booster re-dated to 28 May; 30 Oct Heimdal weights throughout.
  - Named 2027 Base HH 2.26 → 2.14, HH+ 2.44 → 2.14. Compacted 709 → 541 lines.
- **26 Nov 2026 — event update** (skill 2026-11-18.2): Norse Watch → Deep distress (~40 assumed);
  Heimdal weights to 30 Oct; Trustly Q3 read, Distressed kept.
