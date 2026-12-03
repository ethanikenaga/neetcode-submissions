class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i,num in enumerate(nums):
            seen[num] = i
        for num in seen:
            if target - num in seen:
                return [seen[num], seen[target-num]]