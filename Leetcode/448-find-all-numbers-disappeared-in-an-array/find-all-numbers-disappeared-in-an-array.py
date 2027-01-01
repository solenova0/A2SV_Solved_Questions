class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        for v in nums:
            i = abs(v) - 1
            nums[i] = -(abs(nums[i]))

        return [ i + 1 for i in range(len(nums)) if nums[i] > 0]