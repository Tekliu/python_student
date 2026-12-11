s=[1,5,6,46,"6444ada",4,4,4,44,4]
print(s[0:2:1])
new=[i for i in s if type(i)==int]
print(*new)
print(s[0:2])
a=(1,2,3,4,5,6,7,8,9,10)
print(a[1:6:2])