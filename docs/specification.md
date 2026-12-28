# Observable contract

Each implementation exposes `kwic(text: str) -> str`. The CLI reads a UTF-8 file and writes UTF-8 to stdout. Timing begins with a decoded string and ends with the complete output string. No disk or terminal I/O is timed.

Split input using Python str.splitlines(), then each line using str.split(). Ignore blank lines. For each of n tokens, emit the n tokens starting there and wrapping around once. Separate tokens with one space. Preserve repetitions, case, punctuation and Unicode as given. Sort the complete strings in ascending Unicode code point order. Join with LF without a trailing newline. No output for empty input.

```text
software architecture
clean code principles
design patterns
```

becomes

```text
architecture software
clean code principles
code principles clean
design patterns
patterns design
principles clean code
software architecture
```

The intermediate order is private. Stable ties in E04 follow the original line and token order. No locale-aware collation or stemming.
