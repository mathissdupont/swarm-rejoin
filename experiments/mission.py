"""Paired six-vehicle development simulation. Run from the repository root."""

import argparse
from dataclasses import asdict, dataclass, replace
import hashlib
from itertools import groupby, tee
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import uuid

import numpy as np

from experiments import d01_traces as d01
from experiments import fleet
from swarm_rejoin.demo import environment
from swarm_rejoin.evaluation import RecoveryOutcome, RoleInterval, evaluate_recovery, evaluate_role
from swarm_rejoin.fixture_repository import SignedFixtureRepository, release_fields
from swarm_rejoin.lifecycle import (
    ModeledVehicle, NavigationEvidence, OperationalEvidence, Phase, ProducerContext, RoleRule,
)
from swarm_rejoin.verification import Rejected, ReleaseVerifier, SecurityPolicy


@dataclass(frozen=True)
class Scenario:
    sensor: str = "clean"
    interrupted: bool = True
    fail_activation: bool = True
    stale: bool = False
    revoke_old: bool = False
    restart_producer: bool = False
    injection: tuple[str, int] | None = None


SCENARIOS = {
    "clean": Scenario(fail_activation=False, interrupted=False),
    "navigation": Scenario(sensor="ramp", fail_activation=False, interrupted=False),
    "fallback": Scenario(),
    "joint": Scenario(sensor="ramp"),
    "outage": Scenario(sensor="outage"),
    "stale": Scenario(stale=True),
    "prohibited": Scenario(revoke_old=True),
    "reset": Scenario(restart_producer=True),
}
POLICIES = ("B3-nominal", "B3-contingency")
FAULTS = ("outage", "step", "ramp")
VEHICLES = ("U1", "U2", "U3", "U4", "U5", "U6")
HORIZON = 240
RATE = 10
RULE = RoleRule(max_age=2, max_error=2, permission_ttl=1)
TOLERANCE_M = 2.0
IMAGES = {"old": b"Development mission application v1", "new": b"Development mission application v2"}


def choose_action(policy, demand, incumbents):
    """One update opportunity. Rank by worst projected deficit, then progress."""
    if policy not in POLICIES:
        raise ValueError("Unknown policy")
    # Both know success can restore one unit and isolation can cost one.
    # Neither sees whether activation, fallback or sensor observations will fail.
    branches = {"defer": [incumbents + 1], "activate": [incumbents + 1, incumbents]}
    scores = {}
    for action, capacity in branches.items():
        considered = capacity[:1] if policy == "B3-nominal" else capacity
        scores[action] = max(0, demand - min(considered))
    return min(scores, key=lambda action: (scores[action], action != "activate")), scores


def provision(cache):
    repo = SignedFixtureRepository()
    for epoch, (name, payload) in enumerate(IMAGES.items(), 1):
        repo.add(name + ".bin", payload, release_fields(name, epoch))
    repo.publish()
    nodes = {}
    for name in VEHICLES:
        verifier = ReleaseVerifier(repo.bootstrap, cache / name, repo.fetcher,
                                   SecurityPolicy(), trusted_host_clock=True)
        node = ModeledVehicle(name, verifier, verifier.verify("old.bin"))
        node.set_producer(ProducerContext("boot-1", "d01", "local"))
        nodes[name] = node
    return repo, nodes


