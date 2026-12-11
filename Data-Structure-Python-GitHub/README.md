# 博士复试数据结构程序题｜Python 43题图解
每题依次提供算法图、原理、独立可运行代码、实际示例输出与复杂度。代码块内部不保留空行。仅使用 Python 3 标准库。复杂度中的空间默认指辅助空间，另有说明的除外。
复习优先级为通用建议，并非具体院校真题统计。
## 目录
1. 单链表逆置
2. 合并有序链表
3. 链表环检测
4. 寻找链表中点
5. 删除倒数第K个节点
6. 二叉树递归遍历
7. 二叉树非递归遍历
8. 二叉树层序遍历
9. 二叉树高度
10. 统计二叉树节点数
11. 统计不同度的节点
12. 交换二叉树左右子树
13. 判断平衡二叉树
14. 判断两棵二叉树相同
15. 最近公共祖先
16. 先序中序重建二叉树
17. 图的深度优先搜索 DFS
18. 图的广度优先搜索 BFS
19. 无向图连通分量
20. Dijkstra 最短路径
21. Floyd 多源最短路径
22. Prim 最小生成树
23. Kruskal 最小生成树
24. 拓扑排序
25. 冒泡排序
26. 简单选择排序
27. 直接插入排序
28. 希尔排序
29. 快速排序
30. 归并排序
31. 堆排序
32. 基数排序
33. 二分查找
34. 二分查找首末位置
35. 二叉排序树增查删
36. 括号匹配
37. 两个栈实现队列
38. 循环队列
39. KMP 字符串匹配
40. 数组第K大元素
41. 无权图最短路径
42. 最大连续子数组和
43. 0-1 背包

# 一、链表

## 01. 单链表逆置

![单链表逆置算法示意图](images/01.svg)

**算法思想：** 保存后继，再反转当前指针，最后返回新头。

**完整代码：**

```python
class ListNode:  # 单链表节点
    def __init__(self, val, next=None):
        self.val = val  # 数据域
        self.next = next  # 指针域
def make_list(values):  # 根据数组创建链表
    head = None
    for x in reversed(values):  # 从后往前连接
        head = ListNode(x, head)
    return head
def show(head):  # 输出链表
    result = []
    while head:
        result.append(head.val)  # 保存当前值
        head = head.next  # 移到下一节点
    print(result)
def reverse(head):
    prev = None  # 已逆置部分的头
    curr = head  # 待处理节点
    while curr:
        nxt = curr.next  # 保存后继
        curr.next = prev  # 反转指针
        prev = curr  # 更新已逆置部分
        curr = nxt  # 继续处理
    return prev  # 新头节点
head = make_list([1,2,3,4])
show(reverse(head))  # 输出逆置结果
```

**实际运行结果：**

```text
[4, 3, 2, 1]
```

**时间 / 空间复杂度：** O(n) / O(1)。


## 02. 合并有序链表

![合并有序链表算法示意图](images/02.svg)

**算法思想：** 每次取两个链表头部较小的节点，接到尾部。

**完整代码：**

```python
class ListNode:  # 单链表节点
    def __init__(self, val, next=None):
        self.val = val  # 数据域
        self.next = next  # 指针域
def make_list(values):  # 根据数组创建链表
    head = None
    for x in reversed(values):  # 从后往前连接
        head = ListNode(x, head)
    return head
def show(head):  # 输出链表
    result = []
    while head:
        result.append(head.val)  # 保存当前值
        head = head.next  # 移到下一节点
    print(result)
def merge(a,b):
    dummy = ListNode(0)  # 虚拟头节点
    tail = dummy  # 合并链表尾部
    while a and b:
        if a.val <= b.val:
            tail.next = a  # 连接较小节点
            a = a.next  # 移动A指针
        else:
            tail.next = b  # 连接B节点
            b = b.next  # 移动B指针
        tail = tail.next  # 更新尾部
    tail.next = a if a else b  # 接上剩余部分
    return dummy.next
show(merge(make_list([1,3,5]),make_list([2,4,6])))
```

**实际运行结果：**

```text
[1, 2, 3, 4, 5, 6]
```

**时间 / 空间复杂度：** O(m+n) / O(1)。


## 03. 链表环检测

![链表环检测算法示意图](images/03.svg)

**算法思想：** 快指针每次两步，慢指针每次一步；有环时必相遇。

**完整代码：**

```python
class ListNode:  # 单链表节点
    def __init__(self, val, next=None):
        self.val = val  # 数据域
        self.next = next  # 指针域
def has_cycle(head):
    slow = fast = head  # 初始化双指针
    while fast and fast.next:
        slow = slow.next  # 慢指针一步
        fast = fast.next.next  # 快指针两步
        if slow is fast:  # 比较节点身份
            return True
    return False  # 到达末尾则无环
head = ListNode(1,ListNode(2,ListNode(3)))
print(has_cycle(head))
head.next.next.next = head.next  # 构造环
print(has_cycle(head))
```

