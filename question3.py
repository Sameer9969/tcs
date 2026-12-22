import sys
import heapq


def solve():
    data = sys.stdin.read().split()
    if not data:
        return

    n, m, battery_capacity, cold_limit = map(int, data[:4])
    grid = data[4:4 + n]

    start = pickup = delivery = None

    for r in range(n):
        for c in range(m):
            if grid[r][c] == "S":
                start = (r, c)
            elif grid[r][c] == "P":
                pickup = (r, c)
            elif grid[r][c] == "D":
                delivery = (r, c)

    initial_state = (
        start[0], start[1], battery_capacity,
        0, 0, 0, -1
    )

    distances = {initial_state: 0}
    heap = [(0, initial_state)]

    directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

    while heap:
        time, state = heapq.heappop(heap)

        if time != distances.get(state):
            continue

        r, c, battery, picked, sanitized, parity, cold_clock = state

        if not picked or cold_clock + 1 <= cold_limit:
            next_cold = cold_clock + 1 if picked else -1
            next_state = (
                r, c, battery, picked, sanitized,
                1 - parity, next_cold
            )
            next_time = time + 1

            if next_time < distances.get(next_state, float("inf")):
                distances[next_state] = next_time
                heapq.heappush(heap, (next_time, next_state))


        if grid[r][c] == "C": 
            if not picked or cold_clock + 1 <= cold_limit:
                next_cold = cold_clock + 1 if picked else -1
                next_state = (
                    r, c, battery_capacity, picked, sanitized,
                    1 - parity, next_cold
                )
                next_time = time + 1

                if next_time < distances.get(next_state, float("inf")):
                    distances[next_state] = next_time
                    heapq.heappush(heap, (next_time, next_state))

        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if not (0 <= nr < n and 0 <= nc < m):
                continue

            cell = grid[nr][nc]
            if cell == "#":
                continue

            
            if cell == "G" and parity != 0:
                continue

            
            if picked and cell == "W":
                continue

            
            if picked and cell == "D" and not sanitized:
                continue

            move_time = 2 if cell == "X" else 1
            battery_cost = 2 if cell == "W" else 1

            if battery < battery_cost:
                continue

            next_time = time + move_time

            if picked:
                next_cold = cold_clock + move_time
                if next_cold > cold_limit:
                    continue
            else:
                next_cold = -1

            
            next_picked = picked
            if not picked and (nr, nc) == pickup:
                next_picked = 1
                next_cold = 0

            
            next_sanitized = sanitized
            if next_picked and cell == "H":
                next_sanitized = 1

    
            if next_picked and (nr, nc) == delivery:
                print(next_time)
                return

            next_state = (
                nr, nc,
                battery - battery_cost,
                next_picked,
                next_sanitized,
                (parity + move_time) % 2,
                next_cold
            )

            if next_time < distances.get(next_state, float("inf")):
                distances[next_state] = next_time
                heapq.heappush(heap, (next_time, next_state))

    print(-1)


if __name__ == "__main__":
    solve()