n= int(input("enter the number :"))
for i  in range (1,n+1):
	if n%i==0:
		print("{} is the factor of {} ".format(i,n))
	else:
		print("{} is not the factor of {}".format(i,n))

