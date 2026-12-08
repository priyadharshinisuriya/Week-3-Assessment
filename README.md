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







Ticket: "i cannot log in to the app to see my invoice"

Reason: The words "invoice" and "app" may have influenced the model to predict Billing instead of Account.



Ticket: "the billing page shows an error when i open my invoice"

Reason: The word "error" strongly suggests a Technical issue, although the actual category is Billing.



Ticket: "can you merge my two accounts and keep one login"

Actual category: Account  
Predicted category: Account  
Confidence: 0.54

Reason: The ticket contains account and login-related terms, making it ambiguous. The model predicted the correct category but with relatively low confidence.

**Note:** There were 2 cross-validation misclassified tickets and 1 misclassified ticket in the 20% test split. The third example is a correctly classified near-miss, not a misclassification.