# Ms.Z的python学习
# 时间:2023/1/15 18:43

lst=[10,20,30,40]

lst[2]=100
print(lst)

lst[1:3]=[300,400,500,600]
print(lst)

print('----排序------')
lst=[20,40,64,10,65]
print('排序前的列表：',lst,id(lst))
lst.sort()
print('排序后的列表：',lst,id(lst))


#通过指定关键字的参数，将列表中的元素进行降序排序
lst.sort(reverse=True)    #reverse=True 表示降序排序
print(lst)
lst.sort(reverse=False)   #everse=False 表示升序排序
print(lst)


#使用内置函数sorted()对列表对象进行排序，将产生一个新的列表对象,原列表不发生变化

lst=[20,40,10,98,54]
print('原列表',lst)
#开始排序
new_lst=sorted(lst)
print(new_lst)

#指定关键字参数，实现列表元素的降序排序
desc_list=sorted(lst,reverse=True)
print(desc_list)


lst=[i*i for i in range(1,10)]
print(lst)

#列表中的元素的值为2，4，6，8，10
lst2=[i*2 for i in range(1,6)]
print(lst2)


