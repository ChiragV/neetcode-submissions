class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map=defaultdict(int)
        for char in s:
            print(char)
            map[char]+=1
    
        for ch1 in t:
            if map[ch1]==0:
                return False
            map[ch1]-=1

            if map[ch1]==0:
                del map[ch1]
        return len(map)==0
       
        return len(map)==0


        
        