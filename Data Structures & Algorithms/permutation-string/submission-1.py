class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l,r = 0, len(s1)
        perm = sorted(s1)
        while r <= len(s2):
            temp = sorted(s2[l:r])
            if temp == perm:
                return True
            l += 1
            r += 1
        return False

        