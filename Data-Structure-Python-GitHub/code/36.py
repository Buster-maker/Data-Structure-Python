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
