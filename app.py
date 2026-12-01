import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(page_title="BankGuard", page_icon="🏦", layout="wide")
st.title("🏦 BankGuard – Banking Transaction Risk Monitor")
st.caption("Educational demo using sample data. Not connected to any real bank or payment system.")

DEFAULT_FILE = "sample_transactions.csv"
RISK_ORDER = ["High", "Medium", "Low"]
RISK_COLORS = ["#d62728", "#ff9f1c", "#2ca02c"]


@st.cache_data
def load_sample():
    return pd.read_csv(DEFAULT_FILE)


def assess_risk(df):
    """Apply rule-based checks to every transaction and assign a risk level."""
    data = df.copy()
    data["Amount"] = pd.to_numeric(data["Amount"], errors="coerce").fillna(0)
    reasons = []
    levels = []
    for _, row in data.iterrows():
        r = []
        if row["Amount"] >= 25000:
            r.append("High transaction amount")
        if str(row.get("Transaction Type", "")).lower() == "transfer" and row["Amount"] >= 15000:
            r.append("Large transfer")
        if str(row.get("Status", "")).lower() in ["failed", "declined"]:
            r.append("Failed/declined transaction")
        reasons.append("; ".join(r) if r else "No rule triggered")
        levels.append("High" if len(r) >= 2 or row["Amount"] >= 50000 else ("Medium" if r else "Low"))
    data["Risk Reason"] = reasons
    data["Risk Level"] = levels
    return data


st.sidebar.header("Upload transaction data")
upload = st.sidebar.file_uploader("Upload CSV", type=["csv"])
if upload is not None:
    try:
        raw = pd.read_csv(upload)
    except Exception as e:
        st.error(f"Could not read CSV: {e}")
        st.stop()
else:
    raw = load_sample()

required = ["Transaction ID", "Customer ID", "Transaction Type", "Amount", "Status"]
missing = [c for c in required if c not in raw.columns]
if missing:
    st.error("CSV is missing required columns: " + ", ".join(missing))
    st.info("Use sample_transactions.csv as the template.")
    st.stop()

result = assess_risk(raw)
flagged = result[result["Risk Level"].isin(["Medium", "High"])]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Transactions", f"{len(result):,}")
c2.metric("Total Amount", f"₹{result['Amount'].sum():,.0f}")
c3.metric("Flagged", f"{len(flagged):,}")
c4.metric("High Risk", f"{(result['Risk Level'] == 'High').sum():,}")

st.subheader("Transaction risk overview")
chart_df = (
    result["Risk Level"].value_counts()
    .reindex(RISK_ORDER, fill_value=0)
    .rename_axis("Risk Level")
    .reset_index(name="Count")
)
chart = (
    alt.Chart(chart_df)
    .mark_bar()
    .encode(
        x=alt.X("Risk Level:N", sort=RISK_ORDER, axis=alt.Axis(labelAngle=0), title=None),
        y=alt.Y("Count:Q", scale=alt.Scale(domainMin=0), title="Transactions"),
        color=alt.Color("Risk Level:N", scale=alt.Scale(domain=RISK_ORDER, range=RISK_COLORS), legend=None),
        tooltip=["Risk Level", "Count"],
    )
    .properties(height=350)
)
try:
    st.altair_chart(chart, width="stretch")
except TypeError:  # older Streamlit versions
    st.altair_chart(chart, use_container_width=True)

st.subheader("Flagged transactions")
if flagged.empty:
    st.success("No transactions were flagged by the demo rules.")
else:
    st.dataframe(flagged, hide_index=True)

st.subheader("All transactions")
st.dataframe(result, hide_index=True)

csv_bytes = result.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download analyzed report (CSV)",
    data=csv_bytes,
    file_name="bankguard_analyzed_transactions.csv",
    mime="text/csv",
)

st.markdown("---")
st.caption(
    "Demo rules only: amount ≥ ₹25,000, large transfer ≥ ₹15,000, or failed/declined status "
    "(Medium risk). High risk = amount ≥ ₹50,000 or two or more rules triggered together. "
    "These are illustrative rules, not actual bank fraud criteria."
)
