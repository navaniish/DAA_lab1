from math import inf


def travelling_salesman(graph, start=0):
    """Find the minimum tour cost and route, or return (inf, []) if none exists."""
    num_cities = len(graph)
    if num_cities == 0 or any(len(row) != num_cities for row in graph):
        raise ValueError("The graph must be a non-empty square matrix.")
    if not 0 <= start < num_cities:
        raise ValueError("The starting city must be a valid city index.")
    if any(
        weight != weight or weight == -inf
        for row in graph
        for weight in row
    ):
        raise ValueError("Edge weights must not be NaN or negative infinity.")

    if num_cities == 1:
        return 0, [start, start]

    # Each state stores the cheapest path from start through a subset of cities
    # that ends at a particular city.
    cities = [city for city in range(num_cities) if city != start]
    start_bit = 1 << start
    costs = {}
    parents = {}

    for city in cities:
        edge_cost = graph[start][city]
        if edge_cost != inf:
            mask = start_bit | (1 << city)
            costs[(mask, city)] = edge_cost
            parents[(mask, city)] = start

    for mask in range(1 << num_cities):
        if not mask & start_bit:
            continue
        for last in cities:
            state = (mask, last)
            if state not in costs:
                continue
            for next_city in cities:
                next_bit = 1 << next_city
                if mask & next_bit or graph[last][next_city] == inf:
                    continue
                next_mask = mask | next_bit
                next_state = (next_mask, next_city)
                candidate = costs[state] + graph[last][next_city]
                if candidate < costs.get(next_state, inf):
                    costs[next_state] = candidate
                    parents[next_state] = last

    full_mask = (1 << num_cities) - 1
    best_cost = inf
    last_city = None
    for city in cities:
        path_cost = costs.get((full_mask, city), inf)
        return_cost = graph[city][start]
        if path_cost != inf and return_cost != inf:
            tour_cost = path_cost + return_cost
            if tour_cost < best_cost:
                best_cost = tour_cost
                last_city = city

    if last_city is None:
        return inf, []

    route = [last_city]
    mask = full_mask
    while route[-1] != start:
        city = route[-1]
        previous_city = parents[(mask, city)]
        mask ^= 1 << city
        route.append(previous_city)
    route.reverse()
    route.append(start)
    return best_cost, route


if __name__ == "__main__":
    # INF represents a missing edge. Rows and columns correspond to cities.
    graph = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0],
    ]

    total_cost, route = travelling_salesman(graph)
    if route:
        print("Minimum tour:", " -> ".join(map(str, route)))
        print("Minimum tour cost:", total_cost)
    else:
        print("No tour visits every city and returns to the start.")

    print("\nTime Complexity: O(V^2 * 2^V)")
    print("Space Complexity: O(V * 2^V)")
