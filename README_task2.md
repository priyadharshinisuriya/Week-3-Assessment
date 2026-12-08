
# Task 2 - Embeddings and Semantic Search

## What I built

- Created 12 FAQs covering HR, IT and Payroll.
- Generated text embeddings using Sentence Transformers (`all-MiniLM-L6-v2`).
- Implemented cosine similarity manually using NumPy.
- Implemented `semantic_search(query, top_k=3)`.
- Implemented `keyword_search(query)`.

## How cosine similarity works

Cosine similarity measures the similarity between two vectors by calculating the cosine of the angle between them.

- 1 means highly similar.
- 0 means unrelated.
- A higher score indicates greater semantic similarity.

## Search Results

### Query 1: I cannot log in

- Keyword search: No match.
- Semantic search: FAQ #6 - Account locked (0.51).
- Other results: FAQ #5 (0.45), FAQ #11 (0.24).

### Query 2: when is salary credited

- Keyword search: FAQ #9 - Salary credited.
- Semantic search: FAQ #9 - Salary credited (0.67).
- Other results: FAQ #12 (0.50), FAQ #10 (0.32).

### Query 3: work from home rules

- Keyword search: FAQ #8 - Equipment request.
- Semantic search: FAQ #1 - Remote work policy (0.46).
- Other results: FAQ #8 (0.24), FAQ #12 (0.23).

### Additional Test: reset password

- Keyword search: FAQ #5 - Password reset.
- Semantic search: FAQ #5 - Password reset (0.86).

## Where Semantic Search Won

1. **I cannot log in:** Keyword search returned no match, but semantic search identified the account-lockout FAQ (#6).
2. **work from home rules:** Keyword search returned the equipment FAQ (#8), while semantic search correctly identified the remote-work policy (#1).

For the salary query, both methods identified the correct FAQ (#9).

## Comparison Table

See `comparison_table.md` for the keyword and semantic search comparison.

## Limitations

- The dataset contains 12 FAQs.
- Testing was performed using three required queries and one additional query.
- Keyword search uses exact word matching and does not include stemming.
- Semantic search results depend on the embedding model and similarity scores.
