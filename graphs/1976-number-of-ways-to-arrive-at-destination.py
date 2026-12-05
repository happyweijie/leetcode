import heapq

MOD = 10 ** 9 + 7

class Solution:
    def countPaths(self, n: int, roads: list[list[int]]) -> int:
        """
        Modified Dijkstra's algorithm for path counting

        Time: O(E log V)
        Space: O(V  + E)
        """
        adj = [[] for _ in range(n)]
        for u, v, time in roads:
            adj[u].append((time, v))
            adj[v].append((time, u))

        dist = [float("inf")] * n
        paths = [float("inf")] * n # array for counting paths

        # start from 0
        dist[0] = 0
        paths[0] = 1
        pq = [(dist[0], 0)]

        while pq:
            d, cur = heapq.heappop(pq)
            if d != dist[cur]:
                continue

            if cur == n - 1:
                break

            for time, nei in adj[cur]:
                candidate = d + time

                if candidate < dist[nei]:
                    dist[nei] = candidate
                    heapq.heappush(pq, (candidate, nei)) 
                    paths[nei] = paths[cur]
                elif candidate == dist[nei]:
                    paths[nei] += paths[cur] % MOD

        return paths[n - 1]  % MOD
