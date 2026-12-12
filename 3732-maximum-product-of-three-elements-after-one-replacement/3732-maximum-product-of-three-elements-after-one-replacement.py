class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a, b = sorted([abs(x) for x in nums], reverse=True)[:2]
        return a * b * 100000