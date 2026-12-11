class CircularQueue:
    def __init__(self,capacity):
        self.n=capacity+1  # 额外保留一个位置
        self.a=[None]*self.n
        self.front=self.rear=0
    def empty(self): return self.front==self.rear
    def full(self): return (self.rear+1)%self.n==self.front
    def push(self,x):
        if self.full(): return False
        self.a[self.rear]=x
        self.rear=(self.rear+1)%self.n  # 循环移动
        return True
    def pop(self):
        if self.empty(): return None
        x=self.a[self.front]
        self.a[self.front]=None
        self.front=(self.front+1)%self.n  # 循环移动
        return x
    def length(self): return (self.rear-self.front)%self.n
q=CircularQueue(3)
for x in [10,20,30]: q.push(x)
print(q.full(),q.length())
print(q.pop())
q.push(40)
while not q.empty(): print(q.pop())
