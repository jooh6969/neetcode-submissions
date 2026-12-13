class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        n = len(intervals)
        intervals.sort()
        ans = []
        ans.append(intervals[0])
        for i in range(1, n):
            firstS, firstE = ans[-1]
            secondS, secondE = intervals[i]
            
            if firstE >= secondS:
                ans[-1] = [firstS, max(firstE, secondE)]
            else:
                ans.append(intervals[i])
        return ans
