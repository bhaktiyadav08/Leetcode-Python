class Solution(object):
    def subarraysDivByK(self, nums, k):
        count=0
        d={0:1}
        rem=0
        curr_sum=0
        for i in range (len(nums)):
            curr_sum+=nums[i]
            rem=curr_sum%k
            if rem in d:
                count+=d[rem]
            d[rem]=d.get(rem,0)+1
        return count
        