class Solution(object):
    def missingNumber(self, nums):
        n = len(nums)
        expected_sum = n * (n + 1) // 2
        real_sum = sum(nums)
        return expected_sum - real_sum
