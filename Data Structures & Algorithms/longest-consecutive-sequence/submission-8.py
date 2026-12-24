class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        res = 0
        for i in numset:
            curr_res = 0
            if i - 1 not in numset:
                while i+curr_res in numset:
                    curr_res += 1
                res = max(curr_res,res)

        return res