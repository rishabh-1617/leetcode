class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        """
        res = [0] * (2 * n)
        for i in range(2*n):
            if i % 2 == 0:
                res[i] = nums[i // 2]
            else:
                res[i] = nums[n + i // 2]
        return res
        """

        # Two Pointers
        r = [0] * (2 * n)
        i = 0
        j = n
        for c in range(0, 2 * n, 2):
            r[c] = nums[i]
            r[c + 1] = nums[j]
            i += 1
            j += 1
        return r