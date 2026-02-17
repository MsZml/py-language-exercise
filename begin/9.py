# Ms.Z的python学习
# 时间:2023/1/13 8:27

i=3+4
print(i)


a=b=c=20
print(a,id(a))
print(b,id(b))
print(c,id(c))
print('--------------------')
a=20
a+=30   #a=a+30
print(a)
a-=10
print(a)   #还有*=  /=  //=  %=

#解包赋值  交换两个数，不用中间变量
a,b,c=20,30,40   #左右变量的个数应该一样
print(a,b,c)

a,b=b,a
print(a,b)
