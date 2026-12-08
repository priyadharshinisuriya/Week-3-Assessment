
import re

import numpy as np
import pandas as pd

MODEL_NAME = "all-MiniLM-L6-v2" 

faqs = pd.read_csv("faqs.csv")
_model = None            
_faq_vectors = None      



def embed(texts):
    """Turn a list of strings into a (n, dim) numpy array of embeddings."""
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer(MODEL_NAME)
    return np.asarray(_model.encode(list(texts)), dtype=float)


def cosine_similarity(a, b):
    """Cosine of the angle between two vectors: dot(a, b) / (|a| * |b|).

    1.0 = same direction (same meaning), 0 = unrelated, -1 = opposite.
    Written by hand with numpy (no sklearn/scipy).
    """
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    if denom == 0:          
        return 0.0
    return float(np.dot(a, b) / denom)


def build_index():
    """Embed every FAQ question once and keep the vectors."""
    global _faq_vectors
    _faq_vectors = embed(faqs["question"])
    return _faq_vectors



def semantic_search(query, top_k=3):
    """Rank FAQs by cosine similarity between query and question embeddings."""
    if _faq_vectors is None:
        build_index()
    q = embed([query])[0]
    scores = [cosine_similarity(q, v) for v in _faq_vectors]
    order = np.argsort(scores)[::-1][:top_k]
    return [(float(scores[i]), int(faqs.loc[i, "id"]), faqs.loc[i, "question"])
            for i in order]


STOPWORDS = {"i", "a", "an", "the", "is", "are", "do", "does", "how", "what",
             "when", "where", "can", "my", "me", "to", "in", "on", "of", "for",
             "from", "and", "or", "it", "at", "be", "will", "get", "we", "you"}


def _tokens(text):
    """Lower-case words without stopwords. No stemming: 'work' != 'working'."""
    return {w for w in re.findall(r"[a-z0-9']+", text.lower())} - STOPWORDS


def keyword_search(query, top_k=3):
    """Rank FAQs by how many query words appear in the question. Exact words only."""
    q = _tokens(query)
    hits = []
    for _, row in faqs.iterrows():
        overlap = q & _tokens(row["question"])
        if overlap:
            hits.append((len(overlap), int(row["id"]), row["question"], sorted(overlap)))
    hits.sort(key=lambda h: (-h[0], h[1]))
    return hits[:top_k]


TESTS = [
    ("I cannot log in", {5, 6}),
    ("when is salary credited", {9}),
    ("work from home rules", {1}),
    ("reset password", {5}),   
]


def main():
    build_index()
    rows, sem_wins = [], []
    for query, relevant in TESTS:
        kw = keyword_search(query)
        sem = semantic_search(query)
        kw_top = kw[0] if kw else None
        kw_ok = bool(kw_top) and kw_top[1] in relevant
        sem_ok = sem[0][1] in relevant

        print(f"\nQUERY: {query!r}   (correct FAQ id: {sorted(relevant)})")
        print("  keyword :", [(h[1], h[2], h[3]) for h in kw] or "no match")
        print("  semantic:", [(round(s, 2), i, q) for s, i, q in sem])

        kw_cell = (f"#{kw_top[1]} {kw_top[2]} (matched: {', '.join(kw_top[3])})"
                   if kw_top else "No match")
        sem_cell = f"#{sem[0][1]} {sem[0][2]} (score {sem[0][0]:.2f})"
        rows.append((query, kw_cell, sem_cell, kw_ok, sem_ok))
        if sem_ok and not kw_ok:
            sem_wins.append(query)

    lines = ["| Query | Keyword result | Semantic result |", "|---|---|---|"]
    for q, k, s, kok, sok in rows:
        lines.append(f"| {q} | {'OK ' if kok else 'WRONG '}{k} | {'OK ' if sok else 'WRONG '}{s} |")
    table = "\n".join(lines)
    open("comparison_table.md", "w", encoding="utf-8").write(table + "\n")
    print("\n" + table)
    print(f"\nQueries where semantic is right and keyword is wrong: {sem_wins}")


if __name__ == "__main__":
    main()