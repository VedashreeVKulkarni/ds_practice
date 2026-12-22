class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count={}
        ans=0
        for ch in s:
            if ch not in count:
                count[ch]=1
            else:
                count[ch]+=1
        count = dict(sorted(count.items(), key=lambda x: x[1]))
        d=len(count)-k
        if d<=0:
            return 0
        for values in count.values():
            if d>0:
                ans+=values
                d-=1    
        return ans    


        