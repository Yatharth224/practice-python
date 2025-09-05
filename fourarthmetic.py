
#write a pyscript to make a calculator which can perform four arthmetic opertion(+-*/) where the operands and oprators are user define and this program contiune until user decline 


continue_check=True
while continue_check :
	n=int(input("enter the numbers :"))
	m=int(input("enter the second number"))
	operator=input("enter the +,-,*,/ operator")

	if operator=='+':
		A= n+m
		print(A)
	elif operator=='-':
		b=n-m 
		print(b)
	elif operator=='*':
		c=n*m
		print(c)
	elif operator=='/':
		d=n/m 
		print(d)
	else :
		print(" invalid syntax")

	choice=input("press Y  to continue or N to stop:").lower()
	if choice=='N':
		continue_check=False
		print("thanks for usnig program")



