"""Basic tests for the strain-design pipeline."""
from straindesign.model_io import load_model, model_summary
from straindesign.analysis import run_fba, rank_targets

MODEL = "data/ecoli_core.xml"


def test_model_loads():
    model = load_model(MODEL)
    assert model_summary(model)["reactions"] > 0


def test_fba_feasible():
    model = load_model(MODEL)
    assert run_fba(model) > 0


def test_rank_targets_nonempty():
    model = load_model(MODEL)
    targets = rank_targets(model, "EX_succ_e")
    assert len(targets) > 0
    assert "reaction" in targets.columns
