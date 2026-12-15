"""Bounded rolling maintenance decisions for the development simulator."""

from dataclasses import dataclass, replace
from math import isfinite

from swarm_rejoin.evaluation import RecoveryOutcome, evaluate_recovery
from swarm_rejoin.lifecycle import OperationalEvidence, Phase
from swarm_rejoin.verification import Rejected


POLICIES = ("B3-nominal", "B3-contingency", "B3-fixed")


@dataclass(frozen=True)
class FleetConfig:
    activation_s: int = 2
    recovery_s: int = 4
    launch_s: int = 1
    dispatch_s: tuple[int, ...] = (3, 5, 7)
    fault_scale: float = 1.0

    def __post_init__(self):
        for duration in (self.activation_s, self.recovery_s, self.launch_s, *self.dispatch_s):
            if type(duration) is not int or duration < 1:
                raise ValueError("Durations must be positive integer seconds")
        if len(self.dispatch_s) != 3:
            raise ValueError("Provide a dispatch time for each of U1, U2 and U3")
        if not isfinite(self.fault_scale) or self.fault_scale < 0:
            raise ValueError("Fault scale must be finite and nonnegative")


def plan(policy, second, horizon, demand, available, candidates, config):
    """Only public schedule, present readiness and admissible options enter the planner.

    available maps each vehicle to its earliest projected service second or None.
    It holds current readiness constant. Replan when the single slot is free.
    """
    if policy not in POLICIES:
        raise ValueError("Unknown fleet policy")

    def deficit(vehicle=None, completion=None):
        projected = dict(available)
        if vehicle is not None and projected[vehicle] is not None:
            projected[vehicle] = (None if completion is None else
                                  max(projected[vehicle], completion + config.launch_s))
        return sum(max(0, demand - sum(t is not None and t <= s for t in projected.values()))
                   for s in range(max(1, second), horizon))

    success = second + config.activation_s
    alternatives = {"defer": {"unchanged": deficit()}}
    for name in sorted(candidates):
        alternatives[name] = {
            "success": deficit(name, success),
            "fallback": deficit(name, success + config.recovery_s),
            "isolation": deficit(name, None),
        }

    def rank(name):
        branches = alternatives[name]
        if name == "defer":
            return branches["unchanged"], 1, 0, name
        cost = max(branches.values()) if policy == "B3-contingency" else branches["success"]
        return cost, 0, branches["fallback"] if policy == "B3-contingency" else 0, name

    choice = min(candidates, default="defer") if policy == "B3-fixed" else min(alternatives, key=rank)
    return choice, alternatives


class Fleet:
    """One pending release per returning member and one shared ground activation slot."""

    def __init__(self, nodes, repo, scenario, policy, demand, config, horizon):
        self.nodes, self.scenario, self.policy = nodes, scenario, policy
        self.demand, self.config, self.horizon = demand, config, horizon
        self.dispatch = dict(zip(("U1", "U2", "U3"), config.dispatch_s, strict=True))
        self.events, self.outcomes = [], []
        self.pending = set(self.dispatch)
        self.started, self.completed = [], []
        self.busy = None
        self.due = None
        self.launch = {}
        # Independent expected images from the injected transition outcomes.
        self.expected = dict.fromkeys(nodes, "old")
        for name in self.dispatch:
            node = nodes[name]
            if name == "U1" and scenario.interrupted:
                repo.fetcher.truncate_targets = True
                try:
                    node.stage("new.bin")
                except Rejected as exc:
                    if exc.reason != "TUF_VERIFICATION_FAILED" or node.staged is not None:
                        raise
                    self.record(-2, name, "partial_transfer_rejected")
                else:
                    raise AssertionError("Truncated update accepted")
                finally:
                    repo.fetcher.truncate_targets = False
            node.stage("new.bin")
            self.record(-1, name, "verified")
        if scenario.restart_producer:
            node = nodes["U1"]
            node.set_producer(replace(node.producer, boot="boot-2"))
            self.record(0, "U1", "producer_restart")

    def record(self, second, name, event, **details):
        node = self.nodes[name]
        self.events.append(dict(second=second, vehicle=name, event=event, phase=node.phase.value,
                                session=node.session, release=node.active.release.release_id, **details))

    def airborne(self, name, second):
        return name not in self.dispatch or (name in self.launch and second >= self.launch[name])

    def advance(self, second, now):
        # Same-second ordering: revocation, health, dispatch, then observations and planning.
        if self.scenario.revoke_old and second == self.config.activation_s:
            self.nodes["U1"].verifier.policy.revoked.add("old")
            self.record(second, "U1", "old_release_revoked")
        if self.busy and second == self.due:
            name = self.busy
            node = self.nodes[name]
            node.observe_operational(OperationalEvidence(True, False, now))
            recovering = node.phase == Phase.RECOVERING
            failure = name == "U1" and self.scenario.fail_activation and not recovering
            node.report_health(not failure, now)
            self.busy = None
            if recovering:
                self.expected[name] = "old"
                restored = node.healthy and node.active.release.release_id == "old"
                self.outcomes.append(RecoveryOutcome.RESTORED_HEALTHY_AUTHORIZED
                                     if restored else RecoveryOutcome.ATTEMPT_FAILED)
            elif failure:
                if self.scenario.revoke_old:
                    if node.phase != Phase.FAILED:
                        raise AssertionError("Prohibited fallback accepted")
                    self.outcomes.append(RecoveryOutcome.NO_USABLE_FALLBACK)
                else:
                    if node.phase != Phase.RECOVERING:
                        raise AssertionError("Expected authorized fallback")
                    self.busy = name
                    self.due = second + self.config.recovery_s
            elif node.healthy:
                self.expected[name] = "new"
                self.completed.append(name)
            self.record(second, name, "fallback_health" if recovering else "candidate_health",
                        reason=node.last_reason)
        for name, deadline in self.dispatch.items():
            if second < deadline or name in self.launch:
                continue
            self.pending.discard(name)
            if self.nodes[name].arming_permitted():
                self.launch[name] = second + self.config.launch_s
                self.record(second, name, "launch", airborne_at=self.launch[name])

    def schedule(self, second, now, rule):
        if self.busy or not self.pending:
            return
        available, candidates = {}, []
        for name, node in self.nodes.items():
            app_ok = node.arming_permitted()
            ready = node.navigation_ready(now, rule)
            earliest = self.launch.get(name, self.dispatch[name] + self.config.launch_s
                                       if name in self.dispatch else 0)
            available[name] = max(second, earliest) if ready and app_ok else None
            if name in self.pending and app_ok and node.phase == Phase.STAGED:
                candidates.append(name)
        action, scores = plan(self.policy, second, self.horizon, self.demand, available, candidates, self.config)
        self.events.append(dict(second=second, event="decision", action=action, available=available,
                                projected_unmet_seconds=scores, candidates=candidates))
        if action != "defer":
            node = self.nodes[action]
            node.begin_activation(now)
            self.pending.remove(action)
            self.started.append(action)
            self.expected[action] = None
            self.busy = action
            self.due = second + self.config.activation_s
            self.record(second, action, "activation", health_due=self.due)

    def summary(self):
        outcomes = self.outcomes.copy()
        if self.busy and self.nodes[self.busy].phase == Phase.RECOVERING:
            outcomes.append(RecoveryOutcome.ATTEMPT_PENDING)
        return dict(activation_order=self.started, updated=self.completed, attempts=len(self.started),
                    completions=len(self.completed), unfinished=self.busy,
                    recovery=evaluate_recovery(outcomes))
