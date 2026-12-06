import os
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Sahulat Data Cleaning Dashboard", layout="wide")

# Light theme styling
st.markdown(
    """
    <style>
        .stApp { background-color: #F8FAFC; color: #0F172A; }
        [data-testid="stSidebar"] { background-color: #EFF6FF; }
        [data-testid="stMetric"] {
            background-color: #FFFFFF;
            border: 1px solid #DBEAFE;
            padding: 12px 16px;
            border-radius: 10px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Sahulat Data Cleaning & Insights (FemHack 2026)")
st.caption("By Anum Hanif | Repository: FEMHACK26-AnumHanif-831276")


@st.cache_data
def load_cleaned_datasets():
    files = {
        "Customers": "cleaned_data/customers_cleaned.csv",
        "Bookings": "cleaned_data/bookings_cleaned.csv",
        "Payments": "cleaned_data/payments_cleaned.csv",
    }
    loaded = {}
    for name, path in files.items():
        if not os.path.exists(path):
            raise FileNotFoundError(f"Missing cleaned file: {path}")
        loaded[name] = pd.read_csv(path)
    return loaded


try:
    datasets = load_cleaned_datasets()
except Exception as e:
    st.error(f"Could not load cleaned datasets: {e}")
    st.stop()

cust_df = datasets["Customers"]
book_df = datasets["Bookings"]
pay_df = datasets["Payments"]

# Sidebar controls
st.sidebar.header("Dashboard Controls")
selected_dataset = st.sidebar.selectbox(
    "Dataset Selector",
    options=["All Datasets", "Bookings", "Payments", "Customers"],
    index=0,
)
row_limit = st.sidebar.selectbox("Table Row Limit", options=[10, 25, 50, 100], index=0)
show_summary = st.sidebar.toggle("Show Cleaning Summary", value=True)

# Top KPIs
st.subheader("Cleaned Dataset Overview")
k1, k2, k3 = st.columns(3)
k1.metric("Customers (Cleaned)", f"{len(cust_df):,}", "-24 duplicates removed")
k2.metric("Bookings (Cleaned)", f"{len(book_df):,}", "-60 duplicates | 179 prices fixed")
k3.metric("Payments (Cleaned)", f"{len(pay_df):,}", "1 out-of-range amount fixed")

if show_summary:
    st.divider()
    st.subheader("Before vs. After Cleaning Summary")
    summary_df = pd.DataFrame([
        {
            "Dataset": "Customers",
            "Raw Rows": 1225,
            "Cleaned Rows": len(cust_df),
            "Duplicates Removed": 24,
            "Prices/Amounts Fixed": 0,
            "Key Fixes": "Standardized areas & KHI -> Karachi, parsed signup_date",
        },
        {
            "Dataset": "Bookings",
            "Raw Rows": 8133,
            "Cleaned Rows": len(book_df),
            "Duplicates Removed": 60,
            "Prices/Amounts Fixed": 179,
            "Key Fixes": "Unified areas & status casing, coerced dates, median-filled bad prices",
        },
        {
            "Dataset": "Payments",
            "Raw Rows": 5088,
            "Cleaned Rows": len(pay_df),
            "Duplicates Removed": 0,
            "Prices/Amounts Fixed": 1,
            "Key Fixes": "Merged payment method variants, stripped PKR/commas, fixed outlier",
        },
    ])
    st.dataframe(summary_df, use_container_width=True, hide_index=True)

st.divider()

# Compact charts with insights
st.subheader("Key Visual Insights")
c1, c2, c3 = st.columns(3)

with c1:
    if os.path.exists("charts/chart1_top_areas.png"):
        st.image("charts/chart1_top_areas.png", width=360)
    st.info("**Insight 1:** Korangi leads with 799 bookings, followed closely by Gulistan-e-Johar (714) and DHA (705).")

with c2:
    if os.path.exists("charts/chart2_payment_methods.png"):
        st.image("charts/chart2_payment_methods.png", width=360)
    st.info("**Insight 2:** JazzCash (880) and Easypaisa (870) lead slightly once spelling and casing variants are merged.")

with c3:
    if os.path.exists("charts/chart3_payment_amounts.png"):
        st.image("charts/chart3_payment_amounts.png", width=360)
    st.info("**Insight 3:** Payment amounts are right-skewed with a median of PKR 3,610 and mean of PKR 4,853.48.")

st.divider()

# Data preview and CSV download
st.subheader(f"Cleaned Data Preview (Top {row_limit} Rows)")

if selected_dataset == "All Datasets":
    tab1, tab2, tab3 = st.tabs(["Bookings", "Payments", "Customers"])

    with tab1:
        st.caption(f"Showing {min(row_limit, len(book_df))} of {len(book_df):,} cleaned booking rows")
        st.dataframe(book_df.head(row_limit), use_container_width=True, hide_index=True)
        st.download_button(
            label="Download bookings_cleaned.csv",
            data=book_df.to_csv(index=False).encode("utf-8"),
            file_name="bookings_cleaned.csv",
            mime="text/csv",
        )

    with tab2:
        st.caption(f"Showing {min(row_limit, len(pay_df))} of {len(pay_df):,} cleaned payment rows")
        st.dataframe(pay_df.head(row_limit), use_container_width=True, hide_index=True)
        st.download_button(
            label="Download payments_cleaned.csv",
            data=pay_df.to_csv(index=False).encode("utf-8"),
            file_name="payments_cleaned.csv",
            mime="text/csv",
        )

    with tab3:
        st.caption(f"Showing {min(row_limit, len(cust_df))} of {len(cust_df):,} cleaned customer rows")
        st.dataframe(cust_df.head(row_limit), use_container_width=True, hide_index=True)
        st.download_button(
            label="Download customers_cleaned.csv",
            data=cust_df.to_csv(index=False).encode("utf-8"),
            file_name="customers_cleaned.csv",
            mime="text/csv",
        )
else:
    active_df = datasets[selected_dataset]
    file_map = {
        "Customers": "customers_cleaned.csv",
        "Bookings": "bookings_cleaned.csv",
        "Payments": "payments_cleaned.csv",
    }
    st.caption(f"Showing {min(row_limit, len(active_df))} of {len(active_df):,} cleaned {selected_dataset.lower()} rows")
    st.dataframe(active_df.head(row_limit), use_container_width=True, hide_index=True)
    st.download_button(
        label=f"Download {file_map[selected_dataset]}",
        data=active_df.to_csv(index=False).encode("utf-8"),
        file_name=file_map[selected_dataset],
        mime="text/csv",
    )