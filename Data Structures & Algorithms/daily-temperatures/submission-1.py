class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        result = [0] * n
        stack = []
        stack.append((temperatures[0], 0))
        for i in range(1, n):
            temp = temperatures[i]
            while stack and stack[-1][0] < temp:
                day_added = stack.pop()[1]
                days = i - day_added
                result[day_added] = days
            stack.append((temp, i))
        return result

