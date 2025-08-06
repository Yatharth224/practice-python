n =int (input("enter the number of items:"))
r= int(input("enter the number of choosen items"))
a=1
b=1
c=1
d=n-r
for i in range (1,n+1):
	a=a*i
print('the factorial of n is ',a)

for m in range(1,r+1):
	b=b*m
print("the factorial of r is ",b)

for p in range(1,d+1):
	c=c*p
print(" the factorial of n-r is",c)


e =b*c
f =a/e
print(" the answer is ",f)