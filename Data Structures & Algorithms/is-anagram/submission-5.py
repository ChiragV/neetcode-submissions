class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map=defaultdict(int)
        for ch in s:
            map[ch]+=1
        
        for ch1 in t:
            if(map[ch1]==0):
                return False
            else:
                map[ch1]=map[ch1]-1
                if(map[ch1]==0):
                    del(map[ch1])
        return len(map)==0


        
        