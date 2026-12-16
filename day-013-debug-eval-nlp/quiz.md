# Day 013 Quiz (3.5/5) and T14 check (2/3)

## Opening quiz
1. Zero/one/few-shot: correct. Zero = instructions only, one = 1 example, few = 3-5. Few-shot also fixes format and tone.
2. Jitter: correct. Random extra wait so 1000 clients do not retry at the same moment.
3. Mutable default: partial. Output 3 and 6 right. Cause: default list is created once and shared. Fix: acc=None, then `if acc is None: acc = []`.
4. React key design: mostly correct. REACT_APP_* is bundled into public JS. Call the model from a backend, add auth and a rate limit.
5. Confident but wrong: partial. Model predicts likely words, not verified facts (hallucination). Fix with RAG, low temperature, strict prompt.

## T14 check
1. One run is not proof: partial. Output is random, a pass can be luck. Use a fixed eval set and several runs.
2. Rule check = JSON parses. Judge model = fuzzy answers, like faithful summary.
3. One change at a time: partial. So you know which change caused the result.

Weak topics: mutable defaults, why hallucination happens, why outputs vary, lambda, sorted key=.