class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:
        #Two Pointers
        res = []
        for num in nums:
            if len(res) < k or res[-k] != num:
                res.append(num)

        return res
        
        # Hash Set
        """
        freq = {}
        res = []
        for num in nums:
            if freq.get(num, 0) < k:
                res.append(num)
                freq[num] = freq.get(num, 0) + 1
        
        return res
        """