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
