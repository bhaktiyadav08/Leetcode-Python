class Solution(object):
    def maxPower(self, s):
        i=1
        cnt=1
        max_cnt=1
        while i<len(s):
            if s[i-1]==s[i]:
                cnt+=1
                max_cnt=max(max_cnt,cnt)
            else:
                cnt=1
            i+=1
        return max_cnt
