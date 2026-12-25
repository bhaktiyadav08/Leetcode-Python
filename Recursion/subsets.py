nums=[1,2,3]
def subsets(nums):
    ans=[]
    def solve(start_idx,curr):
      ans.append(list(curr))
      for i in range(start_idx,len(nums)):
         curr.append(nums[i])
         solve(i+1,curr)
         curr.pop()
    solve(0,[])
    return ans        
print(subsets(nums))