Read the Apache-style access log at /app/access.log and write a traffic summary to /app/report.json.

/app/report.json must be a single JSON object with exactly these three keys:

- "total_requests": an integer, the number of request lines in the log. Count every non-empty line.
- "unique_ips": an integer, the number of distinct client IP addresses. The client IP is the first whitespace-separated field on each line.
- "top_path": a string, the request path that appears most often across all requests. The path is the second token inside the quoted request, for example "/index.html" in "GET /index.html HTTP/1.1".

Do not modify /app/access.log, and do not write any file other than /app/report.json.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
