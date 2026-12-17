class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res= []
        path = []

        def backtrack(start , total):
            if total == target:
                res.append(path[:])
                return
            
            for j in range(start ,  len(nums)):
                if total + nums[j] > target:
                    break

                path.append(nums[j])
                backtrack(j , total+nums[j])
                path.pop()
        backtrack(0 , 0)
        return res  