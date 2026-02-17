# Ms.Z的python学习
# 时间:2023/1/16 11:06

scores={'张三':100,'李四':98,'王五':45}
#字典元素的遍历
for item in scores:
    #print(item)
    print(item,scores[item],scores.get(item))

d={'name':'张三','name':'李四'}   #key不允许重复
print(d)

d={'name':'张三','nikename':'张三'}   #value不允许重复

#字典中的元素是无序的
# 字典中的key必须是不可变对象    整数，字符串
#字典也可以根据需要动态地伸缩
#字典会浪费较大的内存，是一种使用空间换时间的数据结构


print('--------字典生成式----------')
items=['Fruits','Book','Others']
prices=[96,78,85]
d={item:price  for item ,price in zip(items,prices)}
print(d)

d={item.upper():price  for item ,price in zip(items,prices)}  #加个upper可以变成大写
print(d)