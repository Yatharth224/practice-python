var_a={1:"mohit",2:"rohit","3":456}
'''for i in var_a:
	print(i)
	print(var_a[i])
for j in var_a.values():   # using .values function for accessing values
	print(j)'''

for m,n in var_a.items(): # using .items function for accessing both keys and values .
	print(m,n)
	print(n)
'''
#for adding an item 

var_a["rohit"]="mango"
print(var_a)

#change an item
var_a[2]="Naman"
print(var_a)

# delete (key)
var_a.pop(1)
print(var_a)'''