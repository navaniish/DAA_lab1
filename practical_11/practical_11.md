## Introduction

The Floyd-Warshall algorithm finds the shortest-path distance between every pair of vertices in a weighted graph. It repeatedly considers each vertex as an intermediate point and updates a distance when the path through that vertex is shorter. The graph is represented by an adjacency matrix; `INF` indicates that there is no direct edge.

## Program

Run `python practical_11/floyd_warshall.py` from the repository root. The example uses a directed graph. The algorithm supports negative edge weights, but reports an error if the graph contains a negative-weight cycle.

## Complexity

- **Time:** O(V^3)
- **Space:** O(V^2)

Here, V is the number of vertices.

## Conclusion

Floyd-Warshall computes shortest paths between all pairs of vertices using dynamic programming. It is useful when distances between every pair are needed, especially for dense graphs and small-to-medium vertex counts.
