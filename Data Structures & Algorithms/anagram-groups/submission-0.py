class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        res = defaultdict(list)

        for s in strs:
            ans = ''.join(sorted(s))
            res[ans].append(s)

        return list(res.values())