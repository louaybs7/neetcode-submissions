class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        shelfs={}
        shelft={}
        for  ch  in s :
            shelfs[ch] = shelfs.get(ch,0)+1
        for  ch  in t :
            shelft[ch] = shelft.get(ch,0)+1
     
        return  shelft  == shelfs  
