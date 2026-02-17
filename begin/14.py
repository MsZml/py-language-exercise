# Ms.Z的python学习
# 时间:2023/1/14 9:09

#不管range对象表示的整数序列有多长，所有range对象占用的内存空间都是相同的，只有当用到range对象时，才会计算序列中的相关元素
r=range(10)
print(r)
print(list(r))

r=range(1,10)
print(r)
print(list(r))
print('---------------')
r=range(1,10,2)
print(r)
print(list(r))

#判断指定的整数，在序列中是否存在
print(10 not in r)
print(9 in r)
print(8 in r)








