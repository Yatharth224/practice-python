def fact(a):
	result =1
	for i in range (1,a+1):
		result=result*i
	return result

n = int (input("enter the value of n:"))
r= int (input("enter the value of r :"))

n_result= fact(n)
r_result= fact(r)
nr_result=fact(n-r)
npr=n_result/(nr_result*r_result)
print("{}C{} = {}".format(n,r,npr))
#print(b,c,d)