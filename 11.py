class Solution(object):
    def findDisappearedNumbers(self, nums):
        all_nums = set(range(1, len(nums) + 1))
        return list(all_nums - set(nums))
