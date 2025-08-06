#write a python script to calculate factorial of first 100 integers
#result=result*iresult = 1
'''for i in range (1,101):
	result=result*i
	print(" factorial of {} = {}".format(i,result))'''

def factorial(x):
	result=1
	for i in  range(1,101):
		result=result*i
	print("factorial of {} = {}".format(x,result))
for y in range(1,101):
	factorial(y)