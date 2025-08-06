'''def intro(x,y):
	print("hey i am  ",x)
	print("i live in ",y)
intro("aman","indore")
intro("naman","pune")'''


def fact(x):
	result=1
	for i in range (1,x+1):
		result=result*i
	print("factorial of{}={}".format(x,result))
fact(2)
fact(3)
fact(5)