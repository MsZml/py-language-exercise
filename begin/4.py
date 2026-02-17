# Ms.Z的python学习
# 时间:2023/1/12 10:53


#整数类型->int->45 正数，负数，0
#浮点数类型->float->3.1415926
#布尔类型->bool->True,False
#字符串类型->str->'人生苦短，我用Python'

#整数类型
n1=0
print(n1,type(n1))

print('十进制',118)
print('二进制',0b1011111)
print('八进制',0o176)
print('十六进制',0x1eaf)

#个别情况
n2=1.1
n3=2.2
print(n2+n3)

from decimal import Decimal
print(Decimal('1.1')+Decimal('2.2'))


#布尔类型
f1=True
f2=False

print(f1,type(f1))
print(f2,type(f2))

print(f1+1)
print(f2+1)

#字符串
#三引号可以多行
str1='rensheng'
str2="rensheng"
str3="""rensheng,
kuduan"""
str4='''rensehng,
kuduan'''
print(str1)
print(str2)

print(str3)
print(str4)


