import sys
from collections import deque


def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return

    rows, cols, delay, max_moves = map(int, data[:4])
    expected_tokens = 4 + rows * cols
    if len(data) < expected_tokens:
        return

    grid = [
        [token.decode() for token in data[4 + r * cols : 4 + (r + 1) * cols]]
        for r in range(rows)
    ]

    start = target = None
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                start = (r, c)
            elif grid[r][c] == "T":
                target = (r, c)

    if start is None or target is None:
        print(-1)
        return

    if start == target:
        print(0)
        return

    # Directions: up, down, left, right
    dr = (-1, 1, 0, 0)
    dc = (0, 0, -1, 1)

    # State:
    # (player_row, player_col, echo_row, echo_col,
    #  open_gates_mask, turn_mod_6, recent_moves)
    initial = (
        start[0], start[1],
        start[0], start[1],
        0, 0, ()
    )

    queue = deque([(initial, 0)])
    visited = {initial}

    def trap_is_active(turn):
        return (turn - 1) % 6 in (2, 3, 4)

    def gate_bit(cell):
        return 1 << (ord(cell) - ord("A"))

    def next_history(hist, move):
        if delay <= 0:
            return ()
        updated = hist + (move,)
        return updated[-delay:]

    while queue:
        state, moves_used = queue.popleft()

        if moves_used == max_moves:
            continue

        pr, pc, er, ec, gates, _, history = state
        next_turn = moves_used + 1
        trap_active = trap_is_active(next_turn)

        for direction in range(4):
            npr = pr + dr[direction]
            npc = pc + dc[direction]

            if not (0 <= npr < rows and 0 <= npc < cols):
                continue

            player_cell = grid[npr][npc]

            # Player cannot enter walls or the echo's current cell.
            if player_cell == "#" or (npr, npc) == (er, ec):
                continue

            # A gate must be open before entering it.
            if "A" <= player_cell <= "Z" and player_cell not in ("S", "T"):
                if not (gates & gate_bit(player_cell)):
                    continue

            # Entering an active trap is fatal.
            if player_cell == "!" and trap_active:
                continue

            new_gates = gates

            # Player enters a switch and toggles its gate.
            if "a" <= player_cell <= "z":
                bit = 1 << (ord(player_cell) - ord("a"))
                new_gates ^= bit

                # Closing a gate occupied by either character is fatal.
                if not (new_gates & bit):
                    gate_cell = chr(ord("A") + ord(player_cell) - ord("a"))
                    if grid[npr][npc] == gate_cell or grid[er][ec] == gate_cell:
                        continue

            # The echo stays at S for the first D turns.
            # Afterwards it replays the oldest stored move.
            ner, nec = er, ec
            if delay > 0 and moves_used >= delay:
                echo_direction = history[0]
                ner += dr[echo_direction]
                nec += dc[echo_direction]

                if not (0 <= ner < rows and 0 <= nec < cols):
                    continue

                echo_cell = grid[ner][nec]

                if echo_cell == "#" or (ner, nec) == (npr, npc):
                    continue

                if "A" <= echo_cell <= "Z" and echo_cell not in ("S", "T"):
                    if not (new_gates & gate_bit(echo_cell)):
                        continue

                if echo_cell == "!" and trap_active:
                    continue

                # Echo enters a switch and toggles its gate.
                if "a" <= echo_cell <= "z":
                    bit = 1 << (ord(echo_cell) - ord("a"))
                    new_gates ^= bit

                    # Closing a gate under the player or echo is fatal.
                    if not (new_gates & bit):
                        gate_cell = chr(ord("A") + ord(echo_cell) - ord("a"))
                        if (
                            grid[npr][npc] == gate_cell
                            or grid[ner][nec] == gate_cell
                        ):
                            continue

            new_hist = next_history(history, direction)

            # Victory is checked after all events on this turn.
            if (npr, npc) == target:
                print(next_turn)
                return

            next_state = (
                npr, npc, ner, nec,
                new_gates, next_turn % 6, new_hist
            )

            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, next_turn))

    print(-1)


if __name__ == "__main__":
    solve()