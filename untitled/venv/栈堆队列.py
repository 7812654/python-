class Solution:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []
    def push(self, node):
        self.stack1.append(node)  #先将元素压入栈1
        if len(self.stack2) == 0 or self.stack2[-1] > node: #当辅助栈长度为0（即为空栈）或新压入的元素小于栈顶元素时
            self.stack2.append(node)
        else:
            self.stack2.append(self.stack2[-1])#将栈中最小值重复压入，保证辅助栈的状态与栈1一致
    def pop(self):
        self.stack1.pop()
        self.stack2.pop()
    def top(self):
        return self.stack1[-1] #top需要的是栈顶元素，不返回辅助栈的原因是，辅助栈记录的是最小值，栈1才是真正的数据栈
    def min(self):
        return self.stack2[-1]#需要最小值时就可返回辅助栈
