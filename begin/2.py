# Ms.Z的python学习
# 时间:2023/1/10 13:15
#转义字符\
print('hello\nworld')    #\n表示换行
print('hello\tworld')     #表示四个空格，如果有四个字母占位，就另起，否则接着
print('hello\rworld')     #覆盖,光标退回到初始位置
print('hello\bworld')     #退一个格，将o退没了

#网址类，加两个反斜杠
print('http:\\\\www.baidu.com')
#t说话引号
print('老师说:\'大家好')

#原字符，不希望字符串中的转义字符起作用，就使用原字符，就是在字符串之前加上r，或者R
print(r'hello\nworld')

#注意：最后一个字符不能是反斜杠，但是最后两个可以
#print(r'hello\nworld\')
print(r'hello\nworld\\')


#calc命令，打开电脑计算器
#
print(chr(0b100111001011000))  #0b是二进制
print(ord('乘'))  #输出十进制
print(id('乘'))

print(ord('田'))
print(ord('润'))