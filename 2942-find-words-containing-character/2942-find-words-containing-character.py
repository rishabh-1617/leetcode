class Solution:
    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
        ans = []
        for i, w in enumerate(words):
            for ch in w:
                if ch == x:
                    ans.append(i)
                    break
        return ans