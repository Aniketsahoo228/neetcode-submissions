class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        path = []

        def backtrack(i, total):
            if total == target:
                res.append(path[:])          # save a COPY
                return
            if i == len(nums) or total > target:
                return                       # dead end

            path.append(nums[i])             # choose: take nums[i]
            backtrack(i, total + nums[i])    # explore: same i, number can be reused

            path.pop()                       # un-choose
            backtrack(i + 1, total)          # explore: skip nums[i]

        backtrack(0, 0)
        return res