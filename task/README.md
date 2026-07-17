# dynamo/log-report

Parse an Apache-style access log at /app/access.log and write a JSON summary to
/app/report.json with the keys total_requests, unique_ips, and top_path.

- environment/: single image (agent + verifier), pinned base, test deps baked in.
- solution/: reference oracle (solve.sh -> solve.py). Never copied into the image.
- tests/: verifier. Overlaid at verify time. Writes reward.txt + ctrf.json to /logs/verifier/.

Verification checks the three real values (6 requests, 3 unique IPs, /index.html),
not just that the file exists.
