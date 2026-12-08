Task 2 - Embeddings and Semantic Search

What I built
(12 FAQs about HR, IT and payroll; embedded with sentence-transformers all-MiniLM-L6-v2;
cosine_similarity written by hand with numpy; semantic_search and keyword_search)

How cosine similarity works
(One or two sentences: it measures the angle between two vectors. 1 = same meaning,
0 = unrelated.)

Comparison table
(Paste the contents of comparison_table.md here)

Where semantic search won
1. "I cannot log in" - (why, with scores)
2. "work from home rules" - (why, with scores)

here it did not win
"when is salary credited" - (overtime 0.50 vs correct FAQ 0.49, a near-tie)

Limits
(12 FAQs and 3 queries only; my keyword search has no stemming)