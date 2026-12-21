class Solution(object):
    def findMaxLength(self, nums):
        d={0:-1}
        max_len=0
        curr_sum=0
        for i in range(len(nums)):
            if nums[i]==1:
               curr_sum+=nums[i]
            else:
                curr_sum+=(-1)
            if curr_sum in d:
              max_len=max(max_len,i-d[curr_sum])
            else:
             d[curr_sum]=i
        return max_len
            


        


        