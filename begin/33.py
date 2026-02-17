# Ms.Z的python学习
# 时间:2023/1/17 21:13

s={10,20,30,40}
s2={30,40,20,10}
print(s==s2)     #True
print(s!=s2)     #False

#一个集合是否是另一个集合的子集
s1={10,20,30,40,50,60}
s2={10,20,30,40}
s3={10,20,90}
print(s2.issubset(s1))  #True
print(s3.issubset(s1))  #False
print('-----------------')
#一个集合是否是另一个集合的超集
print(s1.issubset(s2))   #True
print(s1.issubset(s3))   #False
print('---------------')
#两个集合是否含有交集
print(s2.isdisjoint(s3))    #有交集为False
s4={100,200,300}

print(s2.isdisjoint(s4))    #没有交集为True















