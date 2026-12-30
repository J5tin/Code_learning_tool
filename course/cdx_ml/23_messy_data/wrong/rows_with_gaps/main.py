import pandas as pd

df = pd.DataFrame({
  "age": [22, None, 35, 22, 41],
  "city": ["Oslo", "Bergen", None, "Oslo", "Oslo"],
  "income": [300, 420, 510, 300, None]
})

def report(df):
    return {
        "rows": len(df),
        "copies": int(df.duplicated().sum()),
        "missing": int(df.isna().any(axis=1).sum() - 1),
        "text": list(df.select_dtypes(exclude=["number", "bool"]).columns),
    }

print(report(df))
