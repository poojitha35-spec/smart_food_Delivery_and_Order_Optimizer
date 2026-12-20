def distance_squared(p1, p2):

    return (
        (p1[0]-p2[0])**2 +
        (p1[1]-p2[1])**2
    )


def closest_pair(points):

    points = sorted(
        points,
        key=lambda p: p[1][0]
    )

    def solve(points):

        if len(points) <= 3:

            best = (None, None, float("inf"))

            for i in range(len(points)):
                for j in range(i+1, len(points)):

                    d = distance_squared(
                        points[i][1],
                        points[j][1]
                    )

                    if d < best[2]:
                        best = (points[i], points[j], d)

            return best

        mid = len(points)//2

        left = points[:mid]
        right = points[mid:]

        left_best = solve(left)
        right_best = solve(right)

        if left_best[2] < right_best[2]:
            best = left_best
        else:
            best = right_best

        middle_x = points[mid][1][0]

        strip = [
            p for p in points
            if (p[1][0]-middle_x)**2 < best[2]
        ]

        strip.sort(key=lambda p: p[1][1])

        for i in range(len(strip)):

            j = i+1

            while j < len(strip):

                dy = strip[j][1][1]-strip[i][1][1]

                if dy**2 >= best[2]:
                    break

                d = distance_squared(
                    strip[i][1],
                    strip[j][1]
                )

                if d < best[2]:
                    best = (strip[i], strip[j], d)

                j += 1

        return best

    if len(points) < 2:
        return None, None, 0

    first, second, d = solve(points)

    return first, second, d**0.5