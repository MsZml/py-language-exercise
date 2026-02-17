# Ms.Z的python学习
# 时间:2023/1/25 20:43

#python常见的异常类型
'''
ZeroDivisionError 除(或取模）零（所有数据类型）
indexError 序列中没有此索引(index)
KeyError  映射中没有这个键
NameError  未声明/初始化对象（没有属性）
SyntaxError  Python语法错误
ValueError   传入无效的参数
'''

#traceback打印异常信息
#print(10/0)
'''
import traceback
try:
    print('-----------')
    print(1/0)
except:
    traceback.print_exc()
'''
#ZeroDivisionError: division by zero


















