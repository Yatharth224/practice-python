#write a python script ot make calculator where four arthmetic opertions {+-/*}are implemented through functions for each operation#


def cal(x,A,B):
	if x=="+":
		C=A+B
		print("the sum=",C)

	elif x=="-":
		C=A-B
		print("the subtraction = ",C)

	elif x=="/":
		C=A/B
		print("the divison = ",C)

	elif x=="*":
		C=A*B
		print("the multiplication = ",C)
	else :
		print("invalid syntax ")


print(' welcome to the simple calculator')
continue_check = True
while continue_check:
	x = input ( " enter the operator to perform +,-,*,/")

	A = int(input(" enter the first  number :"))
	B = int(input("enter the second number :"))

	cal(x,A,B)

	choice = input("Enter Y to continue and N to stop: ")
	if choice == "n" or choice=="N":
        	continue_check = False
        	print("Thanks for using our program")







