class Solution(object):
    def intersection(self, nums1, nums2):
        seen = set(nums1)
        res = []
        for num in nums2:
            if num in seen:
                res.append(num)
                seen.remove(num)
        return res