**实际运行结果：**

```text
False
True
```

**时间 / 空间复杂度：** O(n) / O(1)。


## 04. 寻找链表中点

![寻找链表中点算法示意图](images/04.svg)

**算法思想：** 快指针走完时，慢指针到达中点；偶数长度取第二个中点。

**完整代码：**

```python
class ListNode:  # 单链表节点
    def __init__(self, val, next=None):
        self.val = val  # 数据域
        self.next = next  # 指针域
def make_list(values):  # 根据数组创建链表
    head = None
    for x in reversed(values):  # 从后往前连接
        head = ListNode(x, head)
    return head
def show(head):  # 输出链表
    result = []
    while head:
        result.append(head.val)  # 保存当前值
        head = head.next  # 移到下一节点
    print(result)
def middle(head):
    slow = fast = head  # 同时从头出发
    while fast and fast.next:
        slow = slow.next  # 一步
        fast = fast.next.next  # 两步
    return slow  # 中间节点
head = make_list([1,2,3,4,5])
print(middle(head).val)
```

**实际运行结果：**

```text
3
```

**时间 / 空间复杂度：** O(n) / O(1)。


## 05. 删除倒数第K个节点

![删除倒数第K个节点算法示意图](images/05.svg)

**算法思想：** 使用虚拟头，快指针领先K步，慢指针停在待删除节点前。

**完整代码：**

```python
class ListNode:  # 单链表节点
    def __init__(self, val, next=None):
        self.val = val  # 数据域
        self.next = next  # 指针域
def make_list(values):  # 根据数组创建链表
    head = None
    for x in reversed(values):  # 从后往前连接
        head = ListNode(x, head)
    return head
def show(head):  # 输出链表
    result = []
    while head:
        result.append(head.val)  # 保存当前值
        head = head.next  # 移到下一节点
    print(result)
def remove(head,k):
    dummy = ListNode(0,head)  # 处理删除头节点的情况
    slow = fast = dummy
    if k <= 0:
        return head  # 非法K
    for _ in range(k):
        if not fast.next:
            return head  # K超过长度
        fast = fast.next  # 快指针先行
    while fast.next:
        fast = fast.next
        slow = slow.next  # 同步移动
    slow.next = slow.next.next  # 跳过待删除节点
    return dummy.next
show(remove(make_list([1,2,3,4,5]),2))
```

**实际运行结果：**

```text
[1, 2, 3, 5]
```

**时间 / 空间复杂度：** O(n) / O(1)。


# 二、二叉树

## 06. 二叉树递归遍历

![二叉树递归遍历算法示意图](images/06.svg)

**算法思想：** 根节点的访问位置决定先序、中序、后序。

**完整代码：**

```python
class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def preorder(r):
    if r:
        print(r.val,end=' ')  # 先访问根
        preorder(r.left)
        preorder(r.right)
def inorder(r):
    if r:
        inorder(r.left)
        print(r.val,end=' ')  # 中间访问根
        inorder(r.right)
def postorder(r):
    if r:
        postorder(r.left)
        postorder(r.right)
        print(r.val,end=' ')  # 最后访问根
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))  # 创建示例树
for f in (preorder,inorder,postorder):
    f(root)  # 执行遍历
    print()
```

**实际运行结果：**

```text
1 2 4 5 3 6 7 
4 2 5 1 6 3 7 
4 5 2 6 7 3 1
```

**时间 / 空间复杂度：** O(n) / O(h)。


## 07. 二叉树非递归遍历

![二叉树非递归遍历算法示意图](images/07.svg)

**算法思想：** 用栈模拟递归；后序可逆置根右左序列。

**完整代码：**

```python
class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def preorder(r):
    stack = [r] if r else []  # 初始化栈
    out = []
    while stack:
        x = stack.pop()  # 访问栈顶
        out.append(x.val)
        if x.right: stack.append(x.right)  # 先右
        if x.left: stack.append(x.left)  # 后左
    return out
def inorder(r):
    stack, out = [], []
    while r or stack:
        while r:
            stack.append(r)  # 沿左链入栈
            r = r.left
        r = stack.pop()
        out.append(r.val)  # 访问根
        r = r.right  # 转右
    return out
def postorder(r):
    stack = [r] if r else []
    out = []
    while stack:
        x = stack.pop()
        out.append(x.val)
        if x.left: stack.append(x.left)  # 先左
        if x.right: stack.append(x.right)  # 后右
    return out[::-1]  # 逆置根右左
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))  # 创建示例树
print(preorder(root))
print(inorder(root))
print(postorder(root))
```

**实际运行结果：**

```text
[1, 2, 4, 5, 3, 6, 7]
[4, 2, 5, 1, 6, 3, 7]
[4, 5, 2, 6, 7, 3, 1]
```

**时间 / 空间复杂度：** O(n) / O(h)，结果 O(n)。


## 08. 二叉树层序遍历

