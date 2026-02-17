# Ms.Z的python学习
# 时间:2023/1/26 20:41

class Student:
    def __init__(self,name,age):
        self.name=name
        self.__age=age   #年龄不希望在类的外部被使用，所以加了两个__
    def show(self):
        print(self.name,self.__age)

stu=Student('张三',20)
stu.show()
#在类的外使用使用name与age
print(stu.name)
#print(stu.__age)  #会报错，遇到__就说明不希望被使用
print('------')
print(dir(stu))
print(stu._Student__age)  #在类的外部可以通过  _Student__age进行访问

























