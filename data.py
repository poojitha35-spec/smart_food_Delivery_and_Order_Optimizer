LOCATIONS = {
    "Restaurant": (0, 0),
    "Customer A": (2, 3),
    "Customer B": (5, 4),
    "Customer C": (6, 1),
    "Customer D": (1, 6)
}

def distance(p1, p2):
    x1, y1 = p1
    x2, y2 = p2

    return ((x2-x1)**2 + (y2-y1)**2)**0.5

def build_distance_matrix(locations):

    names = list(locations.keys())
    matrix = []

    for name1 in names:
        row = []

        for name2 in names:
            d = distance(
                locations[name1],
                locations[name2]
            )
            row.append(d)

        matrix.append(row)

    return names, matrix