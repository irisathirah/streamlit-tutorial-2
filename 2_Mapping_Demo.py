"""Interactive mapping page with official-demo data and honest sample fallback."""

import numpy as np
import pandas as pd
import pydeck as pdk
import streamlit as st

st.set_page_config(page_title="Mapping Demo", page_icon="🌍", layout="wide")
st.title("🌍 Mapping Demo")
st.write(
    "Select map layers in the sidebar to explore a geographic visualization "
    "of the San Francisco Bay Area. The live data source is from the official "
    "Streamlit demo."
)

DATA_ROOT = "https://raw.githubusercontent.com/streamlit/example-data/master/hello/v1/"


@st.cache_data(ttl=60 * 60 * 24, show_spinner="Loading map data...")
def load_demo_data(filename):
    return pd.read_json(DATA_ROOT + filename)


def sample_data():
    """Clearly identified illustrative fallback if remote datasets cannot load."""
    rng = np.random.default_rng(19)
    bikes = pd.DataFrame(
        {
            "lat": rng.normal(37.77, 0.025, 140),
            "lon": rng.normal(-122.42, 0.035, 140),
        }
    )
    stations = pd.DataFrame(
        {
            "name": ["Station A", "Station B", "Station C", "Station D", "Station E"],
            "lat": [37.7749, 37.785, 37.764, 37.789, 37.752],
            "lon": [-122.4194, -122.406, -122.432, -122.447, -122.392],
            "exits": [1500, 2300, 950, 2000, 700],
        }
    )
    journeys = stations.iloc[:-1][["lat", "lon"]].copy()
    journeys["lat2"] = stations.iloc[1:]["lat"].to_numpy()
    journeys["lon2"] = stations.iloc[1:]["lon"].to_numpy()
    journeys["outbound"] = [900, 1200, 600, 1500]
    return bikes, stations, journeys


try:
    bike_data = load_demo_data("bike_rental_stats.json")
    station_data = load_demo_data("bart_stop_stats.json")
    path_data = load_demo_data("bart_path_stats.json")
    source = "Official Streamlit example dataset (live)."
except Exception:
    bike_data, station_data, path_data = sample_data()
    source = "Illustrative sample data; the official online dataset could not be reached."
    st.warning("Live mapping data could not be downloaded. Displaying illustrative sample data.")

st.sidebar.subheader("Map Layers")
show_bikes = st.sidebar.checkbox("Bike Rentals", value=True)
show_exits = st.sidebar.checkbox("BART Stop Exits", value=True)
show_names = st.sidebar.checkbox("BART Stop Names", value=True)
show_flow = st.sidebar.checkbox("Outbound Flow", value=False)

layers = []
if show_bikes:
    layers.append(
        pdk.Layer(
            "HexagonLayer",
            data=bike_data,
            get_position="[lon, lat]",
            radius=200,
            elevation_scale=4,
            elevation_range=[0, 1000],
            extruded=True,
            pickable=True,
        )
    )
if show_exits:
    layers.append(
        pdk.Layer(
            "ScatterplotLayer",
            data=station_data,
            get_position="[lon, lat]",
            get_color="[30, 110, 220, 150]",
            get_radius="exits",
            radius_scale=0.05,
            pickable=True,
        )
    )
if show_names:
    layers.append(
        pdk.Layer(
            "TextLayer",
            data=station_data,
            get_position="[lon, lat]",
            get_text="name",
            get_size=15,
            get_color="[20, 30, 50, 230]",
            get_alignment_baseline="'bottom'",
            pickable=True,
        )
    )
if show_flow:
    layers.append(
        pdk.Layer(
            "ArcLayer",
            data=path_data,
            get_source_position="[lon, lat]",
            get_target_position="[lon2, lat2]",
            get_source_color="[50, 140, 225, 160]",
            get_target_color="[220, 80, 85, 160]",
            get_width="outbound",
            width_scale=0.0001,
            width_min_pixels=2,
            width_max_pixels=8,
            pickable=True,
        )
    )

if layers:
    st.pydeck_chart(
        pdk.Deck(
            layers=layers,
            map_style="https://basemaps.cartocdn.com/gl/positron-gl-style/style.json",
            initial_view_state=pdk.ViewState(
                latitude=37.76, longitude=-122.42, zoom=11, pitch=40
            ),
            tooltip={"text": "{name} {exits}"},
        ),
        use_container_width=True,
    )
else:
    st.info("Choose at least one layer in the sidebar to display the map.")

st.caption("Data source: " + source)