![二叉树层序遍历算法示意图](images/08.svg)

**算法思想：** 使用队列，出队后将左右孩子依次入队。

**完整代码：**

```python
class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
from collections import deque  # 双端队列
def level_order(r):
    q = deque([r]) if r else deque()
    out = []
    while q:
        x = q.popleft()  # 队首出队
        out.append(x.val)
        if x.left: q.append(x.left)  # 左孩子入队
        if x.right: q.append(x.right)  # 右孩子入队
    return out
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))  # 创建示例树
print(level_order(root))
```

**实际运行结果：**

```text
[1, 2, 3, 4, 5, 6, 7]
```

**时间 / 空间复杂度：** O(n) / O(w)，结果 O(n)。


## 09. 二叉树高度

![二叉树高度算法示意图](images/09.svg)

**算法思想：** 空树高度0，非空树高度为左右子树最大高度加1。

**完整代码：**

```python
class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def depth(r):
    if not r:
        return 0  # 空树
    return 1 + max(depth(r.left),depth(r.right))  # 取较高子树
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))  # 创建示例树
print(depth(root))
```

**实际运行结果：**

```text
3
```

**时间 / 空间复杂度：** O(n) / O(h)。


## 10. 统计二叉树节点数

![统计二叉树节点数算法示意图](images/10.svg)

**算法思想：** 左右子树节点数相加，再加根节点。

**完整代码：**

```python
class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def count(r):
    if not r:
        return 0  # 空树没有节点
    return 1 + count(r.left) + count(r.right)  # 累加子树
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))  # 创建示例树
print(count(root))
```

**实际运行结果：**

```text
7
```

**时间 / 空间复杂度：** O(n) / O(h)。


## 11. 统计不同度的节点

![统计不同度的节点算法示意图](images/11.svg)

**算法思想：** 根据左右孩子是否存在确定节点度数。

**完整代码：**

```python
class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def count_degree(r,k):
    if not r:
        return 0  # 空树
    degree = int(r.left is not None) + int(r.right is not None)  # 孩子数
    return int(degree == k) + count_degree(r.left,k) + count_degree(r.right,k)
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))  # 创建示例树
for k in range(3):
    print(k,count_degree(root,k))  # 输出各度数节点数量
```

**实际运行结果：**

```text
0 4
1 0
2 3
```

**时间 / 空间复杂度：** O(n) / O(h)。


## 12. 交换二叉树左右子树

![交换二叉树左右子树算法示意图](images/12.svg)

**算法思想：** 每个节点交换左右孩子，再递归处理子树。

**完整代码：**

```python
class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def invert(r):
    if r:
        r.left,r.right = r.right,r.left  # 交换孩子
        invert(r.left)  # 递归左子树
        invert(r.right)  # 递归右子树
    return r
def pre(r):
    if r:
        print(r.val,end=' ')
        pre(r.left)
        pre(r.right)
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))  # 创建示例树
pre(root)
print()
pre(invert(root))
```

**实际运行结果：**

```text
1 2 4 5 3 6 7 
1 3 7 6 2 5 4
```

**时间 / 空间复杂度：** O(n) / O(h)。


## 13. 判断平衡二叉树

![判断平衡二叉树算法示意图](images/13.svg)

**算法思想：** 自底向上计算高度，发现不平衡返回-1。

**完整代码：**

```python
class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def height(r):
    if not r: return 0  # 空树
    a,b = height(r.left),height(r.right)  # 左右高度
    if a == -1 or b == -1 or abs(a-b)>1:
        return -1  # 不平衡标记
    return max(a,b)+1
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))  # 创建示例树
print(height(root)!=-1)
root.left.left.left = TreeNode(8)  # 加长左链
root.left.left.left.left = TreeNode(9)
print(height(root)!=-1)
```

**实际运行结果：**

```text
True
False
```

**时间 / 空间复杂度：** O(n) / O(h)。


## 14. 判断两棵二叉树相同

![判断两棵二叉树相同算法示意图](images/14.svg)

**算法思想：** 同时比较节点是否为空、值是否相同及左右子树。

**完整代码：**

```python
class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def same(a,b):
    if not a or not b:
        return a is b  # 同为空才相同
    return a.val==b.val and same(a.left,b.left) and same(a.right,b.right)  # 递归比较
p = TreeNode(1,TreeNode(2))
q = TreeNode(1,TreeNode(2))
print(same(p,q))
q.left.val = 3  # 修改节点值
print(same(p,q))
```

**实际运行结果：**

```text
True
False
```

**时间 / 空间复杂度：** O(n) / O(h)。


## 15. 最近公共祖先

![最近公共祖先算法示意图](images/15.svg)

**算法思想：** 假定两个目标节点存在；左右子树各找到一个目标，则当前根是公共祖先。

**完整代码：**

