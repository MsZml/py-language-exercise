# Ms.Z的python学习
# 时间:2023/1/16 9:28


#字典是以键值对的方式存储数据，字典是一个 无序 的序列  不可变序列
#python中的字典根据hash函数计算key查找value所在的位置

#字典的创建方式
#使用{}创建字典
scores={'张三':100,'李四':'98','王五':45}
print(scores)
print(type(scores))

#第二种创建  dict()
student=dict(name='jack',age=20)
print(student)

#空字典
d={}
print(d)

print('-----------------------------')
#获取字典的元素
scores={'张三':100,'李四':98,'王五':45}
print(scores['张三'])
#print(scores['陈六'])  #KeyError: '陈六'

print('----第二种方法------')
print(scores.get('张三'))
print(scores.get('陈六'))   #None
print(scores.get('麻七',99))   #99是在查找’麻七‘所对的value不存在时，提供的一个默认值

