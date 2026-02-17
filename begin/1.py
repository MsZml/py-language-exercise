# Ms.Z的python学习
# 时间:2023/1/10 12:03
#python（1）

#print()
#可以输出数字
#可以输出字符串
#含有运算符的表达式
print(520)
print('hello')
print("hello")
print(3+1)

#将数据输出到文件中
fp=open('D:\save data\pycharm/text.txt','a+')#a+如果文件不存在就创建，存在就在文件内容的后面继续追加   自己打开试了试，其实意思就是打开文件几次，就输出几次结果

print('helloworld',file=fp)
fp.close()

#不进行换行输出（输出内容在一行当中）
#print('hello','world','Python')