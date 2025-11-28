import os
import requests
from Bio import PDB
from collections import Counter

RCSB_PDB_URL = "https://files.rcsb.org/download/{pdb_id}.pdb"

def download_pdb(pdb_id: str, outdir: str = "data") -> str:
    pdb_id = pdb_id.lower()
    os.makedirs(outdir, exist_ok=True)
    outpath = os.path.join(outdir, f"{pdb_id}.pdb")
    if os.path.exists(outpath):
        return outpath
    url = RCSB_PDB_URL.format(pdb_id=pdb_id)
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    with open(outpath, "wb") as fh:
        fh.write(r.content)
    return outpath

def parse_sequences(pdb_path: str) -> dict:
    parser = PDB.PDBParser(QUIET=True)
    structure = parser.get_structure("X", pdb_path)
    ppb = PDB.PPBuilder()
    chains = {}
    for model in structure:
        for chain in model:
            seq_parts = []
            for pp in ppb.build_peptides(chain):
                seq_parts.append(str(pp.get_sequence()))
            if seq_parts:
                chains[chain.id] = "".join(seq_parts)
    return chains

def residue_frequency(seq: str) -> dict:
    return dict(Counter(seq))

def basic_stats(seq: str) -> dict:
    freq = residue_frequency(seq)
    length = len(seq)
    return {"length": length, "counts": freq}
