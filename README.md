## Monitoring solution

- `main.py` monitors the database sending 1 request per second and storing the status, request response and headers
- `payload_testing.py` was built to find what payloads could fail given the api in place.

## Answers

- The service has a 90% of uptime. (The server fails each time the seconds are the same [00,11,22,33,44,55] -> 10% of the time it fails)
  - with approximation in 10 minutes I got to 88% probably a longer time period will give this error exactly.
- The service doesn't know how to handle script injection.
  - `{"name": "<script>alert('xss!');</script>"},` this payload fails
