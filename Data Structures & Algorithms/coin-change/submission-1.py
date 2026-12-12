class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        #dp(i) returns the minimum number of coins to make up amount dollars
        memo = [-1] * (amount + 1)
        def dp(amount):
            if amount == 0:
                return 0
            ways = float('inf')
            if memo[amount] == -1:
                for coin in coins:
                    if coin > amount:
                        continue
                    ways = min(ways, 1 + dp(amount - coin))
                memo[amount] = ways
            return memo[amount]
        if dp(amount) == float('inf'):
            return -1
        else:
            return dp(amount)