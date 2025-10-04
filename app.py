import streamlit as st
import pandas as pd

from Core import file_handlers, profiling, recommender, charts, gemini_client

st.set_page_config(page_title="AI Data Analyst (Gemini demo)", layout="wide")
st.title("AI Data Analyst — Gemini demo")

# Upload
uploaded = st.sidebar.file_uploader("Upload CSV/XLSX/PDF/JPG/PNG",
                                    type=["csv","xlsx","pdf","jpg","jpeg","png"])

if "datasets" not in st.session_state:
    st.session_state.datasets = []

if uploaded:
    name = uploaded.name
    b = uploaded.read()
    if name.endswith(".csv"):
        df = file_handlers.read_csv_bytes(b); text_blob=""
    elif name.endswith((".xls",".xlsx")):
        df = file_handlers.read_xlsx_bytes(b); text_blob=""
    elif name.endswith(".pdf"):
        dfs, text_blob = file_handlers.extract_from_pdf_bytes(b)
        df = dfs[0] if dfs else pd.DataFrame()
    elif name.endswith((".jpg",".jpeg",".png")):
        text_blob = file_handlers.extract_from_image_bytes(b); df=pd.DataFrame()
    else:
        df, text_blob = pd.DataFrame(), ""

    profile = profiling.profile_df(df) if not df.empty else {"roles":{}}
    st.session_state.datasets.insert(0, {"name":name,"df":df,"profile":profile,"text":text_blob})

if st.session_state.datasets:
    dataset = st.session_state.datasets[0]
    df, profile, text_blob = dataset["df"], dataset["profile"], dataset["text"]

    st.subheader("Preview")
    st.write(df.head() if not df.empty else text_blob[:500])

    st.subheader("Recommended Charts")
    for r in recommender.recommend_charts(profile):
        st.write(r)

    st.subheader("Charts")
    if not df.empty:
        choice = st.selectbox("Type", ["line","bar","scatter","histogram","heatmap_corr"])
        if st.button("Render chart"):
            if choice=="heatmap_corr":
                fig = charts.plot_chart(df, {"type":"heatmap_corr"})
            else:
                x = st.selectbox("X", df.columns)
                y = st.selectbox("Y", df.select_dtypes("number").columns)
                fig = charts.plot_chart(df, {"type":choice,"x":x,"y":y})
            st.plotly_chart(fig)

    st.subheader("Ask Gemini")
    q = st.text_area("Your question:")
    if st.button("Ask"):
        client = gemini_client.init_gemini_client()
        prompt = gemini_client.build_prompt(profile, df, q)
        ans = gemini_client.ask_gemini(client, prompt)
        st.write(ans)
