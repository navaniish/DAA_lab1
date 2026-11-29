from math import inf


def floyd_warshall(graph):
    """Return shortest distances between every pair of vertices."""
    num_vertices = len(graph)
    if num_vertices == 0 or any(len(row) != num_vertices for row in graph):
        raise ValueError("The graph must be a non-empty square matrix.")
    if any(
        weight != weight or weight == -inf
        for row in graph
        for weight in row
    ):
        raise ValueError("Edge weights must not be NaN or negative infinity.")

    distances = [row[:] for row in graph]
    for vertex in range(num_vertices):
        distances[vertex][vertex] = min(distances[vertex][vertex], 0)

    for intermediate in range(num_vertices):
        for start in range(num_vertices):
            for end in range(num_vertices):
                distance_through_intermediate = (
                    distances[start][intermediate]
                    + distances[intermediate][end]
                )
                if distance_through_intermediate < distances[start][end]:
                    distances[start][end] = distance_through_intermediate

    if any(distances[vertex][vertex] < 0 for vertex in range(num_vertices)):
        raise ValueError("The graph contains a negative-weight cycle.")

    return distances


def print_distance_matrix(distances):
    """Print a distance matrix, using INF for unreachable vertices."""
    for row in distances:
        print(" ".join("INF" if distance == inf else str(distance) for distance in row))


if __name__ == "__main__":
    # INF represents the absence of a direct edge.
    graph = [
        [0, 5, inf, 10],
        [inf, 0, 3, inf],
        [inf, inf, 0, 1],
        [inf, inf, inf, 0],
    ]

    print("Shortest distance matrix:")
    print_distance_matrix(floyd_warshall(graph))

    print("\nTime Complexity: O(V^3)")
    print("Space Complexity: O(V^2)")
