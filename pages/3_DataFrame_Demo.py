"""Dataframe and interactive Altair visualization based on the official tutorial."""

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="DataFrame Demo", page_icon="📊", layout="wide")
st.title("📊 DataFrame Demo")
st.write(
    "Explore agricultural production statistics and compare countries "
    "using an interactive DataFrame and an Altair chart."
)

DATA_URL = "https://streamlit-demo-data.s3-us-west-2.amazonaws.com/agri.csv.gz"


@st.cache_data(ttl=60 * 60 * 24, show_spinner="Loading agriculture data...")
def load_agriculture_data():
    df = pd.read_csv(DATA_URL)
    return df.set_index("Region")


def sample_agriculture_data():
    """Illustrative figures, used only when the official data is inaccessible."""
    return pd.DataFrame(
        {
            "2000": [350_000_000, 200_000_000, 100_000_000, 65_000_000],
            "2005": [380_000_000, 208_000_000, 111_000_000, 72_000_000],
            "2010": [420_000_000, 215_000_000, 125_000_000, 78_000_000],
            "2015": [460_000_000, 230_000_000, 137_000_000, 84_000_000],
            "2020": [480_000_000, 225_000_000, 145_000_000, 90_000_000],
        },
        index=pd.Index(
            ["China", "United States of America", "India", "Malaysia"],
            name="Region",
        ),
    )


try:
    agriculture = load_agriculture_data()
    source = "Official Streamlit agriculture demo dataset, sourced from UN data."
except Exception:
    agriculture = sample_agriculture_data()
    source = "Illustrative example values (not official statistics)."
    st.warning("Could not load official data. Showing illustrative example values instead.")

available_countries = agriculture.index.dropna().astype(str).tolist()
default = [country for country in ("China", "United States of America") if country in available_countries]
if not default:
    default = available_countries[:2]

chosen = st.multiselect(
    "Choose countries",
    options=available_countries,
    default=default,
)

if not chosen:
    st.info("Select at least one country to see the comparison.")
else:
    numeric = agriculture.loc[chosen].select_dtypes(include=["number"]).copy()
    if numeric.empty:
        numeric = agriculture.loc[chosen].apply(pd.to_numeric, errors="coerce")
    numeric = numeric / 1_000_000.0

    st.subheader("Gross Agricultural Production (billions)")
    st.dataframe(numeric, use_container_width=True)

    long_data = (
        numeric.reset_index()
        .melt(id_vars=["Region"], var_name="Year", value_name="Production (billions)")
        .dropna(subset=["Production (billions)"])
    )
    line_chart = (
        alt.Chart(long_data)
        .mark_area(opacity=0.35)
        .encode(
            x=alt.X("Year:O", title="Year"),
            y=alt.Y("Production (billions):Q", stack=None),
            color="Region:N",
            tooltip=["Region:N", "Year:O", "Production (billions):Q"],
        )
        .interactive()
    )
    st.altair_chart(line_chart, use_container_width=True)

st.caption("Data source: " + source)
