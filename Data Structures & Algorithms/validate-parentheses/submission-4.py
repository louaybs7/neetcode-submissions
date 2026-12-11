class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        hashmap={")":"(","]":"[","}":"{"}
        for i in s:
            if i in hashmap:
                if not stack or stack.pop()!=hashmap[i]:
                    return False
                
            else:
                stack.append(i)
        return not stack
            

             

        