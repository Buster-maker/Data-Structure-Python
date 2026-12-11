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
