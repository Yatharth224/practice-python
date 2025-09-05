 

#write a py script to find the maximum and minimum value in a set 
x = {2,32,3,52}
chota = None
bada = None

for i in x : 
	if chota == None :
		chota = i
	elif chota > i :
		chota = i

for j in x : 
	if bada == None :
		bada = j 
	elif bada < j : 
		bada = j 

print("chotaimum Value : ",chota)
print("badaimum Value : ",bada)

