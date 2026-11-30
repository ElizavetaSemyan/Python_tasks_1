class Solution(object):
    def isHappy(self, n):
        def next_num(x):
            summ = 0
            while x > 0:
                d = x % 10
                summ += d * d
                x //= 10
            return summ

        seen = set()
        while n != 1 and n not in seen:
            seen.add(n)
            n = next_num(n)

        return n == 1
