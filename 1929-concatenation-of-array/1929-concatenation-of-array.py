class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        """
        res = []
        for i in nums:
            res.append(i)
        
        return nums + res
        """

        """
        res=nums
        res.extend(nums)
        return res
        """

        n = len(nums)
        ans = [0] * (2 * n)
        for i in range(n):
            ans[i] = nums[i]
            ans[i + n] = nums[i]
        return ans