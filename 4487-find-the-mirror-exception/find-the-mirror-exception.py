class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s=set(nums)
        seen={}
        for x in s:
            if x not in seen:
                seen[x]=1
        for x in seen:        
         original=x    
         n=x
         rev=0
         while n>0:
            digit=n%10
            rev=rev*10+digit
            n=n//10
         if rev not in seen:
            return original
        return -1    

        