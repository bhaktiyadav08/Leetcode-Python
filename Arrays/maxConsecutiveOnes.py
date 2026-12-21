class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        i=0
        j=0
        while j<len(nums):
            if nums[j]==1:
                i=j+1
                j
            curr_len=j-i+1
            max_len=max(curr_len,max_len)
            j+=1