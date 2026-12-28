# Where the decisions live

## A · One routine

```text
kwic(text)
  split → build (row, start) records → sort by render → render and join
```

A local closure reads the words from its enclosing scope. Both clients use that helper. This is a credible solution for a short index. One changed file is inevitable. Follow the actual changed expressions to evaluate its impact.

## B · Shared representation

```text
               ┌── ordering ───┐
input → rows → shifts          ├→ text
               └── output ─────┘
```

Sorting reads both elements of a pair. Output unpacks them independently. Both call the same rotation helper and still need to understand the record format. Follow the imports in the [ordering](../kwic/procedural/ordering.py) and [output](../kwic/procedural/output.py) modules. The flow of results is sequential even though both consumers depend on the same representation.

## C · A decision behind a boundary

```text
input → LineStorage → CircularShifter
                         ├─ count, get → ordering → positions
                         └─ get ───────────────────→ output
```

The integer position identifies one rotation for this run. Consumers require valid dense positions and repeatable access. The module hides its representation, not the cost of each request. Text is rebuilt for both sorting and output in the baseline. E02 avoids this repeat work. E03 replaces pairs with a cumulative index but retains an ordered list of positions.

## Code-reading exercise

Which components know what the second element in a record means? Which have to know how a row is stored? Where can the ordering be changed without touching output? Then try the E05 counterexample. B can read the leading token directly, while C must request a rendered string and split out its first token. A new accessor might remove work but would also enlarge the interface.

Dijkstra's [essay](https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD447.html) motivates treating correctness, efficiency and usefulness as separate questions. Parnas's [KWIC paper](https://www.cs.lafayette.edu/~gexia/cs301/resources/parnas.html) motivates the two multi-module designs. Ousterhout's [lecture notes](https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=modularDesign) motivate comparing client knowledge to interface cost. The focus here is storage replacement, not a reconstruction of character-level 1970s interfaces.
