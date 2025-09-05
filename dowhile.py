contiune_check=True
while contiune_check==	True:
	x=int(input("enter the value:"))
	fact=1
	i=1
	while i<=x:
		fact=fact*i
		i=i+1
	print("factorial of {}={}".format(x,fact))
	choice=input("press Y  to continue or N to stop:")
	if choice=='N':
		contiune_check=False
		print("thanks for usnig program")
	else:
		contiune_check=True

