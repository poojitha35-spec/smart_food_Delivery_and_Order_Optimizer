def greedy_route(matrix):

    n = len(matrix)

    current = 0

    unvisited = set(range(1, n))

    route = [0]

    total_distance = 0

    while unvisited:

        next_customer = min(
            unvisited,
            key=lambda x: matrix[current][x]
        )

        total_distance += matrix[current][next_customer]

        route.append(next_customer)

        unvisited.remove(next_customer)

        current = next_customer


    total_distance += matrix[current][0]

    route.append(0)

    return route, total_distance