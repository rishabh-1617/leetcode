class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:
        freq = {}
        res = []
        for num in nums:
            if freq.get(num, 0) < k:
                res.append(num)
                freq[num] = freq.get(num, 0) + 1
        
        return res
