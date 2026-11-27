class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for str in strs:
            temp = "".join(sorted(str))
            res[temp].append(str)
        return list(res.values())