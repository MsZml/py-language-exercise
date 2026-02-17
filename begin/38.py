# Ms.Z的python学习
# 时间:2023/1/21 11:23

#字符串替换
s='hello,Python'
print(s.replace('Python','Java'))
s1='hello,Python,Python,Python'
print(s1.replace('Python','Java',2))

#字符串的合并
lst=['hello','java','Python']
print('|'.join(lst))
print(' '.join(lst))
print('*'.join('Python'))

#比较字符串
#首先比较第一个，相等比较下一个，依次比较
#比较的时字符串的ordinal value的值
print('apple'>'app')
print('apple'>'banana')  #97>98
print(ord('a'),ord('b'))
print(chr(97),chr(98))  #查ascll码的值

print(ord('赵'))
print(chr(36213))

print(ord('孟'))
print(ord('丽'))

print('------------')
a=b='Python'
c='Python'
print(a==b)  #True
print(b==c)  #
print(a is b)
print(a is c)
print('-------------')
print(id(a))
print(id(b))
print(id(c))
print('----------------------')
#字符串的切片操作
s='hello,Python'
s1=s[:5]   #从0开始，到4截至
s2=s[6:]   #从6开始，到最后截止
s3='!'
newstr=s1+s2+s3

print(s1)
print(s2)
print(newstr)
#id值不一样，产生的是新的字符串
print(id(s))
print(id(s1))
print(id(s2))
print(id(s3))
print(id(newstr))

print('------------切片[start:end:step]-----------')
print(s[1:5:1])  #从1开始截到5（不包含5），步长为1
print(s[::2])   #从头到尾，步长为2
print(s[::-1])  #默认从字符串的最后一个元素开始，到字符串的最后一个元素结束，因为步长为负数
print(s[-6::1])  #从索引为-6开始，到字符串的最后一个元素结束，步长为1











