import streamlit as st
import plotly.express as px
from utils.data_loader import load_csv

st.title("4. Target Prediction")
st.caption("Synthetic Table 3 style module: compound-protein relationships.")

df = load_csv("target_links.csv")
st.dataframe(df, use_container_width=True)

compound = st.selectbox("Filter by compound", ["All"] + sorted(df.Compound.unique()))
filtered = df if compound == "All" else df[df.Compound == compound]

fig = px.histogram(filtered, x="Protein", color="Target_Class", title="Predicted target frequency")
st.plotly_chart(fig, use_container_width=True)

st.write("### Selected links")
st.dataframe(filtered, use_container_width=True)
