# Ms.Z的python学习
# 时间:2023/2/1 17:35

file=open('c.txt','r') #这里测a文件和c文件
file.seek(2)  #一个中文占两个字节,从第二个字开始读，1就报错
print(file.read())
print(file.tell())  #返回文件当前的指针
file.close()





