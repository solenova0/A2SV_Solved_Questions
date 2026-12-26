class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        freq = Counter(nums)
        summ = 0
        for v in nums:
            if freq[v] == 1:
                summ += v
        return summ