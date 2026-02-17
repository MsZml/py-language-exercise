# Ms.Z的python学习
# 时间:2023/1/24 12:37

'''
def fac(n):
    if n==1:
        return 1
    else:
        return n*fac(n-1)

print(fac(6))
'''

def fac(n):
    if n==1:
        return 1
    else:
        res=n*fac(n-1)
        return res

print(fac(6))





