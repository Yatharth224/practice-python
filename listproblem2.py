# wps to store your information {name,address,email,phoneno}and display it where the information are user define


name=(input("enter your name:"))
address=input("enter your address:")
email=input("enter your email:")
phone=int(input("enter your phone number :"))
info=[]
info.append(name)
info.append(address)
info.append(email)
info.append(phone)
print(info)

# wps to store various factors of user define number in list

num=int(input("enter the number :"))
fact=[]
for i in range(1,num+1):
	if num%i==0:
		fact.append(i)

print("the factors are {}".format(fact))


