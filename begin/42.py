# Ms.Z的python学习
# 时间:2023/1/22 19:10

def fun(num):
    odd=[]  #存奇数
    even=[]  #存偶数
    for i in num:
        if i%2:
            odd.append(i)
        else:
            even.append(i)
    return odd,even

lst=[10,29,34,23,44,53,55]
print(fun(lst))

'''函数的返回值
（1）如果函数没有返回值【函数执行完毕后，不需要给调用处提供数据】 return 可以省略不写
（2）函数的返回值，如果是1个，直接返回类型
（3）函数的返回值，如果是多个，返回的类型为元组
'''
print('------------------------')
def fun1():
    print('hello')
    #return
fun1()

def fun2():
    return 'hello'

res=fun2()
print(res)

def fun3():
    return 'hello','world'  #将两个返回值放在了一个元组中
print(fun3())
'''函数在定义时，是否需要返回值，视情况而定'''










