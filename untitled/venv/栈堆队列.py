class Solution:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []
    def push(self, node):
        self.stack1.append(node)
    def pop(self):
        while self.stack1:  # 当栈1不为空，把元素逐个倒入 stack2
            self.stack2.append(self.stack1.pop())#将栈1的元素弹出并放入栈2
        res = self.stack2.pop()  #将栈2的队首弹出
        while self.stack2:  # 当栈2不为空，把元素逐个倒入 stack1
            self.stack1.append(self.stack2.pop())
        return res