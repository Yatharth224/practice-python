"""1]write a python script ot make calculator where four arthmetic opertions {+-/*}are implemented through functions for each operation
2upgrade the python script to identify factors of a given number and find the prime number of is usinh a function prime
3} write python script to continue a program excuetion if invalid input in given from the user 
4]write a python script to calculate average of n user define inetger where the values are user define 
5}write a python script to calculate area and volume for the following fig a)cube b) cubiod c} sphere """



#3 average 


x= int (input("enter the range : "))
def avg(x):
	i=1
	Sum =0
	while i<=x:
		A=int(input("enter the number :"))
		Sum=Sum+A
		i+=1
	print("the total sum = ",Sum)
	b=Sum/x
	print("the average = ",b)

avg(x)
