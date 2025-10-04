import pandas as pd

def infer_col_role(s: pd.Series):
    try:
        parsed = pd.to_datetime(s.dropna().sample(min(len(s.dropna()), 100)), errors="coerce")
        if parsed.notna().mean() > 0.8:
            return "datetime"
    except Exception:
        pass
    if pd.api.types.is_numeric_dtype(s):
        return "numeric"
    if s.nunique() / max(len(s), 1) < 0.2:
        return "categorical"
    return "text"

def profile_df(df: pd.DataFrame):
    roles = {c: infer_col_role(df[c]) for c in df.columns}
    summary = {}
    for c in df.columns:
        col = df[c]
        summary[c] = {
            "role": roles[c],
            "n_null": int(col.isnull().sum()),
            "n_unique": int(col.nunique(dropna=True)),
            "sample_vals": list(col.dropna().astype(str).head(5).values)
        }
    return {"n_rows": len(df), "n_cols": len(df.columns), "roles": roles, "summary": summary}
