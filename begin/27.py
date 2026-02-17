# Ms.Z的python学习
# 时间:2023/1/16 10:36

#key的判断
scores={'张三':100,'李四':98,'王五':45}
print('张三' in scores)
print('张三' not in scores)

#删除指定的key-value
del scores['张三']
#scores.clear() #清空字典的元素
print(scores)
scores['陈六']=98  #新增元素
print(scores)

scores['陈六']=100  #修改元素
print(scores)

print('---获取所有的key-----')
scores={'张三':100,'李四':98,'王五':45}
print(scores)
keys=scores.keys()
print(keys)
print(type(keys))
print(list(keys)) #将所有的key组成的视图转换成列表

#获取所有的value
values=scores.values()
print(values)
print(type(values))
print(list(values))

#获取所有的key-value
items=scores.items()  #这里必须是items，其他会报错
print(items)
print(list(items))   #转换之后的列表是由元组组成