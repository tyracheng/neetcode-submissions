class Solution:
    def isValid(self, s: str) -> bool:
        if s.count(")") != s.count("(") or s.count("]") != s.count("[") or s.count("}") != s.count("{"):
            return False 

        stack = []
        for char in s:
            if char == "(" or char == "[" or char == "{":
                stack.append(char)
            
            if stack:
                if char == ")":
                    if stack[-1] == "(":
                        stack.pop()
                    else:
                        return False
                elif char == "}":
                    if stack[-1] == "{":
                        stack.pop()
                    else:
                        return False
                elif char == "]":
                    if stack[-1] == "[":
                        stack.pop()
                    else:
                        return False
        
        if stack:
            return False
        return True

            