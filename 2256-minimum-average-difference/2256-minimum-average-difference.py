class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        mini=float("inf")
        curr=0
        prefix=0
        total=sum(nums)
        for i in range(len(nums)):
            prefix+=nums[i]
            left_avg=prefix//(i+1)
            if i==n-1:
                right_avg=0
            else:
                right_avg = (total - prefix) // (n-i-1)    
            curr_avg=abs(left_avg-right_avg)
            if curr_avg<mini:
              curr=i
              mini=curr_avg
        return curr        
        