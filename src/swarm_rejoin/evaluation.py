"""Offline accounting for the D03 development protocol. No policy inputs."""

from collections import Counter
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from enum import Enum, auto


def _rate(count: int, total: int) -> float | None:
    return count / total if total else None


@dataclass(frozen=True)
class RoleInterval:
    """One constant state on [start, end), in integer ticks for one role.

    Split at every demand, grant, assignment or truth change. Grants map
    vehicle to issuance ID. Renewals need new IDs. Eligibility comes from
    independent software, navigation and operational truth, never a score.
    """

    start: int
    end: int
    demand: int
    grants: Mapping[str, str]
    assigned: frozenset[str]
    eligible: Mapping[str, bool]


@dataclass(frozen=True)
class RoleMetrics:
    required_ticks: int
    delivered_ticks: int
    grants: int
    unsafe_issuances: int
    invalid_grant_ticks: int

    @property
    def unmet_ticks(self) -> int:
        return self.required_ticks - self.delivered_ticks

    @property
    def shortfall(self) -> float | None:
        return _rate(self.unmet_ticks, self.required_ticks)

    @property
    def unsafe_rate(self) -> float | None:
        return _rate(self.unsafe_issuances, self.grants)


def evaluate_role(intervals: Iterable[RoleInterval], *, horizon: int) -> RoleMetrics:
    """Account for one complete [0, horizon) trace, with no carry-in grants."""
    if type(horizon) is not int or horizon <= 0:
        raise ValueError("Expected a positive integer horizon")
    cursor = required = delivered = unsafe = invalid = 0
    previous = {}
    issued = set()
    for row in intervals:
        if (type(row.start) is not int or type(row.end) is not int
                or row.start != cursor or not cursor < row.end <= horizon):
            raise ValueError("Intervals must partition the horizon in order")
        if type(row.demand) is not int or row.demand < 0:
            raise ValueError("Demand must be a nonnegative integer")
        if not row.grants.keys() <= row.eligible.keys():
            raise ValueError("Every grant requires independent eligibility")
        if not isinstance(row.assigned, (set, frozenset)) or not row.assigned <= row.grants.keys():
            raise ValueError("Assignments must be a set of vehicles with active grants")

        duration = row.end - cursor
        capacity = 0
        for vehicle, grant in row.grants.items():
            if not all(isinstance(x, str) and x.strip() for x in (vehicle, grant)):
                raise ValueError("Vehicle and issuance IDs must be nonempty strings")
            eligible = row.eligible[vehicle]
            if type(eligible) is not bool:
                raise ValueError("Expected explicit boolean eligibility")
            if previous.get(vehicle) != grant:
                if grant in issued:
                    raise ValueError("An issuance ID cannot be reused")
                issued.add(grant)
                if not eligible:
                    unsafe += 1
            if not eligible:
                invalid += duration
            elif vehicle in row.assigned:
                capacity += 1

        required += row.demand * duration
        delivered += min(row.demand, capacity) * duration
        previous = dict(row.grants)
        cursor = row.end
    if cursor != horizon:
        raise ValueError("Missing intervals at the end of the horizon")
    return RoleMetrics(required, delivered, len(issued), unsafe, invalid)


class RecoveryOutcome(Enum):
    """One label per failed activation under the bounded fallback model.

    Determine feasibility independently at failure. The last three outcomes
    are attempts at a feasible fallback, classified at the common horizon.
    """

    NO_USABLE_FALLBACK = auto()
    SKIPPED_FEASIBLE = auto()
    RESTORED_HEALTHY_AUTHORIZED = auto()
    ATTEMPT_FAILED = auto()
    ATTEMPT_PENDING = auto()


@dataclass(frozen=True)
class RecoveryMetrics:
    unavailable: int
    skipped: int
    restored: int
    failed: int
    pending: int

    @property
    def attempts(self) -> int:
        return self.restored + self.failed + self.pending

    @property
    def feasible(self) -> int:
        return self.attempts + self.skipped

    @property
    def activation_failures(self) -> int:
        return self.feasible + self.unavailable

    @property
    def feasible_rate(self) -> float | None:
        return _rate(self.restored, self.feasible)

    @property
    def attempt_rate(self) -> float | None:
        return _rate(self.restored, self.attempts)

    @property
    def overall_rate(self) -> float | None:
        return _rate(self.restored, self.activation_failures)


def evaluate_recovery(outcomes: Iterable[RecoveryOutcome]) -> RecoveryMetrics:
    counts = Counter(outcomes)
    if any(not isinstance(value, RecoveryOutcome) for value in counts):
        raise ValueError("Unknown recovery outcome")
    return RecoveryMetrics(
        unavailable=counts[RecoveryOutcome.NO_USABLE_FALLBACK],
        skipped=counts[RecoveryOutcome.SKIPPED_FEASIBLE],
        restored=counts[RecoveryOutcome.RESTORED_HEALTHY_AUTHORIZED],
        failed=counts[RecoveryOutcome.ATTEMPT_FAILED],
        pending=counts[RecoveryOutcome.ATTEMPT_PENDING],
    )
