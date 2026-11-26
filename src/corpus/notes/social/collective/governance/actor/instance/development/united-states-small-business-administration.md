---
tags: [note, social, actor, sme-support, public-agency, industrial-policy, usa]
---

# United States Small Business Administration (SBA)

Tags: Observatorio
ID: PRO-1376
L: 49

> The **Small Business Administration (SBA)** is the U.S. federal agency created by the Small Business Act of 1953 to “aid, counsel, assist and protect the interests of small business concerns,” preserve free competitive enterprise and strengthen the national economy. It is the canonical SME agency: it mostly **guarantees** loans made by private lenders rather than lending directly, and it adds procurement set-asides, counseling, surety-bond guarantees and innovation awards.

## Mandate and instruments

| Instrument | What it does | Mechanism-design role |
| --- | --- | --- |
| **7(a) loan guarantee** | Guarantees 75–85% of a loan made by a private lender; maximum loan $5 million, maximum guarantee $3.75 million. | Delegated screening: the lender originates and services, the SBA absorbs part of the loss. |
| **504 loan** | Long-term fixed-asset finance through Certified Development Companies, with a bank and borrower equity. | Risk-sharing for collateral-heavy investment. |
| **Microloans** | Small loans through intermediary lenders. | Delegated screening at the small end. |
| **Disaster loans** | Direct loans and advances after declared disasters. | Emergency liquidity; high verification and fraud risk. |
| **SBIR/STTR** | Competitive, phase-gated R&D awards; STTR requires a research-institution partner. | Prizes and contracts: selection, milestone funding and commercialisation. |
| **Procurement set-asides** | 8(a), HUBZone, WOSB and SDVOSB preferences, plus government-wide small-business contracting goals. | Demand-side preference; eligibility certification. |
| **Counseling** | Small Business Development Centers, SCORE and Women's Business Centers. | Information and technical assistance; low-powered relative to credit. |
| **Surety bond guarantee** | Guarantees surety bonds for small contractors. | Risk-sharing for bonding access. |
| **PPP/EIDL** | Pandemic-era forgivable or guaranteed loans and direct Economic Injury Disaster Loans. | Emergency credit; speed versus verification. |

> The SBA's direct lending is limited. The core instrument is a **guarantee**: the private lender originates and services the loan, and the SBA absorbs a share of the loss. That is a mechanism choice before it is a subsidy: it uses the lender's local information, but it transfers part of the credit risk to the public.

## The mechanism

> The chain is Congress (principal) → SBA (agent) → lenders and Certified Development Companies (agents) → small firms (agents). The SBA's core design choice is **delegated screening**. The private lender knows the local firm and its cash flow; the SBA knows the program rules and bears part of the loss. The credit-elsewhere test and the creditworthiness standard are the formal screens, and the lender certifies them. The SBA's oversight is the enforcement layer.

> The logic is sound: use lenders' information and infrastructure, lower the lender's expected loss, and reach firms that lack collateral or a credit history. The vulnerability is equally clear: the same delegation that uses lender information weakens the lender's incentive to say no. A guarantee is a risk-sharing contract, and its coverage, pricing, covenants and monitoring decide whether it reaches viable constrained firms or subsidises non-viable ones.

## A mechanism-design critical view

