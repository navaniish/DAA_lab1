## Introduction

The Travelling Salesman Problem (TSP) asks for the least-cost route that visits every city exactly once and returns to the starting city. This practical solves TSP with dynamic programming and a bitmask to track which cities have been visited.

## Program

Run `python practical_12/travelling_salesman.py` from the repository root. The example uses a weighted adjacency matrix where rows and columns represent cities. Use `INF` for a missing edge. The function accepts an optional starting city index; it returns the minimum cost and route, or `(inf, [])` when no complete tour exists.

## Complexity

- **Time:** O(V^2 * 2^V)
- **Space:** O(V * 2^V)

Here, V is the number of cities. This dynamic-programming approach is substantially more efficient than checking every possible route, but its exponential complexity still makes it best suited to relatively small problems.

## Conclusion

The dynamic-programming solution finds an optimal travelling-salesman tour by reusing the best costs for partial routes. It returns both the minimum cost and the complete route, including the return to the starting city.
