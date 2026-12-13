# Backtesting & Validating Systematic Strategies (Solo Retail Quant)

> Research note, written December 2026. **About the sources:** this session's network blocked direct fetching of most primary sources (SSRN, escholarship, arXiv, Duke, Wikipedia, rdrr). The cited findings come from search-result abstracts and snippets of the listed URLs. Formulas marked "[standard form, not verified against full text this session]" are the widely used published forms. They were not re-checked against the PDFs in this session, and the report writer should flag them that way. All worked numbers were computed in Python (stdlib) by the researcher from those formulas. One cross-check passed: the computed MinBTL for N=45 trials (5.0 years) matches the published example.

## 1. Major backtesting pitfalls and how to detect/prevent each

### Takeaway
Most retail backtests fail for a few repeatable reasons: leakage of future information, a biased universe, too many tried variants, and unmodeled costs. Each has a mechanical guard a solo quant can code: point-in-time data, a trial ledger, cost-inclusive fills, and regime-split reporting. Use those guards rather than judgment.

### Cited Findings
- Arnott, Harvey & Markowitz's "A Backtesting Protocol in the Era of Machine Learning" says backtest overfitting must be avoided and research should "start any research project with an ex-ante hypothesis, driven by economic foundations." It also says "there is no real 'out of sample'... save live trading data and fresh historical data." — [Duke PDF](https://people.duke.edu/~charvey/Research/Published_Papers/P138_A_backtesting_protocol.pdf); [Alpha Architect summary](https://alphaarchitect.com/2018/12/17/protocol-to-prevent-quants-gone-wild/)
- A 2026 pre-registered audit of 91 LLM trading papers found that half of trading tests deduct no costs. Among papers whose test window may overlap the model's training data, almost none control for it. This is evidence that cost-omission and look-ahead remain common even in published work. — [arXiv 2611.18934](https://arxiv.org/pdf/2611.18934)
- "What survives honest evaluation?" (2026) re-selects the tradeable universe point-in-time to remove universe-selection look-ahead, which is a survivorship guard. It also keeps a "ledger" that "grows honestly with each specified variant", which is a multiple-testing guard. — [arXiv 2608.27734](https://arxiv.org/pdf/2608.27734)
- Lo (2002): serial correlation can distort annualized Sharpe ratios. In his hedge-fund example, ignoring it overstates annual SR by more than 65%. The √12 scaling rule holds only in special cases (e.g., IID). — [Lo 2002, FAJ/CFA](https://rpc.cfainstitute.org/research/financial-analysts-journal/2002/the-statistics-of-sharpe-ratios); [RePEc](https://ideas.repec.org/a/taf/ufajxx/v58y2002i4p36-52.html)
- Standard hold-out methods "tend to be unreliable and inaccurate in the context of investment backtests" (Bailey, Borwein, López de Prado, Zhu). — [SSRN 2326253](https://papers.ssrn.com/abstract=2326253)
- Harvey, Liu & Zhu argue that "most claimed research findings in financial economics are likely false" because of extensive data mining. — [NBER w20592](https://www.nber.org/papers/w20592)

### Pitfall -> detection -> prevention checklist (synthesis; practitioner consensus)
| Pitfall | How to detect | How to prevent (Python-level) |
|---|---|---|
| **Look-ahead bias** | Shift all signals forward by +1 bar: if performance collapses from "too good" to plausible, there was leakage. A Sharpe above about 3 on daily data for a simple rule is a red flag. Check that fundamentals use *report/release date*, not period-end date. | Compute signal on bar t close and trade at bar t+1 open (or t close only if the signal uses data up to t−1). Use `df.shift(1)` explicitly. Never use `auto_adjust` prices for signal levels if dividends/splits are announced later. Fit scalers/normalizers only on training windows. |
| **Survivorship bias** | Compare your universe count over time; a constant count is suspicious. Check whether delisted tickers are present. | Use point-in-time constituent lists. For ETF-only strategies, include ETFs that later closed or merged (e.g., leveraged/inverse ETNs that were liquidated). |
| **Data snooping / multiple testing** | Count *every* variant tried (parameters, universes, filters). If the count isn't known, the p-value is meaningless. | Keep a trial ledger (CSV, one row per backtest run, with params and SR). Feed N and the variance of trial SRs into the Deflated Sharpe Ratio (Section 3). Require t > 3 (HLZ). |
| **Overfitting** | Performance cliff when parameters move ±10–20%. Large gap between in-sample and OOS SR. PBO > 0.5 (Section 3). | Few parameters, economic rationale, parameter-plateau checks, walk-forward/CPCV, MinBTL limit on how many variants to try. |
| **Unrealistic fills** | Strategy profits come mainly from trades at the bar's high/low, or from limit orders assumed filled when price merely touched. | Market orders fill at next open ± half-spread + slippage. Limit orders fill only if price trades *through* the limit. No fills at the same bar's close that generated the signal (unless MOC is modeled). |
| **Ignoring costs/slippage** | Re-run at 2×, 3× assumed cost; if SR goes from 1.5 to below 0.5, the edge is cost-fragile. Compute the breakeven cost per trade. | Model commission + half-spread + slippage per side (Section 5). Report gross and net. |
| **Regime dependence** | Split results by year, by VIX regime (<15, 15–25, >25), by bull/bear (price vs 200-day MA), by rate regime. One period contributing >50% of P&L is a warning. | Require positive (or at least non-catastrophic) performance in most sub-periods; stress-test 2008, 2020-03, 2022 rate shock, 2025 tariff sell-off. |
| **Annualization/autocorrelation errors** | Compute the autocorrelation of returns; positive autocorrelation inflates √T-annualized SR. | Use Lo's (2002) adjusted annualization, or compute SR on non-overlapping returns. |

### Inferences
- For a solo operator, the trial ledger is the most valuable single control. Without a known N, neither DSR nor HLZ adjustments can be applied honestly.
- The repo's own `full_analysis` reference (CLAUDE.md) uses same-bar close for RSI/MACD/MA signals. Any backtest built on it must trade at t+1 to avoid look-ahead.

### Gaps
- Full text of the Arnott-Harvey-Markowitz checklist could not be fetched; its exact seven-category list is not reproduced here.
- No quantitative source was found on how large survivorship bias is for ETF-only universes specifically.

## 2. Walk-forward, OOS holdout, purging/embargo, CPCV

### Takeaway
A single train/test split gives one noisy OOS path. Walk-forward gives one realistic path. Purged/embargoed k-fold and CPCV (López de Prado, AFML Ch. 7 & 12) give a *distribution* of OOS results while preventing label-overlap leakage. For a solo quant with daily data, combine three layers: a final untouched holdout (most recent 20–30%), walk-forward for realism, and CPCV/PBO for overfitting probability.

### Cited Findings
- Purged k-fold CV was developed in 2017 by Marcos López de Prado. It removes overlapping observations from training and optionally adds an "embargo" buffer around the test set. The embargo applies only *after* the test set, and in practice "one first embargoes the data set, and then purges it." — [Wikipedia: Purged cross-validation](https://en.wikipedia.org/wiki/Purged_cross-validation)
- CPCV splits [0, T) into N contiguous groups. For every combination of K test groups it purges/embargoes the rest and yields one train/test fold, giving C(N,K) folds that tile into multiple OOS backtest paths. "The main advantage is that it produces a distribution of performance metrics." — [fynance docs](https://fynance.readthedocs.io/en/latest/generated/fynance.data.combinatorial_purged_cv.html); [IBKR Quant blog](https://www.interactivebrokers.com/campus/ibkr-quant-news/cross-validation-in-finance-purging-embargoing-combination/)
- The methods are described in *Advances in Financial Machine Learning* (Wiley 2018), Ch. 7 "Cross-Validation in Finance" (purge/embargo) and Ch. 12 (CPCV). — [purgedcv on PyPI](https://pypi.org/project/purgedcv/0.0.6/)
- Python implementations: `purgedcv` (scikit-learn splitter interface: purged, embargoed, combinatorial), `skfolio` CPCV. The original `mlfinlab` went closed-source/paid. — [PyPI purgedcv](https://pypi.org/project/purgedcv/0.0.6/); [Wikipedia](https://en.wikipedia.org/wiki/Purged_cross-validation)
- AlgoXpert framework (2026) proposes three chronological stages (in-sample -> walk-forward -> out-of-sample), with a strategy advancing only upon passing "clearly defined decision gates." — [arXiv 2603.09219](https://arxiv.org/html/2603.09219)

### Procedures (synthesis)
**Walk-forward (anchored or rolling):**
1. Choose a train window (e.g., 3 years of daily bars, 756) and a test window (e.g., 6 months, 126).
2. Optimize/fit on the train window, freeze params, and trade the test window. Then roll forward by the test length and repeat.
3. Concatenate the test windows into one OOS equity curve and report SR, max DD, and turnover on that curve only.
4. Report the walk-forward efficiency, OOS SR / IS SR. As a practitioner heuristic, a ratio below about 0.5 suggests overfitting (heuristic, not from a cited source).

**Purging and embargo (when labels span multiple bars, e.g., a 5-day forward return label):**
- *Purge*: drop any training observation whose label interval [t, t+h] overlaps any test observation's label interval.
- *Embargo*: also drop training observations immediately *after* the test set, for a span of about 1–2% of T or at least h bars, because serial correlation lets post-test training data "see" the test period.
- For daily strategies with h-day holding, use embargo ≥ h bars.

**CPCV worked example:** N=6 groups, K=2 test groups -> C(6,2)=15 splits. Each group appears in the test set in C(5,1)=5 splits, so the splits combine into φ = K/N × C(N,K) = 2/6 × 15 = **5 full OOS backtest paths**. With N=10, K=2: 45 splits, 9 paths. This yields a distribution of OOS Sharpe ratios rather than one number. [path formula is the AFML standard form, not verified against full text this session]

**Final holdout:** reserve the most recent ~20–30% of data, untouched until all design decisions are frozen, and look at it **once**. If it is examined repeatedly, it becomes in-sample.

### Inferences
- For rule-based (non-ML) strategies with few parameters, walk-forward plus a one-shot holdout plus PBO via CSCV is usually sufficient. CPCV matters most when an ML model with overlapping labels is being fit.
- In this repo, the `backtest_strategy` / `compare_strategies` MCP tools should be checked for whether they report in-sample-only numbers. Parameter search across `compare_strategies` counts toward N.

### Gaps
- No cited benchmark for "acceptable" walk-forward efficiency was found; the 0.5 threshold is a practitioner heuristic.

## 3. DSR, PBO, HLZ t>3, MinBTL, MinTRL — formulas and worked numbers

### Takeaway
Once you account for how many variants you tried, a backtest Sharpe that looks excellent can be statistically indistinguishable from luck. Quantify this with the DSR, PBO, the HLZ t-stat hurdle, MinBTL and MinTRL. All of them are a few lines of numpy.

### Cited Findings
- DSR (Bailey & López de Prado, JPM 2014) corrects for "selection bias under multiple testing and non-Normally distributed returns." DSR = PSR(SR₀*), where SR₀* is the expected maximum SR of N zero-skill trials, built from N, the variance V of trial SRs, and the Euler–Mascheroni constant γ. — [SSRN 2460551](https://papers.ssrn.com/abstract=2460551); [Wikipedia DSR](https://en.wikipedia.org/wiki/Deflated_Sharpe_ratio)
- Implementation notes: use **non-annualized** SR at the native return frequency (e.g., monthly SR 0.433 displays as 1.50 annualized, but 1.50 must *not* be used with T=60 months). Use **Pearson** kurtosis (=3 for a Gaussian), not excess kurtosis. — [quantt.co.uk DSR](https://www.quantt.co.uk/resources/deflated-sharpe-ratio)
- A DSR of 0.95 means a 95% probability that the true SR is positive after deflation. — [endgame-ml sharpe module](https://endgame-ml.readthedocs.io/en/latest/_modules/endgame/utils/sharpe.html)
- PBO (Bailey, Borwein, López de Prado, Zhu, J. Computational Finance 2017) is estimated via **combinatorially symmetric cross-validation (CSCV)**, which is model-free and nonparametric, and gives "reasonable estimates of PBO, with relatively small errors." — [SSRN 2326253](https://papers.ssrn.com/abstract=2326253); [Risk.net](https://www.risk.net/journal-of-computational-finance/2471206/the-probability-of-backtest-overfitting)
- MinBTL ≈ (E[max_N] / target SR)². The published example: N=45 trials, target SR=1 -> about 5 years ("should equal 5"). — [timelyportfolio R translation](https://timelyportfolio.github.io/research_lopezdePrado). Rule of thumb from the same framework: with 2 years of daily data, try no more than about 7 variations. — [Jansen, Hands-On ML for Algorithmic Trading](https://www.oreilly.com/library/view/hands-on-machine-learning/9781789346411/39f6a559-4dc4-46f9-b366-ae9d226be578.xhtml)
- HLZ ("...and the Cross-Section of Expected Returns", RFS 2016, 29:5–68): "a newly discovered factor today should have a t-ratio that exceeds 3.0," not 2.0. — [NBER w20592](https://www.nber.org/papers/w20592); [RePEc](https://ideas.repec.org/a/oup/rfinst/v29y2016i1p5-68..html). Green, Hand & Zhang adopt the 3.0 cutoff ([Wharton PDF](https://jacobslevycenter.wharton.upenn.edu/wp-content/uploads/2014/05/Green_Updated_Paper.pdf)). A Feb-2026 NBER paper (Harvey, Sancetta, Zhao) reaffirms "a t-statistic cutoff of at least 3.0." — [NBER w34898](https://www.nber.org/system/files/working_papers/w34898/w34898.pdf). Note: SSRN lists the third author as Caroline Zhu; RFS/NBER list Heqing Zhu.
- MinTRL (Bailey & López de Prado, "The Sharpe Ratio Efficient Frontier," J. Risk) is the track-record length needed to reject "SR ≤ threshold" at a given confidence under non-normal returns. It rises with negative skew, fat tails, a threshold close to the observed SR, and higher confidence. — [Risk.net](https://www.risk.net/journal-risk/2223785/sharpe-ratio-efficient-frontier); [arXiv 2101.07217](https://arxiv.org/pdf/2101.07217). R implementation: `PerformanceAnalytics::MinTrackRecord` ([rdrr](https://rdrr.io/cran/PerformanceAnalytics/man/MinTrackRecord.html)).

### Formulas [standard form, not verified against full text this session]
All SR are **per-period** (e.g., daily). T is the number of observations, γ₃ the skew, γ₄ the Pearson kurtosis, Φ the standard normal CDF, and γ ≈ 0.5772.

- **PSR:** PSR(SR*) = Φ( (ŜR − SR*)·√(T−1) / √(1 − γ₃·ŜR + ((γ₄−1)/4)·ŜR²) )
- **Expected max SR of N zero-skill trials:** SR₀ = √V · [ (1−γ)·Φ⁻¹(1 − 1/N) + γ·Φ⁻¹(1 − 1/(N·e)) ]
- **DSR** = PSR(SR₀)
- **MinBTL (years)** ≈ ( [(1−γ)Φ⁻¹(1−1/N) + γΦ⁻¹(1−1/(Ne))] / SR_target_annual )²
- **MinTRL (observations)** = 1 + (1 − γ₃ŜR + ((γ₄−1)/4)ŜR²) · ( Φ⁻¹(1−α) / (ŜR − SR*) )²
- **PBO via CSCV:** (1) Form a T×N matrix M of returns for N strategy variants. (2) Split the rows into S equal blocks (S even; 16 is common). (3) For each of the C(S, S/2) ways to pick half the blocks as in-sample (IS), with the complement as OOS: find the best-IS variant n*, compute its OOS rank ω̄ ∈ (0,1), and take the logit λ = ln(ω̄/(1−ω̄)). (4) PBO = fraction of combinations with λ ≤ 0, i.e., the IS-best variant ranks below the OOS median. With S=16 there are C(16,8)=12,870 combinations. PBO > 0.5 means your selection process is worse than a coin flip. Aim for PBO well below 0.5 (e.g., <0.2–0.3 as a working gate, heuristic).
- **HLZ / Bonferroni:** two-sided t-threshold for M independent tests at 5% = Φ⁻¹(1 − 0.025/M).

### Worked numbers (computed by researcher)
**MinBTL (years of data needed so the expected best-of-N *zero-skill* annual SR does not exceed 1.0):**
| N trials | 2 | 5 | 7 | 10 | 20 | 45 | 100 | 1000 |
|---|---|---|---|---|---|---|---|---|
| Years | 0.27 | 1.42 | 1.92 | 2.48 | 3.61 | **5.00** | 6.40 | 10.6 |
(N=45 -> 5.0 matches the published example; N=7 -> 1.9 years matches the "2 years -> ≤7 variants" rule.)

**DSR example:** 5 years of daily data (T=1260), observed annual SR 1.5 (daily 0.0945), skew −0.5, Pearson kurtosis 6. The cross-trial SR standard deviation is 0.5 annualized.
- PSR vs 0 = **0.9994**, which looks extremely significant.
- N=10 trials: SR₀ (annualized) = 0.79 -> **DSR = 0.94** (just misses 0.95).
- N=100 trials: SR₀ = 1.27 -> **DSR = 0.69**, not significant.
- N=1000 trials: SR₀ = 1.63 -> **DSR = 0.39**: the "SR 1.5" is below what luck alone would produce.

**Bonferroni t-thresholds (two-sided 5%):** M=1: 1.96; 10: 2.81; 20: **3.02**; 100: 3.48; 1000: 4.06. HLZ's "t > 3" corresponds roughly to having tested about 20 independent ideas.

**Relation of t to Sharpe:** t ≈ SR_annual × √(years) (approx., IID). A 10-year backtest with SR 1.0 has t ≈ 3.2, which barely clears HLZ. A 10-year SR 0.5 has t ≈ 1.6 and fails even t > 2.

**MinTRL (α=5% one-sided, threshold SR*=0), daily data:**
| True annual SR | Normal returns | Skew −1, kurt 8 |
|---|---|---|
| 0.5 | 10.8 yrs | 11.2 yrs |
| 1.0 | 2.7 yrs | 2.9 yrs |
| 2.0 | 0.69 yrs | 0.78 yrs |

### Inferences
- **Python gate proposal for this repo:** promote a strategy only if (a) DSR ≥ 0.95 using the honest N from the trial ledger, (b) PBO < 0.3, (c) OOS-holdout t-stat > 2 (and full-sample t > 3), and (d) net-of-cost SR survives a 2× cost stress.
- The non-normality adjustment matters less than N. Going from 10 to 100 trials cut DSR from 0.94 to 0.69, while skew/kurtosis changed MinTRL by under 10%.

### Gaps
- Exact constants could not be confirmed against the PDFs this session; the DSR/MinTRL formulas above are standard forms. The researcher-computed MinBTL matching the published N=45 example is partial confirmation.
- The original paper's numerical DSR example was not retrieved.

## 4. How long must paper/live trading run to tell SR 0.5 or 1.0 from zero? What can 3 months show?

### Takeaway
Live or paper trading cannot validate a Sharpe 0.5–1.0 strategy statistically on any short horizon. It takes about 4 years (SR 1.0) to about 16 years (SR 0.5) to reach t=2, and 6–25 years for 80% power. Three months of paper trading is an **operational** test (fills, slippage, bugs, data, signal parity with the backtest), not a performance test.

### Cited Findings
- Lo (2002) derives the sampling distribution of the Sharpe estimator under IID, stationary and time-aggregated returns, allowing standard errors and tests "in much the same way that they are computed for regression coefficients." The asymptotic IID SE is √((1 + SR²/2)/T) in per-period units. — [Lo 2002, CFA Institute](https://rpc.cfainstitute.org/research/financial-analysts-journal/2002/the-statistics-of-sharpe-ratios); [Benhamou, arXiv 1808.04233](https://arxiv.org/abs/1808.04233v3) (shows Lo's result as the large-sample limit, and that the √T rule is questionable with autocorrelation)
- MinTRL lengthens with fat tails, negative skew and higher confidence. — [arXiv 2101.07217](https://arxiv.org/pdf/2101.07217)

### Worked numbers (computed by researcher)
*Unit caution:* the SR²/2 term must use **per-period** SR. With daily or monthly data that term is negligible, so **SE(annual SR) ≈ 1/√(years)**. Plugging annual SR into the formula with T in years (a common shortcut) overstates SE slightly: for SR=1 it gives 1.22/√years instead of about 1.0/√years.

| True annual SR | SE after 3 months | 95% CI after 3 months | P(observed SR < 0 after 3 mo) | Years for t=2 | Years for t=3 (HLZ) | Years for 80% power (one-sided 5%) |
|---|---|---|---|---|---|---|
| 0.5 | ≈2.0 | ≈ −3.5 to +4.5 | ≈ 40% | **16** | 36 | ≈25 |
| 1.0 | ≈2.0 | ≈ −3.0 to +5.0 | ≈ 31–34% | **4** | 9 | ≈6.2 |
| 2.0 | ≈2.0 | ≈ −2 to +6 | ≈ 16% | 1 | 2.25 | ≈1.5 |
(Formulas: years for t-stat k ≈ k²/SR²; power: ((1.645+0.842)/SR)². With the conservative (1+SR²/2) form these become 18/40/28 years for SR 0.5 and 6/13.5/9.3 years for SR 1.0.)

**What 3 months of paper trading *can* tell you (synthesis):**
- **Implementation parity:** do live signals/positions match the backtest code run on the same dates? Target 100% signal match; any mismatch indicates look-ahead or a data bug.
- **Cost realism:** measure realized slippage vs the modeled cost per trade (arrival price vs fill). Over ~50–100 fills, this estimate converges much faster than the SR does.
- **Operational robustness:** IB/TWS disconnects, missed bars, order rejects, corporate actions.
- **Gross failure detection only:** a realized SR far outside the backtest distribution, e.g., below −3 annualized over 3 months with SR 1 expected, or drawdown beyond the backtest's 95th percentile, is evidence of breakage.
- **Not learnable:** whether the true SR is 0, 0.5 or 1.0.
- Note: paper fills (IB paper account) are simulated and can be optimistic for limit orders. Treat paper slippage as a lower bound.

### Inferences
- Decision rules for a solo quant should therefore rely on backtest statistics (DSR/PBO), economic rationale and implementation checks. Allocate live capital in small, staged increments rather than waiting for statistical proof live.
- Higher-frequency strategies (many independent bets) reach significance faster only if returns are genuinely independent across bets. For daily-rebalanced ETF strategies, the calendar-time numbers above apply.

### Gaps
- No primary source was retrieved giving a canonical "paper trading duration" recommendation; the 3-month guidance is the researcher's synthesis from the SE math.

## 5. Transaction-cost modeling for liquid US ETFs at small size

### Takeaway
For liquid ETFs (SPY, QQQ, IVV) at retail size ($1k–$100k per order), market impact is negligible. Cost ≈ commission + half-spread + a small slippage buffer. A conservative, simple model is **2–5 bps per side for mega-liquid ETFs and 5–15 bps for thinner sector/leveraged ETFs**, stress-tested at 2×. Turnover, not per-trade cost, determines whether the edge survives.

### Cited Findings
- SPY's spread is typically one cent: half a basis point on average (Morningstar 2015, "$4 for a US$100,000 trade"). State Street cites a 0.002% spread for SPY and says SPY "maintained a bid-ask spread below 1 bps" during a steep 2025 sell-off. — [Morningstar](https://tw.morningstar.com/tw/news/140711/a-closer-look-at-the-total-cost-of-etp-ownership-(part-2).aspx); [SSGA](https://www.ssga.com/us/en/intermediary/insights/spy-liquidity-flexibility-to-navigate-any-market)
- An SSGA comparison lists spread costs of 0.07 bps (SPY), 0.18 (IVV) and 0.17 (VOO), measured from the NBBO mid. *(Sponsor marketing; treat as indicative.)* — [SSGA](https://www.ssga.com/us/en/intermediary/insights/spy-liquidity-flexibility-to-navigate-any-market)
- For frequent traders, an ETF's bid-ask spread can matter more to total cost of ownership than its expense ratio. — [etf.com](https://www.etf.com/node/72304.md); [Morningstar](https://tw.morningstar.com/tw/news/140711/a-closer-look-at-the-total-cost-of-etp-ownership-(part-2).aspx)
- IBKR Pro Tiered: $0.0035/share (≤300k shares/month), falling to $0.0020 and $0.0015 at higher volume. Minimum $0.35/order, cap 1% of trade value per an IBKR FAQ; another IBKR page lists a 0.5% cap (conflict). Exchange/regulatory (SEC, FINRA) fees are passed through on top. — [IBKR FAQ](https://www.interactivebrokers.com/support/faq/content/28238472); [IBKR commissions](https://investors.interactivebrokers.com/en/pricing/commissions-stocks.php?re=amer); [IBKR tiers](https://gdcdyn.interactivebrokers.com/en/index.php?f=49637)

### Worked numbers (computed by researcher; SPY assumed ≈$600, 1-cent spread)
- 10 shares ($6,000): commission = $0.35 minimum -> **0.58 bps**; half-spread $0.005/share -> **0.08 bps**. The commission minimum dominates at tiny size.
- 100 shares ($60,000): commission $0.35 -> **0.06 bps**.
- **Annual cost drag** = 2 × cost/side × round-trips/year:

| Cost per side | 12 round-trips/yr (monthly) | 52 (weekly) | 252 (daily) |
|---|---|---|---|
| 2 bps | 0.48% | 2.1% | 10.1% |
| 5 bps | 1.2% | 5.2% | 25.2% |
| 10 bps | 2.4% | 10.4% | 50.4% |

### Practical model (synthesis)
- `cost_per_side = commission/notional + 0.5*quoted_spread/price + slippage`. Set slippage ≈ 1–2 bps for SPY/QQQ at market open/close and higher for the first or last minutes and for volatile days. Use 3–5× the normal spread for sector ETFs and leveraged ETFs (TQQQ/SOXL) in fast markets.
- Prefer MOC/LOC orders or trading in liquid hours. Avoid the opening 5–15 minutes, when ETF spreads are widest (practitioner consensus; not sourced here).
- Model borrow fees for shorts (inverse/leveraged ETFs can be hard to borrow) and the daily-reset decay for leveraged ETFs (per this repo's CLAUDE.md).
- Report a **breakeven cost**: the per-side cost at which net SR = 0. Require it to be ≥3× the modeled cost.
- Calibrate with live fills: log arrival mid vs fill price for every IB execution and update the model monthly.

### Inferences
- For a daily-rebalancing strategy, even 2 bps/side costs about 10%/year at full turnover. Short-horizon ETF strategies must have very high gross edge or low turnover (e.g., trade only on signal changes, use rebalance bands).

### Gaps
- No independent (non-sponsor) 2025–2026 data on retail-size slippage for SPY/QQQ was found; the figures are sponsor- or older-source estimates.
- Market impact for small orders is not quantified in the sources (assumed negligible).

## 6. What pre-registration of strategy rules looks like in practice

### Takeaway
Pre-registration means writing down, timestamping and freezing the hypothesis, rules, data, parameters, evaluation metrics and the pass/fail decision *before* looking at the OOS/holdout data or going live. Every variant is then counted honestly in a ledger. A solo quant can implement it as a git-committed, hashed YAML/Markdown file.

### Cited Findings
- Arnott, Harvey & Markowitz: start from an ex-ante, economically motivated hypothesis. True OOS is only live data and fresh historical data. — [Alpha Architect](https://alphaarchitect.com/2018/12/17/protocol-to-prevent-quants-gone-wild/); [Duke PDF](https://people.duke.edu/~charvey/Research/Published_Papers/P138_A_backtesting_protocol.pdf)
- A 2026 paper treats a human hypothesis as "a pre-registered arm," with "the ledger grow[ing] honestly with each specified variant." — [arXiv 2608.27734](https://arxiv.org/pdf/2608.27734)
- "Thinking Fast, Trading Late" (2026) has a section on "pre-registration, freeze and blinding" (content not retrieved). — [arXiv 2611.03985](https://arxiv.org/pdf/2611.03985)
- The arXiv 2611.18934 audit was itself pre-registered, which is a model for a pre-specified evaluation. — [arXiv 2611.18934](https://arxiv.org/pdf/2611.18934)
- AlgoXpert: staged IS -> WF -> OOS with predefined decision gates. — [arXiv 2603.09219](https://arxiv.org/html/2603.09219)

### Practical template (synthesis)
`strategies/<name>/prereg.yaml`, committed to git **before** the holdout or live run. The commit hash and date are the timestamp.
1. **Hypothesis & economic rationale:** why the edge should exist and who is on the other side.
2. **Universe:** exact tickers or a point-in-time rule, data source (IB), and date range for IS / WF / holdout.
3. **Signal & rules:** exact formulas and parameters (fixed values, or the parameter grid used, with its size counted in N), entry/exit, sizing, rebalance timing (t+1 open).
4. **Cost model:** per-side bps, slippage, borrow.
5. **Metrics & gates:** e.g., holdout net SR > 0.5 and t > 2; DSR ≥ 0.95 with N = ledger count; PBO < 0.3; max DD < 1.5× backtest 95th percentile; cost-breakeven ≥ 3× model.
6. **Trial ledger:** append-only CSV of every backtest run (timestamp, git hash, params, SR, T).
7. **Live/paper plan:** duration (e.g., 3 months, operational only), kill-switch rules (e.g., DD > X%, signal-parity mismatch > 0, slippage > 2× model), and the capital ramp schedule.
8. **Change policy:** any rule change after registration = new strategy version, the N count increments, and the holdout counts as burned.

### Inferences
- Pre-registration is cheap and is the only realistic defense a solo operator has against self-deception. Combining it with the trial ledger makes DSR computable.

### Gaps
- No formal registry or industry-standard template for trading-strategy pre-registration was found (OSF-style registries were not searched). The template above is a synthesis.