| Issue | Mechanism-design diagnosis | Where it shows |
| --- | --- | --- |
| **Non-viable firm support** | The guarantee lowers the lender's loss, not the firm's binding constraint; survival is counted as success. | Recurrent recapitalisation; sub-scale firms; the [Non-Viable Firm Support](/corpus/notes/social/representation/collective-action-antipatterns.html#antipattern/non-viable-firm-support) antipattern. |
| **Adverse selection** | Firms and lenders know more about viability than the SBA; guarantees attract risks the market rejected. | High-default lenders; concentrated franchisee defaults; OIG findings on high-risk lenders. |
| **Lender moral hazard** | A partial guarantee reduces the lender's incentive to screen and monitor; transaction-based lenders have no relationship to protect. | SBLC default rates; high-risk lender oversight gaps. |
| **Additionality and deadweight** | The credit-elsewhere test is a certification, not a counterfactual; some loans would have been made anyway. | Mixed OECD evidence; guarantee-notch bunching; subsidy to lenders and infra-marginal firms. |
| **Soft budget constraint** | Disaster loans and PPP/EIDL create rescue expectations; repeated support removes exit discipline. | Pandemic programs; forbearance; zombie dynamics. |
| **Size-bracket fallacy** | “Small” is an industry or receipts bracket, not a viability diagnosis. | Size standards; the alternative net-worth test; firms above and below the threshold. |
| **Political economy** | Congressional constituencies, district offices and lender lobbies reward volume. | Credit-first policy; geographic allocation; the survival metric. |
| **Measurement and verification** | The agency reports loans, firms assisted and jobs; counterfactual and viability are not routine; self-certification invites fraud. | GAO and OIG reports; PPP/EIDL; 7(a) screening gaps. |
| **Who is served** | Guarantee fees, loan sizes, collateral and lender coverage can exclude the smallest and riskiest firms. | Access gaps; equity versus viability. |

### Support to non-viable firms

> The core failure is not that the SBA lends to small firms. It is that the guarantee can keep a firm alive without changing the binding constraint. A firm below its minimum viable size — too small for its cost structure, without the capability, capital, demand access or coordination to reproduce itself — can qualify as “small,” pass the credit-elsewhere test if conventional credit is unavailable, and receive a guaranteed loan. The guarantee lowers the lender's loss, not the firm's scale gap. The agency's success metric — loans guaranteed, firms assisted, jobs maintained — records survival, not viability.

> The result is the [Non-Viable Firm Support](/corpus/notes/social/representation/collective-action-antipatterns.html#antipattern/non-viable-firm-support) antipattern: recurrent support to the same equilibrium; the binding axis never changes; the firm returns for recapitalisation; the agency's survival metric makes exit look like failure. The SBA's rules try to prevent this — the borrower must be creditworthy and must not be able to obtain credit elsewhere — but “creditworthy” is a lender judgment and “credit elsewhere” is a lender certification. The screen is weakest exactly where the risk is highest.

> The alternative is not to deny all risky firms. It is to diagnose the binding axis and match the instrument: bridge finance for a temporary shock, consolidation or shared services for a scale gap, capability support for a capability gap, and exit or transition where no path exists. The [essay on firm minimum viable size](/view.html?p=notes/social/collective/governance/writing/informe/an-essay-on-firm-minimum-viable-size.md) gives the scorecard.

### Adverse selection and lender moral hazard

> The 7(a) guarantee is partial — 75–85% — which is the right instinct: the lender keeps 15–25% of the loss. But the exposure may be too small relative to origination volume, and transaction-based non-bank lenders have no relationship to protect. The SBA OIG found high-risk lenders with 19% default rates and $112.5 million transferred to liquidation; a 2026 OIG report found Small Business Lending Companies with a 14.97% default rate against 9.79% for other lenders, and early defaults more than double. GAO's franchisee review found 74 of 170 loans defaulted, 55 of them from four high-volume lenders. That is the signature of lender moral hazard and adverse selection, not merely bad luck.

> On the borrower side, a guaranteed loan lowers the cost of failure. Personal guarantees and collateral mitigate the risk-shifting but do not eliminate it. The 7(a) guarantee notch at $150,000 also creates bunching: borrowers and lenders respond to the guarantee schedule, so the design details matter. A smooth, risk-based schedule would distort less than a cliff.

### Additionality and deadweight

> The credit-elsewhere test is meant to ensure additionality, but it is self-certified and hard to verify. The OECD literature finds financial additionality — more credit, lower cost — but mixed economic additionality in investment and productivity, and some evidence of higher default risk. Some SBA loans go to firms that would have been financed anyway, so the guarantee becomes a subsidy to the lender or the infra-marginal firm. The empirical picture is heterogeneous: some studies find positive employment effects, and a recent structural study of 7(a) in the hotel industry finds positive welfare gains in concentrated markets.

> The conclusion is not that additionality is absent. It is that additionality must be measured counterfactually, by segment, and targeted where the market failure is real — young firms, collateral-poor firms, concentrated markets — rather than assumed across the whole “small” bracket.

### Soft budget constraints and emergency lending

> Disaster loans and PPP/EIDL create a rescue expectation; repeated support turns a temporary shock into a soft budget constraint. The pandemic programs are the largest natural experiment: about $1.2 trillion disbursed, with the SBA OIG estimating more than $200 billion in potentially fraudulent EIDL and PPP funds — about 17% — and GAO documenting fraud schemes and weak controls. Speed and verification are in tension, but the lesson is not to choose one: use ex ante data matching, tiered verification and ex post clawbacks, separate emergency liquidity from structural viability support, and set a sunset.

> Disaster lending is compensation for a declared disaster, not a viability program, so the non-viable-firm critique applies differently. But the expectation of rescue can still create moral hazard in location, investment and risk decisions.

### The size bracket, political economy and measurement

> SBA size standards are industry-specific, based on employees or receipts, with an alternative tangible-net-worth and net-income test for 7(a) and 504. “Small” is a statistical and political category, not a viability diagnosis. The [Size-Bracket Fallacy](/corpus/notes/social/representation/collective-action-antipatterns.html#antipattern/size-bracket-fallacy) is exact: a firm can be above the bracket and still below minimum viable size; a firm can be below the bracket and viable; the bracket says nothing about the binding axis.

> The SBA is a congressional creation with district offices and lender constituencies; its budget and reputation depend on loan volume and firms assisted. The [Survival Metric](/corpus/notes/social/representation/collective-action-antipatterns.html#antipattern/survival-metric) and [Credit-First SME Policy](/corpus/notes/social/representation/collective-action-antipatterns.html#antipattern/credit-first-sme-policy) antipatterns capture the result. Geographic allocation and lender lobbying can override additionality. The agency's performance reporting leads with loans guaranteed, firms assisted and jobs maintained; it does not routinely report counterfactual additionality, viability or consolidation.

> A better accountability standard is value added per dollar of support, survival of viable firms, completed consolidations, default rates by lender, and take-up by the underserved — with the diagnostic function separated from the disbursement function, so the unit that says “no path” is not the unit whose budget depends on saying “yes.”

### Verification, fraud and who is served

> PPP/EIDL showed the cost of weak verification: self-certification, limited data access and speed. The 7(a) program has eligibility and credit-elsewhere certifications, but the OIG has found incomplete screening and high-risk lender oversight gaps. Data matching against tax, payroll and business registries, pre-approval verification, audits, lender accountability and clawbacks are the obvious controls; the design problem is to keep them compatible with emergency speed.

> The SBA's mandate includes underserved firms, but guarantee fees, loan sizes, collateral requirements and lender coverage can exclude the smallest and riskiest. The program may serve relatively established small firms rather than the firms with the deepest constraints. If the goal is access, the instrument should target the constraint — collateral, information, scale — and measure take-up by the underserved, not just total volume. Equity is not a substitute for viability; the two dimensions must be kept separate.

## What a better mechanism would look like

| Problem | Design response |
| --- | --- |
| **Non-viable firm support** | Independent viability diagnosis; grow, merge or exit; milestone-based tranches. |
| **Adverse selection** | Risk-based guarantee fees; a menu of guarantee contracts; lender first-loss. |
| **Lender moral hazard** | Lender recourse; performance-based eligibility; risk-focused oversight. |
| **Additionality** | Counterfactual evaluation; target young, collateral-poor and concentrated markets; smooth the guarantee schedule. |
| **Soft budget constraint** | Sunset; one-time emergency support separated from structural support; explicit exit funding. |
| **Size bracket** | Separate statistical classification from eligibility; use a viability scorecard. |
| **Political economy** | Transparent allocation; independent evaluation; conflict-of-interest rules. |
| **Measurement** | Value added per dollar; viable-firm survival; completed consolidations; default rates. |
| **Fraud** | Data matching; pre-approval verification; audits; clawbacks. |

> The SBA is not a failure of intent; it is a portfolio of blunt instruments. The mechanism-design view does not say “abolish it.” It says the guarantee is a risk-sharing contract whose parameters — coverage, pricing, screening, covenants, sunset and measurement — determine whether it reaches viable constrained firms or subsidises non-viable ones. The SBA's own credit-elsewhere test is the right instinct; the problem is that it is a certification, not a diagnosis.

## See also

- [An Essay on Firm Minimum Viable Size](/view.html?p=notes/social/collective/governance/writing/informe/an-essay-on-firm-minimum-viable-size.md) — the grow/merge/exit scorecard.
- [Non-Viable Firm Support](/corpus/notes/social/representation/collective-action-antipatterns.html#antipattern/non-viable-firm-support) · [Soft Budget Constraint](/corpus/notes/social/representation/collective-action-antipatterns.html#antipattern/soft-budget-constraint) · [Survival Metric](/corpus/notes/social/representation/collective-action-antipatterns.html#antipattern/survival-metric) · [Credit-First SME Policy](/corpus/notes/social/representation/collective-action-antipatterns.html#antipattern/credit-first-sme-policy) · [Size-Bracket Fallacy](/corpus/notes/social/representation/collective-action-antipatterns.html#antipattern/size-bracket-fallacy).
- [Mechanism Design Models for Promoting R&D in Firms](/view.html?p=notes/social/collective/governance/domain/research/mechanism/readme.md) — the principal-agent vocabulary.
- [Collective Action](/view.html?p=notes/social/collective/governance/collective-action.md) — the action kind and its coordination problem.
- [United States](/view.html?p=notes/social/collective/polity/instance/usa/united-states-of-america-usa.md) — the polity profile.

## References

- U.S. Small Business Administration. [About SBA](https://www.sba.gov/about-sba) · [7(a) loans](https://www.sba.gov/loans/7a-loans/) · [Size standards](https://www.sba.gov/document/support-table-size-standards).
- Congressional Research Service. (2024). *Small Business Administration: A Primer on Programs and Funding* (RL33243). [PDF](https://www.congress.gov/crs_external_products/RL/PDF/RL33243/RL33243.113.pdf).
- U.S. Government Accountability Office. (2013). *Small Business Administration: Review of 7(a) Guaranteed Loans to Select Franchisees* (GAO-13-759). [Report](https://www.gao.gov/products/gao-13-759).
- U.S. Government Accountability Office. (2023). *COVID Relief: Fraud Schemes and Indicators in SBA Pandemic Programs* (GAO-23-105331). [Report](https://www.gao.gov/products/gao-23-105331).
- U.S. Government Accountability Office. (2021). *Paycheck Protection Program: SBA Added Program Safeguards, but Additional Actions Are Needed* (GAO-21-577). [PDF](https://www.gao.gov/assets/gao-21-577.pdf).
- U.S. Government Accountability Office. (2003). *Small Business Administration: Progress Made but Improvements Needed in Lender Oversight* (GAO-03-720T). [Report](https://www.gao.gov/products/gao-03-720t).
- SBA Office of Inspector General. (2019). *Audit of SBA's Oversight of High-Risk Lenders* (Report 20-03). [PDF](https://www.oversight.gov/sites/default/files/documents/reports/2019-11/SBA-OIG-Report-20-03.pdf).
- SBA Office of Inspector General. (2023). *COVID-19 Pandemic EIDL and PPP Loan Fraud Landscape* (White Paper 23-09). [PDF](https://smallbusiness.house.gov/uploadedfiles/sba_oig_report_23-09.pdf).
- SBA Office of Inspector General. (2026). *Small Business Lending Companies' Performance in the 7(a) Loan Program and SBA's Oversight* (Report 26-14). [PDF](https://www.oversight.gov/sites/default/files/documents/reports/2026-09/SBA%20OIG%20Report%2026-14%20-%20Small%20Business%20Lending%20Companies%E2%80%99%20Performance%20in%20the%207%28a%29%20Loan%20Program%20and%20SBA%E2%80%99s%20Oversight.pdf).
- SBA Office of Inspector General. (2026). *SBA's Screening of 7(a) Loan Applications Under Its Risk Mitigation Framework* (Report 26-07). [PDF](https://www.oversight.gov/sites/default/files/documents/reports/2026-03/SBA%20OIG%20Report%2026-07%20-%20SBA%27s%20Screening%20of%207%28a%29%20Loan%20Applications%20Under%20its%20Risk%20Mitigation%20Framework.pdf).
- OECD. (2017). *Evaluating Publicly Supported Credit Guarantee Programmes for SMEs*. [PDF](https://www.oecd.org/content/dam/oecd/en/publications/reports/2017/08/evaluating-publicly-supported-credit-guarantee-programmes-for-smes_1e4e9990/0f952b4a-en.pdf).
- OECD. (2021). *From Hibernation to Reallocation: Loan Guarantees and Their Implications for Post-COVID-19 Productivity*. [PDF](https://www.oecd.org/content/dam/oecd/en/publications/reports/2021/11/from-hibernation-to-reallocation-loan-guarantees-and-their-implications-for-post-covid-19-productivity_0f9cfe63/2f4a4c20-en.pdf).
- Isaacson, M., & Lohani, C. (2025). *Financing Small Business: Competition Effects and Welfare Gains from Credit Assistance* (working paper). [PDF](https://chinmaylohani.com/files/LohaniJMP_SharedDB.pdf).
- Bachas, N., Kim, O. S., & Yannelis, C. (2019). *Loan Guarantees and Credit Supply* (working paper). [PDF](https://cmepr.gmu.edu/wp-content/uploads/2019/08/Bachas-Yannelis-Loan-Guarantees-and-Credit-Supply-1.pdf).