```python
class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def lca(r,p,q):
    if not r or r is p or r is q:
        return r  # 空或命中目标
    a,b = lca(r.left,p,q),lca(r.right,p,q)  # 两侧搜索
    if a and b: return r  # 两侧均命中
    return a or b  # 返回非空结果
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))  # 创建示例树
print(lca(root,root.left.left,root.left.right).val)
```

**实际运行结果：**

```text
2
```

**时间 / 空间复杂度：** O(n) / O(h)。


## 16. 先序中序重建二叉树

![先序中序重建二叉树算法示意图](images/16.svg)

**算法思想：** 先序首元素是根，中序根位置划分左右子树；节点值唯一。

**完整代码：**

```python
class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def build(pre,ino):
    if not pre: return None  # 空子树
    r = TreeNode(pre[0])  # 先序首元素是根
    k = ino.index(r.val)  # 找根的中序位置
    r.left = build(pre[1:k+1],ino[:k])  # 左子树
    r.right = build(pre[k+1:],ino[k+1:])  # 右子树
    return r
def post(r):
    if r:
        post(r.left)
        post(r.right)
        print(r.val,end=' ')  # 后序验证
root = build([1,2,4,5,3,6,7],[4,2,5,1,6,3,7])
post(root)
```

**实际运行结果：**

```text
4 5 2 6 7 3 1
```

**时间 / 空间复杂度：** 最坏 O(n²) / O(n²)。


# 三、图

## 17. 图的深度优先搜索 DFS

![图的深度优先搜索 DFS算法示意图](images/17.svg)

**算法思想：** 访问一个顶点后递归访问未访问邻居，回溯后继续。

**完整代码：**

```python
graph = {'A':['B','C'], 'B':['A','D','E'], 'C':['A','F'], 'D':['B'], 'E':['B'], 'F':['C']}  # 无向图邻接表
def dfs(g,u,seen):
    seen.add(u)  # 标记访问
    print(u,end=' ')
    for v in g[u]:
        if v not in seen:
            dfs(g,v,seen)  # 深入未访问邻居
dfs(graph,'A',set())
```

**实际运行结果：**

```text
A B D E C F
```

**时间 / 空间复杂度：** O(V+E) / O(V)。


## 18. 图的广度优先搜索 BFS

![图的广度优先搜索 BFS算法示意图](images/18.svg)

**算法思想：** 使用队列逐层访问，入队时标记。

**完整代码：**

```python
graph = {'A':['B','C'], 'B':['A','D','E'], 'C':['A','F'], 'D':['B'], 'E':['B'], 'F':['C']}  # 无向图邻接表
from collections import deque
def bfs(g,start):
    q = deque([start])  # 起点入队
    seen = {start}
    while q:
        u = q.popleft()  # 队首出队
        print(u,end=' ')
        for v in g[u]:
            if v not in seen:
                seen.add(v)  # 入队时标记
                q.append(v)
bfs(graph,'A')
```

**实际运行结果：**

```text
A B C D E F
```

**时间 / 空间复杂度：** O(V+E) / O(V)。


## 19. 无向图连通分量

![无向图连通分量算法示意图](images/19.svg)

**算法思想：** 每次从未访问顶点发起DFS，计数加1。

**完整代码：**

```python
def components(g):
    seen = set()
    def dfs(u):
        seen.add(u)  # 标记当前顶点
        for v in g[u]:
            if v not in seen: dfs(v)
    count = 0
    for u in g:
        if u not in seen:
            dfs(u)  # 访问一个完整分量
            count += 1
    return count
graph = {'A':['B'],'B':['A','C'],'C':['B'],'D':['E'],'E':['D'],'F':[]}
print(components(graph))
```

**实际运行结果：**

```text
3
```

**时间 / 空间复杂度：** O(V+E) / O(V)。


## 20. Dijkstra 最短路径

![Dijkstra 最短路径算法示意图](images/20.svg)

**算法思想：** 非负权图；选择未确定且距离最小的顶点，执行松弛。

**完整代码：**

```python
INF = float('inf')  # 无边
graph = [[0,4,1,INF],[4,0,2,1],[1,2,0,5],[INF,1,5,0]]  # 带权邻接矩阵
def dijkstra(g,start):
    n = len(g)
    dist = [float('inf')]*n  # 暂定距离
    seen = [False]*n
    dist[start] = 0
    for _ in range(n):
        u = -1
        for v in range(n):
            if not seen[v] and (u == -1 or dist[v]<dist[u]):
                u = v  # 选择距离最小顶点
        if u == -1 or dist[u] == float('inf'): break  # 不可达
        seen[u] = True
        for v in range(n):
            if not seen[v]:
                dist[v] = min(dist[v],dist[u]+g[u][v])  # 松弛
    return dist
print(dijkstra(graph,0))
```

**实际运行结果：**

```text
[0, 3, 1, 4]
```

**时间 / 空间复杂度：** O(V²) / O(V)。


## 21. Floyd 多源最短路径

![Floyd 多源最短路径算法示意图](images/21.svg)

