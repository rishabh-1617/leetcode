class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        st = s.split()
        n = len(st)
        res = []
        if k >= n:
            return " ".join(st)
        
        else:
            for i in range(k):
                res.append(st[i])
            
            return " ".join(res)
