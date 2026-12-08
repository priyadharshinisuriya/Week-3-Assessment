(What you planted: 6 duplicates, 5 missing values, mixed casing like "billing" and "TECHNICAL")


(Rows with no text or no label were dropped. Duplicates were found after lower-casing and stripping spaces. Result: 46 -> 38 rows)


| | Accuracy | Macro F1 |
|---|---|---|
| Baseline (always Billing) | 0.38 | 0.18 |
| TF-IDF + LogisticRegression | 0.88 | 0.89 |
(One sentence: the model clearly beats the baseline.)

1. "the billing page shows an error when i open my invoice" - why?
2. "i cannot log in to the app to see my invoice" - why?
3. "can you merge my two accounts and keep one login" - near-miss, why?


(3 lines: clusters match the 3 categories, purity 0.89, mistakes are the ambiguous tickets)

(Small synthetic data, 8 test tickets, so 0.88 is a rough estimate)
