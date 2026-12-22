import sys


data = sys.stdin.read().split()

if not data:
    raise SystemExit

n = int(data[0])
q = int(data[1])


mem = [0] * (n + 1)


dead_ids = set()

idx = 2

for _ in range(q):
    op = data[idx]
    idx += 1

    if op == "ALLOCATE":
        pid = int(data[idx])
        size = int(data[idx + 1])
        idx += 2

        active_positions = []

        for i in range(1, n + 1):
            if mem[i] == pid:
                active_positions.append(i)

        if active_positions:
            last_pos = active_positions[-1]
            end_pos = last_pos + size

            if end_pos <= n:
                can_extend = True

                for j in range(last_pos + 1, end_pos + 1):
                    if mem[j] != 0:
                        can_extend = False
                        break

                if can_extend:
                    for j in range(last_pos + 1, end_pos + 1):
                        mem[j] = pid

        elif pid not in dead_ids:
            run = 0
            start_pos = -1

            for j in range(1, n + 1):
                if mem[j] == 0:
                    run += 1

                    if run == size:
                        start_pos = j - size + 1
                        break
                else:
                    run = 0

            if start_pos != -1:
                for j in range(start_pos, start_pos + size):
                    mem[j] = pid

    elif op == "FREE":
        pid = int(data[idx])
        size = int(data[idx + 1])
        idx += 2

        active_positions = []

        for i in range(1, n + 1):
            if mem[i] == pid:
                active_positions.append(i)

        current_size = len(active_positions)

        if current_size == 0 or size > current_size:
            continue

        for k in range(size):
            pos_to_free = active_positions[current_size - 1 - k]
            mem[pos_to_free] = 0

        if size == current_size:
            dead_ids.add(pid)

    elif op == "COMPACT":
        new_mem = [0] * (n + 1)
        write_pos = 1

        for j in range(1, n + 1):
            if mem[j] != 0:
                new_mem[write_pos] = mem[j]
                write_pos += 1

        mem = new_mem

    elif op == "REPORT":
        total_free = 0
        largest_free = 0
        free_blocks = 0
        current_run = 0

        for j in range(1, n + 1):
            if mem[j] == 0:
                total_free += 1
                current_run += 1

                if current_run > largest_free:
                    largest_free = current_run
            else:
                if current_run > 0:
                    free_blocks += 1
                    current_run = 0

        if current_run > 0:
            free_blocks += 1

        print(total_free, largest_free, free_blocks)