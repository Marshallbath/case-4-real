# AI-Use Disclosure

**Tool:** Claude (Anthropic), used in a chat session on December 8, 2026.

**How it was used:** Claude did most of coding
- repaired the repository structure (files had been uploaded without their folders)


**What I contributed:**
 set up the model improvement (American exercise, continuous-rate conversion,  steps)
- wrote the Module 4 analysis and check tables and all Module 5 code: Greeks, finite-difference validation, approximations, checks and the combined Plotly dashboard
- gathered and documented the market inputs: the AXP price and the AXP271217C00330000 quote from Yahoo Finance, the Treasury yield, the dividend, nine analyst targets and peer P/E multiples
- generated the decision memo from the computed results
- ran the notebook and committed the changesthe DCF value ($280.98 per diluted share) comes from my own earlier DCF assignment (`data/prior_dcf_AXP.xlsx`). I chose American Express, set up the GitHub repository and turned on GitHub Pages. [Add anything else you personally did, reviewed or changed.]

**How the output was verified:** the course notebook's own validation tests (risk-neutral probability, bounds, put-call parity, convergence) pass unchanged. The analytic Greeks were checked against finite differences on the course CRR function, and the Greek approximations were checked against full repricing. The gamma gap was explained rather than hidden. Market inputs are listed with dates and sources in `data/source_documentation.csv`. [Add any checks you did yourself, e.g. comparing the option quote with your broker.]

**What was revised or rejected:** Claude's first version used a placeholder option quote and a stand-in DCF. Both were replaced with the observed Yahoo Finance quote (December 8, 2026) and my own DCF value, and the memo's conclusion was rewritten once the real quote showed a gap between the market and the model. [Add anything you changed or rejected.]