**算法思想：** 枚举允许经过的中间顶点k，更新任意起终点距离；无负权环。

**完整代码：**

```python
INF = float('inf')  # 无边
graph = [[0,4,1,INF],[4,0,2,1],[1,2,0,5],[INF,1,5,0]]  # 带权邻接矩阵
def floyd(g):
    d = [row[:] for row in g]  # 复制矩阵
    n = len(d)
    for k in range(n):  # 中间点必须在外层
        for i in range(n):
            for j in range(n):
                d[i][j] = min(d[i][j],d[i][k]+d[k][j])  # 松弛
    return d
for row in floyd(graph): print(row)
```

**实际运行结果：**

```text
[0, 3, 1, 4]
[3, 0, 2, 1]
[1, 2, 0, 3]
[4, 1, 3, 0]
```

**时间 / 空间复杂度：** O(V³) / O(V²)。


## 22. Prim 最小生成树

![Prim 最小生成树算法示意图](images/22.svg)

**算法思想：** 每次选取连接当前树与外部顶点的最小权边。

**完整代码：**

```python
INF = float('inf')  # 无边
graph = [[0,4,1,INF],[4,0,2,1],[1,2,0,5],[INF,1,5,0]]  # 带权邻接矩阵
def prim(g):
    n = len(g)
    if not n: return 0
    d = [float('inf')]*n  # 到树的最小边权
    seen = [False]*n
    d[0] = 0
    total = 0
    for _ in range(n):
        u = -1
        for v in range(n):
            if not seen[v] and (u == -1 or d[v]<d[u]): u = v
        if u == -1 or d[u] == float('inf'): return None  # 不连通
        seen[u] = True
        total += d[u]  # 累加边权
        for v in range(n):
            if not seen[v]: d[v] = min(d[v],g[u][v])  # 更新边权
    return total
print(prim(graph))
```

**实际运行结果：**

```text
4
```

**时间 / 空间复杂度：** O(V²) / O(V)。


## 23. Kruskal 最小生成树

![Kruskal 最小生成树算法示意图](images/23.svg)

**算法思想：** 按权重排序，用并查集拒绝形成环的边。

**完整代码：**

```python
def kruskal(n,edges):
    parent = list(range(n))  # 每个顶点初始独立
    size = [1]*n
    def find(x):
        if parent[x] != x: parent[x] = find(parent[x])  # 路径压缩
        return parent[x]
    total = 0
    chosen = []
    for u,v,w in sorted(edges,key=lambda e:e[2]):  # 按边权排序
        a,b = find(u),find(v)
        if a != b:
            if size[a]<size[b]: a,b = b,a
            parent[b] = a  # 按大小合并
            size[a] += size[b]
            total += w
            chosen.append((u,v,w))
    return (chosen,total) if len(chosen)==max(0,n-1) else None
edges = [(0,1,4),(0,2,1),(1,2,2),(1,3,1),(2,3,5)]
print(kruskal(4,edges))
```

**实际运行结果：**

```text
([(0, 2, 1), (1, 3, 1), (1, 2, 2)], 4)
```

**时间 / 空间复杂度：** O(E log E)（连通图） / O(V+E)。


## 24. 拓扑排序

![拓扑排序算法示意图](images/24.svg)

**算法思想：** 不断取出入度0的顶点，并降低其后继入度。

**完整代码：**

```python
from collections import deque
def topo(g):
    indeg = {u:0 for u in g}  # 初始入度
    for u in g:
        for v in g[u]: indeg[v] += 1  # 统计入度
    q = deque(u for u in g if indeg[u]==0)
    out = []
    while q:
        u = q.popleft()
        out.append(u)
        for v in g[u]:
            indeg[v] -= 1  # 删除对应边
            if indeg[v]==0: q.append(v)
    return out if len(out)==len(g) else None  # 有环则失败
graph = {'A':['B','C'],'B':['D'],'C':['D'],'D':['E'],'E':[]}
print(topo(graph))
```

**实际运行结果：**

```text
['A', 'B', 'C', 'D', 'E']
```

**时间 / 空间复杂度：** O(V+E) / O(V)。


# 四、排序

## 25. 冒泡排序

![冒泡排序算法示意图](images/25.svg)

**算法思想：** 相邻元素逆序则交换，每轮最大值移到末尾。

**完整代码：**

```python
def bubble(a):
    for i in range(len(a)-1):
        changed = False  # 记录是否交换
        for j in range(len(a)-1-i):
            if a[j]>a[j+1]:
                a[j],a[j+1] = a[j+1],a[j]  # 交换相邻逆序元素
                changed = True
        if not changed: break  # 已有序
    return a
arr = [6, 3, 8, 2, 7, 1, 5]  # 待排序数组
print(bubble(arr))
```

**实际运行结果：**

```text
[1, 2, 3, 5, 6, 7, 8]
```

**时间 / 空间复杂度：** 平均 O(n²) / O(1)；稳定。


## 26. 简单选择排序

