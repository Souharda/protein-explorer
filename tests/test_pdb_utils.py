from bioinfo.pdb_utils import residue_frequency, basic_stats

def test_residue_frequency():
    seq = "ACDEFGHIKLMNPQRSTVWYACD"
    freq = residue_frequency(seq)
    assert freq["A"] == 2
    assert freq["W"] == 1

def test_basic_stats():
    seq = "AAA"
    stats = basic_stats(seq)
    assert stats["length"] == 3
    assert stats["counts"]["A"] == 3
