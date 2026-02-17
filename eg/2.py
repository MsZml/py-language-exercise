# Ms.Z的python学习
# 时间:2023/2/19 16:57

print('\033[0:35m\t\t图书音像勋章\033[m')
print('\033[0:35m---------------------\033[m')


height=170
weight=50.5
bmi=weight/(height+weight)
print('您的身高是：'+str(height))
print('您的体重是：'+str(weight))
print('您的bmi指数是:'+str(bmi))
print('您的bmi指数是:{:0.2f}'.format(bmi)) #转两位小数


#二进制转换
def fun():
    num=int(input('请输入一个十进制整数')) #将str类型转换成int类型
    print(num,'的二进制数为：',bin(num)) #第一种写法,使用了个数可变的位置参数
    print(str(num)+'的二进制数为：'+bin(num)) #第二种写法，使用”+“作为连接符（+的左右均为str类型）
    print('----------------------------------')
    print('%s的二进制为：%s' % (num,bin(num))) #第三种写法，格式化字符串
    print('{0}的二进制数为：{1}'.format(num,bin(num))) #第三种写法，格式化字符串
    print(f'{num}的二进制数为：{bin(num)}') #第三种写法，格式化字符串
    print('-----------------------------')
    print(f'{num}的八进制数为：{oct(num)}')
    print(f'{num}的十六进制数为：{hex(num)}')

if __name__=='__main__':
    while True:
        try:
            fun()
            break
        except:
            print('只能输入整数！程序出错，请重新输入')
