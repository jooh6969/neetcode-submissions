class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = [[] for i in range(n)]
        # for node i, graph[i - 1] contains (neighbour, distance)
        for ui, vi, ti in times:
            graph[ui - 1].append([vi - 1, ti])
        dist = [float('inf')] * n
        dist[k - 1] = 0
        heap = [(0, k - 1)]
        while heap:
            d, node = heapq.heappop(heap)
            if d > dist[node]:
                continue
            for neighbor, cost in graph[node]:
                newDist = d + cost
                if newDist < dist[neighbor]:
                    dist[neighbor] = newDist
                    heapq.heappush(heap, (newDist, neighbor))
        if float('inf') in dist:
            return -1
        else:
            return max(dist)
