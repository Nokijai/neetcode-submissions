class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ans = {}
        for i , num in enumerate(nums):
            if num not in ans:
                ans[target - num] = i
            else:
                return [min(i , ans[num]) , max(i , ans[num])]
        return []