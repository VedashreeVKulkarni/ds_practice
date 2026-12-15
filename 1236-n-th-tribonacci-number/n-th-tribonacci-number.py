class Solution:
    def tribonacci(self, n: int) -> int:
        if n<=1:
            return n
        elif n==2:
            return 1
        a,b,c=0,1,1
        ans=1
        for i in range(3,n+1):
            ans=a+b+ans 
            a,b,c=b,c,ans
            
        return ans
            
        