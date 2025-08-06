#write a pyscript to check the prime number 

n= int(input("enter the the number to check:"))
for i in range (2,n):
	if n%i==0:
		print("composite")
		break
else:
	print("prime")
