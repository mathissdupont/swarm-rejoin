"""Local paired mission viewer. Run with python -m experiments.dashboard."""

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import threading
import traceback
import uuid

from experiments.fleet import FleetConfig
from experiments.mission import FAULTS, SCENARIOS, run_pair


HERE = Path(__file__).resolve().parent
ASSETS = {"/": ("index.html", "text/html"), "/mark.svg": ("mark.svg", "image/svg+xml"),
          "/style.css": ("style.css", "text/css"),
          "/app.js": ("app.js", "text/javascript"), "/map.js": ("map.js", "text/javascript")}
BUSY = threading.Lock()


def run_request(args, root):
    if not isinstance(args, dict):
        raise ValueError("Expected a mission configuration")
    args = args.copy()
    mode = args.pop("mode", "single")
    if mode not in ("single", "fleet"):
        raise ValueError("Unknown rollout mode")
    if set(args) != {"case", "seed", "demand", "fault", "fault_second"}:
        raise ValueError("Expected a complete mission configuration")
    if not isinstance(args["case"], str) or args["case"] not in SCENARIOS:
        raise ValueError("Unknown scenario")
    if args["fault"] is not None and args["fault"] not in FAULTS:
        raise ValueError("Invalid fault")
    for name, maximum in (("seed", 2**32 - 1), ("demand", 99)):
        if type(args[name]) is not int or not 0 <= args[name] <= maximum:
            raise ValueError(f"Invalid {name}")
    output = root / f"mission-{args['case']}-{uuid.uuid4().hex}"
    summaries = run_pair(output, **args, fleet_config=FleetConfig() if mode == "fleet" else None)
    manifest = json.loads((output / "manifest.json").read_text(encoding="utf8"))
    policies = []
    for policy, summary in zip(manifest["configuration"]["policies"], summaries, strict=True):
        record = {"summary": summary}
        for key in ("events", "decisions", "truth"):
            with (output / f"{policy}-{key}.jsonl").open(encoding="utf8") as stream:
                record[key] = [json.loads(line) for line in stream]
        policies.append(record)
    return {"run": output.name, "config": manifest["configuration"], "policies": policies}


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, body, mime="application/json"):
        if mime == "application/json":
            body = json.dumps(body, allow_nan=False, separators=(",", ":")).encode()
        self.send_response(status)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self' 'unsafe-inline'; "
                         "object-src 'none'; frame-ancestors 'none'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path not in ASSETS:
            return self.reply(404, "Unknown file")
        file, mime = ASSETS[self.path]
        self.reply(200, (HERE / "dashboard" / file).read_bytes(), mime)

    def do_POST(self):
        host = self.headers.get("Host")
        if (self.path != "/run" or host not in {f"{h}:{self.server.server_port}" for h in ("127.0.0.1", "localhost")}
                or self.headers.get("Origin", f"http://{host}") != f"http://{host}"
                or self.headers.get_content_type() != "application/json"):
            return self.reply(403, "Local JSON requests only")
        if not BUSY.acquire(blocking=False):
            return self.reply(409, "Another simulation is running. Try again shortly.")
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 1024:
                return self.reply(400, "Invalid request size")
            self.connection.settimeout(10)
            result = run_request(json.loads(self.rfile.read(size)), HERE / "results")
        except ValueError as exc:
            return self.reply(400, str(exc))
        except Exception:
            traceback.print_exc()
            return self.reply(500, "Simulation failed. Check the local server log.")
        finally:
            BUSY.release()
        self.reply(200, result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as server:
        print(f"Swarm Rejoin at http://127.0.0.1:{server.server_port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
