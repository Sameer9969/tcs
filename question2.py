import sys


def solve():
    data = sys.stdin.read().split()
    if not data:
        return

    m = int(data[0])
    k = int(data[1])

    priority = {"A": 1, "F": 2, "P": 3, "V": 4, "N": 5}
    vehicles = []

    index = 2
    for _ in range(m):
        vid = int(data[index])
        vtype = data[index + 1]
        arrival = int(data[index + 2])
        charge_time = int(data[index + 3])
        max_wait = int(data[index + 4])
        reserved_charger = int(data[index + 5])
        reservation_time = int(data[index + 6])
        index += 7

        vehicles.append({
            "id": vid,
            "priority": priority[vtype],
            "arrival": arrival,
            "charge": charge_time,
            "deadline": arrival + max_wait,
            "reserved_charger": reserved_charger,
            "reservation_time": reservation_time,
            "started": False,
            "end_time": -1,
        })

    # Charger busy hone ka time; charger numbers 1 se K hain.
    busy_until = [0] * (k + 1)
    waiting = []

    max_waiting_time = 0
    vehicles_left = 0
    completed = 0
    time = 0

    while completed < m:
        # 1. Is time par charging khatam karne wale vehicles.
        for vehicle in vehicles:
            if vehicle["started"] and vehicle["end_time"] == time:
                vehicle["end_time"] = -2
                completed += 1

        # 2. Bina reservation wale arrivals waiting list mein aayenge.
        for vehicle in vehicles:
            if (
                vehicle["reserved_charger"] == -1
                and vehicle["arrival"] == time
            ):
                waiting.append(vehicle)

        # 3. Reserved vehicles apne charger par isi waqt start karte hain.
        for vehicle in vehicles:
            if (
                vehicle["reserved_charger"] != -1
                and vehicle["reservation_time"] == time
            ):
                charger = vehicle["reserved_charger"]
                finish_time = time + vehicle["charge"]

                busy_until[charger] = finish_time
                vehicle["started"] = True
                vehicle["end_time"] = finish_time

                wait = time - vehicle["arrival"]
                max_waiting_time = max(max_waiting_time, wait)

        # 4. Free chargers ko number ke increasing order mein allocate karein.
        waiting.sort(
            key=lambda v: (v["priority"], v["arrival"], v["id"])
        )

        for charger in range(1, k + 1):
            if busy_until[charger] > time:
                continue

            # Is charger ki agli reservation ka time dhoondhein.
            next_reservation = None
            for vehicle in vehicles:
                if (
                    vehicle["reserved_charger"] == charger
                    and vehicle["reservation_time"] > time
                ):
                    if (
                        next_reservation is None
                        or vehicle["reservation_time"] < next_reservation
                    ):
                        next_reservation = vehicle["reservation_time"]

            # Selection order mein pehli aisi gaadi dhoondhein
            # jo agli reservation se pehle (ya usi waqt) finish ho.
            chosen_index = -1
            for i, vehicle in enumerate(waiting):
                finish_time = time + vehicle["charge"]
                if (
                    next_reservation is None
                    or finish_time <= next_reservation
                ):
                    chosen_index = i
                    break

            if chosen_index != -1:
                vehicle = waiting.pop(chosen_index)
                finish_time = time + vehicle["charge"]

                busy_until[charger] = finish_time
                vehicle["started"] = True
                vehicle["end_time"] = finish_time

                wait = time - vehicle["arrival"]
                max_waiting_time = max(max_waiting_time, wait)

        # 5. Jo abhi bhi wait kar rahe hain aur deadline par hain, chale jayenge.
        still_waiting = []
        for vehicle in waiting:
            if vehicle["deadline"] == time:
                vehicles_left += 1
                completed += 1
            else:
                still_waiting.append(vehicle)

        waiting = still_waiting
        time += 1

    print(max_waiting_time, vehicles_left)


if __name__ == "__main__":
    solve()