"""Public examples for E2. Each case gives a name, inputs, and expected output."""

# Inputs are positional arguments. The comma in ([3, 4],) makes one argument.
PRACTICE = {
    "q1": ("Strip", "is_strip", [
        ("consecutive", ([3, 4, 5, 6],), True),
        ("gap", ([3, 4, 6],), False),
        ("descending", ([6, 5],), False),
        ("one item", ([5],), True),
        ("empty", ([],), True),
    ]),
    "q2": ("Only Up", "up", [
        ("new highs", ([3, 1, 4, 5, 4],), [3, 4, 5]),
        ("ties", ([4, 4, 6, 6],), [4, 6]),
        ("negative values", ([-3, -5, -1],), [-3, -1]),
        ("empty", ([],), []),
    ]),
    "q3": ("Prefix Sums", "prefix", [
        ("mixed values", ([2, 0, -3, 5],), [2, 2, -1, 4]),
        ("one item", ([7],), [7]),
        ("empty", ([],), []),
    ]),
    "q4": ("Swap", "swap", [
        ("two positions", (["a", "b", "c"], 0, 2), ["c", "b", "a"]),
        ("same position", ([1, 2, 3], 1, 1), [1, 2, 3]),
        ("reverse index order", ([10, 20, 30], 2, 0), [30, 20, 10]),
    ]),
    "q5": ("Exclude", "exclude", [
        ("equal numbers", ([1, "1", 1.0, 2], 1), ["1", 2]),
        ("no matches", ([1, 2], 3), [1, 2]),
        ("all match", ([3, 3], 3), []),
        ("empty", ([], 3), []),
    ]),
    "q6a": ("Shelf display", "shelf_display", [
        ("multiple rows", ([[4, 0], [2, 8]],), "4 .\n2 8"),
        ("single empty slot", ([[0]],), "."),
        ("two-digit entry", ([[10, 0]],), "10 ."),
    ]),
    "q6b": ("Region sum", "region_sum", [
        ("whole grid", ([[4, 0], [2, 8]], 0, 0, 1, 1), 14),
        ("last column", ([[4, 0], [2, 8]], 0, 1, 1, 1), 8),
        ("one cell", ([[4, 0], [2, 8]], 1, 0, 1, 0), 2),
    ]),
}

HOMEWORK = {
    "q1": ("Make Tens", "tens", [
        ("hits both multiples", ([4, 6, 8, 2],), True),
        ("skips ten", ([4, 7],), False),
        ("sum below ten", ([2, 3],), True),
    ]),
    "q2": ("Drip", "drip", [
        ("alternate", ([1, 3, 5], [2, 4, 6]), True),
        ("missing value", ([1, 4], [2, 5]), False),
        ("wrong starting order", ([2, 4], [1, 3]), False),
        ("only the first list", ([4, 5], []), True),
    ]),
    "q3": ("Longest Pairing", "longest_pairing", [
        ("two pairs", ([8, 0, 4, 4, 7],), [(8, 0), (4, 7)]),
        ("one pair", (["a", "b"],), [("a", "b")]),
        ("three pairs", (list(range(8)),), [(0, 1), (3, 4), (6, 7)]),
    ]),
    "q4": ("Count by Hour", "count_by_hour", [
        ("midnight and missing hour", ([(0, "open"), (None, "submit"), (0, "open")],), {0: 2}),
        ("all missing", ([(None, "open")],), {}),
        ("two distinct hours", ([(9, "open"), (14, "submit")],), {9: 1, 14: 1}),
    ]),
}

PAST = {
    "q1": ("Sparse list lookup", "sparse_item", [
        ("stored zero", (4, 7, {1: 0}, 1), 0),
        ("missing key", (4, 7, {1: 0}, 3), 7),
        ("outside the list", (4, 7, {1: 0}, 4), "out of range"),
    ]),
    "q2": ("Expand a grid", "expand", [
        ("add a row", ([[8, 9]], 2, 1, 0), [[8, 9], [0, 0]]),
        ("add columns", ([[8], [9]], 2, 3, -1), [[8, -1, -1], [9, -1, -1]]),
        ("already large enough", ([[1, 2]], 1, 1, 0), [[1, 2]]),
    ]),
}
