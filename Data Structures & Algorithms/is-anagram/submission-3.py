class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map=defaultdict(int)
        for char in s:
            map[char]+=1
        
        for char in t:
            if map[char]==0:
                return False

            map[char]-=1

            if map[char]==0:
                del map[char]

        return len(map)==0 
        