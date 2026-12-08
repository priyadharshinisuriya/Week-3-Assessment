# Task 4 – Decision Framework and Proposal

## Part 1: Solution Decision Framework

| Problem | Input Type | Output Type | Constraints | Recommended Tool / Approach | Human Review / AI Restrictions |
|---|---|---|---|---|---|
| GST calculation on invoices | Invoice amount, GST rate, item details | Taxable amount, CGST, SGST, IGST and total | High accuracy, low latency, explainable calculations, low cost | Rule-based system with a deterministic calculation engine | Human review for unusual invoices, tax exemptions and disputed cases. Do not use generative AI for final tax calculations. |
| Current leave balance of an employee | Employee ID, leave records, leave policy | Available leave balance | Fast response, accurate live data, privacy and low cost | HRMS database/API lookup with business rules | HR review for conflicting records or policy exceptions. AI is not needed. |
| Ranking resumes for a role | Resume text, job description, required skills and experience | Candidate relevance scores and ranked shortlist | Fairness, explainability, reasonable latency and cost | NLP/ML-based skill extraction and criteria-based matching | Recruiter must review every shortlist and make hiring decisions. Never use AI alone to reject candidates or make final hiring decisions. |
| Answering questions from a 60-page contract | Contract PDF, employee question | Answer with supporting clauses and page references | High accuracy, source traceability, access control, moderate latency and cost | RAG (Retrieval-Augmented Generation) with an LLM | Legal or contract expert must review important answers. AI must not make final legal decisions. |
| Forecasting next month's sales | Historical sales, dates, products, prices and seasonal data | Predicted sales and forecast range | Accuracy, reasonable speed, explainability and cost | Time-series forecasting model | Sales manager reviews unusual forecasts and makes final business decisions. |

## Part 2: Where AI Should and Should Not Be Used

**AI should be used carefully for:**
- Resume matching as decision support.
- Contract question answering using verified source documents.
- Sales forecasting using historical data.

**AI should NOT be used as the final decision-maker for:**
- GST and tax calculations.
- Employee leave balance lookup.
- Final candidate selection or rejection.
- Legal decisions based only on contract AI answers.
- Final business decisions based only on sales forecasts.

**Key principle:** Use simple, reliable software when a problem can be solved using rules or database lookups. Use AI when language understanding, prediction or information retrieval is genuinely needed.