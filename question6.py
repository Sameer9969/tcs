import sys


def build_mappings():
    mirror = {}
    water = {}

    # Mirror mappings
    for ch in "AHIMOTUVWXYovwx":
        mirror[ch] = ch
    mirror["b"] = "d"
    mirror["d"] = "b"
    mirror["p"] = "q"
    mirror["q"] = "p"

    # Water mappings
    for ch in "BCDEHIOXox":
        water[ch] = ch
    water["P"] = "b"
    water["b"] = "P"
    water["d"] = "q"
    water["q"] = "d"
    water["M"] = "W"
    water["W"] = "M"
    water["p"] = "b"

    return mirror, water


def reflect(cell, mapping):
    ch, _was_valid = cell

    if ch in mapping:
        return (mapping[ch], True)

    # Is reflection mein yeh letter glyph ban jata hai.
    # Label ko rakhein, taaki agla reflection ise process kar sake.
    return (ch, False)


def matrix_rank(matrix):
    """Binary matrix ka rank real numbers par Gaussian elimination se."""
    a = [list(map(float, row)) for row in matrix]
    row_count = len(a)
    col_count = len(a[0]) if row_count else 0

    rank = 0
    eps = 1e-9

    for col in range(col_count):
        pivot = None
        for r in range(rank, row_count):
            if abs(a[r][col]) > eps:
                pivot = r
                break

        if pivot is None:
            continue

        a[rank], a[pivot] = a[pivot], a[rank]

        pivot_value = a[rank][col]
        for c in range(col, col_count):
            a[rank][c] /= pivot_value

        for r in range(row_count):
            if r == rank:
                continue

            factor = a[r][col]
            if abs(factor) <= eps:
                continue

            for c in range(col, col_count):
                a[r][c] -= factor * a[rank][c]

        rank += 1
        if rank == row_count:
            break

    return rank


def solve():
    tokens = sys.stdin.read().split()
    if not tokens:
        return

    pos = 0
    rows = int(tokens[pos])
    pos += 1
    cols = int(tokens[pos])
    pos += 1

    raw = []
    for _ in range(rows):
        line = tokens[pos:pos + cols]
        pos += cols

        if any(
            len(ch) != 1 or not ch.isalpha() or not ch.isascii()
            for ch in line
        ):
            print(-1)
            return

        raw.append([(ch, True) for ch in line])

    rotations = int(tokens[pos])
    mirror, water = build_mappings()

    # Cycle: Mirror Right, Water Down, Mirror Left, Water Up
    for step in range(rotations):
        operation = step % 4
        current_rows = len(raw)
        current_cols = len(raw[0])

        if operation == 0:  # Mirror Right
            reflected = [
                [reflect(raw[r][c], mirror)
                 for c in range(current_cols - 1, -1, -1)]
                for r in range(current_rows)
            ]
            raw = [
                raw[r] + reflected[r]
                for r in range(current_rows)
            ]

        elif operation == 1:  # Water Down
            reflected = [
                [reflect(raw[r][c], water) for c in range(current_cols)]
                for r in range(current_rows - 1, -1, -1)
            ]
            raw.extend(reflected)

        elif operation == 2:  # Mirror Left
            reflected = [
                [reflect(raw[r][c], mirror)
                 for c in range(current_cols - 1, -1, -1)]
                for r in range(current_rows)
            ]
            raw = [
                reflected[r] + raw[r]
                for r in range(current_rows)
            ]

        else:  # Water Up
            reflected = [
                [reflect(raw[r][c], water) for c in range(current_cols)]
                for r in range(current_rows - 1, -1, -1)
            ]
            raw = reflected + raw

    binary = [
        [0 if valid else 1 for _, valid in row]
        for row in raw
    ]

    print(matrix_rank(binary))


if __name__ == "__main__":
    solve()