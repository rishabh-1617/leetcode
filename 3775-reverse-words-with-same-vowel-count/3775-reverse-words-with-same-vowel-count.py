class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split(" ")
        n = len(words)
        target = self.countVowels(words[0])

        for i in range(1, n):
            if self.countVowels(words[i]) != target: # Different count, keep word
                continue
            words[i] = words[i][::-1]
        return " ".join(words)

    def countVowels(self, w):
        r = 0
        for c in w:
            if self.isVowel(c):
                r += 1
        return r
    
    def isVowel(self, c):
        return c == "a" or c == "e" or c == "i" or c == "o" or c == "u"