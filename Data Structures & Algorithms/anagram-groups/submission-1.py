class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict1=defaultdict(list) #key with a default value-empty list
        
        for s in strs:
            list_count=[0]*26
            for ch in s:
                list_count[ord(ch)-ord("a")]+=1
            dict1[tuple(list_count)].append(s)
        return list(dict1.values())

















        res=defaultdict(list)
        
        for s in strs:
            count=[0]*26

            for ch in s:
                count[ord(ch)-ord("a")]+=1
            print(tuple(count))
            res[tuple(count)].append(s)
        return res.values()