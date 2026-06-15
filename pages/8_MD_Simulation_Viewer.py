import streamlit as st
import plotly.express as px
from utils.data_loader import load_csv

st.title("8. MD Simulation Viewer")
st.caption("Synthetic Figures 9 and 10 style module: RMSD, RMSF, Rg, H-bonds, and SASA.")

md = load_csv("md_metrics.csv")
rmsf = load_csv("rmsf.csv")

complexes = sorted(md.Complex.unique())
selected = st.multiselect("Complexes", complexes, default=complexes)
f = md[md.Complex.isin(selected)]

for metric in ["RMSD", "Rg", "H_Bonds", "SASA"]:
    fig = px.line(f, x="Time_ns", y=metric, color="Complex", markers=True, title=f"{metric} over simulation time")
    st.plotly_chart(fig, use_container_width=True)

st.write("### RMSF by residue")
rmsf_long = rmsf.melt(id_vars="Residue", var_name="Complex", value_name="RMSF")
rmsf_long = rmsf_long[rmsf_long.Complex.isin(selected)]
fig = px.line(rmsf_long, x="Residue", y="RMSF", color="Complex", markers=True, title="Synthetic RMSF profile")
st.plotly_chart(fig, use_container_width=True)
