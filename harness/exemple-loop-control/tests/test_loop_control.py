from copy import deepcopy
from pathlib import Path

import pytest
import yaml

from loop_control import ProgressStatus, evaluate_directory, load_policy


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

    assert results[2].status == ProgressStatus.NO_OBSERVED
    assert results[2].checkpoints_without_observed_progress == 2
    assert results[2].stagnation_detected is True


def test_claimed_reduction_of_remaining_hypotheses_does_not_reset_stagnation():
    results = evaluate("claimed-only")

    # The agent reports 3 -> 2 -> 1 remaining hypotheses.
    # Harness-observed test metrics remain exactly unchanged.
    assert results[1].claimed_progress is True
    assert results[1].observed_progress is False
    assert results[1].status == ProgressStatus.NO_OBSERVED
    assert results[1].checkpoints_without_observed_progress == 1

    assert results[2].claimed_progress is True
    assert results[2].observed_progress is False
    assert results[2].status == ProgressStatus.NO_OBSERVED
    assert results[2].checkpoints_without_observed_progress == 2
    assert results[2].stagnation_detected is True


def test_policy_rejects_reported_path_as_observed_signal(tmp_path):
    policy = yaml.safe_load(POLICY.read_text(encoding="utf-8"))
    invalid = deepcopy(policy)
    invalid["progress"]["observed"].append(
        {
            "path": "reported.remaining_hypotheses",
            "change": "decrease",
        }
    )

    path = tmp_path / "invalid-loop.yaml"
    path.write_text(yaml.safe_dump(invalid), encoding="utf-8")

    with pytest.raises(ValueError, match="observed\\.\\*"):
        load_policy(path)


def test_policy_rejects_reported_progress_resetting_stagnation(tmp_path):
    policy = yaml.safe_load(POLICY.read_text(encoding="utf-8"))
    invalid = deepcopy(policy)
    invalid["progress"]["reported"]["resets_stagnation"] = True

    path = tmp_path / "invalid-loop.yaml"
    path.write_text(yaml.safe_dump(invalid), encoding="utf-8")

    with pytest.raises(ValueError, match="Reported progress cannot reset"):
        load_policy(path)
