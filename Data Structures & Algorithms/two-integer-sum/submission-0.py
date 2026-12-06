class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       shelf={} # val->index

       for i , num in enumerate(nums):
        diff = target - num
        if diff in shelf:
            return [shelf[diff],i]
                
        shelf[num]=i
        
