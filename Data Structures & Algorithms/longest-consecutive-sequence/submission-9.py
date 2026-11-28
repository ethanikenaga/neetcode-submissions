class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        seen = set(nums)
        maxSequence = 0

        for val in seen:
            if val - 1 not in seen:
                i = 1
                while val + i in seen:
                    i += 1
                maxSequence = max(maxSequence,i)
        return maxSequence