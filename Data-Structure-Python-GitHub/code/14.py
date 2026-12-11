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
