
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
from sklearn.pipeline import make_pipeline

RANDOM_STATE = 42 
LABELS = ["Account", "Billing", "Technical"]


def audit(df: pd.DataFrame, title: str) -> dict:
    """Print and return the key data-quality numbers."""
    text_norm = df["text"].str.strip().str.lower()
    stats = {
        "rows": len(df),
        "missing_text_pct": round(df["text"].isna().mean() * 100, 1),
        "missing_category_pct": round(df["category"].isna().mean() * 100, 1),
        "missing_values_total": int(df[["text", "category"]].isna().sum().sum()),
       
        "duplicate_rows": int(text_norm.dropna().duplicated().sum()),
        "distinct_category_spellings": df["category"].dropna().nunique(),
    }
    print(f"\n=== {title} ===")
    for k, v in stats.items():
        print(f"{k:30s}{v}")
    print("category counts:")
    print(df["category"].str.strip().str.title().value_counts(dropna=False).to_string())
    return stats



raw = pd.read_csv("tickets_raw.csv")
before = audit(raw, "BEFORE cleaning")


clean = raw.copy()
clean = clean.dropna(subset=["text"])                      
clean["text"] = clean["text"].str.strip().str.lower()     
clean["category"] = clean["category"].str.strip().str.title()


clean = clean.sort_values("category", na_position="last")
clean = clean.drop_duplicates(subset="text", keep="first")
clean = clean.dropna(subset=["category"])                  
clean = clean.sample(frac=1, random_state=RANDOM_STATE).reset_index(drop=True)
clean.to_csv("tickets_clean.csv", index=False)
after = audit(clean, "AFTER cleaning")

summary = pd.DataFrame({"before": before, "after": after})
print(f"\nRows {before['rows']} -> {after['rows']} after cleaning")
summary.to_csv("cleaning_summary.csv")


X_train, X_test, y_train, y_test = train_test_split(
    clean["text"], clean["category"],
    test_size=0.2, random_state=RANDOM_STATE, stratify=clean["category"],
)

baseline = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)

def make_model():
    return make_pipeline(
        TfidfVectorizer(stop_words="english", ngram_range=(1, 2)),
        LogisticRegression(C=10, max_iter=1000),
    )

model = make_model().fit(X_train, y_train)


def report(name, clf):
    pred = clf.predict(X_test)
    acc = accuracy_score(y_test, pred)
    f1 = f1_score(y_test, pred, average="macro", labels=LABELS)
    print(f"\n--- {name} ---  accuracy {acc:.2f} | macro F1 {f1:.2f}")
    print("confusion matrix (rows=true, cols=pred, order Account/Billing/Technical):")
    print(confusion_matrix(y_test, pred, labels=LABELS))
    return acc, f1


print(f"\nTrain {len(X_train)} / test {len(X_test)} tickets")
print(f"Most common training category: {y_train.mode()[0]}")
b_acc, b_f1 = report("Baseline (most frequent)", baseline)
m_acc, m_f1 = report("TF-IDF + LogisticRegression", model)
print(f"\nBaseline accuracy {b_acc:.2f} | Model accuracy {m_acc:.2f}, F1 {m_f1:.2f}")


cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
oof = cross_val_predict(make_model(), clean["text"], clean["category"], cv=cv)
wrong = clean.assign(predicted=oof)
wrong = wrong[wrong["category"] != wrong["predicted"]]
wrong.to_csv("misclassified.csv", index=False)
print(f"\nCross-validated accuracy: {(oof == clean['category']).mean():.2f}")
print(f"Misclassified tickets (CV): {len(wrong)}")
print(wrong.to_string(index=False))
print("\nMisclassified on the 20% test split:")
test_pred = model.predict(X_test)
print(pd.DataFrame({"text": X_test, "true": y_test, "pred": test_pred})
      .query("true != pred").to_string())


proba = cross_val_predict(make_model(), clean["text"], clean["category"],
                          cv=cv, method="predict_proba")
conf = pd.Series(proba.max(axis=1), index=clean.index)
correct = clean.assign(predicted=oof, confidence=conf.round(2))
near = correct[correct["category"] == correct["predicted"]].nsmallest(1, "confidence")
print("\nNear-miss (correct but least confident):")
print(near.to_string(index=False))


vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
X_all = vec.fit_transform(clean["text"])
km = KMeans(n_clusters=3, n_init=10, random_state=RANDOM_STATE).fit(X_all)
clean["cluster"] = km.labels_
table = pd.crosstab(clean["cluster"], clean["category"])
purity = table.max(axis=1).sum() / table.values.sum()
print("\nKMeans clusters vs real categories:")
print(table)
print(f"Cluster purity: {purity:.2f}")
terms = vec.get_feature_names_out()
for i, centre in enumerate(km.cluster_centers_):
    top = [terms[j] for j in centre.argsort()[::-1][:5]]
    print(f"cluster {i} top terms: {top}")