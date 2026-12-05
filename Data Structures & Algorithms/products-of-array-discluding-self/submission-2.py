class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pdt = 1
        flag = False
        count = 0
        for num in nums:
            if num == 0:
                flag = True
                count += 1
                continue
            pdt *= num
        ans = []
        if count >= 2:
            return [0] * len(nums)
        for num in nums:
            if not flag:
                ans.append(pdt // num)
            else:
                if num == 0:
                    ans.append(pdt)
                else:
                    ans.append(0)
        return ans


            
        