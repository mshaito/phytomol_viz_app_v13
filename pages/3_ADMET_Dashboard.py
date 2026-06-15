import streamlit as st
import plotly.express as px
from utils.data_loader import load_csv

st.title("3. ADMET Dashboard")
st.caption("Synthetic Table 2 and Figure 3 style module: molecular descriptors and drug-likeness.")

df = load_csv("admet_properties.csv")
st.dataframe(df, use_container_width=True)

compound = st.selectbox("Select compound", df.Compound)
row = df[df.Compound == compound].iloc[0]

c1, c2, c3, c4 = st.columns(4)
c1.metric("MW", row.MW)
c2.metric("LogP", row.LogP)
c3.metric("TPSA", row.TPSA)
c4.metric("Drug-likeness", row.Drug_Likeness)

fig = px.scatter(df, x="MW", y="LogP", size="TPSA", color="Drug_Likeness", hover_name="Compound", title="MW vs LogP with TPSA size")
st.plotly_chart(fig, use_container_width=True)

st.markdown("""
### Interpretation guide
- **MW**: molecular weight.
- **LogP**: lipophilicity.
- **TPSA**: polar surface area.
- **HBA/HBD**: hydrogen bond acceptors and donors.
""")
