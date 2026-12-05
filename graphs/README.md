# Graphs

## Data Structures
- Adjacency List
- Adjacency Matrix
- Edge List
- Grid/Matrix
    - Implicit graph where each cell is a vertice
    - Use coordinates to navigate to neighbors depending on constraint (where you can move)
    - Can be both directed/undirected

## Common Problems

### Cycle Detection

#### Undirected Graphs

- Run BFS/DFS from some source vertice `src` and maintain a parent and visited array.
    - For a vertice, `u`, if we encounter neighbor `v` which is visited but `parent[u] != v`, there is a cycle.
    - Because, `v` is already visited, there is a path from the `src` to `v`.
    - Cycle exists: `src,..., u, v,...src`
    - **Time Complexity**: O(V+E)
    - **Space Complexity**: O(V)
    - Example Question: [Leetcode Forum](https://leetcode.com/discuss/post/1408271/5-cycle-in-an-undirected-graph-by-baba_r-n1d8/)
- If given an edge list, use the Union Find Disjoint Sets data structure.
    - For each edge, check if the two vertices, `u` and `v` are in the same disjoint set.
    -  If yes, `u` and `v` can already reach each other, adding the edge will result in a cycle.
    - Otherwise, union `u` and `v` so that `u` and `v` are in the same disjoint set.
    - **Time Complexity**: O(E), time to iterate over all edges
    - **Space Complexity**: O(V), size of Union Find
    - Example Question: [684 Redundant Connection](https://leetcode.com/problems/redundant-connection/)

#### Directed Graphs
- Run BFS (Kahn's Algorithm) and track the size of the resulting toposort arry (no need to store the array itself)
    - Size of toposort must equal number of vertices, otherwise there is a cycle.
    - Kahn's algorithm omits vertices with cycles from the toposort array.
    - **Time Complexity**: O(V+E)
    - **Space Complexity**: O(V)
    - Example Question: [210 Course Schedule II](https://leetcode.com/problems/course-schedule-ii/)

