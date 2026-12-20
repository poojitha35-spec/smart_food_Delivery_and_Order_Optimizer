def dynamic_programming_route(matrix):

    n = len(matrix)

    if n <= 1:
        return [0, 0], 0

    dp = {}
    for customer in range(1, n):

        mask = (1 << 0) | (1 << customer)

        dp[(mask, customer)] = (
            matrix[0][customer], 0
        )
    for mask in range(1 << n):

        if not (mask & 1):
            continue

        for last in range(1, n):

            if (mask & (1 << last)) == 0:
                continue

            if (mask, last) not in dp:
                continue

            current_cost = dp[(mask, last)][0]

            for nxt in range(1, n):

                if mask & (1 << nxt):
                    continue

                new_mask = mask | (1 << nxt)

                new_cost = (
                    current_cost +
                    matrix[last][nxt]
                )

                if (
                    (new_mask, nxt) not in dp
                    or new_cost < dp[(new_mask, nxt)][0]
                ):

                    dp[(new_mask, nxt)] = (
                        new_cost, last
                    )
    full_mask = (1 << n) - 1

    best_cost = float("inf")
    last_customer = None

    for last in range(1, n):

        cost = (
            dp[(full_mask, last)][0] +
            matrix[last][0]
        )

        if cost < best_cost:
            best_cost = cost
            last_customer = last
    route = []
    mask = full_mask
    last = last_customer

    while last != 0:

        route.append(last)

        previous = dp[(mask, last)][1]

        mask = mask ^ (1 << last)

        last = previous

    route = [0] + route[::-1] + [0]

    return route, best_cost