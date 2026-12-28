# What changed and what it cost

## Structural findings

| Baseline | SLOC | Functions incl. methods | Classes | Public signatures | Relative imports | Max CC |
|---|---:|---:|---:|---:|---:|---:|
| A · local helper | 9 | 2 | 0 | 1 | 0 | 5 |
| B · shared pairs | 21 | 6 | 0 | 6 | 6 | 3 |
| C · hidden pairs | 37 | 10 | 2 | 8 | 5 | 3 |

![Number of changed files per design and experiment](../results/charts/files.png)

- **H1 and H2.** In E02 and E03 the procedural producer, coordinator, sorter and renderer changed together. C touched only the shifter and changed no public signatures. B changed five and four signature entries, respectively, including removals and additions. A was already contained in one file. The result illustrates leakage in this choice of B's record contract. A pipeline could also hide that choice.
- **H3.** A had the smallest surface and source footprint. Radon reported greater maximum local complexity. These measures answer different questions.
- **H4.** C used about 31 MiB more traced memory than B on baseline XL. C sorts a separate list of integer positions while B sorts references to existing pairs. Both the representation and extra lookups matter. This comparison cannot isolate a generic price of abstraction.
- **H5.** No developer study was run. One can reason about a storage substitution in C by checking one contract, while tracing output demands more navigation. See the [reading exercise](designs.md). [Tempero et al. (2023)](https://kblincoe.github.io/publications/2023_ACE_Modularity.pdf) also measured change success and comprehension separately. [Functional decomposition research](https://juholeinonen.com/assets/pdf/tempero2024comprehensibility.pdf) and [a Java novice study](https://arxiv.org/abs/2602.18579) investigate different tasks and populations. We do not replicate their human experiments.
- **H6.** The controls E01 and E06 and the ordering change E04 needed two files each in B and C. E05 reversed the storage result. A word-level query fits the exposed pairs in B, but C exposes entire strings and a count. A different API could reverse this again. [Sullivan et al.](https://www.cs.drexel.edu/~yc349/papers/2005-2001/fse2001.pdf) explicitly model how the value of the boundary depends on its environment.

## XL · 100,000 lines of ten words

Time in seconds, median [Q1–Q3]. Peak in MiB from one separate tracemalloc run.

| Case | A | B | C | Peaks A / B / C |
|---|---:|---:|---:|---:|
| Base | 2.352 [2.320–2.362] | 2.373 [2.371–2.389] | 2.650 [2.642–2.651] | 277.7 / 277.7 / 308.6 |
| E02 | 1.139 [1.128–1.172] | 1.128 [1.124–1.134] | 1.593 [1.589–1.614] | 213.6 / 213.6 / 252.2 |
| E03 | 2.751 [2.740–2.781] | 2.780 [2.768–2.795] | 2.920 [2.907–2.922] | 247.9 / 247.9 / 247.9 |

![Microseconds per input line as the number of ten-word lines increases for design C](../results/charts/scaling.png)

The baseline builds each rotation once for sorting and again for output. E02 builds it once and retains it. That also avoids keeping pairs alive while building output. E03 uses binary search per access. A smaller rotation index cannot eliminate the globally sorted positions, sort keys or final output. In C on M, median setup fell from 0.82 to 0.13 ms with E03, yet ordering rose from 7.25 to 8.72 ms and emission from 7.19 to 8.25 ms. The work moved.

Both M and long have 10,000 rotations. Baseline B took 13.89 ms for M and 52.35 ms for long. Increasing tokens per line from ten to a hundred multiplies the number of words emitted per rotation tenfold. A line count alone is a poor workload description.

## Scope and reproducibility

One Windows 11 x64 machine, Intel Core i9-9900K, 64 GiB RAM, CPython 3.13.2. Measurements on December 28, 2026. No controlled CPU frequency or isolated core. Six interleaved timing rounds per cell, one traced allocation run, separate stage probes for M. E01, E04, E05 and E06 use only M. E06 times JSON. Compare algorithms within a workload, not across different output formats. Whole cases were run in separate processes at different times. This is descriptive evidence from one family of implementations on synthetic text.

All implementations share the initial acceptance tests and 150 deterministic property examples per run. A second oracle checks 102 inputs × 7 revisions × 3 designs, including each new option. Matching digests for large workloads establish equality among implementations, not independent proof of correctness. No human editing time or productivity was measured.

[Reproduce and interpret each column](reproduction.md) · [Hypotheses](methodology.md) · [Raw data](../results/raw)
