"""Streamlit Tutorial 2 — Multipage app landing page."""

import streamlit as st

st.set_page_config(
    page_title="Hello | Streamlit Tutorial 2",
    page_icon="👋",
    layout="wide",
)

st.title("👋 Welcome to Streamlit!")
st.caption("Tutorial 2 · Create a Multipage App")
st.sidebar.success("Select a demo from the pages above 👆")

st.markdown(
    """
    Streamlit is an open-source framework for building interactive
    **data science and machine learning web apps** with Python.

    This project follows Streamlit's official **Create a multipage app**
    tutorial. Choose a page in the sidebar to explore three demos:
    """
)

col1, col2, col3 = st.columns(3)
with col1:
    st.info("### 📈 Plotting Demo\nGenerate and animate a line chart using NumPy.")
with col2:
    st.info("### 🌍 Mapping Demo\nExplore geographic information with selectable layers.")
with col3:
    st.info("### 📊 DataFrame Demo\nCompare agricultural data using tables and charts.")

st.divider()
st.markdown(
    """
    ### How this multipage app works
    - The main page is **`Hello.py`**.
    - The three other Python files live in the **`pages/`** folder.
    - Streamlit automatically adds those pages to the left sidebar.
    - Each page can have its own title, icon and URL.

    **Official tutorial:**
    [Create a multipage app](https://docs.streamlit.io/get-started/tutorials/create-a-multipage-app)
    """
)
st.caption("Prepared for Nur Ain Athirah Binti Mohd Hanafi · M152520013")
