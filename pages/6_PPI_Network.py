import streamlit as st
import pandas as pd
import networkx as nx
import plotly.graph_objects as go
from utils.data_loader import load_csv

st.title("6. Protein-Protein Interaction Network")
st.caption("Synthetic Figure 5 style module: PPI network and hub proteins.")

df = load_csv("ppi_network.csv")
st.dataframe(df, use_container_width=True)

threshold = st.slider("Minimum interaction score", 0.0, 1.0, 0.65, 0.01)
f = df[df.Interaction_Score >= threshold]

G = nx.Graph()
for _, r in f.iterrows():
    G.add_edge(r.Protein_A, r.Protein_B, weight=r.Interaction_Score)

pos = nx.spring_layout(G, seed=7)
edge_x, edge_y = [], []
for a, b in G.edges():
    x0, y0 = pos[a]; x1, y1 = pos[b]
    edge_x += [x0, x1, None]; edge_y += [y0, y1, None]
node_x, node_y, labels = [], [], []
for n in G.nodes():
    x, y = pos[n]; node_x.append(x); node_y.append(y); labels.append(n)

fig = go.Figure()
fig.add_trace(go.Scatter(x=edge_x, y=edge_y, mode="lines", hoverinfo="none"))
fig.add_trace(go.Scatter(x=node_x, y=node_y, mode="markers+text", text=labels, textposition="top center", marker=dict(size=20)))
fig.update_layout(title="Synthetic PPI network", showlegend=False, height=600)
st.plotly_chart(fig, use_container_width=True)

hub = pd.DataFrame({"Protein": list(dict(G.degree()).keys()), "Degree": list(dict(G.degree()).values())}).sort_values("Degree", ascending=False)
st.write("### Protein degree")
st.dataframe(hub, use_container_width=True)
