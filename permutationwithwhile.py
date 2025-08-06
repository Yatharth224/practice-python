#write a pyscript for permuatation  with while loop
n=int(input("enter the of n :"))
r=int(input("enter the of r :"))
fact=1
i=1

while i<=n:
	fact=fact*i
	i+=1

fact2=1
i=1
while i<=n-r:
	fact2*=i
	i=i+1

c=fact/fact2

print(" the permtation of npr is ",c)


