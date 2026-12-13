# Singapore Tax, Cost and Regulatory Considerations for a Systematic US-Equity Trader (and Future Manager of Others' Money)

> Research method note (Dec 2026): direct page fetches to iras.gov.sg, mas.gov.sg and irs.gov were blocked by this session's network policy, so findings below come from search-result extracts of those official pages plus law-firm, broker and commercial sources. Each claim is cited; items that could not be confirmed against primary text are flagged. This is informational only, not legal or tax advice.

## 1. Singapore income tax: when do trading gains become taxable income?

### Takeaway
Singapore has no capital gains tax, but IRAS taxes gains that arise from "trading" as income, judged on a holistic "badges of trade" test with no numeric safe harbour for individuals. A high-frequency systematic strategy that buys and sells repeatedly over short holding periods scores badly on the key badges (frequency, holding period, intention to profit from resale), so it carries a real risk of being characterised as a trade; an IRAS advance ruling is the only way to get certainty.

### Cited Findings
- IRAS individual guidance: gains from sale of property, shares and financial instruments are generally not taxable, but gains from "trading" may be taxable — [IRAS: Gains from sale of property, shares and financial instruments](https://iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/what-is-taxable-what-is-not/gains-from-sale-of-property-shares-and-financial-instruments)
- IRAS applies the "widely accepted 'Badges of Trade' yardstick", with factors "considered in totality", to decide whether gains are income in nature — [IRAS: Property sales: How IRAS gauges taxability of gains](https://iras.gov.sg/news-events/newsroom/property-sales-how-iras-gauges-taxability-of-gains)
- The IRAS individual page reportedly lists factors written mainly with property in mind: frequency of transactions, reasons for buying and selling (intention), financial means to hold long-term (financing), and holding period; no single factor is conclusive — [Private.law wiki summary](https://wiki.private.law/en/singapore-capital-gains-vs-trading); other commentators enumerate ~8 case-law factors (e.g., subject matter, supplementary work/organisation, circumstances of realisation, motive) — [Longbridge Academy](https://longbridge.com/en/academy/personal-finance/blog/iras-trading-income-when-is-it-taxable-100307) (secondary)
- IRAS material for companies: "a high frequency of similar transactions is more indicative of trading than an isolated transaction"; shorter holding periods point toward trading — [IRAS YA2022 corporate tax webinar slides](https://www.iras.gov.sg/media/docs/default-source/uploadedfiles/pdf/companies'-corporate-income-tax-obligations-for-year-of-assessment-2022-webinar.pdf?sfvrsn=6342a185_16)
- There is no statutory or IRAS numeric threshold (e.g., number of trades) for individuals; figures like ">50 trades/month" circulating online are not IRAS figures — [Private.law wiki](https://wiki.private.law/en/singapore-capital-gains-vs-trading); [Skrumble (crypto blog, unreliable figure)](https://skrumble.com/learn/singapore-crypto-tax/)
- Companies (not individuals) have a safe harbour under s13W: gains on disposal of ordinary shares are not taxed if the company held ≥20% for ≥24 months; scheme extended to 31 Dec 2027 — [IRAS e-Tax Guide: Certainty of non-taxation of companies' gains on disposal of equity investments](https://www.iras.gov.sg/irashome/uploadedFiles/IRASHome/e-Tax_Guides/etaxguide_Certainty%20of%20Non-taxation%20of%20Companies%20Gain%20on%20Disposal%20of%20Equity%20Investments%20(3rd%20Edition).pdf) (irrelevant to a portfolio trader holding <20%)
- Individuals (as well as companies, sole-props, partnerships) can apply for an IRAS advance ruling on whether gains are taxable — [IRAS: About Income Tax Advance Ruling](https://www.iras.gov.sg/irashome/Businesses/Companies/Working-out-Corporate-Income-Taxes/Specific-topics/Advance-ruling-system-for-income-tax/About-Income-Tax-Advance-Ruling/)
- IRAS publishes advance-ruling summaries where share disposals were held capital after weighing intention at acquisition, frequency of similar transactions and circumstances of sale — [IRAS Advance Ruling Summary No. 13/2023](https://www.iras.gov.sg/media/docs/default-source/uploadedfiles/pdf/advance-ruling-summary-no-13-2023.pdf)
- Foreign-sourced income (incl. foreign dividends) received in Singapore by resident individuals is exempt (s13(7A)/(8)-type exemption for individuals since 1 Jan 2004), except when received through a Singapore partnership — [IRAS: Dividends (individuals)](https://www.iras.gov.sg/taxes/individual-income-tax/basics-of-individual-income-tax/what-is-taxable-what-is-not/dividends); [IRAS e-Tax Guide: Tax exemption for foreign-sourced income](https://www.iras.gov.sg/media/docs/default-source/e-tax/tax-exemption-for-foreign-sourced-income285e5d43d6af4001b3ce35da1e9005b5.pdf)
- The 2024 s10L regime taxing gains from sale of foreign assets applies to entities of relevant groups, not individuals — [IRAS e-Tax Guide: Tax treatment of gains or losses from the sale of foreign assets](https://www.iras.gov.sg/media/docs/default-source/e-tax/tax-treatment-of-gains-or-losses-from-the-sale-of-foreign-assets.pdf)

### Inferences
- A systematic strategy is almost by definition "organised" and profit-on-resale driven. Short-horizon (days/weeks) high-turnover strategies look much more like a trade than a monthly-rebalanced trend/factor strategy holding positions for months. Lower turnover, own-capital funding (no margin borrowing), and keeping a full-time unrelated job all help the "investment" characterisation; none guarantees it.
- If characterised as trading: net gains taxed at progressive personal rates (top marginal rate 24% from YA2024 — not re-verified in this session), but losses and expenses (data, software, IB fees, possibly interest) become deductible. Taxpayers cannot pick and choose — consistent treatment across years matters.
- Even if trading gains are taxable, US dividends (foreign-sourced) received by an individual remain exempt in Singapore, so the 30% US withholding is the final cost on dividends.
- Keeping a separate "investment" account (long-hold ETFs) from the "systematic trading" account may help demonstrate different intentions per pool, though IRAS may still look at the whole picture.

### Gaps
- Could not read the current verbatim IRAS badges-of-trade list for individuals (site blocked); verify on IRAS directly.
- No IRAS guidance or published ruling found specifically on algorithmic/systematic retail trading by individuals.
- Current top personal income tax rate and whether IRAS has issued any 2025–2026 guidance on retail day trading not confirmed.

## 2. US taxes for a Singapore resident non-resident alien (NRA)

### Takeaway
As an NRA trading for his own account, capital gains on US stocks/ETFs are generally not US-taxed (trading safe harbour; <183 days presence), but dividends suffer 30% final withholding because there is no US–Singapore income tax treaty, and US-situs assets (US-domiciled stocks and ETFs) above US$60,000 are exposed to US estate tax at up to 40%. Ireland-domiciled UCITS ETFs cut dividend leakage to ~15% (at fund level) and are generally not US-situs.

### Cited Findings
- NRA capital gains: generally not taxed unless present in the US ≥183 days in the tax year; if so, flat 30% on net US-source gains — [IRS: Withholding on other kinds of US-source income paid to NRAs](https://www.irs.gov/individuals/international-taxpayers/federal-income-tax-withholding-and-reporting-on-other-kinds-of-us-source-income-paid-to-nonresident-aliens); [IRS: FDAP income](https://www.irs.gov/individuals/international-taxpayers/fixed-determinable-annual-or-periodical-fdap-income)
- Trading safe harbour: trading in stocks or securities for the taxpayer's own account — personally or through a broker/agent, US-resident or not — is not a US trade or business (IRC §864(b)(2)(A)(ii)); unavailable to dealers — [26 CFR 1.864-2 (eCFR)](https://www.ecfr.gov/current/title-26/chapter-I/subchapter-A/part-1/subject-group-ECFRd2739a01a488679/section-1.864-2); [Cornell LII 1.864-2](https://www.law.cornell.edu/cfr/text/26/1.864-2); [26 USC 864 (govinfo)](https://www.govinfo.gov/link/uscode/26/864)
- W-8BEN: certifies foreign status; the form instructions include the 183-day presence consideration; without it brokers may apply backup withholding — [IRS Instructions for Form W-8BEN](https://www.irs.gov/instructions/iw8ben); (claim of 30% withholding on gross proceeds without W-8BEN is from secondary source [Sprintax](https://blog.sprintax.com/capital-gains-tax-nonresident-aliens/))
- Dividends: Singapore has no income tax treaty with the US → 30% statutory withholding on US dividends to Singapore residents, not recoverable — [Syfe (2026)](https://www.syfe.com/magazine/us-withholding-tax-dividends-singapore-investor-guide/); [Paasa](https://paasa.com/blog/us-dividend-withholding-tax-singapore) (broker/fintech sources, consistent)
- Irish UCITS ETFs: as Irish treaty residents receive US dividends at 15% (US–Ireland treaty); Ireland levies no withholding on distributions to non-Irish investors; accumulating classes still suffer the 15% inside the fund — [Syfe: UCITS ETFs](https://www.syfe.com/magazine/ucits-etf-singapore/); [Paasa: UCITS for Singapore investors](https://paasa.com/blog/ucits-for-singapore-investors)
- Estate tax: NRA estates must file Form 706-NA if US-situs assets (plus certain gifts) exceed US$60,000; threshold not inflation-indexed; due 9 months after death (extension via Form 4768); no portability election — [IRS: Estate tax for nonresidents not citizens](https://irs.gov/businesses/small-businesses-self-employed/estate-tax-for-nonresidents-not-citizens-of-the-united-states); [IRS: Some nonresidents with US assets must file estate tax returns](https://irs.gov/individuals/international-taxpayers/some-nonresidents-with-u-s-assets-must-file-estate-tax-returns); [Instructions for Form 706-NA (09/2025)](https://www.irs.gov/instructions/i706na)
- Unified credit for NRAs is US$13,000 (IRC §2102(b)), effectively sheltering ~US$60,000; rates follow the general schedule, 18%–40% — [26 USC 2101 (govinfo)](https://www.govinfo.gov/link/uscode/26/2101); [ThinkAdvisor Tax Facts](https://thinkadvisor.com/tax-facts/2024/03/13/964-may-a-nonresident-aliens-estate-claim-an-estate-tax-exemption-upon-the-death-of-the-nonresident-alien); [The Tax Adviser (2023)](https://www.thetaxadviser.com/issues/2023/may/us-estate-tax-not-just-for-us-citizens/)
- Stock of a domestic (US) corporation is US-situs regardless of where certificates/broker are held; US-domiciled ETFs organised as corporations are treated as US stock — [IRS SOI: NRA estate tax terms & concepts](https://www.irs.gov/node/7753); [Taxes for Expats](https://www.taxesforexpats.com/articles/non-us-citizens/nonresident-alien-estate-tax-exemption-us-situs-assets.html)
- Irish-domiciled funds are reported to carry no US estate tax exposure — [Syfe](https://www.syfe.com/magazine/ucits-etf-singapore/) (secondary); legal form / look-through issues for trust-form funds noted by [FindLaw](https://corporate.findlaw.com/law-library/estates-involving-foreign-nationals-present-challenges.html)
- There is no US–Singapore estate tax treaty — not found in a primary source this session (widely stated in practice; verify).

### Inferences
- For a US-stock systematic trader, the US estate tax is the largest tail risk: a S$500k account in US stocks/ETFs could face roughly US$100k+ estate tax on death (illustrative, not computed from rate tables). Mitigations used in practice: Irish UCITS ETFs for long-term core holdings; holding via a non-US company (raises Singapore/US corporate and CFC-style considerations, and US anti-abuse look-through risk — needs a professional); term life insurance sized to the exposure.
- For a short-term systematic strategy, dividend withholding matters less (few ex-dates held) than for buy-and-hold; but US-listed leveraged/sector ETFs used in the repo (e.g., XLK etc.) are US-situs at all times while held.
- UCITS ETFs are often unavailable or illiquid for short-horizon signals (LSE listing, wider spreads, GBP/USD lines) and US-listed leveraged ETFs have no UCITS equivalent in many cases — strategy-dependent trade-off.
- PFIC rules are irrelevant to non-US persons; the trading safe harbour does not cover a "dealer".

### Gaps
- Current Pub 515/519 editions not read directly; §871(m) dividend-equivalent withholding on derivatives (options/swaps on US equities) not researched.
- Primary confirmation that no US–Singapore estate tax treaty exists not retrieved.

## 3. FX and cost considerations for SGD-based investors

### Takeaway
Converting SGD to USD at Interactive Brokers via a manual spot FX order costs ~0.2 bp (US$2 minimum), which is negligible versus bank/retail broker spreads; auto-conversion is materially more expensive (listed at 3 bp on some IBKR SG pages). Holding USD cash in the account avoids repeated conversion but creates SGD/USD currency exposure on the whole book.

### Cited Findings
- IBKR spot FX commission: 0.20 bp of trade value (lowest-volume tier ≤US$1bn/month), with US$2 per-order minimum — [IBKR Singapore: Commissions Spot Currencies](https://www.interactivebrokers.com.sg/en/pricing/commissions-spot-currencies.php); [Investing in the Web IBKR SG review](https://investingintheweb.com/reviews/interactive-brokers-singapore-review/)
- IBKR SG "GlobalTrader"/"IMPACT" pages list FX auto-conversion at 3 bp of trade value — [IBKR SG GlobalTrader pricing](https://www.interactivebrokers.com.sg/en/trading/globaltrader/pricing.php); [IBKR SG IMPACT pricing](https://www.interactivebrokers.com.sg/en/trading/impact/pricing.php)

### Inferences
- Practical rule: convert in larger lumps via IDEALPRO (e.g., ≥US$10k so the US$2 minimum ≈ 2 bp or less), then trade in USD; disable auto-conversion.
- Gains/losses on FX itself: for an individual investor these follow the same capital/revenue logic as the securities; for a trader, FX differences on trading capital may become part of taxable trading income.
- For a future fund: base-currency choice (USD vs SGD share class) and hedging cost (SGD/USD forward points reflect the interest differential) become a product design issue.

### Gaps
- Typical Singapore bank / Multi-currency account (e.g., Wise, YouTrip) SGD-USD spreads not researched; IBKR spread (beyond commission) and interest on USD cash/margin not covered.

## 4. MAS regulation: own money vs. other people's money

### Takeaway
Trading one's own money needs no MAS licence. Managing money for anyone else (friends included) is "fund management" under the SFA and needs a Capital Markets Services (CMS) licence or an exemption; the light-touch Registered FMC (RFMC) route was abolished on 1 Aug 2024, so the minimal path for a real third-party fund is now an Accredited/Institutional-investor LFMC (base capital S$250k) — or appointing an existing licensed manager/platform — usually with a VCC as fund vehicle. Publishing trade signals/advice also risks the Financial Advisers Act.

### Cited Findings
**Licensing of fund management**
- RFMC regime repealed 1 August 2024; existing RFMCs had to apply for a CMS licence as A/I LFMC (Form 1AR) or be deemed to cease fund management — [Allen & Gledhill (Apr 2024)](https://www.allenandgledhill.com/sg/perspectives/articles/27787/sgkh-mas-issues-response-to-feedback-from-consultation-on-repeal-of-regulatory-regime-for-registered-fund-management-companies); [Rajah & Tann: MAS targets to repeal RFMC](https://www.singaporelawwatch.sg/Portals/0/Commentaries/RajahTann/2404-01_MAS%20Targets%20to%20Repeal%20RFMC.pdf); [MAS consultation (Nov 2023)](https://www.mas.gov.sg/news/media-releases/2023/mas-consults-on-streamlined-regulatory-framework-for-fund-managers)
- MAS FAQs on Licensing of Fund Management Companies last revised 31 July 2026; Guidelines on Licensing and Conduct of Business for FMCs (SFA 04-G05) last revised 3 Sep 2025; an LFMC compliance toolkit dated May 2026 exists — [MAS FAQs](https://www.mas.gov.sg/regulation/faqs/faqs-on-the-licensing-and-registration-of-fund-management-companies); [MAS LFMC compliance toolkit (May 2026)](https://www.mas.gov.sg/-/media/mas-media-library/regulation/guidance/cmi/compliance-toolkits-for-fund-management-companies/sfa-compliance-toolkit-lfmcs29-may-2026-clean.pdf); [Waystone](https://compliance.waystone.com/mas-issues-revised-guidelines-on-licensing-registration-and-conduct-of-business-for-fund-management-companies)
- Base capital: A/I LFMC S$250,000; Retail LFMC S$500,000 (non-CIS retail mandates) or S$1,000,000 (retail CIS), per SFA 04-G05; base capital must be held at all times and financial resources ≥120% of total risk requirement — [variablecapitalcompaniesact.com (Oct 2026)](https://variablecapitalcompaniesact.com/2026/10/13/fund-management-licence-singapore/); [GSS Legal](https://www.gss-legal.com/insights/what-mas-looks-for-in-a-licensed-fund-manager-fit-and-proper-aum-and-capital/); [Raffles Corporate Services](https://rafflescorporateservices.com/mas-licensed-fund-management-company-lfmc-complete-2026-guide/) (commercial sources; verify against SFA 04-G05)
- Revised Single Family Office licensing exemption framework commenced 15 June 2026 (SFO must be Singapore-incorporated and manage only for specified family members) — [Rajah & Tann](https://www.rajahtannasia.com/viewpoints/revised-licensing-exemption-framework-for-single-family-offices-commences-from-15-june-2026/); [CMS](https://cms.law/en/sgp/legal-updates/mas-finalises-licensing-exemption-framework-for-single-family-offices)
- Remaining exemptions after RFMC repeal reportedly include related-corporation management, the SFO class exemption, and an exemption for individuals managing for close relatives; a friend's money "however small" is outside these — [variablecapitalcompaniesact.com (Oct 2026)](https://variablecapitalcompaniesact.com/2026/10/17/fund-management-exemption-singapore/) (single secondary source — verify against Second Schedule of the SF(LCB) Regulations: [SSO](https://sso.agc.gov.sg/SL/SFA2001-RG10?ProvIds=Sc2-))

**Pooling and offering (collective investment schemes)**
- Since 2017 amendments, a CIS no longer requires both pooling and external management concurrently; key test is that participants lack day-to-day control and property is managed as a whole (SFA s235/definitions); the operator needs a licence/exemption, and units must be authorised/recognised with a prospectus unless an exemption applies (private placement, small offers, restricted schemes for accredited investors) — [WongPartnership LegisWatch](https://www.wongpartnership.com/upload/medias/KnowledgeInsight/document/9003/LegisWatch-Changestoinvestmentmanagementlaw_whatsnewwhatsnotandwhatmightcauseyoutoendupinaknot.pdf); [singaporefunds.sg](https://singaporefunds.sg/singapore-fund-structures/?section=offering-collective-investment-schemes)

**Accredited investors (AI)**
- Individual AI: net personal assets > S$2m (primary residence counted at most S$1m net), or net financial assets > S$1m, or income ≥ S$300k in the preceding 12 months; AI status is opt-in and can be withdrawn — [IBKR: Becoming an AI in Singapore](https://www.interactivebrokers.com/support/faq/content/becoming-accredited-investor-singapore-1112354906); [DBS AI regime](https://dbs.com.sg/personal/accreditedinvestor/default.page); [Bird & Bird: changes to the AI regime](https://www.twobirds.com/-/media/pdfs/singapore/changes-to-the-accredited-investor-regime-in-singapore-mwkc.pdf)

**Advice, signals and newsletters (Financial Advisers Act)**
- Issuing or promulgating analyses or reports on investment products is a financial advisory service; FAR reg. 27(1)(d) exempts a Singapore-resident person advising/issuing analyses or reports to not more than 30 accredited investors on any occasion (exempt under FAA s23(1)(f)), subject to lodging a notice of commencement (reg. 37(2)) — [MAS FAA FAQs (2017)](https://www.mas.gov.sg/-/media/mas/regulations-and-financial-stability/regulations-guidance-and-licensing/financial-advisers/faq/faa_faqs_4apr2017.pdf); [Financial Advisers Regulations (SSO)](https://sso.agc.gov.sg/SL/FAA2001-RG2?DocDate=20240731&ValidDate=20181210&ViewType=Pdf&_=20240731181515) (dated; check for later amendments)

**Minimal path to a real small fund**
- A VCC cannot be self-managed; it must appoint a MAS-regulated "permissible fund manager" (typically a CMS-licensed LFMC); needs ≥1 Singapore-resident director, Singapore company secretary, fund administrator, and annual audit (no audit exemption) — [Bolster Group](https://www.bolster-group.com/insights/singapore-vcc-setup-cost-compliance-2026); [vccsingapore.com](https://vccsingapore.com/how-to-set-up-a-hedge-fund-in-singapore/)
- Indicative cost of a lean VCC with one sub-fund ~S$50k–125k set-up (legal, structuring, incorporation) excluding ongoing audit/admin/substance — [AAMA](https://aama.io/blog/how-to-set-up-a-vcc-singapore) (vendor estimate)
- Fund tax incentive s13O reportedly needs ≥S$5m designated investments and ≥2 Singapore-based investment professionals; s13U typically S$50m — [vccsingapore.com hedge funds](https://vccsingapore.com/hedge-funds/) (secondary; verify with MAS/IRAS)

### Inferences
- Ladder of options, from least to most regulated:
  1. Own money only — no licence; tax question (Section 1) is the main issue.
  2. Close relatives' money — possibly within an individual exemption (unverified); friends' money is not.
  3. Publishing research/signals publicly or for a fee — FAA exposure unless within an exemption (≤30 AIs) or a recognised "newspaper/publication" type exemption (not verified this session); "automated signals" sold to retail likely need a licence. Avoid personalised recommendations.
  4. Managing friends'/clients' money via a sub-advisory or "fund platform" arrangement where an existing LFMC holds the licence and the newcomer is a representative — often the cheapest real-world path (not researched in depth).
  5. Own A/I LFMC (S$250k base capital, fit-and-proper CEO/directors, compliance/AML, risk management, independent custody/valuation/audit), with a VCC or other fund for accredited/institutional investors only, offered under a restricted-scheme/private-placement exemption.
  6. Retail LFMC (S$0.5–1m base capital, authorised CIS, prospectus) — unrealistic for a small start-up.
- Marketing: offering units to the public without prospectus/authorisation is prohibited; reliance on restricted-scheme or private-placement exemptions constrains advertising (detailed advertising rules not confirmed this session).
- Tax at fund level: without s13O/s13U, a Singapore fund's trading gains could be taxable; incentive thresholds make tiny funds tax-inefficient.

### Gaps
- MAS FAQ text, SFA 04-G05 competency requirements (e.g., CEO experience years, minimum number of directors/relevant professionals), and current LFMC application fees/timeline not read directly.
- Exact wording of the "close relatives" individual exemption and any de minimis exemptions under the Second Schedule not confirmed.
- FAA exemptions for publishers/newspapers and the treatment of automated trading signals or copy-trading not confirmed.
- Advertising restrictions for restricted schemes (SFA s305 conditions) not retrieved.

## 5. MAS/SGX retail rules on complex products (SIPs, CKA/CAR) for leveraged ETFs, options, futures

### Takeaway
Retail investors must pass MAS's Specified Investment Product (SIP) safeguards — currently the CAR for listed SIPs and CKA for unlisted SIPs — before brokers let them trade products such as leveraged/inverse ETFs, options, futures and warrants. MAS confirmed on 15 May 2026 that CKA and CAR will be merged into a single CKA for all "complex products", with implementation via legislative amendments still to be published; existing passes carry over.

### Cited Findings
- Since 2012, MAS safeguards apply to retail SIP transactions; listed SIPs assessed via Customer Account Review (CAR), unlisted via Customer Knowledge Assessment (CKA); examples of SIPs include structured notes, ETFs/ETNs with derivatives, warrants, options, futures — [MAS consultation on complex product regime](https://www.mas.gov.sg/-/media/MAS/News-and-Publications/Consultation-Paper---Proposed-Changes-to-the-Complex-Product-Regime.pdf); [Phillip Nova CKA & CAR](https://www.phillipnova.com.sg/cka-car/)
- Leveraged and inverse ETFs are treated as SIPs/complex products requiring CAR/CKA — [The Kopi Notes (2026)](https://thekopinotes.com/glossary/leveraged-inverse-etf-singapore/) (secondary blog)
- Nov 2023 MAS response on changes to the complex products regime — [MAS response (3 Nov 2023)](https://www.mas.gov.sg/-/media/mas/news-and-publications/press-releases/response-to-feedback-received-on-proposed-changes-to-the-complex-products-regime-3-nov-2023.pdf)
- 2025 consultation (closed 1 Sep 2025) on PHS and complex products framework — [Rajah & Tann](https://www.rajahtannasia.com/viewpoints/mas-seeks-feedback-on-enhancements-to-product-highlights-sheet-requirements-and-complex-products-framework-ends-1-sept-2025/)
- MAS response 15 May 2026: CKA and CAR combined into single CKA for all complex products; proposed Product Knowledge Assessment dropped; CKA removed for advised transactions but kept for execution-only; legislative amendments and transition period (previously proposed 6 months) to be consulted separately; clients who passed CKA/CAR deemed to pass new CKA — [Baker McKenzie (May 2026)](https://www.bakermckenzie.com/en/insight/publications/2026/05/singapore-mas-feedback-response-and-complex-product-framework); [Allen & Gledhill](https://www.allenandgledhill.com/sg/perspectives/articles/33039/sgkh-mas-responds-to-feedback-on-proposed-enhancements-to-product-highlights-sheet-requirements-and-complex-products-framework); [MAS response paper](https://www.mas.gov.sg/-/media/phs-and-complex-prdts-response/response-to-feedback-received-on-enhancements-to-phs-requirements-and-the-complex-products-framework.pdf)

### Inferences
- A trader using US-listed leveraged ETFs (TQQQ, SOXL etc.), options or futures through IBKR Singapore will need to pass CAR/CKA (typically via relevant qualifications, prior trading experience, or an online education module) or be treated as an AI. As an execution-only user, the CKA will remain under the new regime.
- These rules bind the broker, not the investor, and do not change tax treatment; but for a future fund, the CKA/CAR concept reappears in suitability obligations for retail-facing products.

### Gaps
- Effective date of the merged CKA regime unknown as of Dec 2026 (no implementing legislation found).
- Precise CAR/CKA passing criteria (e.g., number of trades in past 3 years, education) not confirmed from MAS notice SFA 04-N12.
