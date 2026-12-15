"""Deterministic development traces. Run from repository root with NumPy."""
import csv
import hashlib
import json
import platform
import subprocess
import sys
import uuid
from pathlib import Path

import numpy as np

H = np.eye(6)[:4]
I = np.eye(2)
Z = np.zeros((2, 2))
h = 0.1
F = np.block([[I, h*I, -h*h/2*I], [Z, I, -h*I], [Z, Z, I]])
B = np.vstack([h*h/2*I, h*I, Z])
G = np.block([[-B[:4], np.zeros((4, 2))], [Z, I]])
Q = G @ np.diag([.1**2]*2 + [.01**2*h]*2) @ G.T
R = np.diag([1., 1., .04, .04])
ticks = np.arange(-60, 241)


def generate(seed, *, stationary_until=None, stationary=None):
    rng = np.random.default_rng(seed)
    pos, vel = np.zeros(2), np.zeros(2)
    bias = rng.normal(0, .1, 2)
    for k in ticks:
        a = np.array([.4*np.cos(k/30), .2*np.sin(k/20)])
        if (stationary_until is not None and k < stationary_until) or (stationary and stationary()):
            a.fill(0)
        pos = pos + h*vel + h*h/2*a
        vel = vel + h*a
        imu = a + bias + rng.normal(0, .1, 2)
        bias += rng.normal(0, .01*np.sqrt(h), 2)
        truth = np.r_[pos, vel]
        yield truth, imu, truth + rng.normal(size=4)*[1, 1, .2, .2]


def estimate(samples, period, mode):
    if mode not in ('live', 'lost', 'reset'):
        raise ValueError("Unknown continuity mode")
    for k, (imu, z) in zip(ticks, samples, strict=True):
        if k == ticks[0] or (k == 0 and mode == 'reset'):
            # The mission's reset case starts at rest at the local origin.
            x = np.zeros(6)
            P = np.diag([1., 1., .04, .04, .01, .01])
            streak, last, verdict = 0, None, 'UNKNOWN'
        if k == 0 and mode == 'lost':
            streak = 0
        x = F @ x + B @ imu
        P = F @ P @ F.T + Q
        nis = None
        if k % period == 0:
            verdict = 'UNKNOWN'
            if z is not None:
                r = z - H @ x
                S = H @ P @ H.T + R
                nis = float(r @ np.linalg.solve(S, r))
                verdict = 'PASS' if nis <= 13.277 else 'ALERT'
                if verdict == 'PASS':
                    K = np.linalg.solve(S, H @ P).T
                    x += K @ r
                    A = np.eye(6) - K @ H
                    P = A @ P @ A.T + K @ R @ K.T
                    last = k
            streak = streak + 1 if verdict == 'PASS' else 0
        age = (k-last)/10 if last is not None else float('inf')
        sigma = np.sqrt(np.linalg.eigvalsh(P[:2, :2])[-1])
        ready = k >= 0 and streak >= 3 and age <= 2 and sigma <= 2
        yield x, sigma, age, nis, verdict, bool(ready)


def observations(data, case, period, *, injection=None, fault_scale=1.0):
    if case not in ('clean', 'step', 'ramp', 'outage'):
        raise ValueError("Unknown sensor case")
    for k, (_, imu, raw) in zip(ticks, data, strict=True):
        z = raw.copy() if k % period == 0 else None
        fault, elapsed = case, k
        if injection is not None and 0 <= k - injection[1] < 80:
            fault, elapsed = injection[0], k - injection[1]
        if z is not None and 0 <= elapsed < 80:
            if fault == 'outage':
                z = None
            elif fault == 'step':
                z[0] += 8 * fault_scale
            elif fault == 'ramp':
                z[0] += elapsed/20 * fault_scale
        yield imu, z


def run(seed, data, case, vehicle, period, mode, writer):
    samples = list(observations(data, case, period))
    first = recovery = None
    wrong = alerts = tests = 0
    errors = []
    for k, (truth, _, _), (imu, z), result in zip(
            ticks, data, samples, estimate(samples, period, mode), strict=True):
        x, sigma, age, nis, verdict, ready = result
        err = np.linalg.norm(x[:2]-truth[:2])
        eligible = bool(err <= 2)
        if k >= 0:
            errors.append(err)
            if ready and first is None:
                first = k/10
            if k >= 80 and ready and eligible and recovery is None:
                recovery = (k-80)/10
            wrong += int(ready and not eligible)
            tests += int(nis is not None)
            alerts += int(nis is not None and verdict == 'ALERT')
        writer.writerow([seed, case, vehicle, mode, k/10, *truth, *imu,
                         *(z if z is not None else ['']*4), *x, err, sigma,
                         age, nis, verdict, ready, eligible])
    return first, recovery, wrong, np.mean(np.square(errors)), alerts, tests


def main():
    root = Path('experiments/results') / ('d01-' + uuid.uuid4().hex)
    root.mkdir(parents=True)
    def git(*args):
        return subprocess.check_output(['git', *args], text=True).strip()
    def digest(path):
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()
    metadata = dict(run=root.name, revision=git('rev-parse','HEAD'),
                    dirty=git('status','--porcelain'), command=sys.orig_argv,
                    python=sys.version, platform=platform.platform(), numpy=np.__version__,
                    seeds=list(range(32)), config_script_sha256=digest(__file__))
    groups = {}
    with (root/'trace.csv').open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow('seed case vehicle history t px py vx vy ax ay gx gy gvx gvy estx esty estvx estvy bx by error sigma age nis verdict ready eligible'.split())
        for seed in metadata['seeds']:
            data = list(generate(seed))
            for case in ('clean','step','ramp','outage'):
                for vehicle, period in [('U',20), ('V',10)]:
                    for mode in ('lost','live'):
                        row = run(seed, data, case, vehicle, period, mode, w)
                        groups.setdefault((case, vehicle, mode), []).append(row)
    def median(values):
        valid = [v for v in values if v is not None]
        return float(np.median(valid)) if valid else None
    with (root/'summary.csv').open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow('case vehicle history first_s censored recovery_s unrecovered false_ready_runs rmse alerts tests'.split())
        for key, rows in groups.items():
            a,b,c,d,e,g = zip(*rows)
            w.writerow([*key,median(a),a.count(None),median(b),b.count(None),
                        sum(i>0 for i in c),round(np.sqrt(np.mean(d)),3),sum(e),sum(g)])
    metadata['files'] = {p.name:digest(p) for p in root.glob('*.csv')}
    (root/'manifest.json').write_text(json.dumps(metadata, indent=2))
    print(root)


if __name__ == '__main__':
    main()
