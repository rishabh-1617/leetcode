class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        seen = {}

        for i in nums:
            seen[i] = seen.get(i, 0) + 1
        
        total = 0
        for num, count in seen.items():
            if count == 1:
                total += num
        return total