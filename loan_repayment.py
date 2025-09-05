"""
Problem Statement
Write py script to make a loan repayment schedule for a loan which is given on simple interest 
mechanism where Principal, Rate of Interest and Time (in Years) are user defined.
"""

print("***Welcome to Our Loan Calculator***")
print("Please Enter The Required Details ")
Principal = float(input("Enter Principal : ")) #Principal variable will hold the value of user defined Principal Amount
Rate = float(input("Enter Rate : ")) #Rate variable will hold the value of user defined Rate of Interest
Time = int(input("Enter Time (in years) : ")) #Time Variable will hold the value of user defined Time Tenure of loan in years

Simple_Interest = (Principal*Rate*Time)/100 #simple interest is calculated using the formula (p*r*t)/100
Amount = Principal + Simple_Interest # Total Payable Amount is calculated by adding Principal and Simple Interest value
 
print("+++++++++++++++++++++++++++++++++++")
print("Loan Details")
print("Principal :",Principal)
print("Rate :",Rate)
print("Time (in Years ):",Time)
print("Simple Interest : ",Simple_Interest)
print("Total Payable Amount : ",Amount)
print("+++++++++++++++++++++++++++++++++++")

#Code for printing the repayment schedule

#Calculate EMI value 

T = Time * 12 #T is time tenure in month which is calculated by the formula T= Time *12 where Time is Time Tenure in Years
Emi = Amount / T #EMI varaible will hold the value of EMI to be paid on monthly basis 

Monthly_Interest = round((Simple_Interest / T),2)
Emi_Without_Interest = round((Emi - Monthly_Interest),2)
Remaining_Principal = Principal
print("EMI per Month : ",Emi)
print("Monthly Interest:",Monthly_Interest)
print("Principal Paid per Month :",Emi_Without_Interest)

for i in range(1,T+1) :
	Remaining_Principal = round((Remaining_Principal - Emi_Without_Interest),2)
	print("======================================")
	print("Installment No :",i)
	print("Principal Paid :",Emi_Without_Interest)
	print("Interest Paid:",Monthly_Interest)
	print("Remaining Principal :",Remaining_Principal)
	print("======================================")


"""f = 12.111111111111111111111111
print("Real Value : ",f)
r = round(f,2)
print("Value After Rounding off : ",r)"""