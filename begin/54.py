# Ms.Z的python学习
# 时间:2023/1/25 17:59


#try...except...else...finally结构
try:
    n1=int(input('请输入一个整数：'))
    n2=int(input('请输入另一个整数：'))
    result=n1/n2
except BaseException as e:
    print('出错了')
    print(e)
else:
    print('结果为：',result)
finally:
    print('无论是否产生异常，总会执行的代码，谢谢您的使用')
print('程序结束')




















