class CircularQueue:
    def __init__(self, capacity):
        self.size = capacity + 1  # 保留空位
        self.data = [None] * self.size
        self.front = 0  # 队首
        self.rear = 0  # 下一入队位置
    def is_empty(self):
        return self.front == self.rear  # 判空
    def is_full(self):
        return (self.rear + 1) % self.size == self.front  # 判满
    def enqueue(self, value):
        if self.is_full():
            return False
        self.data[self.rear] = value
        self.rear = (self.rear + 1) % self.size  # 循环后移
        return True
    def dequeue(self):
        if self.is_empty():
            return None
        value = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % self.size  # 循环后移
        return value
queue = CircularQueue(3)
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
print("是否已满：", queue.is_full())
print("出队：", queue.dequeue())
queue.enqueue(40)
print("出队：", queue.dequeue())
print("出队：", queue.dequeue())
print("出队：", queue.dequeue())
