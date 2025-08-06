#write a pyscript for combintion  with while loop


n=int(input("enter the value of n :"))
r=int(input("enter the value of r :"))

fact=1
i=1
while i<=n:
	fact=fact*i
	i=i+1
print("the factorial of n is",fact)

fact2=1
j=1
while j<=n-r:
	fact2=fact2*j
	j=j+1
print(" the factorial of n-r is :",fact2)


fact3=1
k=1
while k<=r:
	fact3=fact3*k
	k+=1
print("the factorial of r is :",fact3)	


c=fact2*fact3
d=fact/c 
print(" the value of ncr is :",d)