# Ms.Z的python学习
# 时间:2023/1/16 20:11

t=(10,[20,30],9)
print(t)
print(type(t))
print(t[0],type(t[0]),id(t[0]))
print(t[1],type(t[1]),id(t[1]))
print(t[2],type(t[0]),id(t[2]))

#尝试将t[1]改为100
print(id(100))
#t[1]=100   #元组是不允许修改元素的    TypeError: 'tuple' object does not support item assignment

#由于[20,30]列表，而列表是可变序列，所以可以向列中添加元素，而列表的内存地址不变
t[1].append(100)       #向列表中添加元素
print(t,id(t[1]))

#为什么要将元组设计成不可变序列
#在多任务环境下，同时操作对象时不需要加锁，因此，在程序中尽量使用不可变序列

#注意事项：元组中存储的是对象的引用
#如果元组中对象本身不可对象，则不能再引用其他对象
#如果元组中的对象是可变对象，则可变对象的引用不允许改变，但数据可以改变
print('-----------------------')
t=('Python','world',98)
print(t[0])
print(t[1])
print(t[2])
#print(t[3])   #IndexError: tuple index out of range
#遍历元组
for item in t:
    print(item)


#id和type输出的都是最后一个元组的
print(id(item))
print(type(item))

















