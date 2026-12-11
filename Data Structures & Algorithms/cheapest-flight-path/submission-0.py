class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        # dist[a][b] is the current cost to node b with a steps
        dist = [[float('inf')] * n for _ in range(k + 2)]
        dist[0][src] = 0
        graph = [[] for i in range(n)]
        for from_i, to_i, price in flights:
            graph[from_i].append([to_i, price])
        # each heap entry is (currDist, currNode, currSteps)
        heap = [(0, src, 0)]
        while heap:
            currDist, currNode, currSteps = heapq.heappop(heap)
            if currSteps >= k + 1:
                continue
            if currDist > dist[currSteps][currNode]:
                continue
            for neighbor, cost in graph[currNode]:
                newDist = cost + currDist
                if newDist < dist[currSteps + 1][neighbor]:
                    dist[currSteps + 1][neighbor] = newDist
                    heapq.heappush(heap, (newDist, neighbor, currSteps + 1))
        minCost = float('inf')
        for i in range(k + 2):
            minCost = min(minCost, dist[i][dst])
        if minCost == float('inf'):
            return -1
        else:
            return minCost