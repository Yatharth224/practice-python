#Tuple : Heterogenous, Duplicate values are allowed, Indexed and Ordered, Immutatable

#CRUD
#Create 
#read 
#delete

#create a tuple 

tuple1 = ("mohit",29,45.5,"Indore")
print(tuple1)
print(type(tuple1))

#read 
#reading using index 
for i in range(len(tuple1)):
	print(i)
	print(tuple1[i])

#reading element via iteratable manner
for j in tuple1 : 
	print(j)

#delete
del(tuple1)

print(tuple1)
