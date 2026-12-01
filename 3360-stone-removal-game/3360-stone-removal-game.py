class Solution:
    def canAliceWin(self, n: int) -> bool:
        c = 10
        while n >= c:
            n -= c
            c -= 1
        return c % 2 == 1