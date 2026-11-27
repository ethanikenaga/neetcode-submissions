class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = defaultdict(int)
        res = []
        for num in nums:
            seen[num] += 1
        while k > 0:
            highestCount = 0
            index = 0
            for val in seen:
                if seen[val] > highestCount:
                    highestCount = max(seen[val], highestCount)
                    index = val
            k -= 1
            res.append(index)
            seen[index] = 0
        return res


        