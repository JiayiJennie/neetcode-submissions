class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        self.stack = []  # only numbers

        for t in tokens:  
            if t == "+":
                temp = int(self.stack[-2]) + int(self.stack[-1])
                self.stack.pop()
                self.stack.pop()
                self.stack.append(temp)
            elif t == "-":
                temp = int(self.stack[-2]) - int(self.stack[-1])
                self.stack.pop()
                self.stack.pop()
                self.stack.append(temp)
            elif t == "*":
                temp = int(self.stack[-2]) * int(self.stack[-1])
                self.stack.pop()
                self.stack.pop()
                self.stack.append(temp)
            elif t == "/":
                temp = int(int(self.stack[-2]) / int(self.stack[-1]))
                self.stack.pop()
                self.stack.pop()
                self.stack.append(temp)
            else:
                self.stack.append(t)
            # print(self.stack)

        return int(self.stack.pop())
