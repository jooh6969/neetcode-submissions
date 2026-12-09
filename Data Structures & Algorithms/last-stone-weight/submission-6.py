class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-x for x in stones]
        heapq.heapify(heap)
        while len(heap) >= 2:
            first = -heapq.heappop(heap)
            second = -heapq.heappop(heap)
            if first == second:
                continue
            else:
                diff = first - second
                heapq.heappush(heap, -diff)
        if not heap:
            return 0
        else:
            return -heapq.heappop(heap)