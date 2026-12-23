class Solution:
    def appealSum(self, s: str) -> int:

        last = {}
        curr = 0
        res = 0

        for i, c in enumerate(s):
            curr += i - last.get(c, -1)
            res += curr
            last[c] = i
        
        return res