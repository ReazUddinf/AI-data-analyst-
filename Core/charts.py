import plotly.express as px

def plot_chart(df, spec: dict):
    t = spec.get("type")
    if t == "line":
        return px.line(df, x=spec["x"], y=spec["y"])
    if t == "bar":
        return px.bar(df, x=spec["x"], y=spec["y"])
    if t == "scatter":
        return px.scatter(df, x=spec["x"], y=spec["y"])
    if t == "histogram":
        return px.histogram(df, x=spec["x"])
    if t == "heatmap_corr":
        corr = df.select_dtypes("number").corr()
        return px.imshow(corr, text_auto=True)
    return px.histogram(df, x=df.columns[0])
