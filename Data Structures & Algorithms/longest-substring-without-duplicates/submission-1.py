class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, res = 0, 0
        temp = 0
        seen = set()
        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
                temp -= 1
            else:
                seen.add(s[r])
                temp += 1
                res = max(res, temp)
        return res
        