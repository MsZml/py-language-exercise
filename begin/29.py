# Ms.Z的python学习
# 时间:2023/1/16 11:45

#不可变序列，可变序列

#可变序列 列表，字典,可以对序列执行增删改的操作，对象地址不发生更改
lst=[10,20,45]
print(id(lst))
lst.append(300)
print(id(lst))
print('----------------------')

#不可变序列 字符串，元组，没有增，删，改的操作
s='hello'
print(id(s))
s=s+'world'
print(id(s))
print(s)









