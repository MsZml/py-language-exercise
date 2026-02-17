# Ms.Z的python学习
# 时间:2023/1/10 13:44
#python中保留字，不能用来命名py文件，下面结果是保留字

import keyword
print(keyword.kwlist)

#标识符
#变量、函数、类、模块和其它对象的起的名字就叫标识符
#规则：字母、数字、下划线
#     不能以数字开头
#     不能是保留字
#     严格区分大小写


#变量
name='maliya'
print(name)
print('标识',id(name))
print('类型',type(name))
print('值',name)