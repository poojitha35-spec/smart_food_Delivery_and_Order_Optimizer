from data import LOCATIONS, build_distance_matrix

from brute_force import brute_force_route
from divide_conquer import closest_pair
from dynamic_programming import dynamic_programming_route
from greedy import greedy_route


def show_route(route, names):

    return " -> ".join(
        names[i] for i in route
    )


def main():

    names, matrix = build_distance_matrix(LOCATIONS)

    print("\n===================================")
    print(" SMART FOOD DELIVERY OPTIMIZER")
    print("===================================")

    print("\nCustomer Locations:")

    for name, point in LOCATIONS.items():
        print(name, ":", point)

    while True:

        print("\n1. Brute Force")
        print("2. Divide and Conquer")
        print("3. Dynamic Programming")
        print("4. Greedy Algorithm")
        print("5. Compare All Algorithms")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            route, cost = brute_force_route(matrix)

            print("\nBrute Force Result")

            print("Route:", show_route(route, names))

            print("Distance:", round(cost, 2))

        elif choice == "2":

            points = [
                (name, LOCATIONS[name])
                for name in names
                if name != "Restaurant"
            ]

            first, second, d = closest_pair(points)

            print("\nDivide and Conquer Result")

            print("Closest Customers:", first[0], "and", second[0])

            print("Distance:", round(d, 2))

        elif choice == "3":

            route, cost = dynamic_programming_route(matrix)

            print("\nDynamic Programming Result")

            print("Route:", show_route(route, names))

            print("Distance:", round(cost, 2))

        elif choice == "4":

            route, cost = greedy_route(matrix)

            print("\nGreedy Algorithm Result")

            print("Route:", show_route(route, names))

            print("Distance:", round(cost, 2))

        elif choice == "5":

            b_route, b_cost = brute_force_route(matrix)

            d_route, d_cost = dynamic_programming_route(matrix)

            g_route, g_cost = greedy_route(matrix)

            print("\n====== ALGORITHM COMPARISON ======")

            print("Brute Force:", round(b_cost, 2))

            print("Dynamic Programming:", round(d_cost, 2))

            print("Greedy:", round(g_cost, 2))

            print("\nBrute Force Route:")
            print(show_route(b_route, names))

            print("\nDynamic Programming Route:")
            print(show_route(d_route, names))

            print("\nGreedy Route:")
            print(show_route(g_route, names))

            points = [
                (name, LOCATIONS[name])
                for name in names
                if name != "Restaurant"
            ]

            first, second, d = closest_pair(points)

            print("\nClosest Customers:")
            print(first[0], "and", second[0])

            print("Distance:", round(d, 2))

        elif choice == "0":

            print("\nThank you!")

            break

        else:

            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()