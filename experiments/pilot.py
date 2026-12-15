"""Run a matched development grid and report paired differences across mission seeds."""

import argparse
import csv
from dataclasses import asdict
from html import escape
from itertools import product
import json
from pathlib import Path
import sys
import uuid

import numpy as np

from experiments.fleet import FleetConfig, POLICIES
from experiments.mission import RATE, digest, run_pair
from swarm_rejoin.demo import environment


# Each cell uses the same sensor streams for all three policies.
CASES = ("clean", "navigation", "fallback", "joint")
METRICS = ("shortfall", "completions", "unsafe_issuances", "invalid_grant_ticks")
BOOTSTRAP_SEED = 20261215


def paired_mean(values, reference, draws):
    """95% percentile interval for the mean of paired mission differences."""
    if len(values) != len(reference) or not values:
        raise ValueError("Expected nonempty paired samples")
    if any(v is None for v in values + reference):
        return None, None, None, None
    delta = np.array(values, dtype=float) - np.array(reference, dtype=float)
    lower = upper = None
    if len(values) >= 2:
        lower, upper = np.quantile(delta[draws].mean(axis=1), [0.025, 0.975]).tolist()
    return float(np.mean(values)), float(delta.mean()), lower, upper


def aggregate(pairs, seeds, draws):
    rows = []
    for (case, demand, scale), by_seed in pairs.items():
        # Never turn a failed run into a smaller, apparently successful cohort.
        if set(by_seed) != set(seeds):
            continue
        for policy in POLICIES:
            row = dict(case=case, demand=demand, scale=scale, policy=policy, n=len(seeds))
            for metric in METRICS:
                values = [by_seed[s][policy][metric] for s in seeds]
                reference = [by_seed[s][POLICIES[0]][metric] for s in seeds]
                mean, diff, low, high = paired_mean(values, reference, draws)
                row.update({metric: mean, metric + "_delta": diff,
                            metric + "_lo": low, metric + "_hi": high})
            rows.append(row)
    return rows


def save_csv(path, rows):
    with path.open("x", encoding="utf8", newline="") as stream:
        if rows:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


def report(rows, failures):
    html = ['''<!doctype html><html lang="en"><meta charset="utf-8">
<title>Swarm Rejoin · Fleet pilot</title>
<style>
body{max-width:1140px;margin:44px auto;padding:0 24px;background:#0b121c;color:#edf6ff;font:15px/1.5 system-ui}
h1{letter-spacing:-1px}p,th{color:#adbed2}a{color:#64efcc}table{border-collapse:collapse;width:100%}
td,th{text-align:right;font-variant-numeric:tabular-nums;padding:8px 10px;white-space:nowrap}
td:first-child,th:first-child{text-align:left}tr.start{border-top:1px solid #405162}
i{display:inline-block;height:10px;background:var(--ink);border-radius:2px}b{color:var(--ink)}
section{overflow:auto}small{display:inline-block;width:74px}
</style><h1>Fleet pilot</h1>
<p>Synthetic development runs · <a href="summary.csv">Paired estimates</a> ·
<a href="missions.csv">Mission rows</a> · <a href="manifest.json">Run manifest</a></p>
<p>Bars show mean unmet demand on a common 0–100% scale. Differences are percentage points
relative to nominal. Brackets show exploratory 95% paired bootstrap intervals across seeds.
Updates, unsafe issuances and invalid vehicle-seconds are means per mission.</p>''']
    if failures:
        html.append(f'<p role="alert">Incomplete pilot · {failures} failed pairs. Incomplete groups excluded. '
                    '<a href="failures.csv">Inspect failures</a></p>')
    html.append('<section><table><tr><th>Case · demand · scale</th><th>Policy</th><th>Seeds</th>'
                '<th>Shortfall</th><th>Difference [95%]</th><th>Updates</th><th>Unsafe</th><th>Invalid s</th></tr>')
    colors = dict(zip(POLICIES, ("#61e9c0", "#85baff", "#efbd72"), strict=True))
    for r in rows:
        policy = r["policy"]
        first = policy == POLICIES[0]
        name = f'{escape(r["case"])} · {r["demand"]} · {r["scale"]:g}×' if first else ""
        value, low, high = r["shortfall"], r["shortfall_lo"], r["shortfall_hi"]
        bar = delta = "N/A"
        if value is not None:
            bar = f'<i style="width:{value * 160}px"></i><small>{value:.2%}</small>'
            delta = "Reference" if first else f'{r["shortfall_delta"] * 100:+.2f}'
            if not first and low is not None:
                delta += f' [{low * 100:+.2f}, {high * 100:+.2f}]'
        html.append(f'<tr class="{"start" if first else ""}" style="--ink:{colors[policy]}">'
                    f'<td>{name}</td><td><b>{policy}</b></td><td>{r["n"]}</td><td>{bar}</td>'
                    f'<td>{delta}</td><td>{r["completions"]:.2f}</td><td>{r["unsafe_issuances"]:.2f}</td>'
                    f'<td>{r["invalid_grant_ticks"] / RATE:.3f}</td></tr>')
    html.append('</table></section><p>Scale applies to position ramps only. Empty denominators are N/A. '
                'An interval from a small development sample cannot establish superiority or safety.</p></html>')
    return "\n".join(html)


