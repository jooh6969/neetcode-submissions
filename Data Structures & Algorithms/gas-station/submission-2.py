class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        start = 0
        total = 0
        tank = 0
        n = len(gas)
        # if tank becomes negative, then every stop before i + 1 isn't going to work
        # if total < 0, we don't have enough fuel to go around to begin with
        for i in range(n):
            gain = gas[i] - cost[i]
            total += gain
            tank += gain
            if tank < 0:
                start = i + 1
                tank = 0
        if total < 0:
            return -1
        return start
                

