# Ms.Z的python学习
# 时间:2023/1/25 17:29

#try...except...else结构
#如果try块中没有抛出异常，则执行else块，如果try中抛出异常，则执行except块


try:
    a = int(input('请输入第一个整数'))
    b = int(input('请输入第二个整数'))
    result = a / b
except BaseException as e:
    print('出错了',e)
else:
    print('计算结果为：',result)


















