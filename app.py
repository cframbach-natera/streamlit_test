import pandas as pd
import streamlit as st

st.set_page_config(page_title="Patient Count Demo", layout="centered")
st.title("Patient Count Demo")
st.caption("Upload a CSV (or use the sample) with a single column named **casebundling_id**. Then view the total patient count.")

# Session storage for the dataset
if "df" not in st.session_state:
    st.session_state["df"] = None

upload_tab, count_tab = st.tabs(["Upload", "Patient Count"])

with upload_tab:
    st.subheader("Upload CSV or use sample")
    uploaded = st.file_uploader("Upload CSV with a single column named 'casebundling_id'", type=["csv"])
    use_sample = st.toggle("Use sample data", value=(uploaded is None))

    # Load data
    if uploaded is not None and not use_sample:
        try:
            df = pd.read_csv(uploaded, dtype={"casebundling_id": "string"})
        except Exception as e:
            st.error(f"Failed to read CSV: {e}")
            df = None
    else:
        df = pd.read_csv("data/sample.csv", dtype={"casebundling_id": "string"})

    st.session_state["df"] = df

    st.markdown("**Expected schema**")
    st.code("casebundling_id", language="text")

    if df is not None:
        st.write("Preview (first 10 rows)")
        st.dataframe(df.head(10), use_container_width=True)

with count_tab:
    st.subheader("Total Patient Count")
    df = st.session_state.get("df", None)

    if df is None:
        st.info("Go to the **Upload** tab to provide data or use the sample.")
    else:
        if "casebundling_id" not in df.columns:
            st.error("The uploaded CSV must contain a column named 'casebundling_id'.")
        else:
            # Drop NA and compute unique count
            ids = df["casebundling_id"].dropna().astype("string")
            unique_count = ids.nunique()
            st.metric("Total patients (unique casebundling_id)", value=int(unique_count))

            with st.expander("Details"):
                st.write(f"Rows: {len(df)}")
                st.write(f"Non-null IDs: {ids.notna().sum()}")
                # Optionally show top duplicates
                dupes = ids.value_counts()
                repeated = dupes[dupes > 1]
                if not repeated.empty:
                    st.write("IDs with duplicates (top 10):")
                    st.dataframe(repeated.head(10).to_frame("count"))
                else:
                    st.write("No duplicate IDs detected.")

    st.caption("That's it — this tab only reports the total unique patient count.")
