'''x= int(input("Enter the number for square :"))
a=x**(1/2)
print("the square root of the {} is {}. ".format(x,a))'''

"""n= int(input("enter the number :"))
'''for i in range (2,n):
	if n%i==0:
		print("composite")
		break
else:
	print("prime")'''
for i in range (1,n):
	if n%i==0:
		#print("{} is factor  of {}".format(i,n))
	#else:
		#print("{} is  not a factor  of {}".format(i,n))
		for j in range(1,i):

			if j%i==0:
				print("{} it is composite factor of {}".format(i,n))
			else :
				print("{} it is prime factor of {}".format(i,n))"""






n = int(input("enter the number :"))
for i in range (1,n+1):
	if n%i==0:
		A=i
		for j in range(	2,i):
			if A%j==0:
				print("{} it is a composite factor of {} ".format(i,n))
				break
		
		else:
			print("{} it is prime factor of {}".format(i,n))
			



