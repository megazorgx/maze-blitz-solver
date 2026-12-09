# Maze Blitz Solver

Batch maze solver in pure Python: up to 64 mazes of 120×120 per test,
250,000 cells total, minimum 4-directional steps or -1.

## Approach

**Bitset BFS.** Each maze becomes one Python big integer (open-cell mask).
The frontier expands by bit shifts with left/right edge masks, so a whole BFS
layer is a handful of big-int operations instead of per-cell queue work.
Parsing uses a byte translation table and `int(..., 2)` per row.

## Verification

- All public examples pass
- 64 random 120×120 mazes matched a reference BFS
- ~0.55s for 921,600 cells locally — the hidden cap is 250,000 cells in 0.75s
