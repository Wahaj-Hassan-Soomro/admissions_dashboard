"""Clean admissions data and draw a one-page dashboard (dashboard.png)."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, pandas as pd

def make_data(n=500, seed=7):
    """Synthetic, deliberately messy data. Replace with your own CSV."""
    r = np.random.default_rng(seed)
    df = pd.DataFrame({"applicant_id": np.arange(1, n + 1),
                       "year": r.choice([2023, 2024, 2025], n),
                       "program": r.choice(["CS", "SE", "BBA", " cs ", "se"], n),
                       "score": r.normal(68, 10, n).round(1),
                       "admitted": r.choice([0, 1], n, p=[.45, .55])})
    df.loc[r.choice(n, 20, replace=False), "score"] = np.nan
    return pd.concat([df, df.head(10)], ignore_index=True)  # duplicates

def clean(df):
    # A repeated applicant_id is a duplicate record.
    df = df.drop_duplicates(subset="applicant_id").copy()
    df["program"] = df["program"].str.strip().str.upper()
    df["score"] = df["score"].fillna(df["score"].median())
    return df

df = clean(make_data())
fig, ax = plt.subplots(2, 2, figsize=(10, 7))
df.groupby("year").size().plot.bar(ax=ax[0, 0], title="Applications by year", rot=0)
df.groupby("program").size().plot.bar(ax=ax[0, 1], title="Applications by program", rot=0)
df.groupby("program")["admitted"].mean().mul(100).plot.bar(ax=ax[1, 0], title="Admission rate (%)", rot=0)
df["score"].plot.hist(ax=ax[1, 1], bins=20, title="Test score distribution")
fig.suptitle("Admissions dashboard (synthetic data)")
fig.tight_layout()
fig.savefig("dashboard.png", dpi=150)
print(f"{len(df)} clean rows. Saved dashboard.png")
