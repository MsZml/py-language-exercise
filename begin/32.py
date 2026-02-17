# Ms.Z的python学习
# 时间:2023/1/17 9:12


#Python语言提供的内置数据结构
#与列表、字典一样都属于可变数据类型的序列
#集合是没有value的字典

#集合的创建方式
s={2,3,4,5,5,6,7,7}   #集合中的元素不能选重复
print(s)

#第二种创建方式使用set()
s1=set(range(6))
print(s1,type(s1))

s2=set([1,2,4,5,5,5,65])
print(s2,type(s2))

s3=set((1,2,4,4,5,65))
print(s3,type(s3))

s4=set('Python')
print(s4,type(s4))

s5=set({12,4,34,5,66,4})
print(s5,type(s5))

#定义一个空集合
s6={}
print(type(s6))    #结果输出的是字典类型

s7=set()
print(type(s7))

#集合的相关操作
s={10,20,30,405,60}
#集合元素的判断操作
print(10 in s)     #True
print(100 in s)     #False
print(10 not in s)     #False
print(100 not in s)     #True
print('-----------------------')
#集合元素的新增操作

#调用add()方法，一次添中一个元素
#调用update()方法至少添中一个元素
s.add(80)
print(s)
s.update({200,400,300})
print(s)

s.update([100,99,8])
s.update((78,64,56))
print(s)

print('------------删除-----------')
#集合元素的删除操作
s.remove(100)
print(s)
#s.remove(500)   #KeyError: 500
s.discard(500)   #没有500，但不报异常
s.discard(300)
print(s)
s.pop()   #删掉第一个
print(s)
s.pop()   #删掉第一个
print(s)
#s.pop(400)    #TypeError: pop() takes no arguments (1 given)   400不是第一个反而会报错
print(s)

s.clear()
print(s)

