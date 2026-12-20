class Solution:
    def sortVowels(self, s: str) -> str:
        vowels = []
        st = list(s)

        for i in st:
            if i in "AEIOUaeiou":
                vowels.append(i)
            
        if vowels == []:
            return s
        
        vowels.sort()
        count = 0

        for j in range(len(s)):
            if st[j] in "AEIOUaeiou":
                st[j] = vowels[count]
                count += 1
        
        return "".join(st)
        