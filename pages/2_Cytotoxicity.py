import streamlit as st
import plotly.express as px
from utils.data_loader import load_csv

st.title("2. Cytotoxicity")
st.caption("Synthetic Figure 2 style module: dose-response and IC50 concept.")

df = load_csv("cytotoxicity.csv")
cell_lines = st.multiselect("Cell lines", sorted(df.Cell_Line.unique()), default=sorted(df.Cell_Line.unique()))
filtered = df[df.Cell_Line.isin(cell_lines)]

fig = px.line(filtered, x="Concentration", y="Viability", color="Cell_Line", markers=True, title="Synthetic dose-response curves")
st.plotly_chart(fig, use_container_width=True)

st.markdown("""
### Equation concept
A common dose-response model is the four-parameter logistic curve:

`Y = Bottom + (Top - Bottom) / (1 + (X / IC50)^HillSlope)`

This starter page displays synthetic measured points. Curve fitting can be added later with SciPy.
""")
