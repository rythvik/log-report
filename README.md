# log-report

Parse an Apache-style access log into a small JSON report.

The agent gets a log file at `/app/access.log` and has to write `/app/report.json`
with three fields: the total number of requests, how many distinct client IPs
there were, and the most requested path.

## Environment

Single Docker image (`environment/Dockerfile`), Python 3.13 slim pinned by digest.
It copies in `access.log` and installs `pytest` + `pytest-json-ctrf` for the
verifier. Nothing else, and no solution files.

## Solution

`solution/solve.sh` runs `solution/solve.py`, which reads the log line by line,
counts requests, collects the unique IPs, and picks the path with the highest
count. Output goes to `/app/report.json`.

## Verification

After the agent stops, `tests/test.sh` runs `tests/test_outputs.py` and writes the
reward to `/logs/verifier/reward.txt` (plus a `ctrf.json`). The tests load
`report.json` and check the actual numbers against the known log:
`total_requests` = 6, `unique_ips` = 3, `top_path` = `/index.html`. One test per
success criterion in `instruction.md`.

## Run it

```
harbor run -p log-report -a oracle     # reward 1
harbor run -p log-report --agent nop   # reward 0
```
