class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        n = 0

        while x > 0:
            d = x % 10
            if n > (2**31 - 1 - d) // 10:
                return 0
            n = n * 10 + d
            x = x // 10

        n = n * sign

        return n

       