# Ms.Z的python学习
# 时间:2023/1/15 17:18

#
lst=[10,20,30,40,50,60,30]
lst.remove(30) #从列表中移除一个元素，如果有重复元素只移第一个元素
print(lst)
#lst.remove(100)  #ValueError: list.remove(x): x not in list

#pop()根据索引移除元素
lst.pop(1)
print(lst)

#lst.pop(5)    #IndexError: pop index out of range  指定索引不存在

lst.pop()  #如果不指定参数（索引），将删除列表中的最后一个元素
print(lst)


print('----切片操作，删除至少一个元素，将产生一个新的列表对象-------')
new_list=lst[1:3] #从1开始到3，但是不包括3
print('原列表',lst)
print('切片后的列表',new_list)

#不产生新的列表对象，而是删除原列表中的内容
lst[1:3]=[]
print(lst)


#清除列表中的所有元素
lst.clear()
print(lst)


#直接删除
del lst
#print(lst)  #NameError: name 'lst' is not defined