"""A plotting / animation page based on Streamlit's official multipage tutorial."""

import time

import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Plotting Demo", page_icon="📈", layout="wide")
st.title("📈 Plotting Demo")
st.sidebar.header("Plotting Demo Settings")
st.write(
    "This page demonstrates dynamic charting with Streamlit. "
    "The data is **randomly generated** for illustration."
)

steps = st.sidebar.slider("Number of steps", 30, 200, 80, step=10)
seed = st.sidebar.number_input("Random seed", min_value=0, max_value=100000, value=42)

generator = np.random.default_rng(seed)
values = generator.standard_normal(steps).cumsum()
chart_data = pd.DataFrame({"Value": values})

left, right = st.columns(2)
with left:
    st.metric("Points", steps)
with right:
    st.metric("Final value", f"{values[-1]:.2f}")

st.subheader("Random walk line chart")
if st.button("▶ Animate chart", type="primary"):
    progress = st.progress(0, text="Preparing animation...")
    chart = st.line_chart(chart_data.iloc[:1], height=400)
    for index in range(1, steps):
        chart.add_rows(chart_data.iloc[index : index + 1])
        progress.progress((index + 1) / steps, text=f"Rendering {index + 1}/{steps}")
        time.sleep(0.015)
    progress.empty()
    st.success("Animation complete! Change a setting or play again.")
else:
    st.line_chart(chart_data, height=400)
    st.caption("Click 'Animate chart' to watch the chart being drawn step by step.")

with st.expander("View generated data"):
    st.dataframe(chart_data, use_container_width=True)
