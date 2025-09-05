
from math import factorial
from time import  *
print("using module time ")
start=time()#.perf_counter()
a=int(input("enter the number :"))
start=time()
b=factorial(a)
print(" the factorial of {} is {}".format(a,b))


end=time()#.perf_counter()

print("the start time = {}".format(start))
print("the start time = {}".format(end))
print(" the total time of execution is {} sec ".format(end-start))

print("=============================================================================")

print("using for loop ")
starting_time=time()#.perf_counter()
m=int(input("enter the number:"))
start=time()
a=1
for i in range(1,m+1):
	a=a*i
print("Factorial of {}={}".format(m,a))
ending_time=time()#.perf_counter()
print("the start time = {}".format(starting_time))
print("the start time = {}".format(ending_time))
print(" the total time of execution is {} sec ".format(ending_time-starting_time))

print("===============================================================")

print(" using while loop")
starting=time()#.perf_counter()
x= int(input("Enter the number:"))

fact=1
i=1
while i<=x:
	fact=fact*i
	i=i+1
print(fact)
ending=time()#.perf_counter()
print("the start time = {}".format(starting))
print("the start time = {}".format(ending))
print(" the total time of execution is {} sec ".format(ending-starting))
