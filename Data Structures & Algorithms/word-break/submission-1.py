class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        shortest = min(map(len, wordDict))
        longest = max(map(len, wordDict))
        seen = set(wordDict)
        memo = {}
        #dp(start, end) returns if it's possible to segment s[start:end] into words in dict
        def dp(start, end):
            length = end - start
            if length < shortest:
                return False
            if (start, end) not in memo:
                substr = s[start:end]
                if substr in seen:
                    memo[(start, end)] = True
                else:
                    ans = False
                    for i in range(shortest + start, end):
                        ans = dp(start, i) and dp(i, end)
                        if ans:
                            break
                    memo[(start, end)] = ans
            return memo[(start, end)]
        return dp(0, n)
