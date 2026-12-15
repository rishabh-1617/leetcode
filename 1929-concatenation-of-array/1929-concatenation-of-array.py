class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        
        res = []
        for i in nums:
            res.append(i)
        
        return nums + res