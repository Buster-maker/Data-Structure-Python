class Stack:
    def __init__(self):
        self.data = []  # 初始化空栈
    def push(self, value):
        self.data.append(value)  # 入栈
    def pop(self):
        if self.is_empty():
            return None  # 空栈
        return self.data.pop()  # 出栈
    def top(self):
        if self.is_empty():
            return None
        return self.data[-1]  # 栈顶
    def is_empty(self):
        return len(self.data) == 0  # 判空
stack = Stack()
stack.push(10)
stack.push(20)
stack.push(30)
print("栈顶：", stack.top())
print("出栈：", stack.pop())
print("出栈：", stack.pop())
print("出栈：", stack.pop())
print("是否为空：", stack.is_empty())
