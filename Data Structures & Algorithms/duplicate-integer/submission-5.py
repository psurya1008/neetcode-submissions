class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicate = set()
        for i in nums:
            duplicate.add(i)
        
        if(len(nums)>len(duplicate)):
            return True
        return False
