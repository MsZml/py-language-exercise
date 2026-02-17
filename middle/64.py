# Ms.Z的python学习
# 时间:2023/1/27 15:16


#方法重写
#如果子类对继承自父类的某个属性或方法不满意，可以在子类中对其（方法体）进行重新编写
#子类重写后的方法可以通过super().xxx调用父类中被重写的方法

class Person(object):
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def info(self):
        print(self.name,self.age)

class Student(Person):
    def __init__(self,name,age,stu_no):
        super().__init__(name,age)
        self.stu_no=stu_no
    def info(self):
        super().info()  #调用13行
        print(self.stu_no)

class Teacher(Person):
    def __init__(self,name,age,teachofyear):
        super().__init__(name,age)
        self.teachofyear=teachofyear
    def info(self):
        super().info()
        print('教龄',self.teachofyear)

stu=Student('张三',20,'1001')
teacher=Teacher('李四',34,10)

stu.info()
print('-----------')
teacher.info()























