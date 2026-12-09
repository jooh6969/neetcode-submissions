class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        tmp = [-x for x in nums]
        heapq.heapify(tmp)
        for i in range(k):
            val = -heapq.heappop(tmp)
        return val