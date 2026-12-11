# 博士复试数据结构基础｜13组 Python 程序

基于上一条回复的13组程序，按概念、图解、代码、实际运行结果、复杂度组织。图片为依据聊天图解重新绘制的静态示意图，并非聊天界面截图；不包含交互动画。

## 目录

1. 顺序表的插入、删除与查找

2. 单链表的创建、插入与删除

3. 单链表逆置

4. 栈的基本操作

5. 括号匹配

6. 队列基本操作

7. 循环队列

8. 二叉树创建与四种遍历

9. 二叉树高度、节点与叶子统计

10. 哈希表与两数之和

11. 图的 DFS 与 BFS

12. 冒泡排序

13. 二分查找

## 01. 顺序表的插入、删除与查找

**基本概念：** 顺序表使用连续存储单元；Python list 是动态数组（存储对象引用）。按下标访问 O(1)，按值查找、任意位置插入删除 O(n)。

![顺序表的插入、删除与查找](images/01.png)

**图解说明：** 在下标2插入25，先扩展空间，再从右往左移动。删除则从左往右覆盖。

**完整 Python 代码：** [源文件](code/01.py)

```python
def insert(arr, index, value):
    if index < 0 or index > len(arr):
        return False  # 非法下标
    arr.append(None)  # 扩展空间
    for i in range(len(arr)-1, index, -1):
        arr[i] = arr[i-1]  # 向右移动
    arr[index] = value  # 插入
    return True
def delete(arr, index):
    if index < 0 or index >= len(arr):
        return False  # 非法下标
    for i in range(index, len(arr)-1):
        arr[i] = arr[i+1]  # 向左移动
    arr.pop()  # 删除多余元素
    return True
def search(arr, value):
    for i in range(len(arr)):
        if arr[i] == value:
            return i  # 返回下标
    return -1  # 未找到
arr = [10, 20, 30, 40, 50]
insert(arr, 2, 25)
print("插入后：", arr)
delete(arr, 3)
print("删除后：", arr)
print("40的位置：", search(arr, 40))
```

**实际运行结果：**

```text
插入后： [10, 20, 25, 30, 40, 50]
删除后： [10, 20, 25, 40, 50]
40的位置： 3
```

**复杂度：** 插入、删除、查找 O(n)，辅助空间 O(1)（不计动态扩容）。

## 02. 单链表的创建、插入与删除

**基本概念：** 节点包含数据域 val 和指针域 next。链表不要求连续存储；已知前驱时插入和删除 O(1)。

![单链表的创建、插入与删除](images/02.png)

**图解说明：** 先让新节点指向后继，再让前驱指向新节点；删除则跳过目标节点。

**完整 Python 代码：** [源文件](code/02.py)

```python
class Node:
    def __init__(self, val):
        self.val = val  # 数据域
        self.next = None  # 指针域
def insert(node, value):
    new_node = Node(value)  # 创建节点
    new_node.next = node.next  # 连接后继
    node.next = new_node  # 连接新节点
def delete(node):
    if node.next is not None:
        node.next = node.next.next  # 跳过待删除节点
def traverse(head):
    while head is not None:
        print(head.val, end=" -> ")  # 输出节点
        head = head.next  # 后移
    print("None")
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
traverse(head)
insert(head, 15)
traverse(head)
delete(head)
traverse(head)
```

**实际运行结果：**

```text
10 -> 20 -> 30 -> None
10 -> 15 -> 20 -> 30 -> None
10 -> 20 -> 30 -> None
```

**复杂度：** 遍历 O(n)，已知前驱的插入删除 O(1)。

## 03. 单链表逆置

**基本概念：** 力扣206题。使用前驱、当前、后继三个指针。

![单链表逆置](images/03.png)

**图解说明：** 保存后继，反转当前指针，再移动两个指针。

**完整 Python 代码：** [源文件](code/03.py)

```python
class Node:
    def __init__(self, val):
        self.val = val  # 数据域
        self.next = None  # 指针域
def reverse(head):
    prev = None  # 前驱
    curr = head  # 当前节点
    while curr is not None:
        next_node = curr.next  # 保存后继
        curr.next = prev  # 反转指针
        prev = curr  # 前驱后移
        curr = next_node  # 当前节点后移
    return prev  # 新头节点
head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head = reverse(head)
while head is not None:
    print(head.val, end=" -> ")
    head = head.next
print("None")
```

**实际运行结果：**

```text
3 -> 2 -> 1 -> None
```

**复杂度：** 时间 O(n)，辅助空间 O(1)。

## 04. 栈的基本操作

**基本概念：** 栈是后进先出（LIFO）的线性表，只在栈顶插入删除。

![栈的基本操作](images/04.png)