![简单选择排序算法示意图](images/26.svg)

**算法思想：** 每轮选择未排序部分最小元素，交换到首位。

**完整代码：**

```python
def selection(a):
    for i in range(len(a)-1):
        k = i  # 最小元素下标
        for j in range(i+1,len(a)):
            if a[j]<a[k]: k = j  # 更新最小值
        a[i],a[k] = a[k],a[i]  # 交换
    return a
arr = [6, 3, 8, 2, 7, 1, 5]  # 待排序数组
print(selection(arr))
```

**实际运行结果：**

```text
[1, 2, 3, 5, 6, 7, 8]
```

**时间 / 空间复杂度：** O(n²) / O(1)；不稳定。


## 27. 直接插入排序

![直接插入排序算法示意图](images/27.svg)

**算法思想：** 将待排序元素插入前方有序区间。

**完整代码：**

```python
def insertion(a):
    for i in range(1,len(a)):
        x = a[i]  # 待插入元素
        j = i-1
        while j>=0 and a[j]>x:
            a[j+1] = a[j]  # 大元素后移
            j -= 1
        a[j+1] = x  # 插入
    return a
arr = [6, 3, 8, 2, 7, 1, 5]  # 待排序数组
print(insertion(arr))
```

**实际运行结果：**

```text
[1, 2, 3, 5, 6, 7, 8]
```

**时间 / 空间复杂度：** 平均 O(n²) / O(1)；稳定。


## 28. 希尔排序

![希尔排序算法示意图](images/28.svg)

**算法思想：** 按间隔分组插入排序，逐步缩小间隔。

**完整代码：**

```python
def shell(a):
    gap = len(a)//2  # 初始增量
    while gap:
        for i in range(gap,len(a)):
            x,j = a[i],i
            while j>=gap and a[j-gap]>x:
                a[j] = a[j-gap]  # 同组元素后移
                j -= gap
            a[j] = x
        gap //= 2  # 缩小增量
    return a
arr = [6, 3, 8, 2, 7, 1, 5]  # 待排序数组
print(shell(arr))
```

**实际运行结果：**

```text
[1, 2, 3, 5, 6, 7, 8]
```

**时间 / 空间复杂度：** 折半增量最坏 O(n²) / O(1)；不稳定。


## 29. 快速排序

![快速排序算法示意图](images/29.svg)

**算法思想：** 选择枢轴，通过双指针划分，再递归排序两侧。

**完整代码：**

```python
def quick(a,l,r):
    if l>=r: return  # 递归终止
    i,j,pivot = l,r,a[l]  # 双指针及枢轴
    while i<j:
        while i<j and a[j]>=pivot: j -= 1  # 右找小值
        a[i] = a[j]
        while i<j and a[i]<=pivot: i += 1  # 左找大值
        a[j] = a[i]
    a[i] = pivot  # 枢轴归位
    quick(a,l,i-1)  # 排序左侧
    quick(a,i+1,r)  # 排序右侧
arr = [6, 3, 8, 2, 7, 1, 5]  # 待排序数组
quick(arr,0,len(arr)-1)
print(arr)
```

**实际运行结果：**

```text
[1, 2, 3, 5, 6, 7, 8]
```

**时间 / 空间复杂度：** 平均 O(n log n) / O(log n)；最坏 O(n²) / O(n)；不稳定。


## 30. 归并排序

![归并排序算法示意图](images/30.svg)

**算法思想：** 递归拆分，使用双指针合并两个有序数组。

**完整代码：**

```python
def merge(a,b):
    i=j=0
    out=[]
    while i<len(a) and j<len(b):
        if a[i]<=b[j]:
            out.append(a[i])  # 取左侧较小值
            i+=1
        else:
            out.append(b[j])
            j+=1
    return out+a[i:]+b[j:]  # 接上剩余元素
def merge_sort(a):
    if len(a)<=1: return a  # 递归终止
    m=len(a)//2
    return merge(merge_sort(a[:m]),merge_sort(a[m:]))  # 分治合并
print(merge_sort([8,3,5,1]))
```

**实际运行结果：**

```text
[1, 3, 5, 8]
```

**时间 / 空间复杂度：** O(n log n) / O(n)；稳定。


## 31. 堆排序

![堆排序算法示意图](images/31.svg)

**算法思想：** 自底向上建立大根堆，再反复交换堆顶与末尾并下沉。

**完整代码：**

```python
def sift(a,n,i):
    while True:
        k=i
        l,r=2*i+1,2*i+2  # 左右孩子下标
        if l<n and a[l]>a[k]: k=l
        if r<n and a[r]>a[k]: k=r
        if k==i: break  # 堆性质满足
        a[i],a[k]=a[k],a[i]
        i=k  # 继续下沉
def heap_sort(a):
    n=len(a)
    for i in range(n//2-1,-1,-1): sift(a,n,i)  # 建堆
    for i in range(n-1,0,-1):
        a[0],a[i]=a[i],a[0]  # 最大值归位
        sift(a,i,0)  # 调整剩余堆
    return a
arr = [6, 3, 8, 2, 7, 1, 5]  # 待排序数组
print(heap_sort(arr))
```

