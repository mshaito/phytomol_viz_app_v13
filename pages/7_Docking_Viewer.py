import streamlit as st
import plotly.express as px
from utils.data_loader import load_csv

st.title("7. Docking Viewer")
st.caption("Synthetic Figures 7 and 8 style module: docking scores and interaction summaries.")

df = load_csv("docking_scores.csv")
st.dataframe(df, use_container_width=True)

fig = px.bar(df.sort_values("Docking_Score"), x="Compound", y="Docking_Score", color="Protein", hover_data=["Hydrogen_Bonds", "Key_Residues"], title="Synthetic docking score ranking")
st.plotly_chart(fig, use_container_width=True)

heat = df.pivot_table(index="Protein", columns="Compound", values="Docking_Score")
fig2 = px.imshow(heat, text_auto=True, aspect="auto", title="Docking score heatmap")
st.plotly_chart(fig2, use_container_width=True)

st.markdown("Lower docking scores generally suggest more favorable predicted binding, but docking alone should not be interpreted as biological validation.")
