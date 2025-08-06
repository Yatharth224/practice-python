
'''write a py script to calculate the permutation of pnr and cnr'''


n= int(input("Enter the number of items :"))
r= int(input("Enter the choosen number :"))

a=1

for i in range(1,n+1):
	a=a*i
print(a)

c=n-r
b=1

for m in range(1,m+1):
	b=b*m 
print(b)


d= a/b
print(d)