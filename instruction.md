There is an Apache-style access log at /app/access.log. Read it and produce a small
summary report as a JSON object, written to /app/report.json.

Each non-empty line of the log is one request and starts with the client IP address,
followed by an HTTP request line in double quotes, e.g.
`"GET /index.html HTTP/1.1"`. The path is the second token inside those quotes.

Write /app/report.json containing exactly these three keys:

- "total_requests": integer, the number of non-empty request lines in the log.
- "unique_ips": integer, the number of distinct client IP addresses.
- "top_path": string, the request path that appears most often.

Success criteria:
1. /app/report.json exists and is a single JSON object containing the keys
   "total_requests", "unique_ips", and "top_path".
2. "total_requests" equals the total number of non-empty request lines.
3. "unique_ips" equals the number of distinct client IP addresses.
4. "top_path" is the most frequently requested path.

Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
