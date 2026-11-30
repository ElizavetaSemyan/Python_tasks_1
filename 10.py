class Solution(object):
    def firstUniqChar(self, s):
        symbols = {}
        for ch in s:
            if ch in symbols:
                symbols[ch] += 1
            else:
                symbols[ch] = 1

        for i, ch in enumerate(s):
            if symbols[ch] == 1:
                return i

        return -1
