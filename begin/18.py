# Ms.Z的python学习
# 时间:2023/1/14 20:29

'''
#要求输出1到50之间所有5的倍数
for item in range(1,51):
    if item%5==0:
        print(item)


for i in range(1,51):
    if i%5!=0:  #i%5不等于0，跳出来，继续循环，i%5=0，执行输出
        continue
    print(i)
'''

#if else  if条件表达式不成立时执行else
# while else   for else   没有碰到break时执行else
a=0
while a<3:
    pwd=input('请输入密码')
    if pwd =='888':
        print('密码正确')
        break
    else:
        print('密码不正确')
    a+=1
else:
    print('三次密码均输入错误')
