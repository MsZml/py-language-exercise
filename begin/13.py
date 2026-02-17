# Ms.Z的python学习
# 时间:2023/1/13 12:37
money=1000
'''
s=int(input('请输入金额'))
if money>=s:
    money=money-s
    print('取款成功，余额为：',money)
'''

#单分支
#判断一个数是奇偶
'''
num=int(input('请输入一个1数'))
if num%2==0:
    print(num,'是偶数')
else:
    print(num,'是奇数')
'''

#多分支
#从键盘录入一个整数：
# 90-100 A
# 80-89 B
# 70-79 C
# 60-69 D
# 0-59 E
# 小于0或大于100的为非法数据
'''
score=int(input('请输入一个成绩:'))
if score>=90 and score<=100:  #也可以这样：90<=score<=100,其他不可以
    print('A')
elif score>=80 and score<90:
    print('B')
elif score>=70 and score<80:
    print('C')
elif score>=60 and score<70:
    print('D')
elif score >=0 and score < 60:
    print('E')
else:
    print('非法数据')
'''

#嵌套
#会员  >=200  8折
#     >=100 9折
#     不打折
#     非会员 >=200 9.5折
#     否则不打折
'''
answer=input('您是会员吗？y/n')
money=float(input('请输入金额：'))
if answer=='y':  #这里注意y是字符串，需要引号
    if money>=200:
        print(money*0.8)
    elif 200>money>=100:
        print(money*0.9)
    else:
        print(money)
else:
    if money>=200:
        print(money*0.95)
    else:
        print(money)
'''

#从键盘录入两个整数，比较两个数的大小
num_a=int(input('请输入第一个整数'))
num_b=int(input('请输入第二个整数'))
'''
if num_a>num_b:
    print(num_a,'大于等于',num_b)    #如果事先没想好，pass可以先占着位置，不会报错
else:
    print(num_a,'小于',num_b)       

'''
'''
print('使用条件表达式进入比较')
print(  str(num_a)+'大于等于'+str(num_b)      if num_a>=num_b else str(num_a)+'小于'+str(num_b)        )
'''


#条件判断需要布尔值
age=int(input('请输入您的年龄:'))
if age:
    print(age)
else:
    print('年龄为：',age)
    