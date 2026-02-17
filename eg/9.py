# Ms.Z的python学习
# 时间:2023/2/25 21:09

x=97 #代表的是a的ASCII的值
for _ in range(1,27):
    print(chr(x),'---->',x)
    x+=1

print('-------------------------')
x=97
while x<123:
    print(chr(x),'---->',x)
    x+=1