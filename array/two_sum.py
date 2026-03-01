# somando cada numero no array com ponteiros ate sair o valor do target, apenas uma soma 

class Solution(object):
    def twoSum(self, nums, target):
        l, r = 0, 1

        while l < len(nums)-1:  
            while r < len(nums):
                if l == r:
                    r += 1
                elif nums[l] + nums[r] != target:
                    r += 1
                else:
                    return l,r
            r = 0
            l += 1 
    
res = Solution()
nums = [2,5,5,11]
target = 10
result = res.twoSum(nums, target)
print(result)