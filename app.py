import matplotlib.pyplot as plt
import streamlit as st

import charts
from filters import apply_filters, load_and_clean

st.set_page_config(page_title="Hotel Bookings Dashboard", layout="wide")
load = st.cache_data(load_and_clean)
df, report = load()

st.title("Hotel Bookings Dashboard")
st.write("Explore demand, pricing and booking behaviour for a city hotel and a resort hotel.")

# A new key suffix gives every widget a fresh default value
st.session_state.setdefault("n", 0)


def reset():
    st.session_state.n += 1


n = st.session_state.n
with st.sidebar:
    st.header("Filters")
    first, last = df["arrival_date"].min().date(), df["arrival_date"].max().date()
    dates = st.date_input("Arrival date range", (first, last), first, last, key=f"d{n}")
    hotels = st.multiselect("Hotel", sorted(df["hotel"].unique()), key=f"h{n}")
    low, high = int(df["lead_time"].min()), int(df["lead_time"].max())
    lead = st.slider("Lead time (days)", low, high, (low, high), key=f"l{n}")
    segments = st.multiselect("Market segment", sorted(df["market_segment"].unique()), key=f"s{n}")
    search = st.text_input("Search country code (e.g. PRT)", key=f"q{n}")
    cat_cols = list(df.select_dtypes(exclude=["number", "datetime"]).columns)
    extra_col = st.selectbox("Another column", cat_cols, key=f"c{n}")
    extra_vals = st.multiselect("Values", sorted(df[extra_col].astype(str).unique()), key=f"v{n}{extra_col}")
    st.button("Reset filters", on_click=reset)

data = apply_filters(df, dates, hotels, lead, segments, search, extra_col, extra_vals)
if data.empty:
    st.warning("No records match these filters.")
    st.stop()

k = st.columns(3)
k[0].metric("Total bookings", f"{len(data):,}")
k[1].metric("Average daily rate", f"{data['adr'].mean():.2f}")
k[2].metric("Average lead time", f"{data['lead_time'].mean():.0f} days")
k = st.columns(3)
k[0].metric("Cancellation rate", f"{data['is_canceled'].mean():.1%}")
k[1].metric("Highest daily rate", f"{data['adr'].max():.2f}")
k[2].metric("Lowest daily rate", f"{data['adr'].min():.2f}")


def show(fig, where=st):
    where.pyplot(fig)
    plt.close(fig)


def pair(a, b):
    left, right = st.columns(2)
    show(a, left)
    show(b, right)


overview, trends, spread, relations, cleaning = st.tabs(
    ["Overview", "Trends", "Distributions", "Relationships", "Data cleaning"])
with overview:
    pair(charts.pie(data), charts.bar(data))
    show(charts.count(data))
with trends:
    pair(charts.line(data), charts.area(data))
with spread:
    col = st.selectbox("Histogram column", list(data.select_dtypes("number").columns),
                       index=list(data.select_dtypes("number").columns).index("lead_time"))
    pair(charts.histogram(data, col), charts.box(data))
    show(charts.violin(data))
with relations:
    show(charts.scatter(data))
    show(charts.heatmap(data))
with cleaning:
    st.table({"Step": list(report), "Rows": list(report.values())})
    st.dataframe(data.head(100))
