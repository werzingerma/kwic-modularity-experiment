# KWIC · Where should a module end?

[![Tests](https://github.com/werzingerma/kwic-modularity-experiment/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/werzingerma/kwic-modularity-experiment/actions/workflows/tests.yml)
[German field report](https://werzingerma.github.io/#/software-architecture/1/1/kwic) · [Study plan](docs/methodology.md) · [Full results](docs/results.md) · [Reproduce](docs/reproduction.md)

**Three Python designs. Six independent changes. One output contract.** With a shared rotation format, changing storage touched four files. With an accessor, the same change stayed in one file. Filtering a single word then exposed a weakness of that accessor.

A Key Word in Context index lists a title under each word, preserving the words around it. For `clean code principles`:

```text
clean code principles
code principles clean
principles clean code
```

This is a small study of [Parnas’s KWIC designs](https://www.cs.lafayette.edu/~gexia/cs301/resources/parnas.html). [A](kwic/monolithic.py) keeps the work in one routine. [B](kwic/procedural) splits the pipeline into stages that know a shared record layout. [C](kwic/hidden) hides the layout behind count and text accessors. Read the [contract](docs/specification.md) and [dependency walkthrough](docs/designs.md).

## Try it

```sh
git clone https://github.com/werzingerma/kwic-modularity-experiment.git
cd kwic-modularity-experiment
uv sync --locked
uv run python -m kwic C example.txt
uv run pytest -q
uv run python -m analysis.verify
```

Substitute A or B to run the same input. A full clone includes the experimental history needed for verification. The CLI itself only needs Python 3.13.

## Explore each change

Every experiment branches directly from [baseline-v1](https://github.com/werzingerma/kwic-modularity-experiment/tree/baseline-v1). Main keeps the original algorithms alongside the analysis. The changes deliberately remain separate. Columns count changed Python source files, excluding tests.

| Experiment | A · routine | B · pipeline | C · hidden | Inspect |
|---|---:|---:|---:|---|
| [E01 · JSON input](experiments/E01.md) | 1 | 2 | 2 | [Diff](https://github.com/werzingerma/kwic-modularity-experiment/compare/baseline-v1...E01) |
| [E02 · Stored strings](experiments/E02.md) | 1 | 4 | 1 | [Diff](https://github.com/werzingerma/kwic-modularity-experiment/compare/baseline-v1...E02) |
| [E03 · On-demand positions](experiments/E03.md) | 1 | 4 | 1 | [Diff](https://github.com/werzingerma/kwic-modularity-experiment/compare/baseline-v1...E03) |
| [E04 · Case folding](experiments/E04.md) | 1 | 2 | 2 | [Diff](https://github.com/werzingerma/kwic-modularity-experiment/compare/baseline-v1...E04) |
| [E05 · Stop words](experiments/E05.md) | 1 | 1 | 2 | [Diff](https://github.com/werzingerma/kwic-modularity-experiment/compare/baseline-v1...E05) |
| [E06 · CSV / JSON output](experiments/E06.md) | 1 | 2 | 2 | [Diff](https://github.com/werzingerma/kwic-modularity-experiment/compare/baseline-v1...E06) |

A can only touch one source file. See [lines, signatures and changed functions](results/processed/changes.csv) before comparing designs.

## A million rotations

![Median time in seconds and peak traced Python allocations in MiB for all three designs](results/charts/costs.png)

**Base** holds a pair per rotation. **E02** stores each rotated string once. **E03** locates words from cumulative line lengths. On this workload materializing strings won on time in every design. C's lowest peak came from E03. The final sort and output remain eager.

Explore [396 timing samples](results/raw), [medians and quartiles](results/processed/measurements.csv), [structure](results/processed/structure.csv) and [limitations](docs/results.md). To repeat all experiments at a smaller scale run `uv run python -m analysis.replay --quick`.

Inspired by Dijkstra, Parnas and Ousterhout. The code and data are original.
