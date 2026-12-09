class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        prioPoints = []
        for point in points:
            prio = math.sqrt(point[0] ** 2 + point[1] ** 2)
            prioPoints.append((prio, point))
        heapq.heapify(prioPoints)
        ans = []
        for i in range(k):
            point = heapq.heappop(prioPoints)[1]
            ans.append(point)
        return ans