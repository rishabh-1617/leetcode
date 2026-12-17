class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        """
        # Two Pointers and Sorting
        nums.sort()
        i = 0
        j = len(nums) - 1
        while i < j:
            if -nums[i] == nums[j]:
                return nums[j]
            elif -nums[i] > nums[j]:
                i += 1
            else:
                j -= 1
        return -1
        """
        
        # Hash Set
        seen = set()
        maxi = -1

        for num in nums:
            if -num in seen:
                maxi = max(maxi, abs(num))
            seen.add(num)
        return maxi

        # Brute Force
        """
        n = len(nums)
        maxi = -1

        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] == -(nums[j]) or -(nums[i]) == nums[j]:
                    maxi = max(maxi, abs(nums[i]))
        return maxi
        """