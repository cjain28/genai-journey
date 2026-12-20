Cheat sheet for notes.md: log prompt and raw output | fixed eval set 10 to 20 | rule checks first | judge with rubric, spot-check | run several times.

# Day 013: T14 Debugging and evaluating outputs

- Log prompt, model, temperature and raw response for every run.
- Fixed eval set of 10-20 cases, kept in git.
- Rule checks first (JSON parses, field exists), judge model with a rubric for fuzzy answers.
- Run several times, change one thing at a time.
- A score of 0.0 or 1.0 on everything means a scoring bug or an eval set that is too easy.

## Lab result (eval.py, scam vs safe, 8 cases)
temp 0 = 1.0, temp 1.5 = 1.0. Cases were too easy. Stretch: add 4 tricky cases.

## Python learned today
- Mutable default: `acc=None`, then `if acc is None: acc = []`.
- lambda: a nameless one-line function. `backoff(lambda: ask(text, temp))` gives backoff a function to call later.
- `sorted(x, key=lambda w: len(w))` sorts by the key, not by the item.
- 404 = not retried, 503 = retried. Model busy errors are temporary.

## T15 Preprocessing and tokenization
- Tokenization splits text into small units (tokens) the model can process. A token can be a word, part of a word or punctuation.
- LLM tokens are not words: tiktoken splits rare words into pieces, so token count is usually higher than word count. Cost and context limits are counted in tokens.
- Common cleaning: lowercasing, removing extra spaces, punctuation and stopwords (the, is, and). It shrinks noise for keyword methods like TF-IDF.
- Do not over-clean for embeddings and LLMs: they use word order and case. Do not lowercase before NER, because capital letters signal names.
- Tools: NLTK (punkt tokenizer, POS tagger), spaCy (tokens, POS, NER pipeline), tiktoken (counts LLM tokens). Lab: lab/tokens.py.