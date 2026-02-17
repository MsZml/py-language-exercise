# Ms.Z的python学习
# 时间:2023/1/22 17:30

def calc(a,b):   #a,b称为形式参数，简称形参，形参的位置是在函数的定义处
    c=a+b
    return c

result=calc(10,20)  #10，20称为实际参数的值，简称实参，实参的位置是函数的调用处
print(result)

res=calc(b=10,a=20)   #=左侧的变量的名称称为  关键字参数
print(res)

print('------------------')
def fun(arg1,arg2):
    print('arg1',arg1)
    print('arg2',arg2)
    arg1=100
    arg2.append(10)
    print('arg1',arg1)
    print('arg2',arg2)
    #return #return可以省略不写，因为这个函数没有返回值

n1=11
n2=[22,33,44]
print('n1',n1)
print('n2',n2)
fun(n1,n2)  #将位置传参 ，arg1,arg2,是函数定义处的形参，n1,n2是函数调用处的实参 ，总结，实参名称和形参名称可以不一致

print('n1',n1)
print('n2',n2)

'''在函数调用过程中，进行参数的传递

如果是  不可变对象  ，在函数体的修改不会影响实参的值 arg1的修改为100，不会影响n1的值
如果是  可变对象    ，在函数体的修改会影响到实参的值 arg2的修改，append(10),会影响到n2的值'''















