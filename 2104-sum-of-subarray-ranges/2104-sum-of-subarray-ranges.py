class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        l=0
        ans=0
        for l in range(len(nums)):
            r=l
            maxi=float("-inf")
            mini=float("inf")
            while r<len(nums):
             maxi=max(maxi,nums[r])
             mini=min(mini,nums[r])
             dif=maxi-mini
             ans+=dif
             r+=1
        return ans