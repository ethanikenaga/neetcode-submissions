class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r, res = 0, 0, 0
        seen = defaultdict(int)
        seen[s[r]] += 1
        while r < len(s):
            if (r-l+1) - max(seen.values()) <= k:
                #valid window
                res = max(res, r - l + 1)
                r += 1
                if r < len(s):
                     seen[s[r]] += 1
            else:
                seen[s[l]] -= 1
                l += 1
        return res

                

