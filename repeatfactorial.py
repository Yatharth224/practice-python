x = "continue"
while (x == "continue") :
	m=int(input("enter the number:"))
	a=1
	for i in range(1,m+1):
		a=a*i
	print("Factorial of {}={}".format(m,a))
	choice = input("Enter Y to Continue and N to Stop : ")
	if choice == "N" or choice == "n":
		x = "Stop"
