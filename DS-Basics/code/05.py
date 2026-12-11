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
