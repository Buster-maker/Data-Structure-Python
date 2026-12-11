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
