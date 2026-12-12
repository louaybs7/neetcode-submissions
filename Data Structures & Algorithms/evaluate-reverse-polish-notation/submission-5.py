class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        operators = {"+", "-", "*", "/"}
        for i in tokens:
            if i in operators:
                 r=stack.pop()
                 l=stack.pop()
                 match i :
                    case "+":
                        stack.append(l+r)
                    case "-":
                        stack.append(l-r)
                    case "*":
                        stack.append(l*r)
                    case "/":
                        stack.append(int(l/r))
            
            else:
                stack.append(int(i))
        return stack[0]
                
        