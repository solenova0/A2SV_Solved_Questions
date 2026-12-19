class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        res = 0 
        for v in nums:
            res ^= v
        return res