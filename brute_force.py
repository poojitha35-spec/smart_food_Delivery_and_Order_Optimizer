from itertools import permutations

def brute_force_route(matrix):

    n = len(matrix)

    customers = list(range(1, n))

    best_route = None
    best_distance = float("inf")

    for order in permutations(customers):

        route = (0,) + order + (0,)

        total = 0

        for i in range(len(route)-1):
            total += matrix[route[i]][route[i+1]]
        if total < best_distance:
            best_distance = total
            best_route = route

    return list(best_route), best_distance