from collections import deque

class Solution:
    """
    Kahn's algorithm
    O(V + E) time
    O(V + E) space
    """
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        adj_list = [[] for _ in range(numCourses)]
        indeg = [0] * numCourses
        for a, b in prerequisites:
            # must take b before a
            adj_list[b].append(a)
            indeg[a] += 1 # a has an edge going in

        q = deque([u for u in range(numCourses) if indeg[u] == 0])

        toposort = []
        while q:
            u = q.popleft()
            toposort.append(u)

            for v in adj_list[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)

        if len(toposort) != numCourses:
            toposort.clear()
        return toposort

class Solution2:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        """
        DFS Approach (Order by descending finishing times)
        O(V + E) time
        O(V + E) space
        """
        adj_list = [[] for _ in range(numCourses)]
        for a, b in prerequisites:
            # must take b before a
            adj_list[b].append(a)

        toposort = []
        visited = set()
        visiting = set()
        def has_no_cycle(u: int) -> bool:

            visiting.add(u)

            for v in adj_list[u]:
                if v in visiting:
                    return False

                if v in visited:
                    continue
                
                # no toposort in some reachable cycle
                if not has_no_cycle(v):
                    return False

            visiting.remove(u)
            visited.add(u)
            toposort.append(u)
            return True

        for u in range(numCourses):
            if u in visited:
                continue
            
            if not has_no_cycle(u):
                toposort.clear()
                break

        toposort.reverse()
        return toposort
