class Solution:
    def calPoints(self, operations: list[str]) -> int:
        stack = []

        for elem in operations:
            if elem not in "CD+":
                elem = int(elem)
                stack.append(elem)
            else:
                if elem == "C":
                    stack.pop()
                if elem == "D":
                    new = stack[-1] * 2 
                    stack.append(new)
                if elem == "+":
                    new = stack[-1] + stack[-2]
                    stack.append(new)
            
        return sum(stack)