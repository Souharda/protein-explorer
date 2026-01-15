# Protein Explorer 🧬

A Python-based bioinformatics web application to explore protein 3D structures from the Protein Data Bank (PDB).

This app allows users to enter a PDB ID and interactively:
- View protein sequences (per chain)
- Analyze residue composition
- Visualize residue frequency plots
- Explore the 3D protein structure interactively

---

## 🔬 Features

- 🔍 Fetch protein structures directly from RCSB PDB
- 🧾 Extract and display chain-wise protein sequences
- 📊 Residue frequency analysis with plots
- 🧬 Interactive 3D protein visualization
- 🌐 User-friendly web interface using Streamlit

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit** (web app)
- **Biopython** (PDB parsing)
- **py3Dmol** (3D structure visualization)
- **Matplotlib & Pandas**
- **Git & GitHub**

---

## ▶️ How to Run Locally

```bash
git clone https://github.com/Souharda/protein-explorer.git
cd protein-explorer

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
streamlit run app/app.py