**实际运行结果：**

```text
[1, 2, 3, 5, 6, 7, 8]
```

**时间 / 空间复杂度：** 最坏 O(n log n) / O(1)；不稳定。


## 32. 基数排序

![基数排序算法示意图](images/32.svg)

**算法思想：** 非负整数从个位开始稳定分桶，再处理更高位。

**完整代码：**

```python
def radix(a):
    if not a: return a
    exp=1  # 当前位权
    m=max(a)
    while m//exp>0:
        buckets=[[] for _ in range(10)]  # 十个桶
        for x in a: buckets[x//exp%10].append(x)  # 稳定分桶
        a=[x for b in buckets for x in b]  # 顺序收集
        exp*=10  # 处理下一位
    return a
print(radix([170,45,75,90,802,24,2,66]))
```

**实际运行结果：**

```text
[2, 24, 45, 66, 75, 90, 170, 802]
```

**时间 / 空间复杂度：** O(d(n+r)) / O(n+r)；稳定。


# 五、查找

## 33. 二分查找

![二分查找算法示意图](images/33.svg)

**算法思想：** 升序数组中，每次比较中间元素并排除一半。

**完整代码：**

```python
def binary(a,x):
    l,r=0,len(a)-1  # 闭区间
    while l<=r:
        m=(l+r)//2  # 中点
        if a[m]==x: return m
        if a[m]<x: l=m+1  # 搜索右半部分
        else: r=m-1  # 搜索左半部分
    return -1  # 未找到
print(binary([1,3,5,7,9,11,13],9))
```

**实际运行结果：**

```text
4
```

**时间 / 空间复杂度：** O(log n) / O(1)。


## 34. 二分查找首末位置

![二分查找首末位置算法示意图](images/34.svg)

**算法思想：** 命中后继续向左或向右寻找边界。

**完整代码：**

```python
def boundary(a,x,first):
    l,r=0,len(a)-1
    ans=-1
    while l<=r:
        m=(l+r)//2
        if a[m]==x:
            ans=m  # 保存命中位置
            if first: r=m-1  # 向左找首位置
            else: l=m+1  # 向右找末位置
        elif a[m]<x: l=m+1
        else: r=m-1
    return ans
a=[1,2,2,2,3,4]
print(boundary(a,2,True),boundary(a,2,False))
```

**实际运行结果：**

```text
1 3
```

**时间 / 空间复杂度：** O(log n) / O(1)。


## 35. 二叉排序树增查删

![二叉排序树增查删算法示意图](images/35.svg)

**算法思想：** 左小右大；删除双孩子节点时用右子树最小值替换。

**完整代码：**

```python
class TreeNode:  # 二叉树节点
    def __init__(self, val, left=None, right=None):
        self.val = val  # 节点值
        self.left = left  # 左孩子
        self.right = right  # 右孩子
def insert(r,x):
    if not r: return TreeNode(x)  # 创建节点
    if x<r.val: r.left=insert(r.left,x)
    elif x>r.val: r.right=insert(r.right,x)
    return r
def search(r,x):
    if not r: return False
    if r.val==x: return True
    return search(r.left if x<r.val else r.right,x)  # 按大小搜索
def delete(r,x):
    if not r: return None
    if x<r.val: r.left=delete(r.left,x)
    elif x>r.val: r.right=delete(r.right,x)
    else:
        if not r.left: return r.right  # 无左孩子
        if not r.right: return r.left  # 无右孩子
        s=r.right
        while s.left: s=s.left  # 找中序后继
        r.val=s.val
        r.right=delete(r.right,s.val)  # 删除后继
    return r
def inorder(r):
    if r:
        inorder(r.left)
        print(r.val,end=' ')
        inorder(r.right)
root=None
for x in [50,30,70,20,40,60,80]: root=insert(root,x)
print(search(root,40),search(root,100))
root=delete(root,50)
inorder(root)
```

**实际运行结果：**

```text
True False
20 30 40 60 70 80
```

**时间 / 空间复杂度：** O(h) / O(h)（单次递归操作）。


# 六、栈、队列与字符串

## 36. 括号匹配

![括号匹配算法示意图](images/36.svg)

**算法思想：** 左括号入栈，右括号与栈顶匹配。

**完整代码：**

```python
def valid(s):
    stack=[]  # 左括号栈
    pairs={')':'(',']':'[','}':'{'}
    for ch in s:
        if ch in '([{': stack.append(ch)  # 左括号入栈
        elif ch in pairs:
            if not stack or stack.pop()!=pairs[ch]: return False  # 匹配失败
        else: return False  # 非法字符
    return not stack  # 栈空表示匹配成功
print(valid('([]{})'))
print(valid('([)]'))
```

**实际运行结果：**

