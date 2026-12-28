# Study plan • specified before implementation

## Hypotheses

1. C localizes changes to how rotations are represented.
2. B shares knowledge about rotation records across separate steps.
3. A starts with fewer source lines and fewer public entry points.
4. Abstractions can cost time or memory. Measure both without assuming the direction.
5. More boundaries need not improve comprehension. Inspect what a reader must know, without treating this as a user study.
6. Benefits depend on the kind of change. Input and output are controls.

## Design

Hold Python, workload, comparison key, built-in sort, common output and tests constant. All designs start with word arrays and (line, start) records. Compute text once per key and once per output. A owns the steps in one function, B shares pair layout across steps, C hides it behind accessors. Use Python modules rather than requiring a class per responsibility. These are adaptations, not reconstructions of the original systems.

Each branch starts at the same baseline. No scenario depends on another.

| ID | Change | Expected observable effect |
|---|---|---|
| E01 | Optional JSON object with a lines array | Same results for equivalent input |
| E02 | Store full rotations instead of pairs | Identical text |
| E03 | Use cumulative line lengths and lookup on demand | Identical text |
| E04 | Optional case-insensitive ordering | Stable sort by casefolded text |
| E05 | Optional exclusion of initial tokens | Retain excluded words inside the context |
| E06 | Optional JSON and CSV output | Include keyword and full rotation |

## Measurements

Compare source-only Git diffs to the baseline. Count touched files, functions, public signatures, added and deleted lines, and review which responsibilities need adjustment. Count test changes separately. File counts structurally favor A. Review dependencies and cyclomatic complexity as descriptors, not scores for design quality.

Use identical seeded input at five scales and a long-line control. Warm up before timing. Interleave variants, report the median and spread, and measure peak traced Python allocations separately. Record the machine and interpreter without host or account identifiers. Attribute stages in separate instrumented runs. Compare representation changes at the same input size and check exact output equality before interpreting results.

No time-to-edit or human comprehension claims. The author knows all designs and the changes in advance. Results do not isolate the causal effect of a programming paradigm.