def maintenance(repo, node, scenario, policy, demand):
    events = []

    def record(second, event, **details):
        events.append(dict(second=second, event=event, phase=node.phase.value,
                           session=node.session, release=node.active.release.release_id,
                           reason=node.last_reason, **details))

    node.observe_operational(OperationalEvidence(True, False, 0))
    record(0, "reconnect")
    if scenario.interrupted:
        before = node.active
        repo.fetcher.truncate_targets = True
        try:
            node.stage("new.bin")
        except Rejected as exc:
            if exc.reason != "TUF_VERIFICATION_FAILED" or node.active != before or node.staged is not None:
                raise
            record(1, "partial_transfer_rejected")
        else:
            raise AssertionError("Truncated transfer passed verification")
        finally:
            repo.fetcher.truncate_targets = False
    node.stage("new.bin")
    record(2, "verified")
    action, deficits = choose_action(policy, demand, len(VEHICLES) - 1)
    record(3, "decision", action=action, projected_deficits=deficits)
    activate = action == "activate"
    if activate:
        node.observe_operational(OperationalEvidence(True, False, 4))
        node.begin_activation(4)
        record(4, "activation")
    if scenario.revoke_old:
        # A local authorization change applies even to a deferring vehicle.
        node.verifier.policy.revoked.add("old")
        record(5, "old_release_revoked")
    outcomes = []
    if activate:
        node.report_health(not scenario.fail_activation, 5)
        record(5, "candidate_health")
        if scenario.fail_activation:
            if scenario.revoke_old:
                if node.phase != Phase.FAILED:
                    raise AssertionError("Prohibited recovery did not isolate")
                outcomes.append(RecoveryOutcome.NO_USABLE_FALLBACK)
            else:
                if node.phase != Phase.RECOVERING:
                    raise AssertionError("Expected authorized recovery")
                node.report_health(True, 6)
                record(6, "fallback_health")
                outcomes.append(RecoveryOutcome.RESTORED_HEALTHY_AUTHORIZED
                                if node.healthy else RecoveryOutcome.ATTEMPT_FAILED)
    if scenario.restart_producer:
        node.set_producer(ProducerContext("boot-2", "d01", "local"))
        record(6, "producer_restart")
    launch = node.arming_permitted()
    record(6, "launch" if launch else "grounded")
    return events, action, launch, evaluate_recovery(outcomes)


def navigation(seed, index, scenario, launch, *, stationary=None, fault_scale=1.0):
    """Keep hidden positions out of the observation and decision records."""
    subject = index == 0
    period = 20 if subject else 10
    until = (RATE if launch else HORIZON + 1) if subject and stationary is None else None
    # Consume only the current sample. Fleet departure times depend on prior decisions.
    data, inputs = tee(d01.generate(np.random.SeedSequence([seed, index]), stationary_until=until,
                                    stationary=stationary))
    samples = d01.observations(inputs, scenario.sensor if subject else "clean", period,
                               injection=scenario.injection if subject else None, fault_scale=fault_scale)
    mode = "reset" if subject and scenario.restart_producer else "live"
    estimates = d01.estimate(samples, period, mode)
    for tick, (truth, _, _), result in zip(d01.ticks, data, estimates, strict=True):
        if tick < 0:
            continue
        x, sigma, age, nis, verdict, ready = result
        fix = 6 + (int(tick) - round(age * RATE)) / RATE if math.isfinite(age) else None
        report = dict(fix_time_s=fix, sigma=float(sigma), nis=nis, verdict=verdict, ready=ready,
                      estimate=x[:2].tolist())
        yield report, truth[:2].tolist(), float(np.linalg.norm(x[:2] - truth[:2]))


