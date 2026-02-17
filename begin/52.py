# Ms.Z的python学习
# 时间:2023/1/25 11:51

'''
a=int(input('请输入第一个整数'))
b=int(input('请输入第二个整数'))
result=a/b
print('结果为：',result)   #输入字母或者第二个输入0，或者不输入就会报错
'''

try:
    a = int(input('请输入第一个整数'))
    b = int(input('请输入第二个整数'))
    result = a / b
    print('结果为：', result)

except ZeroDivisionError:
    print('对不起，除数不允许为0')
except ValueError:
    print('只能输入字符串')
print('程序结束')












#ValueError   ZeroDivisionError   ValueError





