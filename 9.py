class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        letters = {}
        for ch in s:
            if ch in letters:
                letters[ch] += 1
            else:
                letters[ch] = 1

        for ch in t:
            if ch not in letters:
                return False
            letters[ch] -= 1
            if letters[ch] < 0:
                return False

        return True
