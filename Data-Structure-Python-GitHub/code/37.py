class Queue:
    def __init__(self):
        self.a=[]  # 输入栈
        self.b=[]  # 输出栈
    def push(self,x): self.a.append(x)  # 入队
    def pop(self):
        if not self.b:
            while self.a: self.b.append(self.a.pop())  # 逆序转移
        return self.b.pop() if self.b else None  # 出队
    def empty(self): return not self.a and not self.b
q=Queue()
for x in [10,20,30]: q.push(x)
for _ in range(3): print(q.pop())
print(q.empty())
