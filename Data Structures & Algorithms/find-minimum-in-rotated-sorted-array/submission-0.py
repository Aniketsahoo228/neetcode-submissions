class Solution:
    def findMin(self, nums: List[int]) -> int:
        val = nums[0]
        j = 1
        while j < len(nums):
            val = min(val , nums[j])
            j +=1
        return  val    

         