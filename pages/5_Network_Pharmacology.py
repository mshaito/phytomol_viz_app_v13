import streamlit as st
import pandas as pd
import networkx as nx
import plotly.graph_objects as go
from utils.data_loader import load_csv

st.title("5. Network Pharmacology")
st.caption("Synthetic Figures 4 to 6 style module: compound-target-pathway networks.")

links = load_csv("target_links.csv")
pathways = load_csv("compound_pathways.csv")

mode = st.radio("Network type", ["Compound-Target", "Compound-Target-Pathway"])

G = nx.Graph()
if mode == "Compound-Target":
    for _, r in links.iterrows():
        G.add_node(r.Compound, node_type="Compound")
        G.add_node(r.Protein, node_type="Protein")
        G.add_edge(r.Compound, r.Protein)
else:
    for _, r in pathways.iterrows():
        G.add_node(r.Compound, node_type="Compound")
        G.add_node(r.Protein, node_type="Protein")
        G.add_node(r.Pathway, node_type="Pathway")
        G.add_node(r.Disease, node_type="Disease")
        G.add_edge(r.Compound, r.Protein)
        G.add_edge(r.Protein, r.Pathway)
        G.add_edge(r.Pathway, r.Disease)

pos = nx.spring_layout(G, seed=42)
edge_x, edge_y = [], []
for a, b in G.edges():
    x0, y0 = pos[a]
    x1, y1 = pos[b]
    edge_x += [x0, x1, None]
    edge_y += [y0, y1, None]

node_x, node_y, text, group = [], [], [], []
for n, attrs in G.nodes(data=True):
    x, y = pos[n]
    node_x.append(x); node_y.append(y); text.append(n); group.append(attrs.get("node_type", "Node"))

fig = go.Figure()
fig.add_trace(go.Scatter(x=edge_x, y=edge_y, mode="lines", line=dict(width=1), hoverinfo="none"))
fig.add_trace(go.Scatter(x=node_x, y=node_y, mode="markers+text", text=text, textposition="top center", marker=dict(size=18), hovertext=group))
fig.update_layout(title=mode, showlegend=False, height=650)
st.plotly_chart(fig, use_container_width=True)

centrality = nx.degree_centrality(G)
cent_df = pd.DataFrame({"Node": list(centrality.keys()), "Degree_Centrality": list(centrality.values())}).sort_values("Degree_Centrality", ascending=False)
st.write("### Hub ranking")
st.dataframe(cent_df, use_container_width=True)
