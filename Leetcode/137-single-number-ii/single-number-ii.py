class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1

        for num, freq in count.items():
            if freq == 1:
                return num

