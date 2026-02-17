# Ms.Z的python学习
# 时间:2023/1/17 21:28

#交集
s1={10,20,30,40}
s2={20,30,40,50,60}
print(s1.intersection(s2))
print(s1 & s2)   #intersection()与 & 等价，交集操作

print(s1)
print(s2)


print('--------------')
#并集操作
print(s1.union(s2))
print(s1 | s2)   #union与 | 等价
print(s1)
print(s2)

print('---------------')
#差集操作
print(s1.difference(s2))
print(s1-s2)

print(s1)
print(s2)
print('------------------')
#对称差集
print(s1.symmetric_difference(s2))
print(s1^s2)


print('-----列表生成式-------')
#列表生成式
lst=[ i*i for i in range(10)]
print(lst)

#集合生成式   无序
s={ i*i for i in range(10)}
print(s)








