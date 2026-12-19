class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        s_stack = []
        t_stack = []

        for char in s:
            if char != "#":
                s_stack.append(char)
            if s_stack and char == "#":
                s_stack.pop()

        for char in t:
            if char != "#":
                t_stack.append(char)
            if t_stack and char == "#":
                t_stack.pop()

        return s_stack == t_stack