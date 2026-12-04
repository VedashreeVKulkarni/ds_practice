class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i=0
        n=len(s)
        mini=float("inf")
        for i in range(len(s)):
            if s[i]==s[n-i-1]:
                curr=i
                mini=min(mini,curr) 
        if mini== float("inf"):
            return -1          
        return mini           