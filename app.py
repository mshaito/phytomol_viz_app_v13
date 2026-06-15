import streamlit as st
from pathlib import Path
from utils.data_loader import list_demo_files

st.set_page_config(page_title="PhytoMol-Viz", page_icon="🧬", layout="wide")

ROOT = Path(__file__).parent
logo = ROOT / "assets" / "logo.svg"

st.title("🧬 PhytoMol-Viz")
st.subheader("Interactive Natural Product Drug Discovery Visualization")

if logo.exists():
    st.image(str(logo), width=380)

st.info(
    "This prototype uses synthetic demonstration data inspired by common workflows in GC-MS, "
    "cytotoxicity, ADMET, target prediction, docking, and molecular dynamics analysis."
)

st.markdown("""
### Suggested workflow
1. Start with **Home** for the workflow overview.
2. Inspect compounds in **GC-MS Explorer**.
3. Explore dose-response and IC50 concepts in **Cytotoxicity**.
4. Compare molecular descriptors in **ADMET Dashboard**.
5. Explore compound-protein relationships in **Target Prediction** and **Network Pharmacology**.
6. Inspect synthetic docking and MD metrics in **Docking Viewer** and **MD Simulation Viewer**.
7. Summarize the workflow in **Report Summary**.

### Data status
All included datasets are synthetic and should not be reported as experimental findings.
""")

with st.expander("Included demo datasets"):
    for f in list_demo_files():
        st.write(f"- `{f}`")

st.success("Use the pages in the sidebar to explore each module.")
