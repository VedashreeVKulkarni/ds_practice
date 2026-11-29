class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        seen=set(nums)
        for x in seen:          
         n=x
         rev=0
         while n>0:
            digit=n%10
            rev=rev*10+digit
            n=n//10
         if rev not in seen:
            return x
        return -1 