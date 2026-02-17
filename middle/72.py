# Ms.Z的python学习
# 时间:2023/1/29 9:18

#在72中导入calc自定义模块
import calc
print(calc.add(10,20))
print(calc.div(10,4))


from calc import add
print(add(10,20))