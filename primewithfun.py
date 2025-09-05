"""def prime_check(n):
	for i in range (1,n+1):
		if n%i==0:
			A=i
			for j in range(	2,i):
				if A%j==0:
					print("{} it is a composite factor of {} ".format(i,n))
					break
			
			else:
				print("{} it is prime factor of {}".format(i,n))

				


n = int(input("enter the number :"))

prime_check(n)"""


def prime(i):
	for j in range(	2,i):

		if i%j==0:
			print("{} it is a composite factor of {} ".format(i,n))
			break
			
	else:
		print("{} it is prime factor of {}".format(i,n))
	return prime

n = int(input("enter the number :"))

for i in range (1,n+1):
		if n%i==0:
			
			prime(i)

