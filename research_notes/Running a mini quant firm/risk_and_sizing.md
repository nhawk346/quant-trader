# Position Sizing and Risk Management for a Small Systematic US Stock/ETF Portfolio

Context: solo trader, US-listed stocks/ETFs, long-only cash account (no margin at first), Python implementation. Notes current as of Dec 2026.

Research method note: web search worked, but full-text fetches of several primary sources failed because the hosts are not on this session's network allowlist (people.duke.edu, man.com). Many numbers below therefore come from search-result abstracts and summaries, not full papers. Formulas marked "(standard derivation)" are textbook math I checked myself rather than quoted from a source. Numbers marked "(own simulation)" come from a Monte Carlo script I ran (Gaussian i.i.d. daily returns, 4,000 paths). Real returns have fat tails, so treat those numbers as a **floor**, not a forecast.

---

## 1. Volatility targeting: implementation and evidence

### Takeaway
Volatility targeting (scale exposure by target_vol / forecast_vol) reliably cuts tail events and vol-of-vol in every asset class. It modestly improves Sharpe for equities, credit and equity-heavy portfolios, and does little for bonds, commodities and FX (Harvey et al. 2018). The bigger alpha claims (Moreira & Muir 2017) mostly come from in-sample regressions and do not reliably survive real-time tests (Cederburg et al. 2020). In a long-only cash account the main use is **de-risking into cash when vol spikes**, since you cannot lever up when vol is low.