**图解说明：** 30 最后入栈，因此最先出栈。

**完整 Python 代码：** [源文件](code/04.py)

```python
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
```

**实际运行结果：**

```text
栈顶： 30
出栈： 30
出栈： 20
出栈： 10
是否为空： True
```

**复杂度：** 入栈、出栈均摊 O(1)，栈顶访问 O(1)。

## 05. 括号匹配

**基本概念：** 力扣20题。栈用于匹配嵌套结构。

![括号匹配](images/05.png)

**图解说明：** 左括号入栈，右括号与栈顶匹配并出栈。

**完整 Python 代码：** [源文件](code/05.py)

```python
def is_valid(s):
    stack = []  # 创建空栈
    mapping = {')': '(', ']': '[', '}': '{'}  # 括号映射
    for ch in s:
        if ch in "([{":
            stack.append(ch)  # 左括号入栈
        elif ch in mapping:
            if not stack:
                return False  # 无对应左括号
            if stack.pop() != mapping[ch]:
                return False  # 类型不匹配
        else:
            return False  # 非法字符
    return not stack  # 空栈表示匹配
print(is_valid("([])"))
print(is_valid("([)]"))
```

**实际运行结果：**

```text
True
False
```

**复杂度：** 时间 O(n)，空间 O(n)。

## 06. 队列基本操作

**基本概念：** 队列先进先出（FIFO），从队尾插入、从队首删除。

![队列基本操作](images/06.png)

**图解说明：** 10 最先入队，因此最先出队；deque 避免 list.pop(0) 的移动开销。

**完整 Python 代码：** [源文件](code/06.py)

```python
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
```

**实际运行结果：**

```text
队首： 10
出队： 10
出队： 20
出队： 30
```

**复杂度：** 入队、出队 O(1)。

## 07. 循环队列

**基本概念：** 通过取模循环利用存储空间。数组长度 M，保留一个空位；队空 front==rear，队满 (rear+1)%M==front，长度 (rear-front+M)%M。

![循环队列](images/07.png)

**图解说明：** rear 是下一次插入的位置，越过末尾后回到0。

**完整 Python 代码：** [源文件](code/07.py)

```python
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
```

**实际运行结果：**

```text
是否已满： True
出队： 10
出队： 20
出队： 30
出队： 40
```

**复杂度：** 单次入队出队 O(1)，存储空间 O(M)。

## 08. 二叉树创建与四种遍历

**基本概念：** 每个节点最多两个孩子；根为第1层，叶子无孩子。非空二叉树 n0=n2+1，高度 h 时最多 2^h−1 个节点。完全二叉树除最后一层外均满，最后一层从左连续排列。

![二叉树创建与四种遍历](images/08.png)

**图解说明：** 先序根左右、中序左根右、后序左右根、层序使用队列。

**完整 Python 代码：** [源文件](code/08.py)

```python
from collections import deque  # 队列
class TreeNode:
    def __init__(self, val):
        self.val = val  # 数据
        self.left = None  # 左孩子
        self.right = None  # 右孩子
def preorder(root):
    if root is None:
        return
    print(root.val, end=" ")  # 根
    preorder(root.left)  # 左
    preorder(root.right)  # 右
def inorder(root):
    if root is None:
        return
    inorder(root.left)  # 左
    print(root.val, end=" ")  # 根
    inorder(root.right)  # 右
def postorder(root):
    if root is None:
        return
    postorder(root.left)  # 左
    postorder(root.right)  # 右
    print(root.val, end=" ")  # 根
def levelorder(root):
    if root is None:
        return
    queue = deque([root])  # 根入队
    while queue:
        node = queue.popleft()  # 出队
        print(node.val, end=" ")
        if node.left:
            queue.append(node.left)  # 左孩子入队
        if node.right:
            queue.append(node.right)  # 右孩子入队
root = TreeNode("A")
root.left = TreeNode("B")
root.right = TreeNode("C")
root.left.left = TreeNode("D")
root.left.right = TreeNode("E")
root.right.left = TreeNode("F")
root.right.right = TreeNode("G")
print("先序：")
preorder(root)
print("\n中序：")
inorder(root)
print("\n后序：")
postorder(root)
print("\n层序：")
levelorder(root)
```

**实际运行结果：**

```text
先序：
A B D E C F G 
中序：
D B E A F C G 
后序：
D E B F G C A 
层序：
A B C D E F G
```

**复杂度：** 时间均 O(n)，递归辅助空间 O(h)，层序辅助空间 O(w)。

## 09. 二叉树高度、节点与叶子统计

**基本概念：** 三道题都通过递归汇总左右子树结果。

![二叉树高度、节点与叶子统计](images/09.png)

**图解说明：** 高度取最大值加1，节点数求和加1，叶子数只在无孩子时计1。

