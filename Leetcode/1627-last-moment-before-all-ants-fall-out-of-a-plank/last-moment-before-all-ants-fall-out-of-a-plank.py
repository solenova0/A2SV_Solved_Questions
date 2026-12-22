class Solution:
    def getLastMoment(self, n: int, left: list[int], right: list[int]) -> int:
        last = 0

        for p in left:
            last = max(last, p)

        for p in right:
            last = max(last, n - p)

        return last