class Solution:

    # Iterative Euclidean algorithm
    def gcd(self, a: int, b: int) -> int:
        while b:
            a, b = b, a % b
        return a

    # Divide before multiplying to keep values small
    def lcm(self, a: int, b: int) -> int:
        return (a // self.gcd(a, b)) * b

    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Common multiples, computed once
        lcm_ab = self.lcm(a, b)
        lcm_bc = self.lcm(b, c)
        lcm_ac = self.lcm(a, c)
        lcm_abc = self.lcm(lcm_ab, c)

        # The answer is guaranteed to lie in [1, 2 * 10^9]
        low, high = 1, 2_000_000_000
        # Find the smallest value having at least n ugly numbers up to it
        while low < high:
            mid = low + (high - low) // 2
            # Inclusion-exclusion count of ugly numbers <= mid
            cnt = (mid // a + mid // b + mid // c
                   - mid // lcm_ab - mid // lcm_bc - mid // lcm_ac
                   + mid // lcm_abc)
            if cnt < n:
                low = mid + 1  # Too few: go right
            else:
                high = mid     # Enough: keep mid, go left
        return low

        """ Brute Force
        x = a * b * c
        res = []
        for i in range(x):

            if i % a == 0 or i % b == 0 or i % c == 0:
                res.append(i)
        
        return res[n]
        """