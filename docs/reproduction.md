# Reproducing the experiment

Use a normal full clone with Git and uv installed. The replay tool reads the baseline tag and the six experimental commits, including commits outside main. If your clone only has main, run `git fetch origin "+refs/heads/E0*:refs/remotes/origin/E0*" --tags`. Commands below run from the root of the clone.

```sh
uv sync --locked
uv run --locked python -m kwic A example.txt
uv run --locked python -m kwic B example.txt
uv run --locked python -m kwic C example.txt
uv run --locked python -m pytest -q
uv run --locked python -m analysis.replay --test-only
```

All designs accept the same text. The CLI intentionally stays at the baseline contract. Feature switches are Python keyword arguments on the matching experimental branch. For example, on E05 run:

```sh
uv run python -c "from kwic import designs; print(designs['C']('the art of programming', stop_words={'the'}))"
```

## Measure on your own machine

From main, replay extracts the source, specification tests and benchmark harness for each revision into a temporary directory. It does not check out another branch. All runs use the same local interpreter and dependencies. Keep other work light. XL may require considerably more memory than the reported Python allocation peak.

```sh
uv run python -m analysis.replay --quick
uv run python -m analysis.summarize --raw .measurements --output .measurements/quick.csv
uv run python -m analysis.replay
uv run python -m analysis.summarize --raw .measurements --output .measurements/full.csv
```

The quick run covers only M. Keep it separate from a complete series if you need both sets of raw data. For targeted runs use `--cases E02 E03`. Each raw file is overwritten on a new run of that case. The committed data stays untouched.

## Rebuild published tables and figures

```sh
uv run python -m analysis.structure
uv run python -m analysis.summarize
uv run python -m analysis.charts
```

The first command compares Git revisions. The second reads recorded trials, verifies matching output hashes within each input and across equivalent scenarios, and checks six samples per cell. The last regenerates PNGs. For a separate, process-isolated timing check on main, use pyperf:

```sh
uv run python -m pyperf timeit -s "from benchmarks.run import corpus; from kwic import designs; t=corpus('M')" "designs['C'](t)"
```

This optional check does not supply the published timings.

## Reading the data

- **Elapsed time** uses perf_counter_ns around the complete in-memory call, including disposal of its result. One warm-up per design checks output equality before timing. Each of six rounds rotates the starting design. XS batches 200 calls and S batches ten, others use one. The tables report the median and the 25th and 75th percentiles with inclusive linear interpolation. Throughput means input lines per second.
- **Peak MiB** measures one separate call per design with tracemalloc. It includes the output string, excludes prebuilt input and omits untracked native memory. It is not process RSS. Each row repeats the same peak for that cell.
- **Stage milliseconds** are the medians of five extra M runs. A probe inserted before input, rotation setup, ordering and output measures statement boundaries, with a final stamp after return. A local helper definition is charged to setup. Iterators move work into consumers. In E05, selection construction is in setup, evaluation of a lazy selector is in sorting. Do not sum stage medians to reconstruct a trial.
- **Workloads** use a fixed vocabulary and Random(1972). XS is 10 × 5 words. S, M, L and XL use 100, 1,000, 10,000 and 100,000 lines of ten words. The long control uses 100 lines of 100 words. Each line of length n produces n rotations of length n. Equal rotation counts need not mean equal work. E06 times JSON; CSV is tested separately.
- **Structure** counts physical source lines using Radon SLOC, all named function definitions including nested helpers and constructors, classes, relative import statements and maximum Radon complexity among top-level functions and methods. API counts include non-underscored top-level functions and methods, including internal module boundaries, excluding constructors and nested helpers. A changed signature is an added, removed or altered parameter list. A rename counts as removal and addition. AST changes ignore formatting, but a modified nested definition also changes its parent. Definition names are unique within each file for these designs.
- **Churn** includes whitespace and import changes from Git numstat on the design's source path. Shared tests appear once per case, repeated across rows for convenience. Do not sum them over A/B/C. Structural counts and the number of files are proxies, not change effort or cognitive load.
