class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maximum = max(piles)
        minimum = 1
        while minimum < maximum:
            rate = (minimum + maximum) // 2
            time = 0
            for pile in piles:
                time += math.ceil(pile / rate)
            if time <= h:
                maximum = rate
            else:
                minimum = rate + 1
        return minimum