def pilot(output, seeds, demands, scales, activation_s=2, recovery_s=4, resamples=2000):
    for axis in (seeds, demands, scales):
        if not axis or len(set(axis)) != len(axis):
            raise ValueError("Each grid axis must have at least one value and no duplicates")
    if any(type(v) is not int or v < 0 for v in [*seeds, *demands]) or resamples < 1:
        raise ValueError("Invalid seed, demand or bootstrap count")
    timings = FleetConfig(activation_s=activation_s, recovery_s=recovery_s)
    grid = [(case, demand, scale) for case, demand in product(CASES, demands)
            for scale in (scales if case in ("navigation", "joint") else [1.0])]
    for scale in scales:
        FleetConfig(fault_scale=scale)
    config = dict(seed=seeds[0], seeds=seeds, demands=demands, scales=scales, cases=CASES,
                  policies=POLICIES, timings=asdict(timings), bootstrap_seed=BOOTSTRAP_SEED,
                  draws=resamples, grid=grid)
    manifest = environment(config)
    manifest.update(kind="fleet_development_pilot", status="incomplete", run=output.name,
                    command=sys.orig_argv, pilot_sha256=digest(Path(__file__)),
                    seed_usage="Match each mission seed across policies and grid cells",
                    limits=["Synthetic assumptions", "Exploratory percentile intervals", "One slot"])
    manifest["dependencies"]["numpy"] = np.__version__
    output.mkdir(parents=True, exist_ok=False)
    index = output / "manifest.json"
    index.write_text(json.dumps(manifest, indent=2), encoding="utf8")
    pairs = {key: {} for key in grid}
    missions, failures, hashes = [], [], {}
    for i, (case, demand, scale) in enumerate(grid):
        cfg = FleetConfig(activation_s=activation_s, recovery_s=recovery_s, fault_scale=scale)
        for seed in seeds:
            directory = output / f"cell-{i:03d}-seed-{seed}"
            identity = dict(case=case, demand=demand, scale=scale, seed=seed, run=directory.name)
            try:
                results = run_pair(directory, case, seed, demand, fleet_config=cfg)
                group = {result["policy"]: result for result in results}
                if set(group) != set(POLICIES):
                    raise ValueError("Missing matched policy")
                pairs[case, demand, scale][seed] = group
                for result in results:
                    missions.append({**identity, **{k: v for k, v in result.items()
                                     if k not in ("action", "phase", "final_release", "recovery",
                                                  "activation_order", "updated")},
                                     "order": " ".join(result["activation_order"]),
                                     "updated": " ".join(result["updated"]), **result["recovery"]})
            except Exception as exc:
                failures.append(dict(**identity, error=f"{type(exc).__name__}: {exc}"))
            if (directory / "manifest.json").exists():
                hashes[directory.name] = digest(directory / "manifest.json")
        print(f"{case} · demand {demand} · scale {scale:g} · {len(pairs[case, demand, scale])}/{len(seeds)} seeds",
              flush=True)
    draws = np.random.default_rng(BOOTSTRAP_SEED).integers(len(seeds), size=(resamples, len(seeds)))
    summary = aggregate(pairs, seeds, draws)
    save_csv(output / "missions.csv", missions)
    save_csv(output / "summary.csv", summary)
    if failures:
        save_csv(output / "failures.csv", failures)
    (output / "report.html").write_text(report(summary, len(failures)), encoding="utf8")
    manifest.update(status="incomplete" if failures else "completed", failures=len(failures),
                    policy_runs=len(missions), child_manifests=hashes,
                    files={p.name: digest(p) for p in output.iterdir() if p.is_file() and p != index})
    index.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf8")
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seeds", nargs="+", type=int, default=[0, 1, 2, 3])
    parser.add_argument("--demands", nargs="+", type=int, default=[5, 6])
    parser.add_argument("--scales", nargs="+", type=float, default=[1.0, 2.0])
    parser.add_argument("--activation-s", type=int, default=2)
    parser.add_argument("--recovery-s", type=int, default=4)
    parser.add_argument("--resamples", type=int, default=2000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    args.output = args.output or Path("experiments/results") / f"pilot-{uuid.uuid4().hex}"
    try:
        result = pilot(**vars(args))
    except (ValueError, FileExistsError) as exc:
        parser.error(str(exc))
    print(args.output / "report.html")
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
