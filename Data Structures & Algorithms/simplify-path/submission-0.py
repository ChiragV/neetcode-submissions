class Solution:
    def simplifyPath(self, path: str) -> str:
        stack=[]
        curr=[]

        for c in path+"/":
            if c=="/":
                name= "".join(curr)
                if name =="..":
                    if stack:
                        stack.pop()
                elif name!="" and name !=".":
                    stack.append(name)
                curr.clear()                
            else :
                curr.append(c)
            
        return "/"+"/".join(stack)