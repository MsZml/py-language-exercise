# Ms.Z的python学习
# 时间:2023/1/15 9:10

#for in 用于遍历可迭代的对象
#嵌套循环，外层循环执行一次，内层循环执行完整一轮
#流程控制语句break和continue在二重循环中的使用
for i in range(5):   #range函数起始值默认为0，步长默认为1
    for j in range(1,11):
        if j%2==0:
            #break    #break在内层跳出循环，不影响外层
            continue   #退出当前循环，进入下一次循环
        print(j,end='\t')
    print()
