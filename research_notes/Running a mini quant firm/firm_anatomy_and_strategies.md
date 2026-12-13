# Running a Mini Quant Firm: Firm Anatomy and Retail-Viable Systematic Strategies

Research notes as of 2026-12-13. Method note: web search worked, but direct page fetches failed. aqr.com and fairmodel.econ.yale.edu would not resolve in this session's network sandbox. So most figures below come from search-result extracts of primary papers, plus secondary summaries such as Alpha Architect and ETF trackers. Anything taken from background knowledge and not verified this session is marked **[unverified]** and kept in the Inferences or Gaps sections. Yahoo Finance pages showed up in the results but were not used as a data source.

---

## How are quant firms organized (research, data, portfolio construction, execution, risk, ops/compliance), and how do AQR / Man AHL / Two Sigma / Renaissance / Jane Street split the work?

### Takeaway
Two Sigma's public postings show the standard split: quant researchers who build signals and models, quantitative software engineers who build research and production infrastructure, data scientists, ML engineers who take prototypes to production, and portfolio-management research roles. I found no primary-source org detail for Renaissance, Man AHL or Jane Street this session. The functional anatomy below for those firms is mostly inference.

### Cited Findings
- Two Sigma hires "Quantitative Researchers" (experienced, ML-specialist and campus tracks). Postings stress statistical and data-analysis skill. — [Two Sigma QR Experienced](https://careers.twosigma.com/careers/JobDetail/New-York-Ny-United-States-Quantitative-Researcher-Experienced-Hire/13765); [QR Machine Learning](https://careers.twosigma.com/careers/JobDetail/New-York-Ny-United-States-Quantitative-Researcher-Machine-Learning/13766)
- Two Sigma has a "Quantitative Researcher – Systematic Macro Portfolio Management" role that runs the full research process. It applies scientific methods to design investment models for trading global markets, which puts portfolio construction alongside research. — [Two Sigma Systematic Macro PM](https://careers.twosigma.com/careers/JobDetail/New-York-New-York-United-States-Quantitative-Researcher-Systematic-Macro-Portfolio-Management/13975)
- Quantitative software engineering at Two Sigma is split into sub-teams. Posting titles include "Portfolio Research Acceleration", "Fast Engineering", "Techniques Engineering", "Macro Engineering", "Quantitative Components" and "Learning Engineering". One posting describes building the frameworks and libraries that researchers use to do research and build models. — [QSE Portfolio Research Acceleration](https://careers.twosigma.com/careers/JobDetail/New-York-City-United-States-Quantitative-Software-Engineer-Portfolio-Research-Acceleration/13081); [QSE](https://careers.twosigma.com/careers/JobDetail/New-York-City-United-States-Quantitative-Software-Engineer/13045); [QSE Fast Engineering](https://careers.twosigma.com/careers/JobDetail/New-York-City-United-States-Quantitative-Software-Engineer-Fast-Engineering/13078); [Macro Engineering](https://careers.twosigma.com/careers/JobDetail/New-York-City-United-States-Quantitative-Architect-Software-Engineer-Macro-Engineering/13077)
- Two Sigma also posts "Data Scientist – Intraday Dynamics" (execution and microstructure research), "Modeling Engineering", "AI Research Scientist" (PhD preferred, NeurIPS/ICML publications) and "Post-Training Research Scientist" roles. ML engineering roles focus on turning prototypes into production code and automated training pipelines. — [Data Scientist Intraday Dynamics](https://careers.twosigma.com/careers/JobDetail/New-York-New-York-United-States-Data-Scientist-Intraday-Dynamics/13575); [Modeling Engineering London](https://careers.twosigma.com/careers/JobDetail/London-United-Kingdom-of-Great-Britain-and-Northern-Ireland-Modeling-Engineering-London/13899); [AI Research Scientist](https://careers.twosigma.com/careers/JobDetail/New-York-New-York-United-States-AI-Research-Scientist-Campus-Full-Time/13671); [Post-Training Research Scientist](https://careers.twosigma.com/careers/JobDetail/New-York-New-York-United-States-Post-Training-Research-Scientist/14105)
- Senior architect roles at Two Sigma require 7+ years of software engineering, including financial or quant software. Entry-level software roles require a CS bachelor's degree. — [Quant Software Architect](https://careers.twosigma.com/careers/JobDetail/New-York-City-United-States-Quantitative-Software-Architect-Quantitative-Components/13082); [Software Engineer](https://careers.twosigma.com/careers/JobDetail/New-York-New-York-United-States-Software-Engineer/13694)
- Renaissance Medallion is widely reported to have averaged about 66% gross and about 39% net per year over 1988–2018. Fees are reported as 5% management and 44% performance. The fund has been closed to outside investors since 1993. These figures come from secondary or aggregator sources and journalism, not public filings. — [paperswithbacktest](https://paperswithbacktest.com/strategies/jim-simons-trading-strategy); [moneysexnerd](https://www.moneysexnerd.com/medallion-fund-closed-forever/); [brokersdb](https://brokersdb.com/learn/renaissance-technologies-medallion-fund)

### Inferences
- A generic pipeline that holds across systematic firms: **data** (sourcing, cleaning, point-in-time storage, survivorship-free universes) → **alpha research** (signal hypothesis, backtest, out-of-sample tests) → **portfolio construction** (combine signals, risk model, optimizer, constraints, cost model) → **execution** (order slicing, broker/venue routing, transaction cost analysis) → **risk** (independent limits, exposure and drawdown monitoring, stress tests) → **operations/compliance** (reconciliation, accounting, regulatory reporting, model governance). The Two Sigma role taxonomy matches this, with dedicated infrastructure and "intraday dynamics" teams.
- Renaissance's model is widely described as one collaborative, firm-wide model built by PhD scientists. Medallion's capacity is deliberately capped, so it shows that the highest-Sharpe strategies are capacity-limited and not offered to outsiders **[unverified detail]**.
- Jane Street is a proprietary market maker and ETF liquidity provider, organized around traders, quant researchers and software engineers (OCaml) **[unverified, not searched successfully]**. AQR and Man AHL are factor and trend asset managers that publish heavily. Their research libraries are the main academic-style source for the strategies below **[org structure unverified]**.
- **Mapping to a one-person shop:** the same six functions become (1) a data vendor plus a local point-in-time store, (2) a research notebook with walk-forward tests, (3) simple rules-based sizing such as inverse-volatility or equal weight, (4) broker API orders (Alpaca paper trading), (5) hard written risk rules (max position size, max drawdown kill-switch), (6) a trade log, reconciliation against the broker, and tax/wash-sale tracking. Pre-committing rules in writing replaces an independent risk team.

### Gaps
- No primary sources retrieved on how Man AHL, AQR, Renaissance or Jane Street split roles. The aqr.com fetch was blocked, and the search on Jane Street and Man AHL returned only Renaissance aggregator content.
- No firm-disclosed staffing ratios (researchers vs. engineers vs. ops).

---

## Time-series momentum / trend following: mechanism, long-run evidence, recent decay, capacity, ETF implementability

### Takeaway
Trend following has the strongest long-horizon evidence of any strategy here: 1880/1903–2016 across 67 markets, with a reported net-of-fee Sharpe of about 0.76 and strong crisis performance. Its recent decade has been weaker and lumpy: roughly flat CTA indices in 2024, a deep drawdown in H1 2025, then a rebound. A retail investor can implement it with US-listed ETFs, either across asset-class ETFs or through managed-futures ETFs.

### Cited Findings
- Hurst, Ooi and Pedersen (2017, *Journal of Portfolio Management*) test 1-, 3- and 12-month TSMOM on 67 markets in 4 asset classes, January 1880 – December 2016. — [Alpha Architect summary](https://alphaarchitect.com/2018/02/time-series-momentum-aka-trend-following-the-historical-evidence/); [AQR page](https://www.aqr.com/insights/research/journal-article/a-century-of-evidence-on-trend-following-investing)
- Net of fees and costs, the reported Sharpe is 0.76 per Alpha Architect's summary. AQR's appendix subtracts a 2% management fee and a 20% performance fee, accrued monthly with an annual high-water mark. AQR's own "conservative" forward assumption is a Sharpe of 0.4 net. A 60/40 portfolio had a net Sharpe of 0.34, versus 0.57 for 60/40 with a 20% trend allocation. — [Alpha Architect](https://alphaarchitect.com/time-series-momentum-aka-trend-following-the-historical-evidence/); [AQR PDF via trendfollowing.com](https://www.trendfollowing.com/whitepaper/Century_Evidence_Trend_Following.pdf); [ecapital.ch copy](http://www.ecapital.ch/downloads/AQR_A%20Century_of_Evidence_on_Trend-Following.pdf)
- Versions differ on the start date: the 2012/2014 working paper starts in 1903, the 2017 version in 1880. Alpha Architect also cites a Sharpe of about 1.1 for 1925–2013, which appears to be gross. — [search extract of AQR versions/Alpha Architect](https://alphaarchitect.com/time-series-momentum-aka-trend-following-the-historical-evidence/)
- Commentary notes TSMOM drawdowns of up to about 25% over extended periods. The average length of a 60/40 portfolio's 10 largest drawdowns (1880–2016) was about 15 months. — [Alpha Architect](https://alphaarchitect.com/2018/02/08/time-series-momentum-aka-trend-following-the-historical-evidence/)
- An independent dataset (Lempérière et al., "Two centuries of trend following", arXiv 2014) reports an aggregate Sharpe of 0.72. — [arXiv 1404.3274](https://arxiv.org/pdf/1404.3274)
- Moskowitz, Ooi and Pedersen (2012, *JFE* 104(2):228–250) find significant TSMOM in each of 58 liquid futures (equity index, FX, commodity, bond), January 1985 – December 2009. The diversified portfolio earns "substantial abnormal returns with little exposure to standard asset pricing factors". The canonical specification is 12-month lookback with 1-month hold. AQR updates the factor data monthly. — [SSRN](https://papers.ssrn.com/abstract=2089463); [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:104:y:2012:i:2:p:228-250); [AQR dataset](https://www.aqr.com/insights/datasets/time-series-momentum-factors-monthly)
- Recent performance: the SG CTA Index finished 2024 at about +2.4%, close to flat. — [CFM blog](https://www.cfm.com/steady-trends-the-reality-of-cta-return-dispersion/)
- 2025: the SG CTA Index fell 2.52% in Q1 2025 and was down more than 8% YTD by late May 2025. SG Trend gained +5.73% in September 2025. The Barclay CTA Index was about +3.16% and BTOP50 about +3.22% YTD as of December 2025 (provisional). — [Alternatives Watch, Jun 2025](https://www.alternativeswatch.com/2025/06/02/trend-following-hedge-funds-endure-more-pain-societe-generale-indices/); [Alternatives Watch, Sep 2025](https://www.alternativeswatch.com/2025/09/02/ctas-trend-following-hedge-funds-rebound-h1-rout-societe-generale-indices/); [The Full FX](https://thefullfx.com/ctas-end-2025-on-a-positive-note/)
- CFA Institute (2026) discusses CTA allocation by trend horizon: short-term vs. long-term trend speeds perform differently. — [CFA Institute Enterprising Investor 2026](https://rpc.cfainstitute.org/blogs/enterprising-investor/2026/decoding-cta-allocations-by-trend-horizon); see also [arXiv 2507.15876 on CTA replication](https://arxiv.org/html/2507.15876v1)

### Inferences
- **Mechanism (who pays):** behavioral underreaction then overreaction (anchoring, the disposition effect), plus hedgers and central banks who trade for non-profit reasons. Trend followers are paid for providing "crisis alpha" convexity. Trend's long-option-like profile means long flat or choppy stretches, which is the regime of the 2010s.
- **Capacity/turnover:** futures trend is high-capacity, with industry AUM in the hundreds of billions **[unverified figure]**. Turnover is moderate: monthly rebalancing of 12-month signals.
- **ETF implementation:** (a) DIY trend across asset-class ETFs (SPY, EFA, IEF/TLT, GLD, DBC, VNQ, UUP) using 12-month TSMOM or a 10-month SMA, rebalanced monthly. Long/flat is simple; going short needs margin or inverse ETFs. (b) Buy managed-futures ETFs such as DBMF, KMLM or CTA, which are US-listed **[tickers from background knowledge; performance not verified this session]**. A small ETF universe of about 7–10 markets is far less diversified than the 58–67 markets in the papers, so expect a materially lower Sharpe than 0.76.

### Gaps
- Full-year 2025 and 2026 YTD SG Trend Index returns not confirmed.
- No exact peak-to-trough drawdown table retrieved; the paper PDF fetch was blocked.
- No verified live track records for DBMF, KMLM or CTA ETFs.

---

## Cross-sectional momentum (Jegadeesh–Titman), Value and Momentum Everywhere, momentum crashes

### Takeaway
Cross-sectional stock momentum (buy past 12-1 month winners, sell losers) is one of the most robust anomalies. Value and momentum are negatively correlated across 8 markets and asset classes, so combining them helps. Momentum suffers severe crash risk in sharp rebounds after bear markets: 1932, and 2009, when losers rose 163% in three months. Volatility scaling mitigates this.

### Cited Findings
- Asness, Moskowitz and Pedersen (2013, *Journal of Finance* 68(3):929–985) find value and momentum premia in 8 markets and asset classes. The two are negatively correlated with each other both within and across asset classes. Each correlates more strongly across asset classes than passive exposures do. — [Wiley](https://onlinelibrary.wiley.com/doi/abs/10.1111/jofi.12021); [NYU PDF](https://pages.stern.nyu.edu/~lpederse/papers/ValMomEverywhere.pdf); [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2174501)
- Daniel and Moskowitz, "Momentum Crashes" (*JFE* 2016; NBER w20439, 2014): three of the 10 worst momentum months occurred in March–May 2009. The market rose 26% while the loser decile rose 163%. Crashes are partly forecastable (after bear markets, when volatility is high and markets rebound). The losers' payoff is option-like and momentum is short that option. — [NBER w20439](https://www.nber.org/system/files/working_papers/w20439/w20439.pdf); [Columbia](https://business.columbia.edu/faculty/research/momentum-crashes)
- Volatility-scaled momentum (Barroso and Santa-Clara; Daniel and Moskowitz) substantially reduces crash severity in backtests. This claim comes from secondary sources. Blog figures such as "−91.6% in 1932" and "−40% in Q2 2009" are unverified against the paper. — [quantmemo](https://quantmemo.com/writing/paper-daniel-moskowitz-momentum-crashes); [quantdecoded](https://quantdecoded.com/en/momentum-crashes-when-winners-become-losers)
- Live institutional trading data (Frazzini, Israel and Moskowitz, AQR, 1998–2016 trades): value and momentum are scalable after real trading costs. Short-term reversal is the most cost-constrained. — [Frazzini-Israel-Moskowitz PDF](https://pages.stern.nyu.edu/~afrazzin/pdf/Trading%20Cost%20of%20Asset%20Pricing%20Anomalies%20-%20Frazzini,%20Israel%20and%20Moskowitz.pdf)

### Inferences
- **Mechanism:** investor underreaction to news, slow information diffusion and herding/feedback. Momentum is mostly a behavioral premium, with a crash-risk component.
- **Retail implementation:** long-only top-decile or quintile momentum among S&P 500 or Russell 1000 stocks, rebalanced monthly (12-1 lookback), or a momentum ETF such as MTUM. A long-only version captures mainly the winner leg; much of the academic premium historically came from shorting losers **[general knowledge]**. With commission-free brokers like Alpaca, a monthly rebalance of 20–50 large caps keeps costs mostly to spreads, so it is feasible.
- Jegadeesh and Titman (1993) is the original source (3–12 month formation, ~1%/month) **[not re-verified this session]**.

### Gaps
- No verified Sharpe for a 50/50 value-momentum combination; the paper's tables weren't retrieved.
- No verified post-2010 long-short UMD (momentum factor) performance figures.

---

## Factor ETFs (value, momentum, quality, low volatility): evidence and recent decade

### Takeaway
US factor ETFs have broadly not beaten SPY over the past decade on a risk-adjusted basis, except momentum at times. Value badly lagged until a sharp 2025–2026 rebound. Cited post-2013 annualized figures: QUAL 13.3%, MTUM 14.0%, USMV 10.7% vs SPY 13.4%. That is "beta plus small tilts". Anomaly returns typically decay about 26–58% after discovery and publication.

### Cited Findings
- July 2013 – Dec 2026 annualized: QUAL 13.3%, MTUM 14.0%, USMV 10.7%, SPY 13.4%. Volatility: QUAL 17.0%, MTUM 20.7%, USMV lower. This is a secondary source with possibly inconsistent dates. — [awalyt.com](https://awalyt.com/insights/what-is-factor-investing)
- A separate source reports that over the last 10 years MTUM returned 14.46%/yr vs 15.35%/yr for the S&P 500 TR. — [portfolioslab MTUM](https://portfolioslab.com/symbol/MTUM)
- Calendar-year total returns: 2025: MTUM +22.15%, QUAL +12.65%, VLUE +32.67%. 2022: MTUM −18.27%, QUAL −20.50%, VLUE −14.17%. 2015: MTUM +8.91%, QUAL +5.45%, VLUE −3.49%. — [totalrealreturns](https://totalrealreturns.com/n/MTUM,QUAL,VLUE)
- On a price-only basis since 2013, VLUE is up about 292% vs about 376% for the S&P 500, while MTUM is up about 515%. — [Brown Technical Insights](https://www.browninsights.com/p/overtime-038)
- 2026 YTD as of 2026-09-24: VLUE +48.60%, MTUM +27.44%, QUAL +12.76%, USMV +5.43%, vs IVV +13.48%. — [dataporium](https://dataporium.tech/articles/factor-investing-in-2026-value-quality-momentum-and-low-volatility-results-so-far); see also [24/7 Wall St, Jun 2026, S&P momentum beat S&P by ~15%](https://247wallst.com/investing/2026/06/17/forget-the-plain-sp-500-the-momentum-version-captured-the-run-and-beat-it-by-15-this-year/)
- McLean and Pontiff (2016, *JF*), on 97 cross-sectional predictors: returns are 26% lower out-of-sample and 58% lower post-publication. They estimate about 32% of the drop comes from publication-informed trading, and treat the 26% as an upper bound on data mining. — [Gwern copy of paper](https://Www.Gwern.net/doc/economics/2016-mclean.pdf); [Ivey PDF](https://ivey.uwo.ca/media/3775549/pontiff.pdf)
- Jacobs and Müller (2017/JFE 2020), 241 anomalies across 39 markets: US post-publication decline of about 62% (equal-weighted) and 66% (value-weighted). There is no reliable post-publication decline in 38 international markets. Part of the US decline may be a general time trend. — [HU Berlin PDF](https://www.wiwi.hu-berlin.de/en/Professorships/bwl/finance/seminars/papers-fin-acc-res-seminars/17s/jacobs.pdf)
- Ivković and Zekhnini (March 2026 working paper): publication compresses the timeline of anomaly returns, and the effect varies widely across anomalies. — [Ivković PDF](https://ies.fsv.cuni.cz/sites/default/files/uploads/files/Ivkovich03.pdf)

### Inferences
- **Mechanisms:** *value* is risk (distress) plus behavioral overextrapolation. *Momentum* is underreaction. *Quality/profitability* is investors underpricing boring, profitable firms. *Low volatility* comes from leverage constraints (investors who can't lever buy high-beta stocks, so low-beta stocks have a higher risk-adjusted return; Frazzini and Pedersen's BAB, **[unverified this session]**).
- Factor ETFs are cheap and very high-capacity, but they are diluted tilts with high correlation to SPY. Expect tracking error rather than a large Sharpe improvement. The value rebound in 2025–2026 shows long factor droughts can end abruptly. Factor timing is unreliable for a solo trader.
- After a 26–66% decay haircut, retail backtests of published anomalies should assume at most about half the in-sample premium.

### Gaps
- No verified long-run (1963+) Fama–French factor Sharpe figures retrieved this session. The Ken French data library would be the primary source.
- Data conflicts across ETF trackers (price vs. total return, end dates); fund-provider official data is needed.

---

## Risk premia / carry and risk parity

### Takeaway
Carry predicts returns in every asset class studied: equities, bonds, commodities, FX, Treasuries, credit and options (Koijen et al. 2018). It is exposed to recession, liquidity and volatility risk. Risk parity ETFs suffered a record drawdown in 2022 (RPAR about −30% to −32% peak-to-trough) when stocks and bonds fell together.

### Cited Findings
- Koijen, Moskowitz, Pedersen and Vrugt, "Carry" (*JFE* 2018, 127(2):197–225): carry predicts returns across global equities, bonds, commodities, Treasuries, credit and options. A global carry factor earns strong average returns but is exposed to recession, liquidity and volatility risks. Carry's negative skew is not present in every asset class. — [RePEc](https://econpapers.repec.org/RePEc:eee:jfinec:v:127:y:2018:i:2:p:197-225); [LBS](https://www.london.edu/faculty-and-research/academic-research/c/carry); [BI working paper](https://www.bi.no/link/af8ef92ed3ee4896bc0cea7fc855b1ba.aspx)
- RPAR (Risk Parity ETF) was down more than 32% from its November 2021 high by late September 2022, a record drawdown. — [Bloomberg, 2022-09-28](https://www.bloomberg.com/news/articles/2022-09-28/-perfect-storm-for-risk-parity-has-etf-posting-record-32-drop)
- Per the fund's annual report: RPAR −28.45% (market) and UPAR −37.08% from Q1 to Q3 2022, then RPAR +7.92% in Q4 2022. The manager blames simultaneous tightening-driven declines and about 120% target exposure. Max drawdown is about 30.16% (Oct 20, 2022), and full-year 2022 is about −29% per portfolioslab; other sites conflict. — [SEC N-CSR FY2022](https://www.sec.gov/Archives/edgar/data/1742912/000138713123002978/rpar-ncsr_123122.htm); [portfolioslab RPAR](https://portfolioslab.com/symbol/RPAR)

### Inferences
- **Mechanism:** carry pays the investor for bearing crash risk (FX carry) and for supplying liquidity or insurance to hedgers (commodity backwardation, roll-down). With US-listed ETFs only, carry is hard to do purely: there are few FX ETFs, futures-roll commodity ETFs and bond-term ETFs. Practical proxies are dividend/shareholder-yield tilts, term premium via duration, and backwardation-aware commodity ETFs. A true multi-asset carry strategy needs futures.
- Risk parity with ETFs (e.g. inverse-volatility weights across SPY/TLT/GLD/DBC) is simple to build. 2022 shows it fails when the stock–bond correlation turns positive. Pairing it with trend overlays is the common fix **[inference]**.

### Gaps
- No exact Sharpe ratios retrieved for the carry factor.
- No post-2022 RPAR recovery figures.

---

## Short-term mean reversion (1-week/1-month reversal)

### Takeaway
Short-term reversal has a large gross premium but is the most cost-sensitive anomaly. Turnover is about 300%/month, and in AQR's live data it fails to survive trading costs at institutional size. Evidence is mixed for small, liquid, carefully executed books. It is plausible but fragile for a commission-free retail account trading liquid large caps.

### Cited Findings
- Frazzini, Israel and Moskowitz: short-term reversal is the most cost-constrained style, with turnover of about 300%/month. It is unprofitable after realized costs at their trade sizes, with US breakeven capacity of about $9B, versus far higher capacity for value and momentum. — [FIM PDF](https://pages.stern.nyu.edu/~afrazzin/pdf/Trading%20Cost%20of%20Asset%20Pricing%20Anomalies%20-%20Frazzini,%20Israel%20and%20Moskowitz.pdf); [alternate copy](http://spinup-000d1a-wp-offload-media.s3.amazonaws.com/faculty/wp-content/uploads/sites/3/2021/08/Trading-Cost-of-Asset-Pricing-Anomalies.pdf)
- Novy-Marx and Velikov: round-trip costs for typical value-weighted anomaly strategies average more than 50 bp, and much more for strategies that trade high-cost stocks. — [Novy-Marx Taxonomy PDF](https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf)
- De Groot, Huij and Zhou: reversal strategies restricted to large, liquid stocks earn 30–50 bp per week net of costs. — [SSRN](https://papers.ssrn.com/sol3/Delivery.cfm/SSRN_ID1894614_code340546.pdf?abstractid=1605049&mirid=1); [EFMA 2011](https://www.efmaefm.org/0efmameetings/efma%20annual%20meetings/2011-Braga/papers/0259.pdf)
- Graziani (2024, "Time Series Reversal: A Payment Cycle Friction"): aggregate reversal is robust to transaction costs and concentrates in liquid, high-priced stocks. Both retail and institutional flows contribute. — [AFA](https://afajof.org/management/viewp.php?n=133448)

### Inferences
- **Mechanism:** reversal pays the liquidity provider. Investors who demand immediacy (forced sellers, overreacting retail flow) pay the reverser to take the other side. Today that role is mostly filled by market makers and HFT, which compresses the edge.
- For an Alpaca paper/live account: weekly reversal on S&P 100/500 names is implementable at zero commission. Spreads, slippage and short-term capital-gains taxes dominate, so model at least 5–10 bp per side and test out-of-sample.

### Gaps
- No direct retail-cost study found; retail-specific claims came only from low-authority blogs (excluded).

---

## Which strategies survive after costs for small accounts, and which are infeasible?

### Takeaway
Feasible for one person with US ETFs/stocks: monthly or weekly trend/TSMOM on asset-class ETFs, long-only cross-sectional momentum, factor-ETF tilts, risk parity or inverse-volatility allocation, and possibly liquid-stock short-term reversal. Not feasible: HFT, market making and large-scale stat-arb. They depend on latency, colocation, rebates and infrastructure, as the Medallion and Jane Street models show, and their highest-Sharpe versions are capacity-capped and closed.

### Cited Findings
- Value and momentum remain profitable after real-world institutional costs, while reversal is the most cost-constrained. — [FIM PDF](https://pages.stern.nyu.edu/~afrazzin/pdf/Trading%20Cost%20of%20Asset%20Pricing%20Anomalies%20-%20Frazzini,%20Israel%20and%20Moskowitz.pdf)
- Medallion, the archetype of short-horizon stat-arb, is reportedly closed to outsiders since 1993 and capacity-limited, with reported gross returns of about 66%/yr (1988–2018). — [moneysexnerd](https://www.moneysexnerd.com/medallion-fund-closed-forever/)
- Two Sigma maintains dedicated "Fast Engineering" and "Intraday Dynamics" teams, a sign of the infrastructure needed for short-horizon trading. — [QSE Fast Engineering](https://careers.twosigma.com/careers/JobDetail/New-York-City-United-States-Quantitative-Software-Engineer-Fast-Engineering/13078); [Intraday Dynamics](https://careers.twosigma.com/careers/JobDetail/New-York-New-York-United-States-Data-Scientist-Intraday-Dynamics/13575)

### Inferences
- A small account's structural advantages are no capacity constraints, the ability to trade small or mid caps and to rebalance cheaply, and no career risk from tracking error. Its disadvantages are data quality (point-in-time, survivorship), no futures (no true trend or carry across 50+ markets unless the account has futures permissions), taxes, and behavioral discipline.
- Realistic expectation: a diversified ETF trend/momentum book with a Sharpe of about 0.4–0.6. That is in line with AQR's own conservative 0.4 forward assumption and haircut by McLean–Pontiff decay.

### Gaps
- No primary studies quantifying retail-account costs on Alpaca specifically (e.g. payment-for-order-flow effects on fills).

---

## Simple implementable systems: Faber GTAA / 10-month SMA, Antonacci dual momentum, risk-parity ETF portfolios — out-of-sample results

### Takeaway
Out-of-sample evidence for these simple systems is mixed-to-modest. They tend to reduce drawdowns relative to buy-and-hold, but they mostly regress toward median performance out-of-sample. GEM's specific parameters show no statistically "special" edge vs. nearby variants. Live funds suffered from execution slippage. Risk-parity ETFs had a record drawdown in 2022.

### Cited Findings
- Faber's "A Quantitative Approach to Tactical Asset Allocation" (SSRN 962461): a 10-month SMA timing rule on 5 asset classes. Faber later revisited it with 1972–2005 as in-sample plus about 11 years out-of-sample, extended to foreign stocks, bonds, REITs and commodities. — [ETF.com Swedroe](https://www.etf.com/sections/index-investor-corner/swedroe-why-financial-trends-persist); [SSRN copy via Scribd](https://www.scribd.com/doc/116881446/SSRN-id962461)
- An independent rerun on Jan 2006 – Mar 2025 kept the same 5 assets and monthly rebalancing but used a 200-day SMA. Results are reported in the post, but I couldn't retrieve the numbers. — [Concretum Group Substack](https://concretumgroup.substack.com/p/global-tactical-asset-allocation)
- In 2011 the five-fund GTAA model returned +2.49% while the live GTAA ETF lost 7.29%. The gap was attributed to month-end execution difficulty. — [Canadian Couch Potato, 2013](https://canadiancouchpotato.com/2013/12/30/the-failed-promise-of-market-timing/)
- CXO Advisory warns that data-snooping bias from choosing the 10-month SMA may be material for US stocks. — [CXO Advisory](https://www.cxoadvisory.com/technical-trading/long-term-outperformance-from-trends-defined-by-moving-averages)
- Antonacci GEM, tested out-of-sample by ReSolve (2019) on 1950–1973 and 2012–2018: attractive absolute and risk-adjusted performance in- and out-of-sample. But the original spec's wealth path is well within the distribution of parameter variants, and equal Sharpe ratios can't be rejected. Performance regressed to the median out-of-sample. — [Advisor Perspectives, 2019](https://files.advisorperspectives.com/articles/2019/05/06/global-equity-momentum-a-craftsmans-perspective); [Adam Butler thread](https://threadreaderapp.com/thread/1110908075333038081.html)
- Alpha Architect compared Robust Asset Allocation with Dual Momentum (2015). — [Alpha Architect](https://alphaarchitect.com/2015/02/asset-allocation-horserace-robust-asset-allocation-raa-vs-dual-momentum/)
- A risk-parity ETF (RPAR) lost about 30–32% peak-to-trough in 2022. — [Bloomberg](https://www.bloomberg.com/news/articles/2022-09-28/-perfect-storm-for-risk-parity-has-etf-posting-record-32-drop); [SEC N-CSR](https://www.sec.gov/Archives/edgar/data/1742912/000138713123002978/rpar-ncsr_123122.htm)

### Inferences
- For paper trading on Alpaca, implement these as monthly-rebalanced ETF rules. Use parameter ensembles (e.g. averaging 3/6/9/12-month lookbacks or 6–12 month SMAs) rather than a single "optimal" parameter. That directly addresses the ReSolve and CXO overfitting critiques. Avoid trading exactly at month-end close to reduce crowding and slippage.
- GEM's switching into bonds was hurt in 2022 because bonds fell with stocks **[inference; not verified with data]**.

### Gaps
- No verified post-2014 live or out-of-sample CAGR or max-drawdown numbers for GEM or Faber GTAA through 2026.
- Concretum's 2006–2025 GTAA numbers not retrieved (fetch blocked).
