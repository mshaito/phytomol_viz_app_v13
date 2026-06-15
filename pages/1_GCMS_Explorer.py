import streamlit as st
import plotly.express as px
from utils.data_loader import load_csv

st.title("1. GC-MS Explorer")
st.caption("Synthetic Table 1 style module: compound profile and relative abundance.")

df = load_csv("gcms_compounds.csv")
st.dataframe(df, use_container_width=True)

fig = px.bar(df.sort_values("Area_Percent", ascending=False), x="Compound", y="Area_Percent", color="Chemical_Class", title="Relative abundance of synthetic compounds")
st.plotly_chart(fig, use_container_width=True)

selected = st.selectbox("Select a compound", df["Compound"])
row = df[df["Compound"] == selected].iloc[0]
st.metric("Area %", f"{row['Area_Percent']}%")
st.write(f"**Retention time:** {row['Retention_Time']} min")
st.write(f"**Chemical class:** {row['Chemical_Class']}")
