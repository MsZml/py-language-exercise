# Ms.Z的python学习
# 时间:2023/1/15 16:23

#向列表的末尾添加一个元素
#append()
lst=[10,20,30]

print('添加元素之前',lst,id(lst))
lst.append(100)
print('添加元素之后',lst,id(lst))

lst2=['hello','world']
#lst.append(lst2)  #将lst2做为一个元素添加到列表的末尾
lst.extend(lst2)
print(lst)


#在任意位置上添加一个元素
lst.insert(1,90)
print(lst)

lst3=[True,False,'Hello']
#在任意位置上添加N多个元素
lst[1:]=lst3
print(lst)

