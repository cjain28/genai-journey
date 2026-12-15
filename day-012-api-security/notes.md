Key in .env, .env in .gitignore, never in frontend code.
Leaked key: revoke and rotate first, clean history second.
429 and 503: retry with backoff plus jitter, capped tries.
400, 401, 404: fix your code, do not retry.
Set a spend cap and log token usage.