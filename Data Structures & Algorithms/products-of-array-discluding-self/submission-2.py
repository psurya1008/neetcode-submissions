class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        prefix = [0]*n
        suffix = [0]*n
        res = [0]*n
        prefix[0] = 1
        suffix[len(nums)-1] = 1
        for i in range(1,n):
            prefix[i] = nums[i-1]*prefix[i-1]
            suffix[len(nums)-i-1] = suffix[len(nums)-i]*nums[len(nums)-i]
    
        for i in range(n):
            res[i] = prefix[i]*suffix[i]
        return res