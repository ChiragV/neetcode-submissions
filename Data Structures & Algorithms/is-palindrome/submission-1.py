class Solution:
    def isPalindrome(self, s: str) -> bool:
        def isAlphaNum(s: str) -> bool:
            return ord('a') <= ord(s) <= ord('z') or ord('0') <= ord(s) <= ord('9')
        s = s.lower()
        i = 0
        j = len(s) - 1
      
        if not isAlphaNum(s[i]):
            i += 1
        if not isAlphaNum(s[j]):
            j -= 1
       
        while i <= j:
            if not isAlphaNum(s[i]):
                i += 1
                continue
            if not isAlphaNum(s[j]):
                j -= 1
                continue
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1

        return True
    