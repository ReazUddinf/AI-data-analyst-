def recommend_charts(profile):
    roles = profile["roles"]
    cols = list(roles.keys())
    dts = [c for c in cols if roles[c] == "datetime"]
    nums = [c for c in cols if roles[c] == "numeric"]
    cats = [c for c in cols if roles[c] == "categorical"]

    cands = []
    if dts and nums:
        cands.append({"type": "line", "x": dts[0], "y": nums[0]})
    if cats and nums:
        cands.append({"type": "bar", "x": cats[0], "y": nums[0]})
    if len(nums) >= 2:
        cands.append({"type": "scatter", "x": nums[0], "y": nums[1]})
    if nums:
        cands.append({"type": "histogram", "x": nums[0]})
    if len(nums) >= 3:
        cands.append({"type": "heatmap_corr"})

    seen, out = set(), []
    for c in cands:
        key = (c["type"], str(c.get("x")), str(c.get("y")))
        if key not in seen:
            seen.add(key)
            out.append(c)
    return out
