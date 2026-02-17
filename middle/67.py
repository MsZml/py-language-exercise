# Ms.Z的python学习
# 时间:2023/1/28 11:04

#特殊方法
a=20
b=100
c=a+b  #两个整数类型的对象的相加操做
d=a.__add__(b)

print(c)
print(d)

class Student:
    def __init__(self,name):
        self.name=name

    def __add__(self, other):
        return self.name+other.name
    def __len__(self):
        return len(self.name)

stu1=Student('张三')
stu2=Student('李四')

s=stu1+stu2    #实现了两个对象的加法运算（因为在Student类中 编写__add__()特殊的方法）
print(s)
print('---------------------------------')
lst=[11,22,33,44]
print(len(lst))  #len是内容函数len
print(lst.__len__())

print(len(stu1))


















