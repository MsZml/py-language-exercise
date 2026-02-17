# Ms.Z的python学习
# 时间:2023/1/14 20:05

'''
#输出100到999之间的水仙花数
# 举例：
# 153=3*3*3+5*5*5+1*1*1
#

for item in range(100,1000):
    ge=item%10
    shi=item//10%10
    bai=item//100
    #print(bai,shi,ge)

    if ge**3+shi**3+bai**3==item:
        print(item)
'''

'''
#从键盘录入密码，最多输入3次，如果正确就结束循环
for item in range(3):
    pwd=input('请输入密码：')
    if pwd =='8888':
        print('密码正确')
        break
    else:
        print('密码不正确')
'''


a=0
while a<3:
    pwd=input('请输入密码：')
    if pwd=='22':
        print('密码正确')
        break
    else:
        print('密码不正确')
    a+=1     #这个条件不要忘记