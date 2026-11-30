class Solution(object):
    def subarraySum(self, nums, k):
        p_counts = {0: 1}
        p_sum = 0
        count = 0

        for num in nums:
            p_sum += num
            target = p_sum - k

            if target in p_counts:
                count += p_counts[target]

            if p_sum in p_counts:
                p_counts[p_sum] += 1
            else:
                p_counts[p_sum] = 1
        return count
