class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return []
        seen = set()
        for num in nums:
            seen.add(num)
        maxSequence = 1
        temp = 1
        for val in seen:
            if val+1 in seen:
                temp += 1
                maxSequence = max(maxSequence,temp)
            else:
                temp = 1
        return maxSequence            

        