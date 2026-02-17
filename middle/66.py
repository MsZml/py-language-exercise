# Ms.Z的python学习
# 时间:2023/1/28 10:42

class A:
    pass
class B:
    pass
class C(A,B):
    def __init__(self,name,age):
        self.name=name
        self.age=age
class D(A):
    pass
#创建C类对象
x=C('Jack',20)  #x是C类型的一个实例对象
print(x.__dict__)  #实例对象的属性字典
print(C.__dict__)   #类对象的属性字典
print('-------')
print(x.__class__)  #<class '__main__.C'>输出了对象所属的类

print(C.__bases__)  #C类的父类类型的元素
print(C.__base__)   #类的基类
print('---------------------')
print(C.__mro__)  #类的层次结构
print(A.__subclasses__())  #子类的列表

























