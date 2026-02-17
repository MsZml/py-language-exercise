# Ms.Z的python学习
# 时间:2023/1/29 8:56

#导入模块
#import 模块名称 as别名   导入所有
#from 模块名称 import 函数/变量/类

import math  #关于数学运算
print(id(math))
print(type(math))
print(math)
print(math.pi)
print('-----------------------')
print(dir(math))
print(math.pow(2,3),type(math.pow(2,3)))
print(math.ceil(9.001))  #向上取整
print(math.floor(9.999))  #向下取整
print('---------------------')
from math import pi
import math
print(pi)
print(pow(2,3))   #这个没导入math
print(math.pow(2,8))  #这个导入math模块