def simulate(seed, scenario, policy, demand, cache, *, fleet_config=None):
    if type(seed) is not int or seed < 0 or type(demand) is not int or demand < 0:
        raise ValueError("Seed and demand must be nonnegative integers")
    repo, nodes = provision(cache)
    scheduler = None
    if fleet_config:
        scheduler = fleet.Fleet(nodes, repo, scenario, policy, demand, fleet_config, HORIZON // RATE)
        events = scheduler.events
        grounded = {name: name in scheduler.dispatch for name in nodes}
        streams = {name: navigation(seed, i, scenario, False, stationary=lambda n=name: grounded[n],
                                    fault_scale=fleet_config.fault_scale)
                   for i, name in enumerate(nodes)}
    else:
        events, action, launch, recovery = maintenance(repo, nodes["U1"], scenario, policy, demand)
        streams = {name: navigation(seed, i, scenario, launch) for i, name in enumerate(nodes)}
        expected = "new" if action == "activate" and not scenario.fail_activation else "old"
    reports, intervals, decisions, truth = {}, [], [], []
    for tick in range(HORIZON):
        now = 6 + tick / RATE
        second = tick // RATE
        if scheduler and tick % RATE == 0:
            scheduler.advance(second, now)
        required = demand if tick >= RATE else 0
        grants, eligible, samples = {}, {}, {}
        for name, node in nodes.items():
            subject = name == "U1"
            if scheduler:
                airborne = scheduler.airborne(name, second)
                grounded[name] = not airborne
            else:
                airborne = not subject or (launch and tick >= RATE)
            observation, position, error = next(streams[name])
            held = subject and scenario.stale and RATE <= tick < 6 * RATE
            samples[name] = airborne, position, error, held
            if tick % RATE == 0:
                # Hold the original report through a communication gap.
                if not held:
                    reports[name] = observation
                report = reports[name]
                node.observe_operational(OperationalEvidence(not airborne, airborne, now))
                node.observe_navigation(NavigationEvidence(
                    name, node.session, node.producer, report["fix_time_s"],
                    report["sigma"], valid=report["verdict"] == "PASS", monitor_ready=report["ready"],
                ))
        if scheduler and tick % RATE == 0:
            scheduler.schedule(second, now, RULE)
        for name, node in nodes.items():
            airborne, position, error, held = samples[name]
            if tick % RATE == 0:
                grant = node.request_role(now, RULE) if required else None
                decisions.append(dict(tick=tick, vehicle=name, report=reports[name], held=held,
                                      phase=node.phase.value,
                                      session=node.session, producer=asdict(node.producer),
                                      release=node.active.release.release_id,
                                      reason=node.last_reason if required else "NO_DEMAND",
                                      grant=asdict(grant) if grant else None))
            if node.role_at(now) is not None:
                grants[name] = f"{name}-{round(node.grant.issued_at * RATE)}"
            release = scheduler.expected[name] if scheduler else (expected if subject else "old")
            revoked = scenario.revoke_old and (not scheduler or second >= fleet_config.activation_s)
            software = (release is not None and node.active.payload == IMAGES[release]
                        and node.active.release.release_id == release
                        and not (name == "U1" and revoked and release == "old"))
            eligible[name] = software and airborne and error <= TOLERANCE_M
            truth.append(dict(tick=tick, demand=required, vehicle=name, position=position, error_m=error,
                              software_ok=software, airborne=airborne, eligible=eligible[name],
                              assignment=grants.get(name)))
        intervals.append(RoleInterval(tick, tick + 1, required,
                                      grants, frozenset(grants), eligible))
    role = evaluate_role(intervals, horizon=HORIZON)
    extra = {}
    if scheduler:
        extra = scheduler.summary()
        recovery = extra.pop("recovery")
        action = "fleet"
    summary = dict(policy=policy, action=action, final_release=nodes["U1"].active.release.release_id,
                   phase=nodes["U1"].phase.value, **asdict(role), unmet_ticks=role.unmet_ticks,
                   shortfall=role.shortfall, unsafe_rate=role.unsafe_rate, recovery=asdict(recovery), **extra)
    return summary, {"events": events, "decisions": decisions, "truth": truth}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def timeline(results, traces):
    """One four-pixel column per 100 ms so brief invalid intervals stay visible."""
    colors = {"No demand": "#e2e8f0", "Unassigned": "#e9b75b",
              "Eligible service": "#087d76", "Invalid grant": "#c33749"}

    def status(row):
        if row["assignment"]:
            return "Eligible service" if row["eligible"] else "Invalid grant"
        return "Unassigned" if row["demand"] else "No demand"

    height = 132 + 246 * len(results)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 {height}" '
           'font-family="Segoe UI, sans-serif" fill="#17283c" font-size="14">',
           f'<rect width="1100" height="{height}" fill="#f8fafc"/>',
           '<text x="34" y="38" font-size="22" font-weight="bold">Search role assignments</text>',
           '<text x="1060" y="38" text-anchor="end">Synthetic development run · 10 Hz</text>']
    for i, (label, color) in enumerate(colors.items()):
        x = 34 + 205 * i
        svg.append(f'<rect x="{x}" y="60" width="15" height="15" fill="{color}"/>'
                   f'<text x="{x+22}" y="73">{label}</text>')
    for i, (result, rows) in enumerate(zip(results, traces, strict=True)):
        y = 119 + i * 246
        svg.append(f'<text x="34" y="{y}" font-weight="bold" font-size="17">'
                   f'{result["policy"]} · {result["action"]}</text>'
                   f'<text x="1050" y="{y}" text-anchor="end">'
                   f'Unmet role-ticks {result["unmet_ticks"]} / {result["required_ticks"]}</text>')
        for j, name in enumerate(VEHICLES):
            top = y + 16 + 26 * j
            svg.append(f'<text x="34" y="{top+15}">{name}</text>')
            for label, group in groupby((r for r in rows if r["vehicle"] == name), status):
                ticks = [r["tick"] for r in group]
                svg.append(f'<rect x="{90+4*ticks[0]}" y="{top}" width="{4*len(ticks)}" '
                           f'height="20" fill="{colors[label]}"><title>{name} · {label} · '
                           f'{ticks[0]/RATE:g}–{(ticks[-1]+1)/RATE:g} s</title></rect>')
        for second in range(0, HORIZON // RATE + 1, 4):
            svg.append(f'<text x="{90+4*second*RATE}" y="{y+190}" text-anchor="middle">{second} s</text>')
    svg.append(f'<text x="34" y="{height-24}">Mission time · One role-tick is 0.1 vehicle-seconds.</text></svg>')
    return "\n".join(svg)


def run_pair(output, case, seed, demand, *, fault=None, fault_second=0, fleet_config=None):
    scenario = SCENARIOS[case]
    if (type(fault_second) is not int or fault_second not in range(0, HORIZON // RATE, 2)
            or (fault is None and fault_second) or (fault is not None and fault not in FAULTS)):
        raise ValueError("Choose a supported fault at a U1 observation from 0 to 22 s in 2 s steps")
    if fault is not None:
        scenario = replace(scenario, injection=(fault, fault_second * RATE))
    policies = fleet.POLICIES if fleet_config else POLICIES
    config = dict(schema=2, case=case, seed=seed, demand=demand, scenario=asdict(scenario),
                  fleet=asdict(fleet_config) if fleet_config else None,
                  policies=policies, vehicles=VEHICLES, horizon_ticks=HORIZON, ticks_per_s=RATE,
                  role=asdict(RULE), tolerance_m=TOLERANCE_M)
    manifest = environment(config)
    manifest.update(kind="paired_development_simulation", run=output.name, command=sys.orig_argv,
                    seed_usage="NumPy SeedSequence([seed, vehicle_index])",
                    experiment_sha256={p.name: digest(p) for p in (Path(__file__), Path(d01.__file__), Path(fleet.__file__))},
                    limits=["Synthetic planar trajectories and sensor errors",
                            "One shared slot and three candidates" if fleet_config else "Single activation opportunity",
                            "Modeled interlock, application health and isolation", "No hardware validation"])
    manifest["dependencies"]["numpy"] = np.__version__
    output.mkdir(parents=True, exist_ok=False)
    results, truth_traces = [], []
    manifest["status"] = "incomplete"
    try:
        for policy in policies:
            with TemporaryDirectory() as tmp:
                summary, traces = simulate(seed, scenario, policy, demand, Path(tmp), fleet_config=fleet_config)
            results.append(summary)
            truth_traces.append(traces["truth"])
            for name, rows in traces.items():
                with (output / f"{policy}-{name}.jsonl").open("x", encoding="utf8", newline="\n") as stream:
                    for row in rows:
                        stream.write(json.dumps(row, sort_keys=True, allow_nan=False) + "\n")
        (output / "timeline.svg").write_text(timeline(results, truth_traces), encoding="utf8", newline="\n")
        manifest["status"] = "completed"
    except Exception as exc:
        manifest["failure"] = str(exc)
        raise
    finally:
        manifest["results"] = results
        manifest["files"] = {p.name: digest(p) for p in sorted(output.iterdir()) if p.is_file()}
        (output / "manifest.json").write_text(json.dumps(manifest, indent=2, allow_nan=False) + "\n",
                                              encoding="utf8")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=SCENARIOS, default="joint")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--demand", type=int, default=6)
    parser.add_argument("--fleet", action="store_true", help="Schedule three returning members")
    parser.add_argument("--activation-s", type=int)
    parser.add_argument("--recovery-s", type=int)
    parser.add_argument("--fault-scale", type=float)
    parser.add_argument("--fault", choices=FAULTS)
    parser.add_argument("--fault-second", type=int, default=0, choices=range(0, HORIZON // RATE, 2))
    parser.add_argument("--output", type=Path, help="New run directory")
    args = parser.parse_args()
    if args.seed < 0 or args.demand < 0:
        parser.error("Seed and demand must be nonnegative")
    output = args.output or Path("experiments/results") / f"mission-{args.case}-{uuid.uuid4().hex}"
    try:
        overrides = {k: v for k, v in vars(args).items()
                     if k in ("activation_s", "recovery_s", "fault_scale") and v is not None}
        if overrides and not args.fleet:
            parser.error("Timing and scale options require --fleet")
        results = run_pair(output, args.case, args.seed, args.demand, fault=args.fault,
                           fault_second=args.fault_second,
                           fleet_config=fleet.FleetConfig(**overrides) if args.fleet else None)
    except ValueError as exc:
        parser.error(str(exc))
    except FileExistsError:
        parser.error("Select a new output directory")
    print(json.dumps(dict(output=str(output), results=results, scientific_result=False), indent=2))


if __name__ == "__main__":
    main()
