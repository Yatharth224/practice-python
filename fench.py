# write a pyscript to print to calculate wire requirement to 1)fench the feild is rectangle in shape 2) the feild is square in shape 3) the feild is circle if every fench is user define ,the deminsion of the feild is user define which are in feets  and the cost of wire is 20 rupees/ inch



'''2lb
2*22/7*r
4a'''


l=int(input("enter the length of the feild:"))
b=int(input("enter the breadth of the feild"))
R=int(input("enter the rounds to fench "))
a=2*(l+b)
print("the total perimeter to fench is",a)
cost=a*12
totalcost=cost*20
print("the total amount to fench is ",totalcost)
C=totalcost*R
print(" the totalcost after number of rounds",C)



r=int(input("enter the radius of circle:"))
R=int(input("enter the rounds to fench "))
c=2*(22/7)*r
print("the total perimeter to fench is",c)
cost=c*12
totalcost=cost*20
print("the total amount to fench is ",totalcost,)
D=totalcost*R
print(" the totalcost after number of rounds",D)


a=int(input("enter the side of square:"))
R=int(input("enter the rounds to fench "))
e=4*a
print("the total perimeter to fench is",e)
cost=e*12
totalcost=cost*20
print("the total amount to fench is ",totalcost)
f=totalcost*R
print(" the totalcost after number of rounds",f)



