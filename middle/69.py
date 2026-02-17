# Ms.Z的python学习
# 时间:2023/1/28 15:16
class CPU:
    pass
class Disk:
    pass
class Computer:
    def __init__(self,cpu,disk):
        self.cpu=cpu
        self.disk=disk

#(1)变量的赋值
cpu1=CPU()
cpu2=cpu1
print(cpu1,id(cpu1))
print(cpu2,id(cpu2))

#(2)类有浅拷贝

print('------------')
disk=Disk()  #创建一个键盘类的对象
computer=Computer(cpu1,disk)  #创建一个计算机类的对象

#浅拷贝  对象包含的子对象的内容不拷贝，因此，源对象与拷贝对象会引用同一个子对象 #就是只有表面id是新的，其余还指向原来的
import copy
print(disk)
computer2=copy.copy(computer)
print(computer,computer.cpu,computer.disk)
print(computer2,computer2.cpu,computer2.disk)

#深拷贝  使用copy模块的deepcopy函数，递归拷贝对象中包含的子对象，源对象和拷贝对象所有的子对象也不相同
print('------------------------------')
computer3=copy.deepcopy(computer)
print(computer,computer.cpu,computer.disk)
print(computer3,computer3.cpu,computer3.disk)







