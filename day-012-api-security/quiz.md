# Day 012 Quiz (3.5/5) and T13 check (2.5/3)

## Opening quiz
1. Why API keys live in .env: correct. Code can be pushed or deployed, leaking access. .env goes in .gitignore.
2. 404 vs 503: partial. 404 = model or endpoint not found, fix code, never retry. 503 = temporary, retry.
3. Token: correct. About 3/4 of a word. Input and output tokens are both billed.
4. d.get code prints {'a': 2}: correct.
5. Prompt for a non-engineer: mostly correct. Slip: no example = zero-shot, one example = one-shot, 3-5 = few-shot.

## T13 check
1. Key leaked: first rotate/revoke, then check provider usage, then clean history. Prevention: .env, never frontend.
2. Backoff 1s, 2s, 4s gives the server time to recover. Jitter = small random extra wait so many clients do not retry at the same instant.
3. Retry 429 (after Retry-After or backoff) and 503. Do not retry 401 or 404.

Weak topics: shot types, jitter.
Lab: backoff.py tested with a fake 503 (call 1-3, ok, gave up). 
DSA: First Unique Character solved, two passes, O(n) time, O(1) space.
Bug I made: returned inside the counting loop. Count first, decide after.