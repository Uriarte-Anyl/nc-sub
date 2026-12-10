class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        ms, mt = {}, {}

        if len(s) != len(t):
            return False

        for i in range(len(s)):
            ms[s[i]] = ms.get(s[i], 0) + 1
            mt[t[i]] = mt.get(t[i], 0) + 1

        for i in ms:
            if ms[i] != mt.get(i, 0):
                return False
        return True