class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countchar_s={}
        countchar_t={}
        for ch in s:
            countchar_s[ch]=countchar_s.get(ch,0)+1
        for ch in t:
            countchar_t[ch]=countchar_t.get(ch,0)+1
        
        if countchar_s==countchar_t:
            return True
        else:
            return False

        