**完整 Python 代码：** [源文件](code/09.py)

```python
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
def height(root):
    if root is None:
        return 0  # 空树高度
    return max(height(root.left), height(root.right)) + 1  # 较大高度加1
def count_nodes(root):
    if root is None:
        return 0  # 空树节点数
    return count_nodes(root.left) + count_nodes(root.right) + 1  # 加根节点
def count_leaves(root):
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1  # 当前为叶子
    return count_leaves(root.left) + count_leaves(root.right)  # 汇总
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
print("高度：", height(root))
print("节点数量：", count_nodes(root))
print("叶子数量：", count_leaves(root))
```

**实际运行结果：**

```text
高度： 3
节点数量： 5
叶子数量： 3
```

**复杂度：** 时间 O(n)，递归空间 O(h)。

## 10. 哈希表与两数之和

**基本概念：** 散列函数将关键字映射到存储位置，例如 H(key)=key%5。冲突可用拉链法或开放定址法处理。Python dict 是哈希表。

![哈希表与两数之和](images/10.png)

**图解说明：** 先记录数字2的下标0，访问7时查找差值2，返回两个下标。力扣1题。

**完整 Python 代码：** [源文件](code/10.py)

```python
def two_sum(nums, target):
    record = {}  # 哈希表
    for i in range(len(nums)):
        value = target - nums[i]  # 所需差值
        if value in record:
            return [record[value], i]  # 返回下标
        record[nums[i]] = i  # 保存当前数字
    return []  # 无解
nums = [2, 7, 11, 15]
print(two_sum(nums, 9))
```

**实际运行结果：**

```text
[0, 1]
```

**复杂度：** 平均时间 O(n)，空间 O(n)。

## 11. 图的 DFS 与 BFS

**基本概念：** 图 G=(V,E) 由顶点和边构成。邻接矩阵空间 O(V²)，邻接表 O(V+E)。

![图的 DFS 与 BFS](images/11.png)

**图解说明：** DFS 沿路径深入并回溯；BFS 使用队列逐层访问，入队时标记。

**完整 Python 代码：** [源文件](code/11.py)

```python
from collections import deque
def dfs(graph, node, visited):
    visited.add(node)  # 标记已访问
    print(node, end=" ")
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)  # 递归深入
def bfs(graph, start):
    queue = deque([start])  # 起点入队
    visited = {start}  # 标记起点
    while queue:
        node = queue.popleft()  # 出队
        print(node, end=" ")
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)  # 防止重复
                queue.append(neighbor)  # 邻居入队
graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B"],
    "F": ["C"]
}
print("DFS：")
dfs(graph, "A", set())
print("\nBFS：")
bfs(graph, "A")
```

**实际运行结果：**

```text
DFS：
A B D E C F 
BFS：
A B C D E F
```

**复杂度：** 邻接表时间 O(V+E)，空间 O(V)。仅遍历起点可达节点。

## 12. 冒泡排序

**基本概念：** 比较相邻元素，逆序时交换，每轮将最大未排序元素移到末尾。

![冒泡排序](images/12.png)

**图解说明：** 图中展示第一轮的交换及最终有序结果。

**完整 Python 代码：** [源文件](code/12.py)

```python
def bubble_sort(arr):
    n = len(arr)  # 数组长度
    for i in range(n-1):
        swapped = False  # 交换标记
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]  # 交换
                swapped = True
        if not swapped:
            break  # 已有序
    return arr
arr = [5, 3, 8, 2, 1]
print("排序前：", arr)
print("排序后：", bubble_sort(arr))
```

**实际运行结果：**

```text
排序前： [5, 3, 8, 2, 1]
排序后： [1, 2, 3, 5, 8]
```

**复杂度：** 最好 O(n)，平均及最坏 O(n²)，空间 O(1)，稳定。

## 13. 二分查找

**基本概念：** 要求数组有序，每次将查找范围缩小一半。力扣704题。

![二分查找](images/13.png)

**图解说明：** 目标11大于中间值7，因此向右搜索，第二次找到下标5。

**完整 Python 代码：** [源文件](code/13.py)

```python
def binary_search(arr, target):
    left = 0  # 左边界
    right = len(arr) - 1  # 右边界
    while left <= right:
        mid = (left + right) // 2  # 中间下标
        if arr[mid] == target:
            return mid  # 查找成功
        elif arr[mid] < target:
            left = mid + 1  # 向右查找
        else:
            right = mid - 1  # 向左查找
    return -1  # 未找到
arr = [1, 3, 5, 7, 9, 11, 13]
print(binary_search(arr, 11))
```

**实际运行结果：**

```text
5
```

**复杂度：** 时间 O(log n)，空间 O(1)。
