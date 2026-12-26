# Zippto Night Owl

Analysis of night-order economics and the free-delivery experiment for the Zippto case. The snapshot covers delivered orders through 22 November 2026; night means 00:00 inclusive to 04:00 exclusive IST.

## Deliverables
- [Live Streamlit dashboard](https://zippto-night-owl-vinay-6263.streamlit.app) — city, hour, week and experiment filters. It may sleep after inactivity; use the wake control if needed.
- [Report and CFO memo](Final_Zippto_Report.pdf) — audit, all 12 answers and query expressions, economics, experiment readout and limitations.
- [Analysis notebook](Zippto_Night_Owl_Analysis_Public.ipynb) — cleaning, calculations, tests and generation of aggregate dashboard and report data.
## Reproduce
Open the notebook in [Google Colab](https://colab.research.google.com/github/vinay6263/zippto-night-owl-analysis/blob/main/Zippto_Night_Owl_Analysis_Public.ipynb) and run all cells in order. The first code cell downloads the supplied v1.1 ZIP from the embedded source URL; internet access and continued archive availability are required. It uses Python, pandas, NumPy and SciPy.

Outputs were cleared before publication; a clean Colab run completed. Raw row-level files are not included here. The notebook regenerates aggregate dashboard files and report HTML. `app.py` renders `index.html` and `dashboard_data.js` in Streamlit; the PDF is the rendered report.

## Interpretation
Cleaned non-test delivered orders are the basis for business metrics. UTC-marked legacy timestamps are converted to IST; naive app timestamps are treated as IST. Refunds are linked to delivered parents and attributed to the parent cohort. AOV uses gross delivered GMV; net GMV includes linked negative refunds.

Variable CM is 22% of (net GMV minus discount), plus delivery fee, minus rider cost and INR 7 packaging per order. Fixed night cost is INR 2,300 per enabled store-night, including zero-order nights; it is allocated equally across the four night hours for reporting, not as causal closure savings.

The experiment compares all assigned users, including non-orderers. Frequency lift is positive, but night variable margin per assigned user falls under free delivery. Weekly cuts are exploratory, assignment checks do not prove randomization, and shared fixed overhead is excluded from the experimental comparison. See the report for confidence intervals and tests.

AI assistance was used in analysis, code, dashboard and report drafting. Review the methods, assumptions and outputs against the brief and source data before submission or business use.
