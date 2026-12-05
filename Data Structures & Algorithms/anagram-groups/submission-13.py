class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if not strs:
            return []
        ans = [[strs[0]]]
        dicts = {}
        position = 0
        count = [0] * 26
        for c in strs[0]:
            count[ord(c) - ord("a")] += 1
        key = tuple(count)
        dicts[key] = position
        position += 1
        for i in range(1, len(strs)):
            curr_str = strs[i]
            count = [0] * 26
            for c in curr_str:
                count[ord(c) - ord("a")] += 1
            key = tuple(count)
            if key not in dicts:
                dicts[key] = position
                position += 1
                ans.append([])
            ans[dicts[key]].append(curr_str)
        return ans
        

