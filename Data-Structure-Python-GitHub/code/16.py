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
