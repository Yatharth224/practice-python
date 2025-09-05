'''write a python script to take n intrerger from user and calculate there mean '''



a=int(input("enter the range"))
sum=0
avg=0
for i in range(1,a+1):
	num=int(input("enter the number:"))
	sum=(sum+num)

avg=sum/a
print(avg)


