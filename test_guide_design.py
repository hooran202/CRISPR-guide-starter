from crispr_starter.guide_design import gc_content, find_guides, longest_homopolymer_run


def test_gc_content():
    assert gc_content("GGCC") == 100.0
    assert gc_content("AATT") == 0.0


def test_longest_homopolymer_run():
    assert longest_homopolymer_run("AAATTTGG") == 3
    assert longest_homopolymer_run("ATGC") == 1


def test_find_guides_returns_candidates():
    sequence = "AAAAACCCCCAAAAAGGGGGGGATGCGTACGTACGTACGTACGG"
    guides = find_guides(sequence)
    assert isinstance(guides, list)
