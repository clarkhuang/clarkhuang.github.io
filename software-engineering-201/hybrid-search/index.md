# Hybrid search with keywords and vectors

[SE 201](/software-engineering-201/) · Practical lab · 20 minutes

A reader types a product name. Another describes a problem without knowing its name. Can one search box serve both? Build a tiny search engine, then compare your results with the one running on this site.

<!-- demo -->

## Run the experiment

1. Search for **T3 Code** in Keyword mode. Copy the first link. Try Vector mode. Product names may have no representation in the model.
2. Think of a task and describe it without using the title of its lesson. Try **temporary visitor access**. Switch between the three modes without editing the question. Which link would you open?
3. Try an invented identifier by typing ten random letters and digits. An empty list can be the right answer. Never present the nearest vector as proof of relevance.
4. The experiment skips its own page, so examples do not match these instructions. Open a result and verify the passage. Give your partner a different question. Record whether the correct page appeared in the top three before you change the ranking rules.

## Two lists, one decision

**Keywords** reward matching words, especially in the title. **Vectors** represent meaning as numbers. For each passage, combine its word vectors and normalize the result to length one. Do the same for a query. The dot product of these unit vectors is cosine similarity. A larger value indicates closer directions. It cannot tell you the probability that an answer is correct.

Imagine a tiny vocabulary with two axes, connectivity and billing. A query has vector `[1, 0]`. The normalized passage vectors `[0.8, 0.6]` and `[0, 1]` score 0.8 and 0. A learned model supplies the directions in a real system. Real dimensions rarely have convenient names.

**Reciprocal rank fusion** combines positions instead of adding a word count to a cosine. We give each list up to 40 places. A missing result contributes zero. We use 10 as the smoothing constant so the first few places matter on a small site.

| Page | Keyword rank | Vector rank | Combined score |
| --- | --- | --- | --- |
| A | 1 | missing | 1/11 = 0.091 |
| B | 3 | 2 | 1/13 + 1/12 = 0.160 |
| C | missing | 1 | 1/11 = 0.091 |

Page B wins. For an exact identifier you may prefer page A. Use measured search failures to decide whether to give exact matches more weight.

## Build the smallest version

Run this example in Python 3. The two-dimensional vectors are teaching fixtures. Substitute your own documents and change the query to see where the keyword list fails.

```python
from math import hypot
from collections import Counter

pages = {"Router": ("network repair", [1, 0]),
         "Invoice": ("billing help", [0, 1]),
         "Support": ("network billing help", [0.8, 0.6])}
query, vector = "internet help", [1, 0]
words = set(query.split())
lexical, semantic = {}, {}
for title, (body, row) in pages.items():
    lexical[title] = len(words.intersection(body.split()))
    dot = sum(x*y for x, y in zip(vector, row))
    semantic[title] = dot / (hypot(*row) * hypot(*vector))

scores = Counter()
for values in (lexical, semantic):
    hits = [k for k in values if values[k] > 0]
    for rank, key in enumerate(sorted(hits, key=values.get, reverse=True), 1):
        scores[key] += 1 / (10 + rank)
print(scores.most_common())
```

**Check your work.** Support should win because it appears in both lists. Remove the word “help” from the query and leave the vector unchanged. Router now wins on the vector alone. Real queries need a fresh vector whenever the text changes.

## Follow a real request

1. **Publish.** The [index builder](https://github.com/clarkhuang/clarkhuang.github.io/blob/main/scripts/build_ai_index.py) reads public lessons, transcripts, scenes, guides and book material. It stores one compressed vector per entry in [search-index.json](/search-index.json).
2. **Retrieve.** The [browser](https://github.com/clarkhuang/clarkhuang.github.io/blob/main/assets/hybrid.js) and [Python MCP server](/mcp/) apply the same English text rules. Both normalize a few common phrases, so some improvements come from wording rules. A title hit earns seven points, a series hit three, and body matches up to three per term. We reward coverage and exact title phrases.
3. **Compare.** The first search loads a roughly 4 MB word table. This [Model2Vec](https://github.com/MinishLab/model2vec) adaptation uses the first 128 dimensions of [potion-base-8M](https://huggingface.co/minishlab/potion-base-8M), whole English tokens and signed eight-bit compression. We weight document fields and average known query words. This loses context, word order and some vocabulary. The model and site content use [separate licenses](/assets/search-model.LICENSE).
4. **Combine.** Each page keeps the best keyword and vector evidence across its passages. We require cosine similarity of at least 0.38, or 0.45 for a single search term. These are tunable choices for this model. Raising them cuts weak matches but can hide good ones. A dash means no qualifying cosine. The interface shows the raw evidence and the reciprocal rank score used for sorting. A single-method mode uses only that list for ranking.
5. **Fail safely.** If the model cannot load, continue with keyword search and label it. A query with no recognized vector terms can still find a product name. Local search needs no API key. Choosing an external AI button separately can share the question with that provider.

## Take it to production

Keep a test set of exact names, paraphrases, misspellings and questions with no answer. Measure top-three success, empty results, model download size and latency. Hold back new questions for a final test. Improving your own examples alone can hide regressions.

For a larger collection, put public passages and their normalized vectors in a separate MongoDB collection. Run text and vector queries behind a read-only API and merge their positions with [hybrid search](https://www.mongodb.com/docs/vector-search/hybrid-search/hybrid-search-overview/). Apply the same visibility filters before both searches. Keep credentials server-side and exclude reader profiles, viewing history and private notes. This site uses a local scan, so the lab works without a database.

**Finish the lab** by explaining one search where the two lists disagree, showing the arithmetic for the winner and providing the link you verified. Continue with [SE 201 quality and feedback](/software-engineering-201/06-quality-feedback-and-observability/).
