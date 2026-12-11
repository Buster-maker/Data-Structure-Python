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
