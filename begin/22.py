# Ms.Z的python学习
# 时间:2023/1/15 12:12

lst=['hello','world',98,'hello']

print(lst.index('hello'))   #如果列表中有相同元素，只返回列表中相同元素的第一个元素的索引
#print(lst.index('dfgs'))    #没有会报错，ValueError: 'dfgs' is not in list
#print(lst.index('hello',1,3))  #ValueError:'hello' is not in list   'world',98

print(lst.index('hello',1,4))

print(lst[2])
print(lst[-3])

#print(lst[10])  #IndexError: list index out of range

lst=[10,20,'python','helo']
print(10 in lst)
print(100 not in lst)



print('----列表元素的遍历-----')
for item in lst:
    print(item)

