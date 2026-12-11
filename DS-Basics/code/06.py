from collections import deque  # 双端队列
class Queue:
    def __init__(self):
        self.data = deque()  # 初始化
    def enqueue(self, value):
        self.data.append(value)  # 队尾入队
    def dequeue(self):
        if self.is_empty():
            return None
        return self.data.popleft()  # 队首出队
    def front(self):
        if self.is_empty():
            return None
        return self.data[0]  # 队首元素
    def is_empty(self):
        return len(self.data) == 0  # 判空
queue = Queue()
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
print("队首：", queue.front())
print("出队：", queue.dequeue())
print("出队：", queue.dequeue())
print("出队：", queue.dequeue())
