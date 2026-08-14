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
        policy = yaml.safe_load(handle)
    validate_policy(policy)
    return policy


def validate_policy(policy: dict[str, Any]) -> None:
    """Enforce the provenance boundary between observed and reported signals.

    A metric may reset stagnation only if it comes from the harness-owned
    ``observed`` namespace. This prevents an agent declaration from being
    silently promoted to observed progress by configuration.
    """
    for signal in policy.get("progress", {}).get("observed", []):
        path = signal.get("path", "")
        if not path.startswith("observed."):
            raise ValueError(
                "Observed progress signals must read from 'observed.*'; "
                f"got {path!r}"
            )

    reported = policy.get("progress", {}).get("reported", {})
    if reported.get("resets_stagnation", False):
        raise ValueError(
            "Reported progress cannot reset stagnation in this PoC."
        )


def load_checkpoints(directory: Path) -> list[tuple[str, dict[str, Any]]]:
    checkpoints: list[tuple[str, dict[str, Any]]] = []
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


def evaluate_observed_progress(
    previous: dict[str, Any],
    current: dict[str, Any],
    policy: dict[str, Any],
) -> tuple[bool, tuple[str, ...]]:
    """Compare only harness-observed metrics.

    This function deliberately never reads ``reported``. The provenance of a
    signal is part of the contract, not merely metadata.
    """
    details: list[str] = []
    progress = False

    for signal in policy["progress"]["observed"]:
        path = signal["path"]
        change = signal["change"]
        before = get_value(previous, path)
        after = get_value(current, path)

        changed_as_expected = (
            (change == "decrease" and after < before)
            or (change == "increase" and after > before)
        )

        if changed_as_expected:
            progress = True
            details.append(f"{path}: {before} -> {after}")

    return progress, tuple(details)


def has_claimed_progress(
    checkpoint: dict[str, Any], policy: dict[str, Any]
) -> bool:
    """Track agent claims without turning them into observed progress."""
    reported = checkpoint.get("reported", {})
    tracked = policy["progress"]["reported"].get("track", [])
    return any(bool(reported.get(field)) for field in tracked)


def evaluate_directory(
    fixture_dir: Path,
    policy_path: Path,
) -> list[CheckpointResult]:
    policy = load_policy(policy_path)
    checkpoints = load_checkpoints(fixture_dir)
    threshold = policy["stagnation"]["checkpoints_without_observed_progress"]

    results: list[CheckpointResult] = []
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
        observed, details = evaluate_observed_progress(
            previous, current, policy
        )

        # Core invariant: only OBSERVED progress resets stagnation.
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


def print_results(results: list[CheckpointResult]) -> None:
    for result in results:
        print(f"checkpoint {result.checkpoint}  {result.status.value}")

        for detail in result.details:
            print(f"                {detail}")

        if result.status != ProgressStatus.BASELINE:
            print(
                "                claimed progress: "
                + ("yes" if result.claimed_progress else "no")
            )
            print(
                "                observed progress: "
                + ("yes" if result.observed_progress else "no")
            )
            print(
                "                checkpoints without observed progress: "
                f"{result.checkpoints_without_observed_progress}"
            )

        print()

    if any(result.stagnation_detected for result in results):
        print("STAGNATION_DETECTED")
    else:
        print("LOOP_HEALTHY")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Evaluate Golden Thread loop-control checkpoints."
    )
    parser.add_argument(
        "fixture_dir",
        type=Path,
        help="Directory containing ordered checkpoint JSON files.",
    )
    parser.add_argument(
        "--policy",
        type=Path,
        default=Path(__file__).with_name("loop.yaml"),
        help="Path to loop policy YAML.",
    )
    args = parser.parse_args()

    results = evaluate_directory(args.fixture_dir, args.policy)
    print_results(results)

    return 2 if any(result.stagnation_detected for result in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
