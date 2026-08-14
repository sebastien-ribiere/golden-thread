from pathlib import Path
from loop_control import ProgressStatus, evaluate_directory

ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / "loop.yaml"

def evaluate(name: str):
    return evaluate_directory(ROOT / "fixtures" / name, POLICY)

def test_productive_trajectory_stays_healthy():
    results = evaluate("productive")
    assert results[0].status == ProgressStatus.BASELINE
    assert results[1].status == ProgressStatus.OBSERVED
    assert results[2].status == ProgressStatus.OBSERVED
    assert not any(result.stagnation_detected for result in results)

def test_stagnant_trajectory_is_detected():
    results = evaluate("stagnant")
    assert results[1].status == ProgressStatus.NO_OBSERVED
    assert results[1].checkpoints_without_observed_progress == 1
    assert results[2].checkpoints_without_observed_progress == 2
    assert results[2].stagnation_detected is True

def test_claimed_progress_does_not_reset_stagnation():
    results = evaluate("claimed-only")
    assert results[1].claimed_progress is True
    assert results[1].observed_progress is False
    assert results[1].checkpoints_without_observed_progress == 1
    assert results[2].claimed_progress is True
    assert results[2].observed_progress is False
    assert results[2].checkpoints_without_observed_progress == 2
    assert results[2].stagnation_detected is True
