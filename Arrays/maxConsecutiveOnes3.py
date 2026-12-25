class Solution(object):
    def longestOnes(self, nums, k):
        max_cnt=0
        i=0
        j=0
        zeros=0
        while j<len(nums):
            if nums[j]==0:
                zeros+=1
            while zeros>k:
                if nums[i]==0:
                 zeros-=1
                i+=1
            max_cnt=max(max_cnt,j-i+1)
            j+=1
        return max_cnt
            
            
        