```text
True
False
```

**时间 / 空间复杂度：** O(n) / O(n)。


## 37. 两个栈实现队列

![两个栈实现队列算法示意图](images/37.svg)

**算法思想：** 输入栈负责入队，输出栈为空时将输入栈全部逆序转入。

**完整代码：**

```python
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
```

**实际运行结果：**

```text
10
20
30
True
```

**时间 / 空间复杂度：** 均摊 O(1) 每次操作 / O(n)。


## 38. 循环队列

![循环队列算法示意图](images/38.svg)

**算法思想：** 保留一个空位，通过取模使下标循环。

**完整代码：**

```python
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
```

**实际运行结果：**

```text
True 3
10
20
30
40
```

**时间 / 空间复杂度：** 每次操作 O(1) / O(C)。


## 39. KMP 字符串匹配

![KMP 字符串匹配算法示意图](images/39.svg)

**算法思想：** 构造LPS数组，失配时回退模式串指针而不回退主串。

**完整代码：**

```python
def lps_array(p):
    lps=[0]*len(p)
    j=0  # 当前匹配前缀长度
    for i in range(1,len(p)):
        while j>0 and p[i]!=p[j]: j=lps[j-1]  # 回退前缀
        if p[i]==p[j]: j+=1
        lps[i]=j
    return lps
def kmp(t,p):
    if not p: return 0
    lps=lps_array(p)
    j=0
    for i,ch in enumerate(t):
        while j>0 and ch!=p[j]: j=lps[j-1]  # 仅回退模式串
        if ch==p[j]: j+=1
        if j==len(p): return i-j+1  # 匹配起点
    return -1
print(lps_array('ABABAC'))
print(kmp('ABABABAC','ABABAC'))
```

**实际运行结果：**

```text
[0, 0, 1, 2, 3, 0]
2
```

**时间 / 空间复杂度：** O(n+m) / O(m)。


# 七、综合算法

## 40. 数组第K大元素

![数组第K大元素算法示意图](images/40.svg)

**算法思想：** 保留K个最大的元素，使用小根堆淘汰最小值。

**完整代码：**

```python
import heapq
def kth(a,k):
    if not 1<=k<=len(a): return None
    h=[]  # 小根堆
    for x in a:
        heapq.heappush(h,x)  # 加入元素
        if len(h)>k: heapq.heappop(h)  # 淘汰最小值
    return h[0]  # 第K大
print(kth([3,2,1,5,6,4],2))
```

**实际运行结果：**

```text
5
```

**时间 / 空间复杂度：** O(n log(k+1)) / O(k)。


## 41. 无权图最短路径

![无权图最短路径算法示意图](images/41.svg)

**算法思想：** BFS逐层扩展并记录前驱，找到终点后逆向恢复路径。

**完整代码：**

```python
from collections import deque
def shortest(g,start,end):
    q=deque([start])
    parent={start:None}  # 前驱也用于标记访问
    while q:
        u=q.popleft()
        if u==end:
            path=[]
            while u is not None:
                path.append(u)
                u=parent[u]  # 逆向恢复路径
            path.reverse()
            return len(path)-1,path
        for v in g[u]:
            if v not in parent:
                parent[v]=u  # 记录前驱
                q.append(v)
    return -1,[]
g={'A':['B','C'],'B':['A','D'],'C':['A','E'],'D':['B','F'],'E':['C','F'],'F':['D','E']}
print(shortest(g,'A','F'))
```

**实际运行结果：**

```text
(3, ['A', 'B', 'D', 'F'])
```

**时间 / 空间复杂度：** O(V+E) / O(V)。


## 42. 最大连续子数组和

![最大连续子数组和算法示意图](images/42.svg)

**算法思想：** 当前位置选择重新开始或接上前一段，维护全局最大值。

**完整代码：**

```python
def max_subarray(a):
    if not a: return 0  # 本例空数组返回0
    curr=best=a[0]
    for i in range(1,len(a)):
        x=a[i]  # 当前元素
        curr=max(x,curr+x)  # 重新开始或延续
        best=max(best,curr)  # 全局最优
    return best
print(max_subarray([-2,1,-3,4,-1,2,1,-5,4]))
```

**实际运行结果：**

```text
6
```

**时间 / 空间复杂度：** O(n) / O(1)。


## 43. 0-1 背包

![0-1 背包算法示意图](images/43.svg)

**算法思想：** 容量倒序更新，保证每个物品最多使用一次。

**完整代码：**

```python
def knapsack(weights,values,C):
    dp=[0]*(C+1)  # 各容量最优价值
    for w,v in zip(weights,values):
        for j in range(C,w-1,-1):  # 倒序遍历容量
            dp[j]=max(dp[j],dp[j-w]+v)  # 不选或选择
    return dp[C]
print(knapsack([1,3,4],[15,20,30],4))
```

**实际运行结果：**

```text
35
```

**时间 / 空间复杂度：** O(nC) / O(C)。
