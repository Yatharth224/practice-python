#write a pyscript for average with while loop
n= int (input("enter the range : "))

i=1
sum =0
while i<=n:
	A=int(input("enter the number :"))
	sum=sum+A
	i+=1

print("the total is :",sum)

b = sum/n
print("the average is ",b)