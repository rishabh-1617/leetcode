class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        """
        i = 0
        j = len(nums) - 1
        while i <= j:
            if 
        """
        n = len(nums)
        maxi = -1

        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] == -(nums[j]) or -(nums[i]) == nums[j]:
                    maxi = max(maxi, abs(nums[i]))
        return maxi