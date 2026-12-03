#!/usr/bin/env python3
"""Time one request; append one JSONL record (no headers, no bodies, no secrets)."""
import argparse, json, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone

p = argparse.ArgumentParser()
p.add_argument("url")
p.add_argument("--label", default="")
p.add_argument("--out", default="probes.jsonl")
p.add_argument("--method")
p.add_argument("--data-file")
p.add_argument("--content-type")
p.add_argument("--header", action="append", default=[], help='"Name: value"; used, never logged')
p.add_argument("--timeout", type=float, default=30)
a = p.parse_args()

data = open(a.data_file, "rb").read() if a.data_file else None
req = urllib.request.Request(a.url, data=data, method=a.method or ("POST" if data else "GET"))
if a.content_type:
    req.add_header("Content-Type", a.content_type)
for h in a.header:
    k, _, v = h.partition(":")
    req.add_header(k.strip(), v.strip())

rec = {"ts": datetime.now(timezone.utc).isoformat(timespec="seconds"), "label": a.label,
       "url": a.url.split("?")[0], "method": req.get_method(),
       "request_bytes": len(data or b"")}
t = time.monotonic()
try:
    with urllib.request.urlopen(req, timeout=a.timeout) as r:
        body, rec["status"] = r.read(), r.status
except urllib.error.HTTPError as e:
    body, rec["status"] = e.read(), e.code
except Exception as e:  # timeout, refused, DNS
    body, rec["status"], rec["error"] = b"", None, type(e).__name__
rec["latency_ms"] = round((time.monotonic() - t) * 1000)
rec["response_bytes"] = len(body)
try:
    j = json.loads(body)
    rec["json_keys"] = sorted(j) if isinstance(j, dict) else f"list[{len(j)}]"
except Exception:
    rec["json_keys"] = None
with open(a.out, "a") as f:
    f.write(json.dumps(rec) + "\n")
print(json.dumps(rec))
sys.exit(0 if rec["status"] and rec["status"] < 400 else 1)
