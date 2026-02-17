# Ms.Z的python学习
# 时间:2023/1/15 11:13

#列表的特点：
# 列表元素按顺序有序排序
# 索引映射唯一一个数据
# 列表可以存储重复数据
# 任意数据类型混存
# 根据动态分配和回收内存
'''
a=10 #变量存储的是一个对象的引用
lst=['hello','world',98]
print(id(lst))
print(type(lst))
print(lst)
'''

#创建列表的第一种方式，使用[]
lst=['hello','world',98]
#创建列表的第二种方式，使用内置函数list()
lst2=list(['hello','world',98])

print(lst)
print(lst[0],lst[-3])