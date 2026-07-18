There is an Apache-style access log at /app/access.log. Analyze the traffic in it and
write a summary report to /app/report.json.

The report must be a single JSON object with exactly these three keys:

1. `total_requests` — an integer: the number of requests in the log (one request per
   non-empty line).
2. `unique_ips` — an integer: how many distinct client IP addresses appear. The client
   IP is the first whitespace-separated field on each line.
3. `top_path` — a string: the request path that was requested most often, taken from the
   quoted request line (for example, the `/index.html` in `"GET /index.html HTTP/1.1"`).

Write valid JSON and nothing else to that file.
