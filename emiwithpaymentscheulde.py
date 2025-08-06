"""write a python script to calculate simple interset of a loan where principle ,rate of interest and time tenure in years  are user define 
2 now claculate the toatal payable amount and emi amount
3now the basis of emi ammount provide payment scheulde consiting of ammount paid interset paid amount remaining.
installment 1
principle paid = all till 2 digits decimal
interest paid =
remaining ammount 
-----------------------
continues like this for all



"""



p= int(input(" enter the principle ammount :"))
r=int(input(" enter the rate of interest :"))
t=int(input(" enter the time tenure :"))
a=(p*r*t)/100
print("the simple interest is {}".format(a))
time=t*12
total_ammount=p+a
emi=total_ammount/time
print("emi =",emi)
for i in range (1,time+1):
	principle=p/time
	interest=a/time
	total_ammount=total_ammount-emi
	
	print("installment {}".format(i))
	print("principle paid = {:.2f}".format(principle))
	print("interest paid = {:.2f}".format(interest))
	print("total amount paid = {:.2f}".format(emi))
	print("remaining amount = {:.2f}".format(total_ammount))
	print("------------------------------------------------------------------")



