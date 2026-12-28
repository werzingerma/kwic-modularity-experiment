# KWIC modularity experiment

How much of a program must change when a storage decision changes? Three Python implementations of a **Key Word in Context** index share one contract. Six independent changes put their boundaries to the test.

- **A · Monolithic** keeps the algorithm together.
- **B · Procedural** exposes a shared representation across processing steps.
- **C · Information hiding** lets the rest of the system request text by position.

Read the [specification](docs/specification.md) and [study plan](docs/methodology.md). This is a small, single-author case study, not a controlled experiment with developers.

Inspired by [David Parnas (1972)](https://www.cs.lafayette.edu/~gexia/cs301/resources/parnas.html). The implementation and data are original.
