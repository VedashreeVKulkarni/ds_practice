class Solution:
    def resultingString(self, s: str) -> str:
        stack=[]
        for x in s: 
            while stack:
                if (abs(ord(x) - ord(stack[-1])) ==1 or abs(ord(x) - ord(stack[-1])) ==25):
                  stack.pop()
                  break
                else:
                    stack.append(x)
                    break  
            else:        
              stack.append(x)   
        return "".join(stack)        
    
        