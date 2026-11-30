class Solution(object):
    def topKFrequent(self, nums, k):
        counts = {}

        for num in nums:
            if num in counts:
                counts[num] += 1
            else:
                counts[num] = 1

        pairs = []
        for num in counts:
            pairs.append([counts[num], num])
        pairs.sort(reverse=True)

        res = []
        for i in range(k):
            res.append(pairs[i][1])

        return res
