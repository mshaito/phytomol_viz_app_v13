import streamlit as st
from pathlib import Path

st.set_page_config(page_title="PhytoMol-Viz Home", page_icon="🧬", layout="wide")

st.title("🧬 PhytoMol-Viz")
st.subheader("Interactive visualization platform for natural product drug discovery workflows")

logo = Path(__file__).resolve().parents[1] / "assets" / "logo.svg"
if logo.exists():
    st.image(str(logo), width=360)

st.info(
    "This version uses synthetic demonstration data. It is intended for app development, teaching, "
    "workflow visualization, and future replacement with real experimental or computational outputs."
)

st.markdown("""
### Workflow covered in this prototype
1. **GC-MS Explorer**, compound profile and relative abundance.
2. **Cytotoxicity**, dose-response and IC50 interpretation.
3. **ADMET Dashboard**, molecular descriptors and drug-likeness.
4. **Target Prediction**, compound-protein relationships.
5. **Network Pharmacology**, compound-target-pathway graph exploration.
6. **PPI Network**, hub protein analysis.
7. **Docking Viewer**, docking score comparison and interaction summaries.
8. **MD Simulation Viewer**, RMSD, RMSF, Rg, H-bonds, and SASA metrics.
9. **Report Summary**, export-ready interpretation.

### Design principle
The vetiver paper can be used as the first case-study structure, but the app is designed to become a reusable platform for other natural product studies.
""")

c1, c2, c3 = st.columns(3)
c1.metric("App version", "1.2")
c2.metric("Data mode", "Synthetic demo")
c3.metric("Core modules", "9")
