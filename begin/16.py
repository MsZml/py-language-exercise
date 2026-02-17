# Ms.Z的python学习
# 时间:2023/1/14 16:54

for item in 'Python':
    print(item)

print('---------------')
#range()产生一个整数序列，也是一个可迭代的对象
for i in range(10):
    print(i)


#如果在循环体中不需要使用到自定义变量，可将自定义变量写为“_"
for _ in range(5):
    print('人生苦短，')

sum=0
for i in range(1,101):
    if i %2==0:
        sum+=i
print(sum)




