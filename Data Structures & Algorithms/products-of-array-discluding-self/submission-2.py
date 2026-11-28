class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        product = 1
        numCounter = 0
        for num in nums:
            if num == 0:
                numCounter +=1
            else:
                product *= num
        if numCounter > 1:
            return [0] * len(nums)
        elif numCounter == 1:
            for val in nums:
                if val != 0:
                    res.append(0)
                else:
                    res.append(product)
        else:
            for val in nums:
                res.append(product//val)
        return res
        