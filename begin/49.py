# Ms.Z的python学习
# 时间:2023/1/24 20:54

def fib(n):
    if n==1:
        return 1
    elif n==2:
        return 1
    else:
        return fib(n-1)+fib(n-2)

#斐波那契数列第六位上的数字

print(fib(6))
print('----------')
#输出这个数列的前六位上的数字
for i in range(1,7):
    print(fib(i))