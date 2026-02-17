# Ms.Z的python学习
# 时间:2023/1/15 8:00
'''
#输出一个三行四列的矩形
for i in range(1,4):  #行表，执行三次，一次是一行
    for j in range(1,5):
        print('*',end='\t')  #不换行输出
    print()  #打行
'''

#打印三角形和九九乘法表
for i in range(1,10):
    for j in range(1,i+1):
        #print('*',end='\t')  #这是打印三角形，注意end这里设置不换行
        print(i,'*',j,'=',i*j,end='\t')
    print()
