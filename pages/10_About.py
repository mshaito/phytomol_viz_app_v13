import streamlit as st

st.set_page_config(page_title="About PhytoMol-Viz", page_icon="ℹ️", layout="wide")

st.title("ℹ️ About PhytoMol-Viz")

st.markdown("""
**PhytoMol-Viz** is a Streamlit-based research and educational prototype for visualizing computational natural product drug discovery workflows.

### Current status
- Uses synthetic demonstration data.
- Does not claim real biological or therapeutic findings.
- Supports modular expansion toward real GC-MS, docking, ADMET, network, and MD outputs.

### Planned future features
- User upload validation.
- Real AutoDock Vina output parsing.
- GROMACS XVG parsing.
- Protein and ligand 3D visualization.
- PDF and HTML report export.
- Dataset selector for multiple natural product studies.

### Suggested citation wording for future manuscripts
PhytoMol-Viz is an interactive web-based visualization platform designed to support exploratory analysis and educational interpretation of natural product drug discovery workflows, including chemical profiling, ADMET properties, target prediction, network pharmacology, docking, and molecular dynamics metrics.
""")
