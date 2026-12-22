import sys

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return

    pos = 0
    n = int(data[pos])
    h = int(data[pos + 1])
    capacity = int(data[pos + 2])
    pos += 3

    weights = list(map(int, data[pos:pos + h]))
    pos += h

    mask_count = 1 << h
    inf = 10**18

    
    move_cost = [[0] * mask_count for _ in range(mask_count)]

    for a in range(mask_count):
        for b in range(mask_count):
            changed_bits = a ^ b
            cost = 0
            for bit in range(h):
                if changed_bits & (1 << bit):
                    cost += weights[bit]
            move_cost[a][b] = cost


    dp = [[inf] * (capacity + 1) for _ in range(mask_count)]
    dp[0][capacity] = 0

    for _ in range(n):
        kind = data[pos].decode()
        pos += 1

        if kind == "R":
            recovered = int(data[pos])
            pos += 1

            next_dp = [[inf] * (capacity + 1) for _ in range(mask_count)]

            for mask in range(mask_count):
                for breath in range(capacity + 1):
                    if dp[mask][breath] == inf:
                        continue

                    new_breath = min(capacity, breath + recovered)
                    next_dp[mask][new_breath] = min(
                        next_dp[mask][new_breath],
                        dp[mask][breath]
                    )

            dp = next_dp

        else:  # kind == "N"
            k = int(data[pos])
            pos += 1

            choices = []
            for _ in range(k):
                mask = int(data[pos])
                required_breath = int(data[pos + 1])
                pos += 2
                choices.append((mask, required_breath))

            next_dp = [[inf] * (capacity + 1) for _ in range(mask_count)]

            for old_mask in range(mask_count):
                for breath in range(capacity + 1):
                    current_cost = dp[old_mask][breath]
                    if current_cost == inf:
                        continue

                    for new_mask, required_breath in choices:
                        if breath >= required_breath:
                            new_breath = breath - required_breath
                            total_cost = (
                                current_cost
                                + move_cost[old_mask][new_mask]
                            )
                            next_dp[new_mask][new_breath] = min(
                                next_dp[new_mask][new_breath],
                                total_cost
                            )

            dp = next_dp

    answer = min(min(row) for row in dp)
    print(-1 if answer == inf else answer)


if __name__ == "__main__":
    solve()