### Cited Findings
- Harvey, Hoyle, Korgaonkar, Rattray, Sargaison & Van Hemert, "The Impact of Volatility Targeting," *Journal of Portfolio Management* (Fall 2018), covers 60+ assets with daily data going back as far as 1926 — [Man Institute summary](https://www.man.com/maninstitute/the-impact-of-volatility-targeting); [Duke PDF](https://people.duke.edu/~charvey/Research/Published_Papers/P135_The_impact_of.pdf)
- Vol targeting improves the Sharpe ratio of "risk assets" (equities, credit) and of balanced and risk-parity portfolios with large allocations to them. For other assets the Sharpe effect is negligible — [Man Institute](https://www.man.com/insights/the-impact-of-volatility-targeting)
- Vol targeting consistently lowers the likelihood of extreme returns and the volatility of volatility across all 60+ assets. It also lowers max drawdowns of balanced and risk-parity portfolios — [Quantpedia summary](https://quantpedia.com/Blog/Details/the-impact-of-volatility-targeting-on-equities-bonds-commodities-and-currencies?a=6080)
- In a different, simplified Man illustration, a vol-targeted portfolio had a -31% max drawdown versus -16% for a 60/40 global benchmark, so vol targeting does not guarantee smaller drawdowns in every setup — [Man, "Volatility is Back"](https://www.man.com/maninstitute/volatility-is-back-better-to-target-returns-or-target-risk)
- Moreira & Muir, "Volatility-Managed Portfolios," *JF* 72(4) 2017, pp. 1611–1644: they scale monthly factor returns by 1/(prior-month realized variance). Their claim is "large alphas, increase Sharpe ratios, and produce large utility gains for mean-variance investors" — [NBER w22208](https://www.nber.org/papers/w22208); [published PDF](https://amoreira2.github.io/alan-moreira.github.io/VolPortfolios_published.pdf)
- A working-paper draft reported mean-variance utility gains of about 65% of lifetime utility. I did not confirm that the published version keeps this figure — [NBER](https://www.nber.org/papers/w22208.pdf)
- Cederburg, O'Doherty, Wang & Yan (*JFE* 2020) tested 103 equity strategies. Volatility-managed versions do not systematically beat the unmanaged ones: they win in 53 cases and lose in 50. The spanning-regression alphas are real in-sample, but the implied strategies cannot be implemented in real time, and out-of-sample versions generally earn **lower** Sharpe ratios and certainty equivalents. The authors blame structural instability in the regressions — [Lehigh PDF](https://www.lehigh.edu/~xuy219/research/COWY.pdf); [Alpha Architect summary](https://alphaarchitect.com/does-portfolio-timing-based-on-volatility-signals-outperform-buy-and-hold/)
- DeMiguel, Martín-Utrera & Uppal (*JF* 2024) find a conditional multifactor vol-managed portfolio does beat the unconditional one out-of-sample and net of costs — [LBS](https://lbsresearch.london.edu/id/eprint/3716)

### Inferences (implementation recipe)
- **Vol estimate (EWMA), standard RiskMetrics-style formula:** `sigma2_t = lam*sigma2_{t-1} + (1-lam)*r_{t-1}^2`, annualized as `sigma_ann = sqrt(252*sigma2_t)`. lam = 0.94 (half-life of about 11 days) is fast. For daily-rebalanced systematic books, lam ≈ 0.97–0.985 (span roughly 35–130 days) trades less. A common compromise blends a short and a long estimate, e.g. 0.7·EWMA(span 35) + 0.3·(10-year average vol), which reduces turnover.
- **Position:** `w_t = min(cap, target_vol / sigma_hat_t)`. In a cash account `cap = 1.0`, i.e. no leverage.
  - Example: target 12%, SPY forecast vol 16% → w = 0.75 (75% SPY, 25% T-bills or SGOV/BIL).
  - If vol spikes to 40% (March 2020-type) → w = 0.30.
  - At 10% vol the formula wants 1.2, but the cap holds it at 1.0. **Long-only vol targeting is therefore asymmetric: it only de-risks.** You keep the tail-reduction benefit and give up some of the Sharpe benefit.
- **Turnover control:** only trade when |w_target − w_current| > 10–20% of w_current (a "buffer" or no-trade zone), or rebalance weekly. This matters given the Cederburg finding that the gains are fragile.
- **Realistic expectation:** for an equity-heavy book, expect fewer extreme months and somewhat lower drawdowns, with a Sharpe uplift of roughly zero to small. Do not expect the in-sample Moreira-Muir alphas.
- Python: `vol = ret.ewm(span=60).std()*np.sqrt(252); w = (0.12/vol).clip(upper=1.0).shift(1)`. The shift(1) avoids look-ahead.

### Gaps
- I could not retrieve the exact Sharpe and max-DD tables from Harvey et al. 2018 (fetch blocked), so there are no per-asset numbers.
- I could not confirm the size of Moreira & Muir's headline market-portfolio alpha.

---

## 2. Kelly criterion: formula, fractional Kelly, estimation error

### Takeaway
For continuous returns the growth-optimal leverage is f* = μ/σ² (excess return over variance). Half Kelly keeps about 75% of the growth at 50% of the volatility. Estimation error in μ is so large that full Kelly on estimated parameters is reckless. Practitioners use ≤ half Kelly, and for most retail strategies Kelly gives leverage far above 1, so in a cash account it acts only as an upper bound sanity check.

### Cited Findings
- The continuous or small-parameter Kelly fraction is f ≈ μ/σ². The approximation gets worse for large σ — [arXiv 1806.05293](https://arxiv.org/pdf/1806.05293). It coincides with Merton's optimal risky share under log utility — [arXiv 2604.24723](https://arxiv.org/pdf/2604.24723)
- Thorp's view, as cited in the literature: half Kelly gives about 3/4 of the growth with about 1/2 the volatility — [arXiv 2202.11309](https://arxiv.org/pdf/2202.11309); Thorp's original 1975 paper on portfolio choice and Kelly — [Thorp 1975 PDF](https://www.Gwern.net/doc/statistics/decision/1975-thorp.pdf)
- Half Kelly is widely described as a prudence heuristic against downside tail risk — [Wikipedia: Kelly criterion](https://www.wikipedia.org/wiki/Kelly_criterion)
- Recent theory justifies half Kelly under parameter uncertainty and log utility — [Markov 2025, arXiv 2503.07498](https://arxiv.org/html/2503.07498v4); [arXiv 2608.23416](https://arxiv.org/pdf/2608.23416)
- Carver (as summarized secondhand) sets the portfolio risk target at about half Kelly. With Kelly vol = SR, the half-Kelly target vol = SR/2. He also caps the risk target at 25% even for 30+ instruments — [blog summary of *Leveraged Trading*](https://the7circles.uk/?p=27875)

### Inferences (math and examples, standard derivation)
- Log-growth: g(f) = r_f + f·μ − f²σ²/2. Maximized at f* = μ/σ², where g* − r_f = μ²/(2σ²) = SR²/2.
- At fraction k of Kelly: growth = (2k − k²)·SR²/2 and vol = k·SR.
  - k = 0.5 → 75% of the growth, 50% of the vol.
  - k = 0.25 → 44% of the growth, 25% of the vol.
  - k = 2 → **zero** excess growth (overbetting by 2x wipes out all edge).
  - Kelly vol = SR, so a SR 0.5 strategy's full-Kelly vol is 50%/yr, and half Kelly is 25%/yr.
- **Example, SPY:** assume excess μ = 5%, σ = 16% → f* = 0.05/0.0256 ≈ 1.95x. Half Kelly ≈ 0.98x, roughly 100% equities. A cash account cannot exceed 1.0 anyway.
- **Example, strategy at 10% vol with SR 0.5:** μ = 5%, f* = 0.05/0.01 = 5x leverage. That is why Kelly is irrelevant to the leverage decision for unlevered accounts and only matters as a ceiling.
- **Estimation error:** the standard error of an annualized Sharpe estimate is about sqrt((1 + SR²/2)/T) ≈ 1/sqrt(T years) (Lo 2002 i.i.d. result, standard). With 10 years of data a measured SR of 0.6 has SE ≈ 0.32, so the true SR could easily be 0. Because f* ∝ μ, error in μ passes one-for-one into the bet size. If the true SR is half the estimate, "full Kelly" on the estimate is actually 2x Kelly, which means zero growth. This is the core argument for half or quarter Kelly. Backtest Sharpe ratios should also be haircut (commonly 30–50%) for data mining before sizing.
- **Multi-asset Kelly:** f* = Σ⁻¹μ. This is very sensitive to Σ and μ errors. Use shrinkage or just risk parity (section 3) instead.

### Gaps
- I found no primary-source quote of Thorp's exact 3/4 / 1/2 wording. The math is verified above.

---

## 3. Risk parity, inverse-vol weighting, diversification math

### Takeaway
Inverse-vol weighting (w_i ∝ 1/σ_i) is a robust, estimation-light alternative to mean-variance. Its benefit depends on low correlations. Diversification has hard limits: with average pairwise correlation ρ, the Sharpe of N equal-risk strategies tops out at SR/sqrt(ρ). Most gains come from the first 5–10 genuinely uncorrelated return streams. Same-asset-class US stocks (ρ ≈ 0.3–0.6) give much less diversification than their count suggests.

### Cited Findings
- Diversifying across many assets with mutual correlation C is equivalent to investing in only about 1/C uncorrelated assets — [arXiv 0805.3397](https://www.arxiv.org/pdf/0805.3397)
- Carver's instrument diversification multiplier (IDM) = target risk / risk of the combined portfolio. In his code, portfolio risk is sqrt(wᵀ C w) on the correlation matrix. Worked example: 12%/9.2% → IDM ≈ 1.30 — [Carver gist](https://gist.github.com/robcarver17/85238b6d538d6e3acedccfc1cc5a76c8); [blog summary](https://the7circles.uk/?p=27875)
- Risk parity in March 2020: the S&P Risk Parity Index was down 16.5% YTD by about March 20. Bridgewater's All Weather was reported down about 12% YTD — [Bloomberg via BNN](https://www.bnnbloomberg.ca/if-ray-dalio-isn-t-making-money-now-neither-will-you-1.1409297). Its All Weather 10% and 12% vol funds were reported to lose nearly 10% and 12% respectively in March — [Institutional Investor](https://institutionalinvestor.com/article/b1l8ycr93db02d/Risk-Parity-Is-Supposed-to-Be-All-Weather-That-s-Not-Happening)
- All Weather 12% nonetheless returned 10.16% in full-year 2020 — [Institutional Investor](https://www.institutionalinvestor.com/article/2bswpyzz05fjtwnke2qdc/portfolio/not-all-risk-parity-strategies-sucked-last-year). The ECB judged that risk-parity deleveraging probably contributed to March 2020 price moves — [ECB FSR box](https://www.ecb.europa.eu/press/financial-stability-publications/fsr/focus/2020/html/ecb.fsrbox202005_02~f6616db9be.fr.html)
- Risk-parity funds saw large outflows after disappointing performance (2022 stock-bond co-crash) — [Fortune, Apr 2024](https://fortune.com/2024/04/23/lackluster-returns-ray-dalio-investing-strategy-investors-pull-billions/)

### Inferences (formulas and examples, standard derivation)
- **Inverse vol:** w_i = (1/σ_i) / Σ_j(1/σ_j).
  - Example: SPY σ = 16%, TLT 14%, GLD 15%, DBC 18%, IEF 7%. The inverse vols are 6.25, 7.14, 6.67, 5.56 and 14.29, summing to 39.9. Weights: SPY 15.7%, TLT 17.9%, GLD 16.7%, DBC 13.9%, IEF 35.8%.
  - Then scale the whole book to target vol: book_vol = sqrt(wᵀΣw); scale = min(1, target/book_vol). Unlevered risk parity has low vol (~6–8%) and a heavy bond weight, so in a cash account you cannot reach 10% vol without leverage. Accept the lower vol, or tilt toward equities.
- **True ERC (equal risk contribution):** solve w_i(Σw)_i = constant. Python: `riskfolio-lib` or a simple scipy minimize on Σ_i (w_i(Σw)_i − b_i·wᵀΣw)².
- **Diversification of N strategies,** each with Sharpe s, equal risk, avg correlation ρ: SR_p = s·sqrt(N / (1 + (N−1)ρ)).
  - ρ = 0: SR scales with sqrt(N). 4 strategies → 2s, 9 → 3s.
  - ρ = 0.2: N = 5 → 1.67s, N = 10 → 1.92s, N = ∞ → 2.24s.
  - ρ = 0.5 (typical for US single stocks or equity-beta strategies): N = 10 → 1.35s, N = ∞ → 1.41s.
  - Effective number of bets ≈ N/(1+(N−1)ρ). Twenty US stocks at ρ = 0.4 ≈ 2.3 independent bets.
  - Takeaway: to double a single-strategy Sharpe you need about 4 strategies at ρ ≈ 0, or about 6–7 at ρ = 0.1. With ρ ≥ 0.25 you can never double it.
- **IDM (Carver):** IDM = 1/sqrt(wᵀCw) on the correlation matrix C. Multiply positions by the IDM so the combined book hits target vol. Cap it (Carver uses about 2.5) because correlations rise in crises. Equity correlations go toward 1 in selloffs, exactly when diversification is needed.
- Stock-bond correlation is regime-dependent. It was negative from about 2000 to 2021, then turned positive in 2022. Do not hard-code a negative correlation.

### Gaps
- I did not retrieve Carver's IDM table by number of instruments, or primary AQR/Man risk-parity long-run Sharpe statistics.

---

## 4. Drawdown controls: limits, de-risking rules, stop-losses vs systematic exits

### Takeaway
Theory and evidence agree on two points. (1) Under a random walk, stop-losses only lower expected return. (2) Stops add value only when returns have momentum or regime persistence (true for trend and time-series momentum at the asset-class level, weak for single stocks over short horizons). Drawdown-proportional de-risking (Grossman–Zhou style) is the principled way to enforce a max-DD limit, but it costs growth and can lock you into low exposure after a drawdown. Systematic exits built into the signal, such as trend reversal or vol scaling, generally beat ad hoc price stops.

### Cited Findings
- Kaminski & Lo, "When Do Stop-Loss Rules Stop Losses?" *J. Financial Markets* 2014: under a random walk, 0/1 stop-loss rules always reduce expected return. With momentum or regime-switching they can add value. On US monthly data 1950–2004, some stop rules added 50–100 bp per month during stop-out periods, which they attribute to conditional momentum after losses. Their metric is expected return, not risk-adjusted return — [MIT DSpace](https://dspace.mit.edu/handle/1721.1/114876); [RePEc](https://ideas.repec.org/p/hhs/sifrwp/0063.html)
- Grossman & Zhou (1993, *Mathematical Finance* 3(3)): to keep W_t ≥ α·M_t (M = running max), the optimal risky investment is proportional to the cushion W_t − α·M_t — [RePEc](https://ideas.repec.org/a/bla/mathfi/v3y1993i3p241-276.html)
- The Grossman–Zhou strategy loses its optimal-growth property in discrete time — [Klass & Nowicki 2005, Lund](https://lup.lub.lu.se/record/223851). Transaction costs make it hard to implement near the drawdown limit — [arXiv 1110.6289](https://ar5iv.arxiv.org/html/1110.6289)

### Inferences (practical rules)
- **Drawdown-scaled exposure (discrete Grossman–Zhou approximation):** `exposure = base_w * max(0, (DD_max − DD_t) / DD_max)`, where DD_t = 1 − W_t/M_t.
  - Example: DD_max = 25%, current DD = 10% → exposure = 60% of normal. At DD 20% → 20%.
  - This guarantees DD stays ≤ 25% (ignoring gaps) but slows recovery. A softer version uses a floor, e.g. never below 0.3·base_w.
- **Tiered risk-reduction rule (common practitioner design):** DD > 10% → cut risk 25%; DD > 15% → cut 50%; DD > 20% → stop and review the strategy. Restore risk in steps once the DD recovers by half. Set the tiers relative to the *expected* DD distribution (section 5). A 10% DD at SR 0.5 / 10% vol is normal, not evidence the strategy is broken.
- **Strategy kill switch:** retire a strategy only when the live DD exceeds about the 95th-percentile simulated max DD for its backtested SR and vol over the live period, or when the live Sharpe is statistically below the backtest. A bad month alone is not enough.
- **Stop-losses on single stocks:** expect little benefit unless your signal is momentum-based. Rules like "exit when price < 200-day MA" or "exit when signal flips" are systematic exits with the same logic. ATR-based trailing stops (e.g. 3×ATR(20)) are a reasonable momentum-consistent choice. Avoid tight stops (< 1×ATR), which get whipsawed. Always backtest with and without stops, including costs.
- **Per-position risk sizing:** shares = (equity × risk_per_trade) / (k × ATR).
  - Example: $100k equity, 0.5% risk per trade, stop = 2×ATR, ATR = $4 → 500/8 = 62 shares.
  - Also cap single-name weight (e.g. ≤ 10% of equity) and sector weight.

### Gaps
- I did not find a large out-of-sample study comparing a max-DD de-risking overlay with no overlay for retail equity strategies. The Kaminski-Lo results do not adjust for risk.

---

## 5. Expected drawdowns and losing streaks (SR 0.5–1.0, 10% vol)

### Takeaway
Even a genuinely good strategy (SR 1.0) at 10% vol should expect a max drawdown of about 16% over 10 years (median), with a 5% chance of more than 25%. At SR 0.5 the 10-year median max DD is about 21%, the 95th percentile is about 35%, and underwater periods of 3+ years are typical. These are Gaussian lower bounds, so real fat-tailed returns will do worse.

### Cited Findings
- Magdon-Ismail, Atiya, Pratap & Abu-Mostafa (*J. Applied Probability* 2004) derive the distribution and expected value of the max drawdown of a Brownian motion with drift. The result is an analytic expression at zero drift and an infinite series otherwise. A companion *Risk* article links expected MDD to Sharpe and gives scaling laws for comparing track records of different lengths — [Cambridge](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/on-the-maximum-drawdown-of-a-brownian-motion/F9E3B8A454B020DDEBF0AC3390EF7807); [Risk.net](https://www.risk.net/risk-management/market-risk/1530272/maximum-drawdown)

### Own simulation (Gaussian i.i.d. daily returns, 10% annual vol, 4,000 paths; script at /tmp/claude-0/s/926968000804/scratchpad/dd.py)

| SR | Horizon | Max DD median | Max DD 95th pct | Longest losing-month streak (median / 95th) | Longest underwater (median / 95th) | P(cumulative return < 0) |
|---|---|---|---|---|---|---|
| 0.5 | 1y | 8.7% | 16.9% | 2 / 5 | 6.0 / 11.8 mo | 32% |
| 0.5 | 3y | 13.9% | 25.5% | 4 / 7 | 15.6 / 34.7 mo | 22% |
| 0.5 | 10y | 21.0% | 35.1% | 5 / 8 | 39 / 99 mo | 8% |
| 0.75 | 1y | 8.0% | 15.4% | 2 / 5 | 5.3 / 11.5 mo | 23% |
| 0.75 | 3y | 12.4% | 22.1% | 3 / 6 | 12.7 / 31.2 mo | 10% |
| 0.75 | 10y | 17.8% | 29.7% | 5 / 8 | 28 / 73 mo | 1% |
| 1.0 | 1y | 7.6% | 14.8% | 2 / 4 | 4.7 / 11.1 mo | 17% |
| 1.0 | 3y | 11.2% | 20.2% | 3 / 6 | 10.6 / 28.0 mo | 5% |
| 1.0 | 10y | 15.8% | 25.3% | 4 / 7 | 21.8 / 52.7 mo | 0.1% |

(Underwater = time from a peak to regaining it, measured in trading days / 21.)

### Inferences
- The analytic check matches: P(losing year) = Φ(−SR). For SR 0.5 that is 31%, for SR 1.0 it is 16%, in line with the simulation.
- **Rule of thumb:** 10-year expected max DD ≈ 1.6–2.1× annual vol for SR 0.5–1.0, and the 95th percentile ≈ 2.5–3.5× vol. Drawdowns scale linearly with vol, so at 15% vol multiply by 1.5. Plain SPY (about 16% vol, SR about 0.4) has had real drawdowns of −50% (2000–02) and −55% (2007–09), well beyond Gaussian estimates, because of fat tails and vol clustering.
- **Sizing from a drawdown budget:** if the maximum tolerable DD is 20% and you want ~95% confidence over 10 years at SR 0.5, target vol ≈ 10% × 20/35 ≈ 5.7%. At SR 1.0, target vol ≈ 8%. This is often a more binding constraint than Kelly.
- Fat-tail adjustment: multiply Gaussian DD percentiles by about 1.3–1.5 for equity-like strategies. This is a judgment call, not a sourced figure.
- To reproduce: simulate with block bootstrap of the strategy's own backtest returns rather than Gaussian draws.

### Gaps
- I could not retrieve Magdon-Ismail's closed-form series to cross-check against the simulation. No sourced fat-tail multiplier was found.

---

## 6. Leverage, leveraged-ETF decay, tail risk, blowup case studies

### Takeaway
Every famous blowup combined **leverage** with **an exposure whose tail was underestimated** (convergence trades, short vol, concentrated single names). Lessons for a small trader: no short-vol products, no leveraged ETFs held as long-term core positions, hard concentration caps, and size from stress losses, not from recent vol.

### Cited Findings
- **Leveraged/inverse ETFs:** most reset daily. Because of compounding, performance over longer periods can differ significantly from the stated multiple, and the effect is magnified in volatile markets — [SEC Investor.gov bulletin](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-alerts/sec-finra); [FINRA Notice 09-31](https://www.finra.org/rules-guidance/notices/09-31)
- Example: a 3x fund on the Russell 1000 Financial Services Index fell 53% while the index rose about 8% (Dec 2008 – Apr 2009) — [FINRA 2009 release](https://finra.org/media-center/news-releases/2009/finra-sec-warn-retail-investors-about-investing-leveraged-or-inverse)
- FINRA: daily-reset leveraged/inverse ETFs are typically unsuitable for retail investors who hold them longer than one session — [FINRA 09-31](https://www.finra.org/industry/notices/09-31)
- Avellaneda & Zhang (*SIAM J. Financial Math.* 2010): LETF returns are path-dependent, and after fees and funding the realized variance over the holding period is the main driver — [NYU PDF](https://math.nyu.edu/~avellane/LeveragedETF20090515.pdf); [slides](https://math.nyu.edu/inmemoriam/avellaneda/LETFSlides.pdf)
- **LTCM 1998:** at the start of 1998 it had about $4.7B equity, more than $124.5B borrowed and about $129B in assets (debt/equity > 25:1). It lost $4.6B in under four months during the Asian and Russian crises — [Wikipedia](https://Www.Wikipedia.org/wiki/LTCM). On Sept 23, 1998, 14 banks and brokers invested $3.6B, facilitated by the NY Fed with no Fed funds — [Federal Reserve History](https://www.federalreservehistory.org/essays/ltcm_near_failure)
- **Volmageddon, Feb 5, 2018:** the VIX rose 115.6% in a day, its largest one-day rise on record at the time. Short-vol ETPs lost more than 90% in one day — [CFA Institute FAJ](https://rpc.cfainstitute.org/research/financial-analysts-journal/2021/volmageddon-failure-short-volatility-products). XIV (about $1.9B AUM) lost about 96% and was terminated via an "acceleration event" — [ETF.com](https://www.etf.com/sections/news/inverse-vix-etn-shuts-down). The prospectus trigger was an 80%+ loss from the prior indicative close — [BIS Quarterly Review, Mar 2018](https://www.bis.org/publ/qtrpdf/r_qt1803t.htm). Sources conflict on the size of the drop because of measurement timing: BIS says 84%, Nasdaq says 92.6% intraday — [Nasdaq](https://www.nasdaq.com/articles/volatility-spike-triggers-inverse-etf-xiv-closure-2018-02-07). They also conflict on the last trading date (Feb 15 vs Feb 20) — [Macroption](https://www.macroption.com/xiv)
- **March 2020 (Covid):** risk-parity and vol-targeted strategies deleveraged as vol and correlations jumped. The S&P Risk Parity Index was down 16.5% YTD by about Mar 20 — [BNN Bloomberg](https://www.bnnbloomberg.ca/if-ray-dalio-isn-t-making-money-now-neither-will-you-1.1409297); ECB on the risk-parity contribution — [ECB](https://www.ecb.europa.eu/press/financial-stability-publications/fsr/focus/2020/html/ecb.fsrbox202005_02~f6616db9be.fr.html)
- **Archegos, March 2021:** concentrated positions held through total return swaps, so large exposure with little upfront cash. Prime brokers raced to sell the collateral blocks. Nomura first warned of about $2B and later reported about $774M in its quarter, and its shares fell 16.3%, a record one-day drop. Credit Suisse disclosed a $4.7B hit (early estimates about $4B). JPMorgan estimated total bank losses at $5–10B, and later tallies put the total at about $10B — [Fortune](https://fortune.com/2021/04/27/heres-how-much-big-banks-have-lost-so-far-from-the-archegos-collapse/); [Nippon.com/Reuters](https://www.nippon.com/en/news/reu20210331KBN2BN00E/); [Fortune, Mar 31 2021](https://fortune.com/2021/03/31/banks-wrong-side-archegos-meltdown-up-to-10-billion-jpmorgan). A commonly cited final CS figure of about $5.5B was **not** confirmed in my searches.

### Inferences
- **LETF decay formula (standard continuous-time derivation, consistent with Avellaneda–Zhang's realized-variance result):** log(LETF_T/LETF_0) ≈ L·log(I_T/I_0) − (L² − L)·σ²T/2 − (fees + financing).
  - 2x at σ = 20%: drag = (4−2)·0.04/2 = **4%/yr**.
  - 3x at σ = 20%: (9−3)·0.04/2 = **12%/yr**. At σ = 30% (high-vol regime) it is **27%/yr**.
  - −1x (inverse) at 20%: (1+1)·0.04/2 = 4%/yr.
  - Add expense ratios (~0.9–1%) plus financing at about the T-bill rate × (L−1).
  - In a cash account TQQQ/UPRO are the only route to leverage. If used: vol-target them (e.g. hold w = target_vol / (3·σ_index)), keep holding periods short, and size from a stress test (QQQ −30% in a month → TQQQ about −65% or worse; a single −33% day can wipe out a 3x fund).
- **Tail-risk sizing:** size each position so a historical stress day/week loss stays within budget. Examples: SPY −12% on 1987-10-19 / −12% on 2020-03-16; single stocks −30% to −50% on earnings or fraud gaps. Rule example: max loss on any single name under a −40% gap ≤ 2% of equity → single-name weight ≤ 5%.
- **Lessons mapped to rules:**
  - LTCM: correlations go to 1 and liquidity disappears in crises → cap gross exposure, never rely on diversification estimated in calm periods.
  - XIV: products with path-dependent termination triggers and short-convexity payoffs can go to ~0 in a day → ban short-vol ETPs (SVXY etc.) from the core book.
  - Covid: vol-targeting de-risks *after* the shock → vol targeting reduces later damage but not the first gap; keep a fixed cash buffer.
  - Archegos: concentration + hidden leverage + illiquid exit → single-name caps (e.g. ≤ 10%) and liquidity caps (position ≤ ~1% of ADV).
- Cash account plus no options means maximum loss = position size, which is itself strong blowup protection. The main risks become concentration, LETF decay, and behavioral overrides.

### Gaps
- I did not confirm the exact Credit Suisse final Archegos loss ($5.5B), or exact LETF drag coefficients from the primary Avellaneda–Zhang text (the extracted text was garbled). The formula above is standard-derivation.
- Primary AQR or Man case-study PDFs were not retrievable (network restrictions).
