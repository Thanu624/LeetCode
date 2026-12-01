import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        
        def lower_bound(k: int):

            w = k // math.lcm(a, b)
            x = k // math.lcm(a, c)
            y = k // math.lcm(b, c)
            z = k // math.lcm(a, b, c)

            return k // a + k // b + k // c - w - x - y + z

        
        low = 1
        high = n * min(a, b, c)

        while low < high:

            mid = (low + high) // 2

            count = lower_bound(mid)

            if count < n:
                low = mid + 1
            else:
                high = mid

        return low