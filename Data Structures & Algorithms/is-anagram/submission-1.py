class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s)!= len(t):
            return False
        
        shelfS , shelfT = {},{}
        for i in range(len(s)):
            shelfS [s[i]] = shelfS.get(s[i],0) + 1
            shelfT [t[i]] = shelfT.get(t[i],0) + 1
     
        return  shelfT  == shelfS 
