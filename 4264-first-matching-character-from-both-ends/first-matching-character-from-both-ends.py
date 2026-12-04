class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i=0
        n=len(s)
        for i in range(len(s)):
            if s[i]==s[n-i-1]:
                return i          
        return -1           