There is an Apache-style access log at `/app/access.log`.

Parse the log and write a JSON summary report to `/app/report.json`.

Your solution is correct if and only if all of the following hold:

1. `/app/report.json` exists and contains a single JSON object.
2. The object has exactly these three keys, with no others: `total_requests` (integer), `unique_ips` (integer), `top_path` (string).
3. The values are correct for `/app/access.log`:
   - `total_requests` is the total number of request lines in the log.
   - `unique_ips` is the number of distinct client IP addresses (the first field of each line).
   - `top_path` is the request path (e.g. `/index.html`) that appears most often across all requests.
