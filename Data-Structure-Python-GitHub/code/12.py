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
