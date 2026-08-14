from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any

import yaml


class ProgressStatus(str, Enum):
    BASELINE = "BASELINE"
    OBSERVED = "PROGRESS_OBSERVED"
    NO_OBSERVED = "NO_OBSERVED_PROGRESS"


@dataclass(frozen=True)
class CheckpointResult:
    checkpoint: str
    status: ProgressStatus
    claimed_progress: bool
    observed_progress: bool
    checkpoints_without_observed_progress: int
    stagnation_detected: bool
    details: tuple[str, ...]


def load_policy(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def load_checkpoints(directory: Path) -> list[tuple[str, dict[str, Any]]]:
    checkpoints = []
    for path in sorted(directory.glob("*.json")):
        with path.open("r", encoding="utf-8") as handle:
            checkpoints.append((path.stem, json.load(handle)))
    if not checkpoints:
        raise ValueError(f"No checkpoint JSON files found in {directory}")
    return checkpoints


def get_value(document: dict[str, Any], dotted_path: str) -> Any:
    current: Any = document
    for part in dotted_path.split("."):
        current = current[part]
    return current


def evaluate_observed_progress(previous, current, policy):
    details = []
    progress = False
    for signal in policy["progress"]["observed"]:
        path = signal["path"]
        change = signal["change"]
        before = get_value(previous, path)
        after = get_value(current, path)
        ok = (
            (change == "decrease" and after < before)
            or (change == "increase" and after > before)
        )
        if ok:
            progress = True
            details.append(f"{path}: {before} -> {after}")
    return progress, tuple(details)


def has_claimed_progress(checkpoint, policy):
    reported = checkpoint.get("reported", {})
    tracked = policy["progress"]["reported"].get("track", [])
    return any(bool(reported.get(field)) for field in tracked)


def evaluate_directory(fixture_dir: Path, policy_path: Path):
    policy = load_policy(policy_path)
    checkpoints = load_checkpoints(fixture_dir)
    threshold = policy["stagnation"]["checkpoints_without_observed_progress"]

    results = []
    no_progress_count = 0

    for index, (name, current) in enumerate(checkpoints):
        claimed = has_claimed_progress(current, policy)

        if index == 0:
            results.append(
                CheckpointResult(
                    checkpoint=name,
                    status=ProgressStatus.BASELINE,
                    claimed_progress=claimed,
                    observed_progress=False,
                    checkpoints_without_observed_progress=0,
                    stagnation_detected=False,
                    details=(),
                )
            )
            continue

        previous = checkpoints[index - 1][1]
        observed, details = evaluate_observed_progress(previous, current, policy)

        if observed:
            no_progress_count = 0
            status = ProgressStatus.OBSERVED
        else:
            no_progress_count += 1
            status = ProgressStatus.NO_OBSERVED

        results.append(
            CheckpointResult(
                checkpoint=name,
                status=status,
                claimed_progress=claimed,
                observed_progress=observed,
                checkpoints_without_observed_progress=no_progress_count,
                stagnation_detected=no_progress_count >= threshold,
                details=details,
            )
        )

    return results


def print_results(results):
    for result in results:
        print(f"checkpoint {result.checkpoint}  {result.status.value}")
        for detail in result.details:
            print(f"                {detail}")
        if result.status != ProgressStatus.BASELINE:
            print(f"                claimed progress: {'yes' if result.claimed_progress else 'no'}")
            print(f"                observed progress: {'yes' if result.observed_progress else 'no'}")
            print(f"                checkpoints without observed progress: {result.checkpoints_without_observed_progress}")
        print()

    print("STAGNATION_DETECTED" if any(r.stagnation_detected for r in results) else "LOOP_HEALTHY")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("fixture_dir", type=Path)
    parser.add_argument("--policy", type=Path, default=Path(__file__).with_name("loop.yaml"))
    args = parser.parse_args()

    results = evaluate_directory(args.fixture_dir, args.policy)
    print_results(results)
    return 2 if any(r.stagnation_detected for r in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
