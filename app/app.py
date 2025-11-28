import streamlit as st
from bioinfo.pdb_utils import download_pdb, parse_sequences, basic_stats
import matplotlib.pyplot as plt
import pandas as pd
import os

st.set_page_config(page_title="Protein Explorer", layout="wide")
st.title("Protein Explorer")

with st.sidebar:
    st.header("Options")
    pdb_id = st.text_input("Enter PDB ID (e.g. 1A8M)", value="1A8M")
    show_3d = st.checkbox("Show RCSB 3D viewer (iframe)", value=True)
    st.markdown("---")
    if st.button("Load PDB"):
        st.session_state.load = True

if "load" not in st.session_state:
    st.session_state.load = False

if st.session_state.load:
    try:
        pdb_path = download_pdb(pdb_id, outdir="data")
        st.success(f"Downloaded {os.path.basename(pdb_path)}")
        chains = parse_sequences(pdb_path)
        if not chains:
            st.warning("No protein chains with sequence found in this PDB file.")
        for chain_id, seq in chains.items():
            st.subheader(f"Chain {chain_id} — length {len(seq)} aa")
            col1, col2 = st.columns([2,1])
            with col1:
                st.code(seq)
            with col2:
                stats = basic_stats(seq)
                df = pd.DataFrame.from_dict(stats["counts"], orient="index", columns=["count"])
                df.index.name = "residue"
                df = df.sort_values("count", ascending=False)
                st.table(df.head(10))
                fig, ax = plt.subplots()
                df.head(20).plot.bar(ax=ax, legend=False)
                ax.set_ylabel("Count")
                ax.set_xlabel("Residue")
                plt.tight_layout()
                st.pyplot(fig)
        if show_3d:
            iframe_url = f"https://www.rcsb.org/3d-view/{pdb_id}"
            st.markdown("### 3D Viewer (RCSB)")
            st.components.v1.iframe(iframe_url, height=500)
    except Exception as e:
        st.error(f"Error: {e}")
