class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        
        i = j = s = 0
        mx = 0
        n = len(nums)
        seen = set()

        while j < n:
            while nums[j] in seen:
                seen.remove(nums[i])
                s -= nums[i]
                i += 1
            seen.add(nums[j])
            s += nums[j]

            if j - i + 1 < k:
                j += 1

            else:
                mx = max(s, mx)
                seen.remove(nums[i])
                s -= nums[i]
                i += 1
                j += 1
        
        return mx
        """
        mx = 0
        n = len(nums)

        for i in range(n - k + 1):
            sub = nums[i:i+k]
            if len(set(sub)) == k:
                mx = max(mx, sum(sub))
        return mx
        """