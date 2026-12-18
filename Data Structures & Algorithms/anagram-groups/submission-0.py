class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res=defaultdict(list)
        
        for s in strs:
            count=[0]*26

            for ch in s:
                count[ord(ch)-ord("a")]+=1
            print(tuple(count))
            res[tuple(count)].append(s)
        return res.values()