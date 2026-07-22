There is an access log at /app/access.log, in Apache common log format (one
request per line, each starting with the client IP).

Parse the log and write a summary report as JSON to /app/report.json with
exactly these three keys:

1. "total_requests" - an integer, the total number of request lines in the log.
2. "unique_ips" - an integer, the count of distinct client IP addresses that made requests.
3. "top_path" - a string, the request path (e.g. "/index.html") that appears most often across all requests.

The task is complete when /app/report.json exists and contains all three keys
with values matching what's actually in /app/access.log.
