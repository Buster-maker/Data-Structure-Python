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
